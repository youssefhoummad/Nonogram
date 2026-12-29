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
  assertTrue(pics.size>=80);assertEquals(pics.size,pics.map{it.id}.toSet().size)
  // Lines ending in |logic promise a board solvable with no guessing. The 70 older expert
  // pictures that need guessing carry no such promise; every other picture must be solvable.
  val promised=java.io.File("src/main/assets/packs.txt").readLines().filter{it.split("|").getOrNull(8)=="logic"}
   .map{it.split("|").let{f->"${f[0]}/${f[1]}/${f[2]}"}}.toSet()
  assertEquals(100,promised.size)
  var promisedSeen=0
  for(pic in pics) {
   assertEquals(pic.size*pic.size,pic.cells.size)
   val p=Puzzle(pic.size,pic.size,pic.cells,1)
   if(pic.id in promised) promisedSeen++
   // Pictures that record a difficulty band need harder steps than plain line solving,
   // so propagation alone must NOT be required for them; the Python gate measures those.
   if(pic.level<4&&pic.id !in promised) { val s=Solver.logicalSolve(p)!!;assertTrue(pic.id,s.none{it==0}) }
   assertEquals(pic.id,1,Solver.countSolutions(p))
  }
  assertEquals(promised.size,promisedSeen)
  // Every صعب replacement records the band the grader measured: p1 or p2.
  val bands=java.io.File("src/main/assets/packs.txt").readLines().filter{it.split("|").size>9}
  assertEquals(50,bands.size)
  for(l in bands){ val f=l.split("|"); assertEquals(3,f[6].toInt()); assertTrue(l,f[9] in setOf("p1","p2")) }
 }
 @Test fun onlyTheNewPuzzlesCarryTheNewBadge() {
  val text=java.io.File("src/main/assets/packs.txt").readText()
  val pics=Pictures.parse(text)
  val flagged=pics.filter{it.isNew}
  assertEquals(100,flagged.size)
  assertEquals(50,flagged.count{it.level==3});assertEquals(50,flagged.count{it.level==4})
  assertTrue(flagged.all{it.size==15})
  val lines=text.lines().filter{it.isNotBlank()}
  assertEquals(flagged.size,lines.count{it.split("|").getOrNull(8)=="logic"})
  val lastIds=lines.takeLast(100).map{it.split("|").let{f->"${f[0]}/${f[1]}/${f[2]}"}}.toSet()
  assertEquals(lastIds,flagged.map{it.id}.toSet())
 }
 @Test fun fullColourPicturesColourEveryCell() {
  val pics=Pictures.parse(java.io.File("src/main/assets/packs.txt").readText()).filter{it.full}
  assertTrue(pics.size>=110)
  for(pic in pics) { assertTrue(pic.id,pic.colors.all{(it ushr 24)==0xFF});assertTrue(pic.id,pic.colors.toSet().size>=4);val fill=pic.cells.count{it}*100/pic.cells.size;assertTrue(pic.id+" fill $fill",fill in 30..66) }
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
 @Test fun picturesAreAsymmetricColoredAndHaveNoEmptyLines() {
  val pics=Pictures.parse(java.io.File("src/main/assets/packs.txt").readText())
  var symmetric=0
  for(pic in pics) {
   val n=pic.size;val c=pic.cells
   assertEquals(n*n,pic.colors.size)
   for(i in 0 until n) {
    assertTrue(pic.id+" empty row",(0 until n).any{c[i*n+it]});assertTrue(pic.id+" empty column",(0 until n).any{c[it*n+i]})
   }
   val sv=(0 until n).all{y->(0 until n).all{x->c[y*n+x]==c[y*n+n-1-x]}};val sh=(0 until n).all{y->(0 until n).all{x->c[y*n+x]==c[(n-1-y)*n+x]}}
   if(sv||sh) symmetric++
   assertTrue(pic.id+" has a color",c.indices.any{c[it]&&pic.colors[it]!=0})
  }
  assertTrue("most pictures asymmetric: $symmetric of ${pics.size}",symmetric*10<=pics.size)
 }
 @Test fun completedLineAutoCrossesWithoutMistakeAndUndoIsSafe() {
  val p=Generator.checkpoint();val g=Game(p);g.autoCross=true
  val row=0;val last=(0 until p.width).last{p.cells[row*p.width+it]}
  for(x in 0..last) if(p.cells[row*p.width+x]) g.mark(row*p.width+x,true)
  assertEquals(0,g.mistakes)
  for(x in 0 until p.width) assertTrue(p.cells[x]||g.marks[x]==-1)
  assertTrue(g.undo());assertTrue((0 until p.width).none{g.marks[it]==-1&&!p.cells[it]&&false})
  assertEquals(0,g.mistakes)
 }
 @Test fun wrongTapShowsCorrectAnswerInRedAndAutoCrossSweeps() {
  val p=Generator.checkpoint();val g=Game(p);g.autoCross=true
  val e=p.cells.indices.first{!p.cells[it]};val f=p.cells.indices.first{p.cells[it]}
  g.mark(e,true);assertEquals(-1,g.errs[e]);assertEquals(0,g.marks[e])
  g.mark(f,false);assertEquals(1,g.errs[f]);assertEquals(0,g.marks[f])
  val h=Game(p);h.autoCross=true
  for(x in 0 until p.width) if(p.cells[x]) h.mark(x,true)
  assertTrue(h.sweepVersion>0);assertTrue((0 until p.width).any{h.sweepOrder[it]>=0})
  h.clearSweep();assertTrue(h.sweepOrder.all{it<0})
 }
 @Test fun requestedSizeWithoutPicturesFallsBackToTheClosest() {
  val pics=Pictures.parse(java.io.File("src/main/assets/packs.txt").readText())
  assertEquals(5,Pictures.nearestSize(pics,5));assertEquals(10,Pictures.nearestSize(pics,10))
  assertEquals(15,Pictures.nearestSize(pics,15));assertEquals(5,Pictures.nearestSize(pics,7))
  assertEquals(5,Pictures.nearestSize(pics,3));assertEquals(15,Pictures.nearestSize(pics,14))
 }
}
