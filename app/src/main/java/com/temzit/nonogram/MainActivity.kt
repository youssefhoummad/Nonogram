package com.temzit.nonogram

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.Canvas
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
        val initial = intent.getIntExtra("size", prefs.getInt("last_size",5)).coerceIn(5,15)
        val pics=Pictures.load(this)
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
                        var serial by remember { mutableIntStateOf(0) }
                        val savedPic = if(checkpoint) null else prefs.getString("picid_$size",null)?.let { id -> pics.firstOrNull { it.id==id && it.size==size } }
                        val startPic: Picture? = if(checkpoint) null else (savedPic ?: Pictures.pick(pics,size,{prefs.getBoolean("done_$it",false)},null))
                        var game by remember { mutableStateOf(Game(if(checkpoint) Generator.checkpoint() else Puzzle(size,size,startPic!!.cells,startPic.id.hashCode())).also { g -> if(savedPic!=null) prefs.getString("marks_$size",null)?.split(",")?.mapNotNull{it.toIntOrNull()}?.toIntArray()?.takeIf{it.size==size*size}?.let{g.restore(it,prefs.getInt("errors_$size",0))} }) }
                        var revision by remember { mutableIntStateOf(0) }
                        var settings by remember { mutableStateOf(false) }
                        var autoCross by remember { mutableStateOf(prefs.getBoolean("auto_cross",true)) }
                        var timer by remember { mutableStateOf(prefs.getBoolean("timer",false)) }
                        var seconds by remember { mutableIntStateOf(if(checkpoint)0 else prefs.getInt("seconds_$size",0)) }
                        var daily by remember { mutableStateOf(false) }
                        var picId by remember { mutableStateOf<String?>(startPic?.id) }
                        var picker by remember { mutableStateOf(false) }
                        var showStats by remember { mutableStateOf(false) }
                        var intro by remember { mutableStateOf(!checkpoint && !intent.hasExtra("size") && !prefs.getBoolean("intro_seen",false)) }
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
                        fun restart(n: Int=size) { size=n; serial++; seconds=0; daily=false; val np=Pictures.pick(pics,n,{prefs.getBoolean("done_$it",false)},picId); picId=np.id; game=Game(Puzzle(n,n,np.cells,np.id.hashCode())); revision++ }
                        @Suppress("UNUSED_VARIABLE") val screenRevision = revision
                        if(intro) Intro { prefs.edit().putBoolean("intro_seen",true).apply();intro=false } else Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding(), horizontalAlignment=Alignment.CenterHorizontally) {
                            Row(Modifier.fillMaxWidth().padding(horizontal=16.dp).padding(top=8.dp,bottom=4.dp),verticalAlignment=Alignment.CenterVertically) {
                                Column(Modifier.weight(1f)) {
                                    Text("نونوغرام",style=if(size==15) MaterialTheme.typography.titleLarge else MaterialTheme.typography.headlineLarge,fontWeight=FontWeight.Bold)
                                    if(size < 15) Text("من الأرقام تولد الصورة",style=MaterialTheme.typography.bodyMedium,color=MaterialTheme.colorScheme.onSurfaceVariant)
                                }
                                TextButton(onClick={ dark=!isDark; themeSet=true; prefs.edit().putBoolean("dark",dark).apply() },modifier=Modifier.testTag("theme")) { Text(if(isDark) "فاتح ☀" else "داكن ☾") }
                            }
                            Row(Modifier.fillMaxWidth().padding(horizontal=16.dp,vertical=2.dp),horizontalArrangement=Arrangement.SpaceBetween) {
                                Text("${size} × ${size}",fontWeight=FontWeight.Bold)
                                Text("♥ ".repeat((3-game.mistakes).coerceAtLeast(0))+"♡ ".repeat(game.mistakes),color=Color(0xFFCB5A6C),modifier=Modifier.testTag("lives"))
                                Text("الأخطاء ${game.mistakes}/3",modifier=Modifier.testTag("mistakes"))
                            }
                            Row(Modifier.fillMaxWidth().padding(horizontal=8.dp),horizontalArrangement=Arrangement.SpaceBetween,verticalAlignment=Alignment.CenterVertically) {
                                TextButton(onClick={settings=true},modifier=Modifier.testTag("settings")){Text("الإعدادات")}
                                TextButton(onClick={restart()},modifier=Modifier.testTag("new")){Text("جديد")}
                                if(timer) Text("${seconds/60}:${(seconds%60).toString().padStart(2,'0')}",style=MaterialTheme.typography.labelMedium)
                                TextButton(onClick={if(game.hint())revision++},modifier=Modifier.testTag("hint")){Text("تلميح")}
                                TextButton(onClick={if(game.undo())revision++},enabled=game.canUndo,modifier=Modifier.testTag("undo")){Text("↶")}
                                TextButton(onClick={if(game.redo())revision++},enabled=game.canRedo,modifier=Modifier.testTag("redo")){Text("↷")}
                            }
                            Row(horizontalArrangement=Arrangement.spacedBy(10.dp)) {
                                for(n in listOf(5,10,15)) FilterChip(selected=size==n,onClick={restart(n)},label={Text("$n × $n")},modifier=Modifier.testTag("size_$n"))
                            }
                            if(size < 15) Text(if(fill) "املأ الخلايا لتكشف الصورة" else "ضع × في الخلايا الفارغة",style=MaterialTheme.typography.bodyMedium,color=MaterialTheme.colorScheme.onSurfaceVariant)
                            Spacer(Modifier.height(if(size == 15) 0.dp else 6.dp))
                            key(game) { Board(game, revision, fill, isDark, Modifier.weight(1f)) { revision++ } }
                            Spacer(Modifier.height(if(size == 15) 2.dp else 8.dp))
                            if(size < 15) Text("كل رقم يصف مجموعة متصلة. اترك خلية بين مجموعتين.",style=MaterialTheme.typography.bodySmall,textAlign=TextAlign.Center,color=MaterialTheme.colorScheme.onSurfaceVariant)
                            Spacer(Modifier.height(2.dp))
                            Surface(shape=RoundedCornerShape(30.dp),color=MaterialTheme.colorScheme.primaryContainer,modifier=Modifier.fillMaxWidth().padding(horizontal=16.dp).padding(bottom=10.dp)) {
                                Row(Modifier.padding(4.dp),horizontalArrangement=Arrangement.SpaceEvenly,verticalAlignment=Alignment.CenterVertically) {
                                    Button(onClick={fill=true},colors=ButtonDefaults.buttonColors(containerColor=if(fill) MaterialTheme.colorScheme.primary else Color.Transparent,contentColor=if(fill) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onPrimaryContainer),modifier=Modifier.testTag("fill")) { Text("■ تعبئة") }
                                    Button(onClick={fill=false},colors=ButtonDefaults.buttonColors(containerColor=if(!fill) MaterialTheme.colorScheme.primary else Color.Transparent,contentColor=if(!fill) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onPrimaryContainer),modifier=Modifier.testTag("cross")) { Text("× فارغ") }
                                }
                            }
                        }
                        if(settings) AlertDialog(onDismissRequest={settings=false},title={Text("الإعدادات")},text={Column {
                            Row(verticalAlignment=Alignment.CenterVertically){Text("شطب السطور المكتملة",Modifier.weight(1f));Switch(autoCross,{autoCross=it;prefs.edit().putBoolean("auto_cross",it).apply()})}
                            Row(verticalAlignment=Alignment.CenterVertically){Text("المؤقت",Modifier.weight(1f));Switch(timer,{timer=it;prefs.edit().putBoolean("timer",it).apply()})}
                            TextButton(onClick={themeSet=false;prefs.edit().remove("dark").apply()}){Text("السمة حسب النظام")}
                            TextButton(onClick={if(game.hint(true))revision++;settings=false}){Text("كشف سطر")}
                            TextButton(onClick={if(game.clear())revision++;settings=false}){Text("مسح العلامات (الأخطاء تبقى)")}
                            TextButton(onClick={daily=true;seconds=0;serial++;val dl=pics.filter{it.size==size};val dp=dl[dailySeed%dl.size];picId=dp.id;game=Game(Puzzle(size,size,dp.cells,dp.id.hashCode()));settings=false},modifier=Modifier.testTag("daily")){Text(if(prefs.getBoolean("daily_done_$todayKey",false)) "لغز اليوم ✓" else "لغز اليوم")}
                            TextButton(onClick={settings=false;picker=true},modifier=Modifier.testTag("pictures")){Text("الصور")}
                            TextButton(onClick={settings=false;showStats=true},modifier=Modifier.testTag("stats")){Text("الإحصائيات")}
                            Text("الأخطاء تكشف فور حدوثها. التراجع لا يعيد الأرواح.",style=MaterialTheme.typography.bodySmall)
                        }},confirmButton={TextButton(onClick={settings=false}){Text("تم")}})
                        if(picker) {
                            val cats=pics.map{it.category}.distinct()
                            var cat by remember { mutableStateOf(cats.first()) }
                            AlertDialog(onDismissRequest={picker=false},title={Text("الصور · $size × $size")},text={Column {
                                Row(Modifier.fillMaxWidth(),horizontalArrangement=Arrangement.spacedBy(4.dp)) { for(c in cats) FilterChip(selected=cat==c,onClick={cat=c},label={Text(c)}) }
                                val list=pics.filter{it.category==cat && it.size==size}
                                androidx.compose.foundation.lazy.LazyColumn(Modifier.height(280.dp)) {
                                    items(list.size) { i -> val pic=list[i]
                                        TextButton(onClick={picker=false;daily=false;picId=pic.id;seconds=0;serial++;game=Game(Puzzle(size,size,pic.cells,pic.id.hashCode()));revision++},modifier=Modifier.fillMaxWidth().testTag("pic_$i")) { Text(pic.name+(if(pic.level>=4) " ★★" else if(pic.level==3) " ★" else "")+(if(prefs.getBoolean("done_${pic.id}",false)) " ✓" else ""),Modifier.fillMaxWidth()) }
                                    }
                                }
                            }},confirmButton={TextButton(onClick={picker=false}){Text("تم")}})
                        }
                        if(showStats) AlertDialog(onDismissRequest={showStats=false},title={Text("الإحصائيات")},text={Column {
                            for(n in listOf(5,10,15)) { val w=prefs.getInt("wins_$n",0);val l=prefs.getInt("losses_$n",0);val bt=prefs.getInt("best_$n",0)
                                Text("$n × $n: الفوز $w، الخسارة $l"+(if(bt>0) "، أفضل وقت ${bt/60}:${(bt%60).toString().padStart(2,'0')}" else "")) }
                            Text("سلسلة لغز اليوم: ${prefs.getInt("streak",0)}"+(if(prefs.getBoolean("daily_done_$todayKey",false)) " (اليوم ✓)" else ""))
                        }},confirmButton={TextButton(onClick={showStats=false}){Text("تم")}})
                        if(game.lost) AlertDialog(onDismissRequest={},title={Text("انتهت المحاولة")},text={Text("ثلاثة أخطاء. جرّب لغزا جديدا وخذ وقتك مع الأرقام.")},confirmButton={TextButton(onClick={restart()},modifier=Modifier.testTag("result_new")){Text("لغز جديد")}},modifier=Modifier.testTag("loss"))
                        if(game.won) WinReveal(game.puzzle,pics.firstOrNull{it.id==picId},isDark,seconds.takeIf{timer}) { restart() }
                    }
                }
            }
        }
    }
}


/** Win reveal: the solved picture large in a framed card with its name, light confetti in the app palette. */
@Composable
fun WinReveal(p: Puzzle, pic: Picture?, dark: Boolean, seconds: Int?, onNext: () -> Unit) {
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
    Box(Modifier.fillMaxSize().background(androidx.compose.ui.graphics.Brush.verticalGradient(listOf(top,bottom))).testTag("win")) {
        Canvas(Modifier.fillMaxSize()) {
            for(k in 0 until 36) {
                val fx=((k*37)%100)/100f; val speed=0.6f+((k*13)%5)/10f
                val y=(((k*29)%100)/100f*0.5f+tick*speed*0.9f)%1f*size.height
                val w=8.dp.toPx(); drawRect(palette[k%palette.size].copy(alpha=.75f),topLeft=Offset(fx*size.width,y),size=Size(w,w*0.6f))
            }
        }
        Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().padding(24.dp),horizontalAlignment=Alignment.CenterHorizontally,verticalArrangement=Arrangement.Center) {
            Text("أحسنت! اكتملت الصورة",style=MaterialTheme.typography.headlineSmall,fontWeight=FontWeight.Bold,color=MaterialTheme.colorScheme.onBackground)
            Spacer(Modifier.height(20.dp))
            Surface(shape=RoundedCornerShape(20.dp),color=paper,shadowElevation=6.dp,modifier=Modifier.fillMaxWidth().aspectRatio(1f)) {
                Canvas(Modifier.fillMaxSize().padding(14.dp)) {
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
            Spacer(Modifier.height(16.dp))
            Surface(shape=RoundedCornerShape(30.dp),color=MaterialTheme.colorScheme.primaryContainer) { Text(name,Modifier.padding(horizontal=22.dp,vertical=8.dp),style=MaterialTheme.typography.titleMedium,fontWeight=FontWeight.Bold) }
            if(seconds!=null) { Spacer(Modifier.height(8.dp)); Text("الوقت ${seconds/60}:${(seconds%60).toString().padStart(2,'0')}",style=MaterialTheme.typography.bodyMedium) }
            Spacer(Modifier.height(24.dp))
            Button(onClick=onNext,modifier=Modifier.testTag("result_new")) { Text("لغز جديد") }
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
    val fg=if(dark) Color(0xFFE4F3EE) else Color(0xFF153B3B)
    val muted=if(dark) Color(0xFF637D7B) else Color(0xFFA8B8B2)
    val grid=if(dark) Color(0xFF50676A) else Color(0xFFA7BBB7)
    val paper=if(dark) Color(0xFF213439) else Color.White
    val clue=if(dark) Color(0xFF193036) else Color(0xFFE6F0EB)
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
                        var last=-1
                        detectDragGestures(onDragStart={point->last=-1;hit(point)?.let{last=it;if(game.mark(it,currentFill))changed()}},onDrag={change,_->
                            change.consume();hit(change.position)?.let{if(it!=last){last=it;if(game.mark(it,currentFill))changed()}}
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
                        if(v==1)drawRoundRect(fg,a+Offset(cell*.08f,cell*.08f),Size(cell*.84f,cell*.84f),androidx.compose.ui.geometry.CornerRadius(cell*.09f))
                        if(v==-1){
                            val so=game.sweepOrder[y*p.width+x]
                            val pr=if(so<0) 1f else ((sweepT*(maxOf(p.width,p.height)+4)-so)/4f).coerceIn(0f,1f)
                            if(pr>0f){val m=muted.copy(alpha=pr);val k=.2f*pr
                                drawLine(m,a+Offset(cell*(.5f-k),cell*(.5f-k)),a+Offset(cell*(.5f+k),cell*(.5f+k)),cell*.05f);drawLine(m,a+Offset(cell*(.5f+k),cell*(.5f-k)),a+Offset(cell*(.5f-k),cell*(.5f+k)),cell*.05f)}
                        }
                        val er=game.errs[y*p.width+x]
                        if(v==0&&er==1)drawRoundRect(wrongRed,a+Offset(cell*.08f,cell*.08f),Size(cell*.84f,cell*.84f),androidx.compose.ui.geometry.CornerRadius(cell*.09f))
                        if(v==0&&er==-1){drawLine(wrongRed,a+Offset(cell*.25f,cell*.25f),a+Offset(cell*.75f,cell*.75f),cell*.09f);drawLine(wrongRed,a+Offset(cell*.75f,cell*.25f),a+Offset(cell*.25f,cell*.75f),cell*.09f)}
                    }
                    for(x in 0..p.width)drawLine(grid,Offset(ox+offset.x+x*cell,oy),Offset(ox+offset.x+x*cell,size.height),if(x%5==0)2.5f else 1f)
                    for(y in 0..p.height)drawLine(grid,Offset(ox,oy+offset.y+y*cell),Offset(size.width,oy+offset.y+y*cell),if(y%5==0)2.5f else 1f)
                }
                val paint=Paint(Paint.ANTI_ALIAS_FLAG).apply{typeface=Typeface.create("sans-serif-medium",Typeface.NORMAL);textAlign=Paint.Align.CENTER;textSize=minOf(base*.43f*zoom,base*.64f)}
                fun number(n:Int,x:Float,y:Float,done:Boolean){val c=if(done)muted else fg;paint.color=android.graphics.Color.argb(255,(c.red*255).toInt(),(c.green*255).toInt(),(c.blue*255).toInt());drawContext.canvas.nativeCanvas.drawText(n.toString(),x,y-(paint.ascent()+paint.descent())/2,paint)}
                clipRect(0f,oy,ox,size.height){
                    for(y in 0 until p.height){val nums=p.rows[y];nums.forEachIndexed{i,n->number(n,ox-base*.3f-(nums.size-1-i)*base*.48f,oy+offset.y+(y+.5f)*cell,game.rowDone(y))}}
                }
                clipRect(ox,0f,size.width,oy){
                    for(x in 0 until p.width){val nums=p.columns[x];nums.forEachIndexed{i,n->number(n,ox+offset.x+(x+.5f)*cell,oy-base*.3f-(nums.size-1-i)*base*.52f,game.columnDone(x))}}
                }
                drawLine(grid,Offset(ox,oy),Offset(size.width,oy),2f)
                drawLine(grid,Offset(ox,oy),Offset(ox,size.height),2f)
            }
        }
    }
}
