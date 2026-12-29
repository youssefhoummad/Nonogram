package com.temzit.nonogram

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.clickable
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.alpha
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectTransformGestures
import androidx.compose.ui.graphics.drawscope.clipRect
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.Alignment
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.testTagsAsResourceId
import androidx.compose.ui.unit.*
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import android.graphics.Paint
import android.graphics.Typeface
import androidx.compose.ui.graphics.nativeCanvas

class MainActivity : ComponentActivity() {
    @OptIn(androidx.compose.ui.ExperimentalComposeUiApi::class)
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val prefs=getSharedPreferences("nonogram", MODE_PRIVATE)
        val checkpoint = intent.getBooleanExtra("checkpoint", false)
        val pics=Pictures.load(this)
        // A size named by the intent or by an old preference may have no pictures at all.
        val initial = Pictures.nearestSize(pics, intent.getIntExtra("size", prefs.getInt("last_size",5)).coerceIn(5,15))
        val cal=java.util.Calendar.getInstance()
        fun keyOf(c: java.util.Calendar)="%04d%02d%02d".format(c.get(java.util.Calendar.YEAR),c.get(java.util.Calendar.MONTH)+1,c.get(java.util.Calendar.DAY_OF_MONTH))
        val todayKey=keyOf(cal)
        val yesterdayKey=keyOf((cal.clone() as java.util.Calendar).apply{add(java.util.Calendar.DAY_OF_MONTH,-1)})
        val dailySeed=Daily.seedFor(cal.get(java.util.Calendar.YEAR),cal.get(java.util.Calendar.MONTH)+1,cal.get(java.util.Calendar.DAY_OF_MONTH))
        setContent {
            var dark by remember { mutableStateOf(intent.getBooleanExtra("dark", prefs.getBoolean("dark",false))) }
            val system = isSystemInDarkTheme()
            var themeSet by remember { mutableStateOf(intent.hasExtra("dark") || prefs.contains("dark")) }
            val isDark = if(themeSet) dark else system
            SideEffect {
                window.statusBarColor = if(isDark) android.graphics.Color.rgb(16,29,33) else android.graphics.Color.rgb(247,250,248)
                window.navigationBarColor = window.statusBarColor
                androidx.core.view.WindowCompat.getInsetsController(window, window.decorView).apply {
                    isAppearanceLightStatusBars = !isDark
                    isAppearanceLightNavigationBars = !isDark
                }
            }
            MaterialTheme(colorScheme = if(isDark) darkColorScheme(primary=Color(0xFF8ED9CB),background=Color(0xFF101D21),surface=Color(0xFF18282D)) else lightColorScheme(primary=Color(0xFF156F68),background=Color(0xFFF7FAF8),surface=Color.White)) {
                CompositionLocalProvider(androidx.compose.ui.platform.LocalLayoutDirection provides LayoutDirection.Rtl) {
                    Surface(Modifier.fillMaxSize().semantics { testTagsAsResourceId = true },color=MaterialTheme.colorScheme.background) {
                        var size by remember { mutableIntStateOf(initial) }
                        val savedPic = if(checkpoint) null else prefs.getString("picid_$size",null)?.let { id -> pics.firstOrNull { it.id==id && it.size==size } }
                        // Harness only: an intent may name the picture, so a UI gate can open a known one.
                        val askedPic = intent.getStringExtra("pic")?.let { id -> pics.firstOrNull { it.id==id && it.size==size } }
                        val startPic: Picture? = if(checkpoint) null else (askedPic ?: savedPic ?: Pictures.pick(pics,size,{prefs.getBoolean("done_$it",false)},null))
                        var game by remember { mutableStateOf(Game(if(checkpoint) Generator.checkpoint() else Puzzle(size,size,startPic!!.cells,startPic.id.hashCode())).also { g -> if(savedPic!=null) prefs.getString("marks_$size",null)?.split(",")?.mapNotNull{it.toIntOrNull()}?.toIntArray()?.takeIf{it.size==size*size}?.let{g.restore(it,prefs.getInt("errors_$size",0))} }) }
                        var revision by remember { mutableIntStateOf(0) }
                        var settings by remember { mutableStateOf(false) }
                        var autoCross by remember { mutableStateOf(prefs.getBoolean("auto_cross",true)) }
                        var timer by remember { mutableStateOf(prefs.getBoolean("timer",false)) }
                        var sounds by remember { mutableStateOf(prefs.getBoolean("sounds",false)) }
                        var keepOn by remember { mutableStateOf(prefs.getBoolean("keep_on",false)) }
                        var seconds by remember { mutableIntStateOf(if(checkpoint)0 else prefs.getInt("seconds_$size",0)) }
                        var daily by remember { mutableStateOf(false) }
                        var picId by remember { mutableStateOf<String?>(startPic?.id) }
                        var picker by remember { mutableStateOf(false) }
                        var showStats by remember { mutableStateOf(false) }
                        var intro by remember { mutableStateOf(!checkpoint && !intent.hasExtra("size") && !prefs.getBoolean("intro_seen",false)) }
                        val act = androidx.compose.ui.platform.LocalContext.current as android.app.Activity
                        SideEffect { if(keepOn) act.window.addFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON) else act.window.clearFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON) }
                        var lastMistakes by remember(game) { mutableIntStateOf(game.mistakes) }
                        LaunchedEffect(game.mistakes) { if(game.mistakes>lastMistakes && sounds) beep(false); lastMistakes=game.mistakes }
                        LaunchedEffect(game.won) { if(game.won && sounds) beep(true) }
                        LaunchedEffect(Unit) { if(intent.getBooleanExtra("solve",false)) { repeat(game.puzzle.width*game.puzzle.height){game.hint()};revision++ } }
                        LaunchedEffect(game,timer,game.won,game.lost) { while(timer && !game.won && !game.lost) { kotlinx.coroutines.delay(1000);seconds++ } }
                        LaunchedEffect(game,game.won,game.lost) {
                            if(!checkpoint && !game.counted && (game.won||game.lost)) {
                                game.counted=true
                                if(game.won) {
                                    picId?.let { prefs.edit().putBoolean("done_$it",true).apply() }
                                    prefs.edit().putInt("wins_$size",prefs.getInt("wins_$size",0)+1).apply()
                                    if(timer) { val b=prefs.getInt("best_$size",0); if(b==0||seconds<b) prefs.edit().putInt("best_$size",seconds).apply() }
                                    if(daily) {
                                        val streak=if(prefs.getString("last_daily","")==todayKey) prefs.getInt("streak",0) else if(prefs.getString("last_daily","")==yesterdayKey) prefs.getInt("streak",0)+1 else 1
                                        prefs.edit().putBoolean("daily_done_$todayKey",true).putString("last_daily",todayKey).putInt("streak",streak).apply()
                                    }
                                } else prefs.edit().putInt("losses_$size",prefs.getInt("losses_$size",0)+1).apply()
                            }
                        }
                        SideEffect {
                            game.autoCross=autoCross
                            if(!checkpoint && !daily) {
                                val e=prefs.edit().putInt("last_size",size)
                                if(picId!=null) e.putString("picid_$size",picId) else e.remove("picid_$size")
                                if(game.won||game.lost) e.remove("puzzle_$size").remove("marks_$size").remove("errors_$size").remove("seconds_$size")
                                else e.putString("puzzle_$size",game.puzzle.cells.joinToString(""){if(it)"1" else "0"}).putInt("seed_$size",game.puzzle.seed).putString("marks_$size",game.marks.joinToString(",")).putInt("errors_$size",game.mistakes).putInt("seconds_$size",seconds)
                                e.apply()
                            }
                        }
                        var fill by remember { mutableStateOf(true) }
                        val hintBudget = intent.getIntExtra("hints",3)
                        @Suppress("UNUSED_VARIABLE") val obs = revision
                        val hintsLeft = (hintBudget - game.hintsUsed).coerceAtLeast(0)
                        
                        var collection by remember { mutableStateOf(false) }
                        var home by remember { mutableStateOf(!checkpoint && (intent.getBooleanExtra("home",false) || (!intent.hasExtra("size") && prefs.getBoolean("intro_seen",false)))) }
                        var newMenu by remember { mutableStateOf(false) }
                        fun startNew(n: Int, lo: Int, hi: Int) { size=n; seconds=0; daily=false; val np=Pictures.pickRange(pics,n,lo,hi,{prefs.getBoolean("done_$it",false)},picId); picId=np.id; game=Game(Puzzle(n,n,np.cells,np.id.hashCode())); revision++; home=false; newMenu=false }
                        val pic0 = pics.firstOrNull{it.id==picId}
                        fun restart(n: Int=size) { size=n; seconds=0; daily=false; val np=Pictures.pick(pics,n,{prefs.getBoolean("done_$it",false)},picId); picId=np.id; game=Game(Puzzle(n,n,np.cells,np.id.hashCode())); revision++ }
                        // Replay the same puzzle: same cells, same seed, marks and errors cleared.
                        fun replay() { val p=game.puzzle; seconds=0; game=Game(Puzzle(p.width,p.height,p.cells,p.seed)); revision++ }
                        @Suppress("UNUSED_VARIABLE") val screenRevision = revision
                        // System back always walks back inside the app and never closes it: dialogs first,
                        // then settings, then the board returns to the start screen.
                        BackHandler(enabled=true) {
                            when {
                                picker -> picker=false
                                collection -> collection=false
                                showStats -> showStats=false
                                newMenu -> newMenu=false
                                settings -> settings=false
                                intro -> { intro=false; home=true }
                                !home -> home=true
                                else -> Unit
                            }
                        }
                        if(intro) Intro { prefs.edit().putBoolean("intro_seen",true).apply();intro=false;home=true } else if(settings) SettingsPage(isDark,sounds,keepOn,timer,autoCross,onBack={settings=false},onSounds={sounds=it;prefs.edit().putBoolean("sounds",it).apply()},onKeepOn={keepOn=it;prefs.edit().putBoolean("keep_on",it).apply()},onDark={dark=it;themeSet=true;prefs.edit().putBoolean("dark",it).apply()},onTimer={timer=it;prefs.edit().putBoolean("timer",it).apply()},onAuto={autoCross=it;prefs.edit().putBoolean("auto_cross",it).apply()},onSystemTheme={themeSet=false;prefs.edit().remove("dark").apply()},dailyLabel=if(prefs.getBoolean("daily_done_$todayKey",false)) "لغز اليوم ✓" else "لغز اليوم",onDaily={daily=true;seconds=0;val dl=pics.filter{it.size==size};val dp=dl[dailySeed%dl.size];picId=dp.id;game=Game(Puzzle(size,size,dp.cells,dp.id.hashCode()));settings=false},onPictures={settings=false;picker=true},onCollection={settings=false;collection=true},onStats={settings=false;showStats=true},onHintLine={if(game.hint(true))revision++;settings=false},onClear={if(game.clear())revision++;settings=false}) else if(home) HomeScreen(isDark,canContinue=!game.won&&!game.lost,levelName=when(pics.firstOrNull{it.id==picId}?.level){1->"سهل";2->"متوسط";3->"صعب";4->"خبير";else->"${size} × ${size}"},onContinue={home=false},onNew={newMenu=true}) else Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding(), horizontalAlignment=Alignment.CenterHorizontally) {
                            val blue=Color(0xFF2F80ED)
                            val title=when(pic0?.level){1->"سهل";2->"متوسط";3->"صعب";4->"خبير";else->"${size} × ${size}"}
                            Row(Modifier.fillMaxWidth().padding(horizontal=16.dp).padding(top=6.dp,bottom=2.dp),verticalAlignment=Alignment.CenterVertically) {
                                Canvas(Modifier.size(44.dp).clickable{home=true}.padding(10.dp).testTag("back")) { val sw=3.dp.toPx(); drawLine(blue,Offset(this.size.width*.3f,this.size.height*.1f),Offset(this.size.width*.75f,this.size.height*.5f),sw,cap=androidx.compose.ui.graphics.StrokeCap.Round); drawLine(blue,Offset(this.size.width*.75f,this.size.height*.5f),Offset(this.size.width*.3f,this.size.height*.9f),sw,cap=androidx.compose.ui.graphics.StrokeCap.Round) }
                                Text(title,Modifier.weight(1f).testTag("title"),textAlign=TextAlign.Center,style=MaterialTheme.typography.titleLarge,fontWeight=FontWeight.Bold)
                                Canvas(Modifier.size(44.dp).clickable{settings=true}.padding(9.dp).testTag("settings")) { val sw=3.dp.toPx(); val xs=listOf(.65f,.3f,.55f); for(i in 0..2){ val y=this.size.height*(.15f+.35f*i); drawLine(blue,Offset(0f,y),Offset(this.size.width,y),sw,cap=androidx.compose.ui.graphics.StrokeCap.Round); drawCircle(Color.White,this.size.width*.17f,Offset(this.size.width*xs[i],y)); drawCircle(blue,this.size.width*.17f,Offset(this.size.width*xs[i],y),style=androidx.compose.ui.graphics.drawscope.Stroke(sw)) } }
                            }
                            Row(Modifier.padding(top=2.dp).semantics(mergeDescendants=true){contentDescription="الأخطاء ${game.mistakes}/3"}.testTag("lives"),horizontalArrangement=Arrangement.spacedBy(10.dp),verticalAlignment=Alignment.CenterVertically) {
                                for(i in 0 until 3) Canvas(Modifier.size(34.dp)) { val w=this.size.width;val h=this.size.height
                                    val path=androidx.compose.ui.graphics.Path().apply{moveTo(w/2,h*.92f);cubicTo(-w*.12f,h*.5f,w*.12f,h*.02f,w/2,h*.3f);cubicTo(w*.88f,h*.02f,w*1.12f,h*.5f,w/2,h*.92f);close()}
                                    drawPath(path,if(i<3-game.mistakes) Color(0xFFFF2D3F) else Color(0xFFD5DAE2)) }
                            }
                            if(timer) Text("${seconds/60}:${(seconds%60).toString().padStart(2,'0')}",style=MaterialTheme.typography.labelMedium)
                            Spacer(Modifier.height(if(size == 15) 0.dp else 6.dp))
                            key(game) { Board(game, revision, fill, isDark, Modifier.weight(1f)) { revision++ } }
                            Spacer(Modifier.height(if(size == 15) 2.dp else 8.dp))
                            if(size < 15) Text("كل رقم يصف مجموعة متصلة. اترك خلية بين مجموعتين.",style=MaterialTheme.typography.bodySmall,textAlign=TextAlign.Center,color=MaterialTheme.colorScheme.onSurfaceVariant)
                            Spacer(Modifier.height(2.dp))
                            CompositionLocalProvider(androidx.compose.ui.platform.LocalLayoutDirection provides LayoutDirection.Ltr) { Row(Modifier.fillMaxWidth().padding(horizontal=12.dp).padding(bottom=10.dp),horizontalArrangement=Arrangement.Center,verticalAlignment=Alignment.CenterVertically) {
                                Surface(shape=RoundedCornerShape(40.dp),color=if(isDark) Color(0xFF26363D) else Color(0xFFE8EEF4)) {
                                    Row(Modifier.padding(4.dp),verticalAlignment=Alignment.CenterVertically) {
                                        Box(Modifier.size(width=64.dp,height=54.dp).clip(RoundedCornerShape(30.dp)).background(if(!fill) (if(isDark) Color(0xFF3B525A) else Color.White) else Color.Transparent).clickable{fill=false}.testTag("cross"),contentAlignment=Alignment.Center) { Text("×",fontSize=34.sp,color=Color(0xFF7C8794)) }
                                        Box(Modifier.size(width=64.dp,height=54.dp).clip(RoundedCornerShape(30.dp)).background(if(fill) (if(isDark) Color(0xFF3B525A) else Color.White) else Color.Transparent).clickable{fill=true}.testTag("fill"),contentAlignment=Alignment.Center) { Box(Modifier.size(26.dp).background(if(isDark) Color(0xFFE4F3EE) else Color(0xFF2F4058))) }
                                    }
                                }
                                Spacer(Modifier.width(34.dp))
                                Box(Modifier.size(74.dp).testTag("hint_box"),contentAlignment=Alignment.Center) {
                                    Box(Modifier.size(58.dp).clip(RoundedCornerShape(40.dp)).background(if(game.hintArmed) blue.copy(alpha=.35f) else if(isDark) Color(0xFF26363D) else Color(0xFFE8EEF4)).clickable(enabled=hintsLeft>0||game.hintArmed){game.hintArmed=!game.hintArmed;revision++}.testTag("hint"),contentAlignment=Alignment.Center) {
                                        Text("💡",fontSize=26.sp,modifier=Modifier.alpha(if(hintsLeft>0) 1f else .35f))
                                    }
                                    Box(Modifier.align(Alignment.TopEnd).size(24.dp).clip(RoundedCornerShape(12.dp)).background(blue),contentAlignment=Alignment.Center) { Text("${minOf(hintsLeft,9)}",color=Color.White,fontSize=13.sp,fontWeight=FontWeight.Bold) }
                                    if(pic0?.isNew==true) Box(Modifier.align(Alignment.CenterStart).offset(x=(-18).dp).clip(RoundedCornerShape(6.dp)).background(blue).padding(horizontal=5.dp,vertical=1.dp).testTag("badge_new")) { Text("جديد",color=Color.White,fontSize=9.sp,fontWeight=FontWeight.Bold) }
                                }
                            } }
                        }

                        if(picker) {
                            val cats=pics.map{it.category}.distinct()
                            var cat by remember { mutableStateOf(cats.first()) }
                            AlertDialog(onDismissRequest={picker=false},title={Text("الصور · $size × $size")},text={Column {
                                Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()),horizontalArrangement=Arrangement.spacedBy(4.dp)) { for(c in cats) FilterChip(selected=cat==c,onClick={cat=c},label={Text(c)}) }
                                val list=pics.filter{it.category==cat && it.size==size}
                                androidx.compose.foundation.lazy.LazyColumn(Modifier.height(280.dp)) {
                                    items(list.size) { i -> val pic=list[i]
                                        TextButton(onClick={picker=false;daily=false;picId=pic.id;seconds=0;game=Game(Puzzle(size,size,pic.cells,pic.id.hashCode()));revision++},modifier=Modifier.fillMaxWidth().testTag("pic_$i")) { Text(pic.name+(if(pic.level>=4) " ★★" else if(pic.level==3) " ★" else "")+(if(prefs.getBoolean("done_${pic.id}",false)) " ✓" else ""),Modifier.fillMaxWidth()) }
                                    }
                                }
                            }},confirmButton={TextButton(onClick={picker=false}){Text("تم")}})
                        }
                        if(newMenu) androidx.compose.ui.window.Dialog(onDismissRequest={newMenu=false},properties=androidx.compose.ui.window.DialogProperties(usePlatformDefaultWidth=false)) {
                            CompositionLocalProvider(androidx.compose.ui.platform.LocalLayoutDirection provides LayoutDirection.Rtl) {
                            Box(Modifier.fillMaxSize().clickable(indication=null,interactionSource=remember{androidx.compose.foundation.interaction.MutableInteractionSource()}){newMenu=false},contentAlignment=Alignment.BottomCenter) {
                                Column(Modifier.fillMaxWidth().padding(horizontal=14.dp).padding(bottom=72.dp).clip(RoundedCornerShape(26.dp)).background(if(isDark) Color(0xFF1E2F35) else Color.White).testTag("new_menu")) {
                                    val rows=listOf("سهل" to {startNew(5,1,4)},"متوسط" to {startNew(10,1,4)},"صعب" to {startNew(15,3,4)},"إلغاء" to {newMenu=false})
                                    rows.forEachIndexed { i,(label,act) ->
                                        Box(Modifier.fillMaxWidth().height(62.dp).clickable{act()},contentAlignment=Alignment.Center) { Text(label,fontSize=20.sp,color=Color(0xFF2F86EB)) }
                                        if(i<rows.size-1) Box(Modifier.fillMaxWidth().padding(horizontal=16.dp).height(1.dp).background(Color(0x22000000)))
                                    }
                                }
                            } }
                        }
                        if(collection) {
                            val got=pics.filter{prefs.getBoolean("done_${it.id}",false)}
                            AlertDialog(onDismissRequest={collection=false},title={Text("مجموعتي · ${got.size} / ${pics.size}")},text={
                                if(got.isEmpty()) Text("أكمل لغزًا لتضيف صورته إلى هنا.",modifier=Modifier.testTag("collection_empty"))
                                else androidx.compose.foundation.lazy.grid.LazyVerticalGrid(androidx.compose.foundation.lazy.grid.GridCells.Fixed(3),Modifier.height(320.dp).testTag("collection_grid"),horizontalArrangement=Arrangement.spacedBy(8.dp),verticalArrangement=Arrangement.spacedBy(8.dp)) {
                                    items(got.size) { i -> Column(horizontalAlignment=Alignment.CenterHorizontally) { PicThumb(got[i],Modifier.fillMaxWidth().aspectRatio(1f).clip(RoundedCornerShape(8.dp)));Text(got[i].name,fontSize=11.sp,maxLines=1) } }
                                }
                            },confirmButton={TextButton(onClick={collection=false}){Text("تم")}})
                        }
                        if(showStats) AlertDialog(onDismissRequest={showStats=false},title={Text("الإحصائيات")},text={Column {
                            for(n in listOf(5,10,15)) { val w=prefs.getInt("wins_$n",0);val l=prefs.getInt("losses_$n",0);val bt=prefs.getInt("best_$n",0)
                                Text("$n × $n: الفوز $w، الخسارة $l"+(if(bt>0) "، أفضل وقت ${bt/60}:${(bt%60).toString().padStart(2,'0')}" else "")) }
                            Text("سلسلة لغز اليوم: ${prefs.getInt("streak",0)}"+(if(prefs.getBoolean("daily_done_$todayKey",false)) " (اليوم ✓)" else ""))
                        }},confirmButton={TextButton(onClick={showStats=false}){Text("تم")}})
                        // Lost: replaying the same puzzle is the primary action, a new game stays available beside it.
                        if(game.lost) AlertDialog(onDismissRequest={},title={Text("انتهت المحاولة")},text={Text("ثلاثة أخطاء. جرّب لغزا جديدا وخذ وقتك مع الأرقام.")},confirmButton={Button(onClick={replay()},modifier=Modifier.testTag("result_again")){Text("إعادة نفس اللعبة")}},dismissButton={TextButton(onClick={restart()},modifier=Modifier.testTag("result_new")){Text("لعبة جديدة")}},modifier=Modifier.testTag("loss"))
                        if(game.won && !home) WinReveal(game.puzzle,pics.firstOrNull{it.id==picId},isDark,seconds.takeIf{timer},onMain={home=true},onNext={restart()},onAgain={replay()})
                    }
                }
            }
        }
    }
}


/** Win reveal: the solved picture large in a framed card with its name, light confetti in the app palette. */
@Composable
fun WinReveal(p: Puzzle, pic: Picture?, dark: Boolean, seconds: Int?, onMain: () -> Unit, onNext: () -> Unit, onAgain: () -> Unit) {
    val top=if(dark) Color(0xFF0E2A2C) else Color(0xFFDFF3EE)
    val bottom=if(dark) Color(0xFF101D21) else Color(0xFFF7FAF8)
    val ink=MaterialTheme.colorScheme.primary
    val paper=Color(0xFFF6F8F6) // light card in both themes so every picture colour stays visible
    val name=pic?.name ?: "لغز ${p.width} × ${p.height}"
    val anim = remember { androidx.compose.animation.core.Animatable(0f) }
    LaunchedEffect(Unit) { anim.animateTo(1f, androidx.compose.animation.core.tween(3500, easing = androidx.compose.animation.core.LinearEasing)) }
    val tick = anim.value
    val reveal = remember { androidx.compose.animation.core.Animatable(0f) }
    LaunchedEffect(Unit) { reveal.animateTo(1f, androidx.compose.animation.core.tween(2600, easing = androidx.compose.animation.core.FastOutSlowInEasing)) }
    val palette=listOf(Color(0xFF156F68),Color(0xFF8ED9CB),Color(0xFFE9A23B),Color(0xFFCB5A6C),Color(0xFF6C8FD8))
    val skyTop=if(dark) Color(0xFF0F3E86) else Color(0xFF1273E6)
    val skyBottom=if(dark) Color(0xFF1B5FB8) else Color(0xFF2CB4FF)
    Box(Modifier.fillMaxSize().background(androidx.compose.ui.graphics.Brush.verticalGradient(listOf(skyTop,skyBottom))).testTag("win")) {
        Canvas(Modifier.fillMaxSize()) {
            val cx=size.width/2; val cy=size.height*0.45f; val r=size.height
            val rays=18
            for(k in 0 until rays step 1) if(k%2==0) {
                val a0=(k.toFloat()/rays)*6.2832f+tick*0.35f; val a1=((k+1).toFloat()/rays)*6.2832f+tick*0.35f
                val path=androidx.compose.ui.graphics.Path().apply{moveTo(cx,cy);lineTo(cx+r*kotlin.math.cos(a0),cy+r*kotlin.math.sin(a0));lineTo(cx+r*kotlin.math.cos(a1),cy+r*kotlin.math.sin(a1));close()}
                drawPath(path,Color.White.copy(alpha=.10f))
            }
            for(k in 0 until 24) {
                val fx=((k*37)%100)/100f; val speed=0.6f+((k*13)%5)/10f
                val y=(((k*29)%100)/100f*0.5f+tick*speed*0.9f)%1f*size.height
                val w=7.dp.toPx(); drawRect(palette[k%palette.size].copy(alpha=.7f),topLeft=Offset(fx*size.width,y),size=Size(w,w*0.6f))
            }
        }
        Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().padding(24.dp),horizontalAlignment=Alignment.CenterHorizontally,verticalArrangement=Arrangement.SpaceBetween) {
            Spacer(Modifier.height(24.dp))
            Column(horizontalAlignment=Alignment.CenterHorizontally) {
                Text("اكتمل المستوى!",style=MaterialTheme.typography.headlineMedium,fontWeight=FontWeight.Bold,color=Color.White)
                Spacer(Modifier.height(6.dp))
                Text("✔ أُضيفت إلى مجموعتي",color=Color.White,style=MaterialTheme.typography.bodyLarge,modifier=Modifier.testTag("added"))
                Spacer(Modifier.height(28.dp))
                Box(contentAlignment=Alignment.BottomCenter) {
                    Surface(shape=RoundedCornerShape(18.dp),color=Color.White,shadowElevation=8.dp,modifier=Modifier.fillMaxWidth(0.82f).aspectRatio(1f)) {
                        Canvas(Modifier.fillMaxSize().padding(10.dp)) {
                            val c=minOf(size.width/p.width,size.height/p.height)
                            val ox=(size.width-c*p.width)/2; val oy=(size.height-c*p.height)/2
                            val rev=reveal.value
                            for(y in 0 until p.height) for(x in 0 until p.width) {
                                val on=p.cells[y*p.width+x]; if(!on && pic?.full!=true) continue
                                val col=pic?.colors?.get(y*p.width+x)?.let{Color(it)} ?: ink
                                val r=if(on) ((rev*1.8f*(p.height+4)-y)/4f).coerceIn(0f,1f) else (((rev-.45f)*1.8f*(p.height+4)-y)/4f).coerceIn(0f,1f)
                                val shown=if(on) androidx.compose.ui.graphics.lerp(Color(0xFF153B3B),col,r) else col.copy(alpha=r)
                                if(on || r>0f) drawRect(shown,topLeft=Offset(ox+x*c,oy+y*c),size=Size(c+0.5f,c+0.5f))
                            }
                        }
                    }
                    Surface(shape=RoundedCornerShape(30.dp),color=Color.White,shadowElevation=4.dp,modifier=Modifier.offset(y=18.dp)) { Text(name,Modifier.padding(horizontal=22.dp,vertical=8.dp),style=MaterialTheme.typography.titleMedium,fontWeight=FontWeight.Bold,color=Color(0xFF14212B)) }
                }
                if(seconds!=null) { Spacer(Modifier.height(30.dp)); Text("الوقت ${seconds/60}:${(seconds%60).toString().padStart(2,'0')}",color=Color.White) }
            }
            Column(horizontalAlignment=Alignment.CenterHorizontally) {
                Button(onClick=onNext,colors=ButtonDefaults.buttonColors(containerColor=Color.White,contentColor=Color(0xFF1273E6)),modifier=Modifier.fillMaxWidth().height(58.dp).testTag("result_new")) { Text("لعبة جديدة",fontWeight=FontWeight.Bold,fontSize=18.sp) }
                Row(horizontalArrangement=Arrangement.spacedBy(4.dp),verticalAlignment=Alignment.CenterVertically) {
                    TextButton(onClick=onAgain,modifier=Modifier.testTag("result_again")) { Text("إعادة نفس اللعبة",color=Color.White,fontWeight=FontWeight.Bold,fontSize=17.sp) }
                    TextButton(onClick=onMain,modifier=Modifier.testTag("result_main")) { Text("الرئيسية",color=Color.White,fontWeight=FontWeight.Bold,fontSize=17.sp) }
                }
            }
        }
    }
}

@Composable
fun Intro(onStart: () -> Unit) {
    Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().padding(24.dp),horizontalAlignment=Alignment.CenterHorizontally,verticalArrangement=Arrangement.Center) {
        Text("نونوغرام",style=MaterialTheme.typography.displayMedium,fontWeight=FontWeight.Bold)
        Text("من الأرقام تولد الصورة",style=MaterialTheme.typography.bodyLarge,color=MaterialTheme.colorScheme.onSurfaceVariant)
        Spacer(Modifier.height(24.dp))
        val primary=MaterialTheme.colorScheme.primary
        val heart=listOf("01110","11111","11111","01110","00100")
        Canvas(Modifier.size(110.dp)) {
            val c=size.minDimension/5
            for(y in 0..4) for(x in 0..4) if(heart[y][x]=='1') drawRoundRect(primary,topLeft=Offset(x*c+c*.08f,y*c+c*.08f),size=Size(c*.84f,c*.84f),cornerRadius=androidx.compose.ui.geometry.CornerRadius(c*.2f,c*.2f))
        }
        Spacer(Modifier.height(24.dp))
        Text("كل رقم يصف مجموعة خلايا متصلة في سطرها.",textAlign=TextAlign.Center)
        Text("ثلاثة أخطاء تنهي المحاولة.",textAlign=TextAlign.Center)
        Text("اسحب لتعبئة الخلايا أو شطبها.",textAlign=TextAlign.Center)
        Spacer(Modifier.height(32.dp))
        Button(onClick=onStart,modifier=Modifier.testTag("start")) { Text("ابدأ") }
    }
}

/** Clues remain pinned to the top and left as the cell viewport pans. A dedicated
 * move mode and multi-touch zoom never mutate the game. Coordinates stay LTR. */
@Composable
fun Board(game: Game, revision: Int, fill: Boolean, dark: Boolean, modifier: Modifier, changed: () -> Unit) {
    val p=game.puzzle
    val fg=if(dark) Color(0xFFE4F3EE) else Color(0xFF2F4058)
    val chip=if(dark) Color(0xFF26363D) else Color(0xFFE8ECF6)
    val bold=if(dark) Color(0xFFD5E0E2) else Color(0xFF14181F)
    val muted=if(dark) Color(0xFF7F9A98) else Color(0xFFA3AAB8)
    val grid=if(dark) Color(0xFF3F565A) else Color(0xFFD3D9E2)
    val paper=if(dark) Color(0xFF213439) else Color.White
    val clue=if(dark) Color(0xFF101D21) else Color(0xFFF7FAF8)
    val wrongRed=Color(0xFFD7263D)
    val sweepAnim = remember { androidx.compose.animation.core.Animatable(1f) }
    LaunchedEffect(game.sweepVersion) {
        if(game.sweepVersion>0 && game.sweepOrder.any{it>=0}) {
            sweepAnim.snapTo(0f)
            sweepAnim.animateTo(1f, androidx.compose.animation.core.tween(550, easing = androidx.compose.animation.core.LinearEasing))
            game.clearSweep()
        }
    }
    val sweepT = sweepAnim.value
    var zoom by remember { mutableFloatStateOf(1f) }
    var pan by remember { mutableStateOf(Offset.Zero) }
    var moving by remember { mutableStateOf(false) }
    val currentFill by rememberUpdatedState(fill)
    Column(modifier.fillMaxWidth()) {
        Row(Modifier.fillMaxWidth().padding(horizontal=8.dp),horizontalArrangement=Arrangement.SpaceBetween,verticalAlignment=Alignment.CenterVertically) {
            TextButton(onClick={moving=!moving},modifier=Modifier.testTag("pan_mode")) { Text(if(moving) "✓ تحريك" else "✥ تحريك") }
            Row(verticalAlignment=Alignment.CenterVertically) {
                TextButton(onClick={zoom=(zoom-0.5f).coerceAtLeast(1f);pan=Offset.Zero},modifier=Modifier.testTag("zoom_out")) { Text("−") }
                Text("${(zoom*100).toInt()}%",style=MaterialTheme.typography.labelMedium,modifier=Modifier.testTag("zoom_value"))
                TextButton(onClick={zoom=(zoom+0.5f).coerceAtMost(3f)},modifier=Modifier.testTag("zoom_in")) { Text("+") }
            }
            TextButton(onClick={zoom=1f;pan=Offset.Zero;moving=false},modifier=Modifier.testTag("zoom_reset")) { Text("ملاءمة") }
        }
        BoxWithConstraints(Modifier.weight(1f).fillMaxWidth(),contentAlignment=Alignment.Center) {
            val density=LocalDensity.current
            val widthPx=with(density){maxWidth.toPx()}
            val heightPx=with(density){maxHeight.toPx()}
            val left=p.rows.maxOf{it.size}.coerceAtLeast(2)*0.48f+0.35f
            val top=p.columns.maxOf{it.size}.coerceAtLeast(2)*0.52f+0.35f
            val base=if(p.width==15) widthPx/(p.width+left) else minOf(widthPx/(p.width+left),heightPx/(p.height+top))
            val cw=base*(p.width+left)
            val ch=minOf(base*(p.height+top),heightPx)
            val ox=left*base;val oy=top*base
            val cell=base*zoom
            fun clamp(o:Offset,z:Float=zoom)=Offset(o.x.coerceIn(minOf(0f,cw-ox-p.width*base*z),0f),o.y.coerceIn(minOf(0f,ch-oy-p.height*base*z),0f))
            val offset=clamp(pan)
            fun hit(o:Offset):Int? {
                if(o.x<ox || o.y<oy || o.x>=cw || o.y>=ch)return null
                val x=((o.x-ox-offset.x)/cell).toInt();val y=((o.y-oy-offset.y)/cell).toInt()
                return if(x in 0 until p.width && y in 0 until p.height)y*p.width+x else null
            }
            Canvas(Modifier.width(with(density){cw.toDp()}).height(with(density){ch.toDp()}).testTag("board")
                .pointerInput(game,moving) {
                    if(moving) detectTransformGestures { centroid,delta,factor,_->
                        val next=(zoom*factor).coerceIn(1f,3f)
                        val scale=next/zoom
                        pan=clamp(Offset((pan.x+ox-centroid.x)*scale+centroid.x-ox+delta.x,(pan.y+oy-centroid.y)*scale+centroid.y-oy+delta.y),next)
                        zoom=next
                    } else detectTapGestures { point->hit(point)?.let{if(game.mark(it,currentFill))changed()} }
                }
                .pointerInput(game,moving,zoom,offset) {
                    if(!moving) {
                        var last=-1;var hinted=false
                        var start=Offset.Zero;var axis=0;var from=-1
                        // One drag draws one straight line: the first movement fixes the direction and a finger
                        // that wanders off it never marks cells in the neighbouring row or column.
                        fun along(pos:Offset):Int? {
                            if(from<0 || axis==0) return hit(pos)
                            return if(axis==1) {
                                val y=from/p.width
                                y*p.width+((pos.x-ox-offset.x)/cell).toInt().coerceIn(0,p.width-1)
                            } else {
                                val x=from%p.width
                                ((pos.y-oy-offset.y)/cell).toInt().coerceIn(0,p.height-1)*p.width+x
                            }
                        }
                        detectDragGestures(
                            onDragStart={point->last=-1;hinted=game.hintArmed;start=point;axis=0;from=hit(point)?:-1
                                if(from>=0){last=from;if(game.mark(from,currentFill))changed()}},
                            onDrag={change,_->
                                change.consume()
                                if(!hinted) {
                                    val d=change.position-start
                                    if(axis==0){val t=cell*0.4f;if(kotlin.math.abs(d.x)>t||kotlin.math.abs(d.y)>t)axis=if(kotlin.math.abs(d.x)>=kotlin.math.abs(d.y))1 else 2}
                                    along(change.position)?.let{if(it!=last){last=it;if(game.mark(it,currentFill))changed()}}
                                }
                            })
                    }
                }) {
                @Suppress("UNUSED_VARIABLE") val observe=revision
                drawRect(clue)
                clipRect(ox,oy,size.width,size.height) {
                    drawRect(paper,Offset(ox,oy),Size(size.width-ox,size.height-oy))
                    for(y in 0 until p.height)for(x in 0 until p.width) {
                        val v=game.marks[y*p.width+x]
                        val a=Offset(ox+offset.x+x*cell,oy+offset.y+y*cell)
                        if(v==1)drawRect(fg,a,Size(cell+0.5f,cell+0.5f))
                        if(v==-1){
                            val so=game.sweepOrder[y*p.width+x]
                            val pr=if(so<0) 1f else ((sweepT*(maxOf(p.width,p.height)+4)-so)/4f).coerceIn(0f,1f)
                            if(pr>0f){val m=fg.copy(alpha=pr*0.85f);val k=.2f*pr
                                drawLine(m,a+Offset(cell*(.5f-k),cell*(.5f-k)),a+Offset(cell*(.5f+k),cell*(.5f+k)),cell*.07f);drawLine(m,a+Offset(cell*(.5f+k),cell*(.5f-k)),a+Offset(cell*(.5f-k),cell*(.5f+k)),cell*.07f)}
                        }
                        val er=game.errs[y*p.width+x]
                        if(v==0&&er==1)drawRoundRect(wrongRed,a+Offset(cell*.08f,cell*.08f),Size(cell*.84f,cell*.84f),androidx.compose.ui.geometry.CornerRadius(cell*.09f))
                        if(v==0&&er==-1){drawLine(wrongRed,a+Offset(cell*.25f,cell*.25f),a+Offset(cell*.75f,cell*.75f),cell*.09f);drawLine(wrongRed,a+Offset(cell*.75f,cell*.25f),a+Offset(cell*.25f,cell*.75f),cell*.09f)}
                    }
                    for(x in 0..p.width)drawLine(if(x%5==0) bold else grid,Offset(ox+offset.x+x*cell,oy),Offset(ox+offset.x+x*cell,size.height),if(x%5==0)4f else 1f)
                    for(y in 0..p.height)drawLine(if(y%5==0) bold else grid,Offset(ox,oy+offset.y+y*cell),Offset(size.width,oy+offset.y+y*cell),if(y%5==0)4f else 1f)
                }
                val paint=Paint(Paint.ANTI_ALIAS_FLAG).apply{typeface=Typeface.create("sans-serif-medium",Typeface.NORMAL);textAlign=Paint.Align.CENTER;textSize=minOf(base*.43f*zoom,base*.64f)}
                fun number(n:Int,x:Float,y:Float,done:Boolean){val c=if(done)muted else fg;paint.color=android.graphics.Color.argb(255,(c.red*255).toInt(),(c.green*255).toInt(),(c.blue*255).toInt());drawContext.canvas.nativeCanvas.drawText(n.toString(),x,y-(paint.ascent()+paint.descent())/2,paint)}
                clipRect(0f,oy,ox,size.height){
                    for(y in 0 until p.height) drawRoundRect(if(game.rowDone(y)) paper else chip,Offset(2f,oy+offset.y+y*cell+cell*.06f),Size(ox-5f,cell*.88f),androidx.compose.ui.geometry.CornerRadius(cell*.15f))
                    for(y in 0 until p.height){val nums=p.rows[y];nums.forEachIndexed{i,n->number(n,ox-base*.3f-(nums.size-1-i)*base*.48f,oy+offset.y+(y+.5f)*cell,game.rowDone(y))}}
                }
                clipRect(ox,0f,size.width,oy){
                    for(x in 0 until p.width) drawRoundRect(if(game.columnDone(x)) paper else chip,Offset(ox+offset.x+x*cell+cell*.06f,2f),Size(cell*.88f,oy-5f),androidx.compose.ui.geometry.CornerRadius(cell*.15f))
                    for(x in 0 until p.width){val nums=p.columns[x];nums.forEachIndexed{i,n->number(n,ox+offset.x+(x+.5f)*cell,oy-base*.3f-(nums.size-1-i)*base*.52f,game.columnDone(x))}}
                }
            }
        }
    }
}

@Composable
fun PicThumb(pic: Picture, modifier: Modifier) {
    Canvas(modifier.background(Color(0xFFF6F8F6))) {
        val c=minOf(size.width/pic.size,size.height/pic.size)
        for(y in 0 until pic.size) for(x in 0 until pic.size) {
            val i=y*pic.size+x
            if(pic.cells[i]||pic.full) drawRect(Color(pic.colors[i]),topLeft=Offset(x*c,y*c),size=Size(c+0.5f,c+0.5f))
        }
    }
}

@Composable
fun HomeScreen(dark: Boolean, canContinue: Boolean, levelName: String, onContinue: () -> Unit, onNew: () -> Unit) {
    val top=if(dark) Color(0xFF0E1A1E) else Color(0xFFF4F9FF)
    val bottom=if(dark) Color(0xFF14262B) else Color(0xFFE9F2FC)
    val blue=Color(0xFF2F86EB)
    Column(Modifier.fillMaxSize().background(androidx.compose.ui.graphics.Brush.verticalGradient(listOf(top,bottom))).statusBarsPadding().navigationBarsPadding().padding(horizontal=32.dp).testTag("home"),horizontalAlignment=Alignment.CenterHorizontally) {
        Spacer(Modifier.weight(0.28f))
        Text("نونوغرام",fontSize=58.sp,fontWeight=FontWeight.ExtraBold,color=if(dark) Color(0xFFE4F3EE) else Color(0xFF2F4058))
        Spacer(Modifier.weight(0.72f))
        if(canContinue) {
            Button(onClick=onContinue,shape=RoundedCornerShape(40.dp),contentPadding=PaddingValues(vertical=2.dp,horizontal=16.dp),colors=ButtonDefaults.buttonColors(containerColor=blue,contentColor=Color.White),modifier=Modifier.fillMaxWidth().height(64.dp).testTag("home_continue")) {
                Column(horizontalAlignment=Alignment.CenterHorizontally) { Text("متابعة اللعبة الحالية",fontWeight=FontWeight.Bold,fontSize=17.sp);Text(levelName,fontSize=12.sp,color=Color.White.copy(alpha=.7f)) }
            }
            Spacer(Modifier.height(14.dp))
        }
        Button(onClick=onNew,shape=RoundedCornerShape(40.dp),colors=ButtonDefaults.buttonColors(containerColor=Color.White,contentColor=blue),elevation=ButtonDefaults.buttonElevation(4.dp),modifier=Modifier.fillMaxWidth().height(50.dp).testTag("home_new")) { Text("لعبة جديدة",fontWeight=FontWeight.Bold,fontSize=19.sp) }
        Spacer(Modifier.height(40.dp))
    }
}

/** Own simple tones (system ToneGenerator, no audio assets): short low beep on a mistake, rising pair on a win. */
fun beep(win: Boolean) {
    try {
        val t = android.media.ToneGenerator(android.media.AudioManager.STREAM_MUSIC, 55)
        if(win) { t.startTone(android.media.ToneGenerator.TONE_DTMF_9, 140) } else t.startTone(android.media.ToneGenerator.TONE_DTMF_0, 160)
        android.os.Handler(android.os.Looper.getMainLooper()).postDelayed({ t.release() }, 400)
    } catch (_: Exception) {}
}

@Composable
fun SettingsGroup(dark: Boolean, content: @Composable ColumnScope.() -> Unit) {
    Surface(shape=RoundedCornerShape(16.dp),color=if(dark) Color(0xFF1E2F35) else Color.White,modifier=Modifier.fillMaxWidth().padding(horizontal=16.dp)) { Column(content=content) }
}
@Composable
fun SettingToggle(label: String, checked: Boolean, tag: String, last: Boolean, onChange: (Boolean) -> Unit) {
    Row(Modifier.fillMaxWidth().clickable{onChange(!checked)}.padding(horizontal=16.dp).height(56.dp).testTag(tag),verticalAlignment=Alignment.CenterVertically) {
        Text(label,Modifier.weight(1f),fontSize=17.sp)
        Switch(checked,{onChange(it)},colors=SwitchDefaults.colors(checkedTrackColor=Color(0xFF2F86EB),checkedThumbColor=Color.White,uncheckedTrackColor=Color(0xFFE3E5EA),uncheckedThumbColor=Color.White,uncheckedBorderColor=Color(0xFFE3E5EA)))
    }
    if(!last) Box(Modifier.fillMaxWidth().padding(horizontal=16.dp).height(1.dp).background(Color(0x1A000000)))
}
@Composable
fun SettingLink(label: String, tag: String, last: Boolean, onClick: () -> Unit) {
    Row(Modifier.fillMaxWidth().clickable{onClick()}.padding(horizontal=16.dp).height(56.dp).testTag(tag),verticalAlignment=Alignment.CenterVertically) {
        Text(label,Modifier.weight(1f),fontSize=17.sp)
        Text("‹",Modifier.clearAndSetSemantics{},fontSize=26.sp,color=Color(0xFFB8BEC8))
    }
    if(!last) Box(Modifier.fillMaxWidth().padding(horizontal=16.dp).height(1.dp).background(Color(0x1A000000)))
}
@Composable
fun SettingsPage(dark: Boolean, sounds: Boolean, keepOn: Boolean, timer: Boolean, autoCross: Boolean, onBack: () -> Unit, onSounds: (Boolean) -> Unit, onKeepOn: (Boolean) -> Unit, onDark: (Boolean) -> Unit, onTimer: (Boolean) -> Unit, onAuto: (Boolean) -> Unit, onSystemTheme: () -> Unit, dailyLabel: String, onDaily: () -> Unit, onPictures: () -> Unit, onCollection: () -> Unit, onStats: () -> Unit, onHintLine: () -> Unit, onClear: () -> Unit) {
    val blue=Color(0xFF2F86EB)
    Column(Modifier.fillMaxSize().background(if(dark) Color(0xFF0E1A1E) else Color(0xFFE9EDF2)).statusBarsPadding().navigationBarsPadding().verticalScroll(rememberScrollState())) {
        Box(Modifier.fillMaxWidth().background(if(dark) Color(0xFF14262B) else Color.White).padding(vertical=8.dp,horizontal=8.dp)) {
            Canvas(Modifier.align(Alignment.CenterStart).size(44.dp).clickable{onBack()}.padding(10.dp).testTag("settings_back")) { val sw=3.dp.toPx(); val w=this.size.width; val h=this.size.height; drawLine(blue,Offset(w*.3f,h*.1f),Offset(w*.75f,h*.5f),sw,cap=androidx.compose.ui.graphics.StrokeCap.Round); drawLine(blue,Offset(w*.75f,h*.5f),Offset(w*.3f,h*.9f),sw,cap=androidx.compose.ui.graphics.StrokeCap.Round) }
            Text("الإعدادات",Modifier.align(Alignment.Center),fontSize=20.sp,fontWeight=FontWeight.Bold)
        }
        Spacer(Modifier.height(22.dp))
        SettingsGroup(dark) {
            SettingToggle("الأصوات",sounds,"set_sounds",false,onSounds)
            SettingToggle("إبقاء الشاشة مضيئة",keepOn,"set_keep_on",true,onKeepOn)
        }
        Spacer(Modifier.height(22.dp))
        SettingsGroup(dark) {
            SettingToggle("الوضع الداكن",dark,"set_dark",false,onDark)
            SettingToggle("المؤقت",timer,"set_timer",false,onTimer)
            SettingToggle("شطب السطور المكتملة",autoCross,"set_auto",false,onAuto)
            SettingLink("السمة حسب النظام","set_system_theme",true,onSystemTheme)
        }
        Spacer(Modifier.height(22.dp))
        SettingsGroup(dark) {
            SettingLink(dailyLabel,"daily",false,onDaily)
            SettingLink("الصور","pictures",false,onPictures)
            SettingLink("مجموعتي","collection",false,onCollection)
            SettingLink("الإحصائيات","stats",true,onStats)
        }
        Spacer(Modifier.height(22.dp))
        SettingsGroup(dark) {
            SettingLink("كشف سطر","set_hint_line",false,onHintLine)
            SettingLink("مسح العلامات (الأخطاء تبقى)","set_clear",true,onClear)
        }
        Spacer(Modifier.height(14.dp))
        Text("الأخطاء تكشف فور حدوثها. التراجع لا يعيد الأرواح.",Modifier.padding(horizontal=24.dp),style=MaterialTheme.typography.bodySmall,color=Color(0xFF7C8794))
        Spacer(Modifier.height(24.dp))
    }
}
