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
}
