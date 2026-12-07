package com.temzit.nonogram

import kotlin.random.Random

data class Puzzle(val width: Int, val height: Int, val cells: BooleanArray, val seed: Int) {
    init { require(width in 5..15 && height in 5..15 && cells.size == width * height) }
    val rows: List<List<Int>> = (0 until height).map { y -> clues((0 until width).map { x -> cells[y * width + x] }) }
    val columns: List<List<Int>> = (0 until width).map { x -> clues((0 until height).map { y -> cells[y * width + x] }) }
    companion object {
        fun clues(line: List<Boolean>): List<Int> {
            val runs = mutableListOf<Int>(); var n = 0
            for (v in line + false) { if (v) n++ else if (n > 0) { runs += n; n = 0 } }
            return runs.ifEmpty { listOf(0) }
        }
    }
}

object Daily { fun seedFor(year: Int, month: Int, day: Int) = year * 372 + month * 31 + day }

/** Independent line-domain solver. A cell is deduced only when every compatible
 * placement in a row or column agrees. No branch choice enters logicalSolve. */
object Solver {
    fun patterns(length: Int, clues: List<Int>): List<Int> {
        if (clues == listOf(0) || clues.isEmpty()) return listOf(0)
        val out = mutableListOf<Int>()
        fun place(i: Int, start: Int, mask: Int) {
            if (i == clues.size) { out += mask; return }
            val tail = clues.drop(i + 1).sum() + (clues.size - i - 1)
            val run = clues[i]
            for (s in start..(length - run - tail)) place(i + 1, s + run + 1, mask or (((1 shl run) - 1) shl s))
        }
        place(0, 0, 0); return out
    }
    private fun propagate(w: Int, h: Int, rows: List<List<Int>>, cols: List<List<Int>>, state: IntArray): Boolean {
        var changed: Boolean
        do {
            changed = false
            for (axis in 0..1) {
                val count = if (axis == 0) h else w; val length = if (axis == 0) w else h
                for (i in 0 until count) {
                    fun index(j: Int) = if (axis == 0) i * w + j else j * w + i
                    val domain = (if (axis == 0) rows[i] else cols[i]).filter { mask ->
                        (0 until length).all { j -> state[index(j)] == 0 || state[index(j)] == if ((mask and (1 shl j)) != 0) 1 else -1 }
                    }
                    if (domain.isEmpty()) return false
                    for (j in 0 until length) {
                        val bit = 1 shl j
                        val v = if (domain.all { it and bit != 0 }) 1 else if (domain.all { it and bit == 0 }) -1 else 0
                        if (v != 0 && state[index(j)] == 0) { state[index(j)] = v; changed = true }
                    }
                }
            }
        } while (changed)
        return true
    }
    fun logicalSolve(p: Puzzle): IntArray? {
        val s = IntArray(p.width * p.height)
        return if (propagate(p.width, p.height, p.rows.map { patterns(p.width, it) }, p.columns.map { patterns(p.height, it) }, s)) s else null
    }
    fun countSolutions(p: Puzzle, limit: Int = 2): Int {
        val rows = p.rows.map { patterns(p.width, it) }; val cols = p.columns.map { patterns(p.height, it) }
        fun visit(s: IntArray): Int {
            if (!propagate(p.width, p.height, rows, cols, s)) return 0
            val i = s.indexOfFirst { it == 0 }; if (i < 0) return 1
            var count = 0
            for (v in listOf(1, -1)) { val t = s.copyOf(); t[i] = v; count += visit(t); if (count >= limit) return limit }
            return count
        }
        return visit(IntArray(p.width * p.height))
    }
}

object Generator {
    /** Rejection sampling with a proof: completed constraint propagation implies a unique
     * solution, because every deduction holds in all solutions of the clues. */
    fun generate(width: Int, height: Int, seed: Int): Puzzle {
        val rng = Random(seed)
        repeat(1200) {
            val density = 0.50 + rng.nextDouble() * 0.32
            val data = BooleanArray(width * height) { rng.nextDouble() < density }
            val p = Puzzle(width, height, data, seed)
            val solved = Solver.logicalSolve(p)
            if (solved != null && solved.none { it == 0 } && solved.indices.all { (solved[it] == 1) == data[it] }) return p
        }
        // Deterministic, nonempty nested strips. Every row is fixed by its one full run.
        val p = Puzzle(width, height, BooleanArray(width * height) { i -> i / width % 3 != 1 }, seed)
        check(Solver.logicalSolve(p)!!.none { it == 0 }); return p
    }
    fun checkpoint() = Puzzle(5, 5, listOf("01110", "11111", "11111", "01110", "00100").joinToString("").map { it == '1' }.toBooleanArray(), 0)
}

class Game(val puzzle: Puzzle) {
    val marks = IntArray(puzzle.cells.size)
    var mistakes = 0; private set
    var won = false; private set
    val lost get() = mistakes >= 3
    var autoCross = false
    /** Display only: after a wrong tap the cell shows its correct answer in red (1 = should be filled, -1 = should stay empty). Never counts as a mark. */
    val errs = IntArray(puzzle.cells.size)
    /** Position inside its line for cells just auto-crossed (-1 = none); the board animates them as a sweep, then calls clearSweep(). */
    val sweepOrder = IntArray(puzzle.cells.size) { -1 }
    var sweepVersion = 0; private set
    fun clearSweep() { sweepOrder.fill(-1) }
    var counted = false
    /** Hint mode: while armed, the next tapped cell is filled with its correct type (filled or crossed). It costs one hint, never a life. */
    var hintArmed = false
    var hintsUsed = 0; private set
    fun hintAt(i: Int): Boolean {
        if(i !in marks.indices || won || lost || marks[i]!=0) return false
        rememberMove(); marks[i]=if(puzzle.cells[i]) 1 else -1; errs[i]=0; hintsUsed++; hintArmed=false; finish(); return true
    }
    private data class Snapshot(val marks: IntArray)
    private val undo = mutableListOf<Snapshot>()
    private val redo = mutableListOf<Snapshot>()
    val canUndo get() = undo.isNotEmpty() && !won && !lost
    val canRedo get() = redo.isNotEmpty() && !won && !lost
    private fun rememberMove() { undo += Snapshot(marks.copyOf()); redo.clear() }
    private fun finish() {
        if(autoCross) {
            var swept=false
            for(y in 0 until puzzle.height) if(rowDone(y)) for(x in 0 until puzzle.width) if(marks[y*puzzle.width+x]==0) { marks[y*puzzle.width+x]=-1; sweepOrder[y*puzzle.width+x]=x; swept=true }
            for(x in 0 until puzzle.width) if(columnDone(x)) for(y in 0 until puzzle.height) if(marks[y*puzzle.width+x]==0) { marks[y*puzzle.width+x]=-1; sweepOrder[y*puzzle.width+x]=y; swept=true }
            if(swept) sweepVersion++
        }
        won = puzzle.cells.indices.all { !puzzle.cells[it] || marks[it] == 1 }
    }
    fun mark(index: Int, fill: Boolean): Boolean {
        if (index !in marks.indices || won || lost) return false
        if(hintArmed) return hintAt(index)
        val value = if(fill) 1 else -1
        if(marks[index]!=0) return false // already marked (fill or cross): never a mistake
        if(puzzle.cells[index]!=fill) { mistakes++; errs[index]=if(puzzle.cells[index]) 1 else -1; return true }
        rememberMove(); marks[index]=value; finish(); return true
    }
    // Undo changes marks, never refunds a life or bypasses the three-error loss.
    fun undo(): Boolean { if(!canUndo)return false;redo+=Snapshot(marks.copyOf());undo.removeAt(undo.lastIndex).marks.copyInto(marks);finish();return true }
    fun redo(): Boolean { if(!canRedo)return false;undo+=Snapshot(marks.copyOf());redo.removeAt(redo.lastIndex).marks.copyInto(marks);finish();return true }
    fun clear(): Boolean { if(won||lost)return false;rememberMove();marks.fill(0);return true }
    fun hint(line: Boolean=false): Boolean {
        if(won||lost)return false
        val i=marks.indices.firstOrNull{marks[it]==0}?:return false
        rememberMove()
        val indices=if(line) (i/puzzle.width*puzzle.width until (i/puzzle.width+1)*puzzle.width).toList() else listOf(i)
        for(j in indices) marks[j]=if(puzzle.cells[j])1 else -1
        finish();return true
    }
    fun restore(saved: IntArray, errors: Int) { require(saved.size==marks.size);saved.copyInto(marks);mistakes=errors.coerceIn(0,3);finish() }
    fun rowDone(y: Int) = (0 until puzzle.width).all { x -> puzzle.cells[y*puzzle.width+x] == (marks[y*puzzle.width+x] == 1) }
    fun columnDone(x: Int) = (0 until puzzle.height).all { y -> puzzle.cells[y*puzzle.width+x] == (marks[y*puzzle.width+x] == 1) }
}
