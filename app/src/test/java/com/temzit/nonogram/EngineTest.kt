package com.temzit.nonogram
import org.junit.Test
import org.junit.Assert.*

class EngineTest {
 @Test fun cluesAndPlacements() {
  assertEquals(listOf(2,1),Puzzle.clues(listOf(true,true,false,true,false)))
  assertEquals(listOf(0),Puzzle.clues(List(5){false}))
  assertEquals(6,Solver.patterns(5,listOf(1,1)).size)
  assertEquals(listOf(31),Solver.patterns(5,listOf(5)))
 }
 @Test fun ambiguousPuzzleRejected() {
  val p=Puzzle(5,5,BooleanArray(25){it/5==it%5},1)
  assertEquals(2,Solver.countSolutions(p));assertTrue(Solver.logicalSolve(p)!!.any{it==0})
 }
 @Test fun generatedPuzzlesHaveUniqueLogicalSolutions() {
  for((w,h) in listOf(5 to 5,10 to 10,15 to 15,5 to 10,15 to 10)) for(seed in 0..7) {
   val p=Generator.generate(w,h,seed)
   val s=Solver.logicalSolve(p)!!
   assertTrue("$w x $h seed $seed",s.none{it==0})
   assertEquals(1,Solver.countSolutions(p))
   assertTrue(s.indices.all{(s[it]==1)==p.cells[it]})
  }
 }
 @Test fun livesAndCompletion() {
  val p=Generator.checkpoint();val g=Game(p)
  repeat(3){g.mark(0,true)};assertTrue(g.lost);assertFalse(g.mark(1,true))
  val win=Game(p);p.cells.indices.filter{p.cells[it]}.forEach{win.mark(it,true)}
  assertTrue(win.won);assertEquals(0,win.mistakes)
 }
 @Test fun undoRedoHintClearRestore() {
  val p=Generator.checkpoint();val g=Game(p)
  val target=p.cells.indices.first{p.cells[it]}
  assertTrue(g.mark(target,true));assertTrue(g.canUndo)
  assertTrue(g.undo());assertEquals(0,g.marks[target]);assertTrue(g.canRedo)
  assertTrue(g.redo());assertEquals(1,g.marks[target])
  assertTrue(g.hint());assertEquals(0,g.mistakes)
  assertTrue(g.clear());assertTrue(g.marks.all{it==0})
  assertTrue(g.undo());assertFalse(g.marks.all{it==0})
  val saved=g.marks.copyOf()
  val g2=Game(p);g2.restore(saved,g.mistakes)
  assertTrue(saved.indices.all{g2.marks[it]==saved[it]});assertEquals(g.mistakes,g2.mistakes)
 }
 @Test fun hintsSolveWithoutMistakes() {
  val g=Game(Generator.generate(5,5,1700))
  while(!g.won && g.hint()){}
  assertTrue(g.won);assertEquals(0,g.mistakes)
  val g2=Game(Generator.generate(5,5,1701))
  assertTrue(g2.hint(true));assertEquals(0,g2.mistakes)
 }
 @Test fun autoCrossAndLifeRules() {
  val p=Generator.checkpoint();val g=Game(p);g.autoCross=true
  for(x in 0 until p.width) if(p.cells[x]) g.mark(x,true)
  assertTrue(g.rowDone(0))
  for(x in 0 until p.width) assertTrue(p.cells[x] || g.marks[x]==-1)
  val g2=Game(p)
  val wrong=p.cells.indices.first{!p.cells[it]}
  g2.mark(wrong,true);assertEquals(1,g2.mistakes);assertFalse(g2.canUndo);assertEquals(0,g2.marks[wrong])
 }
 @Test fun dailySeedDeterministic() {
  assertEquals(Daily.seedFor(2026,12,5),Daily.seedFor(2026,12,5))
  assertNotEquals(Daily.seedFor(2026,12,5),Daily.seedFor(2026,12,6))
  val a=Generator.generate(10,10,Daily.seedFor(2026,12,5))
  val b=Generator.generate(10,10,Daily.seedFor(2026,12,5))
  assertTrue(a.cells.indices.all{a.cells[it]==b.cells[it]})
 }
 @Test fun pictureRulesAndSolvability() {
  val pics=Pictures.parse(java.io.File("src/main/assets/packs.txt").readText())
  assertTrue(pics.size>=150);assertEquals(pics.size,pics.map{it.id}.toSet().size)
  for(pic in pics) {
   assertEquals(pic.size*pic.size,pic.cells.size)
   val p=Puzzle(pic.size,pic.size,pic.cells,1)
   val s=Solver.logicalSolve(p)!!
   assertTrue(pic.id,s.none{it==0});assertEquals(pic.id,1,Solver.countSolutions(p))
  }
 }
 @Test fun tappingMarkedCellIsNeverAMistake() {
  val p=Generator.checkpoint();val g=Game(p)
  val f=p.cells.indices.first{p.cells[it]};val e=p.cells.indices.first{!p.cells[it]}
  g.mark(f,true);g.mark(e,false)
  assertFalse(g.mark(f,false));assertFalse(g.mark(f,true))
  assertFalse(g.mark(e,true));assertFalse(g.mark(e,false))
  assertEquals(0,g.mistakes);assertEquals(1,g.marks[f]);assertEquals(-1,g.marks[e])
  assertTrue(g.mark(p.cells.indices.first{!p.cells[it]&&it!=e},true));assertEquals(1,g.mistakes)
 }
}
