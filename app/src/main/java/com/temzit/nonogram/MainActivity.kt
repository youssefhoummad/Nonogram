package com.temzit.nonogram

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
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
        val checkpoint = intent.getBooleanExtra("checkpoint", false)
        val initial = intent.getIntExtra("size", 5).coerceIn(5,15)
        setContent {
            var dark by remember { mutableStateOf(intent.getBooleanExtra("dark", false)) }
            val system = isSystemInDarkTheme()
            var themeSet by remember { mutableStateOf(intent.hasExtra("dark")) }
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
                        var game by remember { mutableStateOf(Game(if(checkpoint) Generator.checkpoint() else Generator.generate(size,size,1700))) }
                        var revision by remember { mutableIntStateOf(0) }
                        var fill by remember { mutableStateOf(true) }
                        fun restart(n: Int=size) { size=n; serial++; game=Game(Generator.generate(n,n,1700+serial)); revision++ }
                        @Suppress("UNUSED_VARIABLE") val screenRevision = revision
                        Column(Modifier.fillMaxSize().statusBarsPadding().navigationBarsPadding().padding(horizontal=18.dp), horizontalAlignment=Alignment.CenterHorizontally) {
                            Row(Modifier.fillMaxWidth().padding(top=8.dp,bottom=4.dp),verticalAlignment=Alignment.CenterVertically) {
                                Column(Modifier.weight(1f)) {
                                    Text("نونوغرام",style=MaterialTheme.typography.headlineLarge,fontWeight=FontWeight.Bold)
                                    Text("من الأرقام تولد الصورة",style=MaterialTheme.typography.bodyMedium,color=MaterialTheme.colorScheme.onSurfaceVariant)
                                }
                                TextButton(onClick={ dark=!isDark; themeSet=true },modifier=Modifier.testTag("theme")) { Text(if(isDark) "فاتح ☀" else "داكن ☾") }
                            }
                            Row(Modifier.fillMaxWidth().padding(vertical=8.dp),horizontalArrangement=Arrangement.SpaceBetween) {
                                Text("${size} × ${size}",fontWeight=FontWeight.Bold)
                                Text("♥ ".repeat((3-game.mistakes).coerceAtLeast(0))+"♡ ".repeat(game.mistakes),color=Color(0xFFCB5A6C),modifier=Modifier.testTag("lives"))
                                Text("الأخطاء ${game.mistakes}/3",modifier=Modifier.testTag("mistakes"))
                            }
                            Row(horizontalArrangement=Arrangement.spacedBy(10.dp)) {
                                for(n in listOf(5,10,15)) FilterChip(selected=size==n,onClick={restart(n)},label={Text("$n × $n")},modifier=Modifier.testTag("size_$n"))
                            }
                            Spacer(Modifier.height(8.dp))
                            Text(if(fill) "املأ الخلايا لتكشف الصورة" else "ضع × في الخلايا الفارغة",style=MaterialTheme.typography.bodyMedium,color=MaterialTheme.colorScheme.onSurfaceVariant)
                            Spacer(Modifier.height(14.dp))
                            key(game) { Board(game, revision, fill, isDark, Modifier.weight(1f)) { revision++ } }
                            Spacer(Modifier.height(18.dp))
                            Text("كل رقم يصف مجموعة متصلة. اترك خلية بين مجموعتين.",style=MaterialTheme.typography.bodySmall,textAlign=TextAlign.Center,color=MaterialTheme.colorScheme.onSurfaceVariant)
                            Spacer(Modifier.height(8.dp))
                            Surface(shape=RoundedCornerShape(30.dp),color=MaterialTheme.colorScheme.primaryContainer,modifier=Modifier.fillMaxWidth().padding(bottom=10.dp)) {
                                Row(Modifier.padding(10.dp),horizontalArrangement=Arrangement.SpaceEvenly,verticalAlignment=Alignment.CenterVertically) {
                                    Button(onClick={fill=true},colors=ButtonDefaults.buttonColors(containerColor=if(fill) MaterialTheme.colorScheme.primary else Color.Transparent,contentColor=if(fill) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onPrimaryContainer),modifier=Modifier.testTag("fill")) { Text("■ تعبئة") }
                                    Button(onClick={fill=false},colors=ButtonDefaults.buttonColors(containerColor=if(!fill) MaterialTheme.colorScheme.primary else Color.Transparent,contentColor=if(!fill) MaterialTheme.colorScheme.onPrimary else MaterialTheme.colorScheme.onPrimaryContainer),modifier=Modifier.testTag("cross")) { Text("× فارغ") }
                                    TextButton(onClick={restart()},modifier=Modifier.testTag("new")) { Text("جديد") }
                                }
                            }
                        }
                        if(game.won || game.lost) AlertDialog(onDismissRequest={},title={Text(if(game.won) "أحسنت! اكتملت الصورة" else "انتهت المحاولة")},text={Text(if(game.won) "حللت اللغز. هل أنت مستعد للصورة التالية؟" else "ثلاثة أخطاء. جرّب لغزا جديدا وخذ وقتك مع الأرقام.")},confirmButton={TextButton(onClick={restart()},modifier=Modifier.testTag("result_new")){Text("لغز جديد")}},modifier=Modifier.testTag(if(game.won) "win" else "loss"))
                    }
                }
            }
        }
    }
}

/** Board coordinates intentionally stay LTR: clues live above and left of a mathematical grid.
 * Arabic UI around it remains RTL. Drawing and hit testing share exactly the same transform. */
@Composable
fun Board(game: Game, revision: Int, fill: Boolean, dark: Boolean, modifier: Modifier, changed: () -> Unit) {
    val p=game.puzzle
    val fg=if(dark) Color(0xFFE4F3EE) else Color(0xFF153B3B)
    val muted=if(dark) Color(0xFF637D7B) else Color(0xFFA8B8B2)
    val grid=if(dark) Color(0xFF50676A) else Color(0xFFA7BBB7)
    val paper=if(dark) Color(0xFF213439) else Color.White
    val clue=if(dark) Color(0xFF193036) else Color(0xFFE6F0EB)
    val rowSlots=p.rows.maxOf { it.size }.coerceAtLeast(2)
    val colSlots=p.columns.maxOf { it.size }.coerceAtLeast(2)
    val left=rowSlots*0.48f+0.35f; val top=colSlots*0.52f+0.35f
    BoxWithConstraints(modifier.fillMaxWidth(), contentAlignment=Alignment.Center) {
        val widthPx=with(LocalDensity.current) { maxWidth.toPx() }
        val cell=minOf(widthPx/(p.width+left),with(LocalDensity.current) { maxHeight.toPx() }/(p.height+top))
        val boardWidth=with(LocalDensity.current) { (cell*(p.width+left)).toDp() }
        val height=with(LocalDensity.current) { (cell*(p.height+top)).toDp() }
        fun hit(o: Offset): Int? { val x=((o.x/cell)-left).toInt(); val y=((o.y/cell)-top).toInt(); return if(o.x>=left*cell && o.y>=top*cell && x in 0 until p.width && y in 0 until p.height) y*p.width+x else null }
        val currentFill by rememberUpdatedState(fill)
        Canvas(Modifier.width(boardWidth).height(height).testTag("board")
            .pointerInput(game) { detectTapGestures { o -> hit(o)?.let { if(game.mark(it,currentFill)) changed() } } }
            .pointerInput(game) { var last=-1; detectDragGestures(onDragStart={o-> last=-1; hit(o)?.let { last=it; if(game.mark(it,currentFill)) changed() } }, onDrag={change,_->change.consume();hit(change.position)?.let { if(it!=last) { last=it; if(game.mark(it,currentFill)) changed() } } }) }) {
            @Suppress("UNUSED_VARIABLE") val observe=revision
            val ox=left*cell; val oy=top*cell
            drawRect(clue,Offset.Zero,Size(size.width,size.height))
            drawRect(paper,Offset(ox,oy),Size(p.width*cell,p.height*cell))
            val paint=Paint(Paint.ANTI_ALIAS_FLAG).apply { typeface=Typeface.create("sans-serif-medium",Typeface.NORMAL);textAlign=Paint.Align.CENTER;textSize=cell*0.43f }
            fun number(n:Int,x:Float,y:Float,done:Boolean) { paint.color=(if(done) muted else fg).let { android.graphics.Color.argb((it.alpha*255).toInt(),(it.red*255).toInt(),(it.green*255).toInt(),(it.blue*255).toInt()) }; drawContext.canvas.nativeCanvas.drawText(n.toString(),x,y-(paint.ascent()+paint.descent())/2,paint) }
            for(y in 0 until p.height) { val nums=p.rows[y]; nums.forEachIndexed { i,n -> number(n,ox-cell*0.3f-(nums.size-1-i)*cell*0.48f,oy+(y+0.5f)*cell,game.rowDone(y)) } }
            for(x in 0 until p.width) { val nums=p.columns[x]; nums.forEachIndexed { i,n -> number(n,ox+(x+0.5f)*cell,oy-cell*0.3f-(nums.size-1-i)*cell*0.52f,game.columnDone(x)) } }
            for(y in 0 until p.height) for(x in 0 until p.width) {
                val v=game.marks[y*p.width+x]; val a=Offset(ox+x*cell,oy+y*cell)
                if(v==1) drawRoundRect(fg,a+Offset(cell*0.08f,cell*0.08f),Size(cell*0.84f,cell*0.84f),androidx.compose.ui.geometry.CornerRadius(cell*0.09f))
                if(v==-1) { drawLine(muted,a+Offset(cell*0.30f,cell*0.30f),a+Offset(cell*0.70f,cell*0.70f),cell*0.05f);drawLine(muted,a+Offset(cell*0.70f,cell*0.30f),a+Offset(cell*0.30f,cell*0.70f),cell*0.05f) }
            }
            for(x in 0..p.width) drawLine(grid,Offset(ox+x*cell,oy),Offset(ox+x*cell,oy+p.height*cell),if(x%5==0) 2.5f else 1f)
            for(y in 0..p.height) drawLine(grid,Offset(ox,oy+y*cell),Offset(ox+p.width*cell,oy+y*cell),if(y%5==0) 2.5f else 1f)
        }
    }
}
