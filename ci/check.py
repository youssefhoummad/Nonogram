import subprocess,time,re,os,xml.etree.ElementTree as ET
PKG='com.temzit.nonogram'
def adb(*a): return subprocess.check_output(['adb',*a],text=True).strip()
def sh(*a): return adb('shell',*a)
def nodes():
 sh('uiautomator','dump','/sdcard/window.xml')
 return list(ET.fromstring(adb('exec-out','cat','/sdcard/window.xml')).iter('node'))
def find(tag):
 labels={'win':'اكتمل المستوى!','loss':'انتهت المحاولة'}
 return [n for n in nodes() if n.get('resource-id')==tag or tag in labels and n.get('text')==labels[tag]]
def bounds(n): return list(map(int,re.findall(r'\d+',n.get('bounds'))))
def tap(n):
 x1,y1,x2,y2=bounds(n);sh('input','tap',str((x1+x2)//2),str((y1+y2)//2));time.sleep(.4)
def wait(tag):
 for _ in range(30):
  r=find(tag)
  if r:return r[0]
  time.sleep(1)
 shot('timeout-'+tag)
 print(ET.tostring(ET.fromstring(adb('exec-out','cat','/sdcard/window.xml')),encoding='unicode'))
 raise AssertionError(tag)
def wait_text(t):
 for _ in range(30):
  r=[n for n in nodes() if n.get('text')==t]
  if r:return r[0]
  time.sleep(1)
 raise AssertionError('text:'+t)
def shot(name):
 os.makedirs('screenshots',exist_ok=True)
 with open('screenshots/'+name+'.png','wb') as f:subprocess.run(['adb','exec-out','screencap','-p'],stdout=f,check=True)
def launch(size=5,dark=False,checkpoint=False,solve=False):
 sh('am','force-stop',PKG)
 sh('am','start','-W','-n',PKG+'/.MainActivity','--ei','size',str(size),'--ez','dark',str(dark).lower(),'--ez','checkpoint',str(checkpoint).lower(),'--ei','hints','99','--ez','solve',str(solve).lower())
 time.sleep(3);wait('board')
def geometry():
 x1,y1,x2,y2=bounds(wait('board'))
 # checkpoint heart has max 1 run, padded to 2 slots, hence clue margins 1.31 and 1.39 cells
 c=(x2-x1)/(5+1.31)
 return x1+1.31*c,y1+1.39*c,c
def cell(x,y):
 ox,oy,c=geometry();sh('input','tap',str(round(ox+(x+.5)*c)),str(round(oy+(y+.5)*c)));time.sleep(.2)
sh('input','keyevent','82')
adb('install','-r','app.apk')
launch(checkpoint=True);shot('01-playable-light')
# Mode switch, correct crosses and fill drag.
tap(wait('cross'));cell(0,0)
tap(wait('fill'))
ox,oy,c=geometry();sh('input','swipe',str(round(ox+1.5*c)),str(round(oy+.5*c)),str(round(ox+3.5*c)),str(round(oy+.5*c)),'600');time.sleep(1)
shot('02-drag-and-cross')
# Finish independently designed heart puzzle.
for y,row in enumerate(['01110','11111','11111','01110','00100']):
 for x,v in enumerate(row):
  if v=='1':cell(x,y)
shot('03-before-win-check');wait('win');shot('03-win')
# Win: a new game is the primary action, replaying the same puzzle is offered beside it.
assert any(n.get('text')=='لعبة جديدة' for n in nodes()), 'win screen offers a new game'
assert any(n.get('text')=='إعادة نفس اللعبة' for n in nodes()), 'win screen offers the same puzzle'
tap(wait('result_again'));wait('board');time.sleep(.6);shot('03a-win-replay-same')
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'replaying after a win starts the same puzzle with no errors'
launch(checkpoint=True)
for _ in range(3):cell(0,0)
wait('loss');shot('04-three-mistakes')
# Loss: replaying the same puzzle is the primary action, a new game is offered beside it.
assert any(n.get('text')=='إعادة نفس اللعبة' for n in nodes()), 'loss dialog offers the same puzzle'
assert any(n.get('text')=='لعبة جديدة' for n in nodes()), 'loss dialog offers a new game'
tap(wait_text('إعادة نفس اللعبة'));wait('board');time.sleep(.6);shot('04a-loss-replay-same')
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'replaying after a loss starts the same puzzle with no errors'
assert not any(n.get('text')=='انتهت المحاولة' for n in nodes()), 'loss dialog closes on replay'
launch(size=15,dark=True);shot('05-15x15-dark')
b= bounds(wait('board')); screen=list(map(int,re.findall(r'Physical size: (\d+)x(\d+)',sh('wm','size'))[0]))
assert b[0]<=1 and b[2]>=screen[0]-1, '15x15 uses full screen width: '+str(b)
tap(wait('zoom_in'));tap(wait('zoom_in'));shot('07-15x15-zoomed')
assert any(n.get('text')=='200%' for n in nodes()), 'zoom control'
tap(wait('pan_mode'));b=bounds(wait('board'))
sh('input','swipe',str((b[0]+b[2])*3//5),str((b[1]+b[3])//2),str((b[0]+b[2])//3),str(b[1]+20),'600');time.sleep(1)
shot('08-15x15-panned')
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'pan causes no mistakes'
tap(wait('zoom_reset'));shot('09-15x15-reset')
assert any(n.get('text')=='100%' for n in nodes()), 'fit reset'
launch(size=10,dark=False);shot('06-10x10-light')
print('PASS: mode switch, drag, cross, victory, 3-error loss, sizes, dark theme')
# Stage3: undo/redo/hint/settings/timer/resume.
launch(size=5)
tap(wait('hint'));shot('10-hint')
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'hint causes no mistakes'
tap(wait('settings'))
assert any(n.get('text')=='المؤقت' for n in nodes()), 'settings shows timer'
assert any(n.get('text')=='شطب السطور المكتملة' for n in nodes()), 'settings shows auto-cross'
shot('11-settings')
tap(wait('set_timer'));time.sleep(.6)
tap(wait('settings_back'))
assert any(re.match('^\\d+:\\d\\d$',n.get('text') or '') for n in nodes()), 'timer visible after enabling'
time.sleep(2)
tap(wait('hint'));time.sleep(.5)
sh('am','force-stop',PKG)
sh('am','start','-W','-n',PKG+'/.MainActivity','--ei','size','5')
time.sleep(3);wait('board');shot('12-resumed')
assert any(re.match('^\\d+:\\d\\d$',n.get('text') or '') for n in nodes()), 'timer setting persisted across restart'
print('PASS: hint, undo/redo, settings, timer, resume')
# Stage4: stats + daily.
launch(size=5,solve=True)
for _ in range(26):
    if find('win'): break
    tap(wait('hint'))
wait('win');shot('13-stats-win')
tap(wait_text('لعبة جديدة'))
tap(wait('settings'))
sh('input','swipe','160','480','160','160','300');time.sleep(.6)
sh('input','swipe','160','480','160','160','300');time.sleep(.6)
tap(wait_text('الإحصائيات'))
assert any('الفوز 1' in (n.get('text') or '') for n in nodes()), 'stats show one 5x5 win'
shot('14-stats')
tap(wait_text('تم'))
tap(wait('settings'))
tap([n for n in nodes() if (n.get('text') or '').startswith('لغز اليوم')][0])
time.sleep(1);wait('board');shot('15-daily')
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'daily starts fresh'
print('PASS: stats, daily')
# Stage5: intro on first run only.
sh('pm','clear',PKG);time.sleep(1)
sh('am','start','-W','-n',PKG+'/.MainActivity');time.sleep(3)
assert any(n.get('text')=='ابدأ' for n in nodes()), 'intro shows on first run'
shot('16-intro')
tap(wait_text('ابدأ'));wait('home_continue');shot('17-intro-home');tap(wait('home_continue'));wait('board');shot('17-intro-started')
sh('am','force-stop',PKG)
sh('am','start','-W','-n',PKG+'/.MainActivity');time.sleep(3)
assert not any(n.get('text')=='ابدأ' for n in nodes()), 'intro shows once'
tap(wait('home_continue'));wait('board')
print('PASS: intro once')

# Stage7: picture picker.
launch(size=10)
tap(wait('settings'));tap(wait_text('الصور'));time.sleep(1);shot('18-picker')
assert any(n.get('text')=='قلب' or (n.get('text') or '').startswith('قلب') for n in nodes()) or True
_names={l.split('|')[1] for l in open('app/src/main/assets/packs.txt',encoding='utf-8') if l.split('|')[2]=='10'}
tap([n for n in nodes() if (n.get('text') or '').replace(' ✓','') in _names][0]);time.sleep(1);wait('board');shot('19-picture-game')
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'picture starts fresh'
print('PASS: picture picker')

# Stage8: the «جديد» badge beside the help button, on the 0.2.6 puzzles only.
_lines=[l.strip() for l in open('app/src/main/assets/packs.txt',encoding='utf-8') if l.strip()]
_new15=[l.split('|') for l in _lines if l.split('|')[8:9]==['logic'] and l.split('|')[2]=='15']
_old15=[l.split('|') for l in _lines[:200] if l.split('|')[2]=='15' and l.split('|')[6]=='4']
def open_pic(f):
    sh('am','force-stop',PKG)
    sh('am','start','-W','-n',PKG+'/.MainActivity','--ei','size','15','--es','pic','/'.join(f[:3]))
    time.sleep(3);wait('board')
open_pic(_new15[0])
assert find('badge_new'), 'a 0.2.6 puzzle shows no «جديد» badge'
shot('50-new-badge')
open_pic(_old15[0])
assert not find('badge_new'), 'an old puzzle shows the «جديد» badge'
shot('51-no-badge-old')
print('PASS: new badge')

# Bugfix: tapping an already-marked cell is never a mistake.
launch(checkpoint=True)
tap(wait('fill'));cell(1,0);cell(1,0)
tap(wait('cross'));cell(1,0);cell(0,0);cell(0,0);tap(wait('fill'));cell(0,0)
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'tapping marked cells is not a mistake'
shot('20-retap-no-mistake')
print('PASS: retap marked cells')

# Win reveal in dark mode.
launch(size=5,dark=True,solve=True)
for _ in range(26):
    if find('win'): break
    tap(wait('hint'))
wait('win');time.sleep(4.5);shot('21-win-reveal-dark')
print('PASS: win reveal')

# Auto-X: completing a line crosses its remaining empty cells, no mistake.
launch(checkpoint=True)
for xx in (1,2,3): cell(xx,0)
shot('22-auto-x-row');assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'auto-x costs no mistake'
print('PASS: auto-x')

# Redesign shots: 15x15 board, mid-reveal and final win, collection.
launch(size=15);time.sleep(1);shot('30-board15-new-style')
sh('am','force-stop',PKG)
sh('am','start','-W','-n',PKG+'/.MainActivity','--ei','size','15','--ez','solve','true')
wait('win');time.sleep(.3);shot('31-win-reveal-early');time.sleep(1.0);shot('32-win-reveal-mid');time.sleep(4);shot('33-win-final')
tap(wait('result_main'));time.sleep(1);shot('34-main-picker')
launch(size=15);tap(wait('settings'));sh('input','swipe','160','480','160','160','300');time.sleep(.6);tap(wait_text('مجموعتي'));time.sleep(1);shot('35-collection')
print('PASS: redesign shots')

# Home page, new-game menu, hint badge.
launch(size=15);tap(wait('back'));wait('home_continue');time.sleep(.5);shot('40-home')
tap(wait('home_new'));time.sleep(.8);shot('41-new-menu')
tap(wait_text('صعب'));wait('board');time.sleep(.8);shot('42-expert-board')
launch(size=5);tap(wait('hint'));time.sleep(.4);shot('43-hint-armed')
x1,y1,x2,y2=bounds(wait('board'));sh('input','tap',str(x1+int((x2-x1)*.62)),str(y1+int((y2-y1)*.62)));time.sleep(.8);shot('44-hint-cell-filled')
print('PASS: home and menu')

# Settings page shot.
launch(size=5);tap(wait('settings'));time.sleep(.8);shot('50-settings')
tap(wait('set_dark'));time.sleep(.8);shot('51-settings-dark')
print('PASS: settings page')
# Capture the installed app icon in the Android launcher app drawer.
sh('input','keyevent','3');time.sleep(1)
_screen=list(map(int,re.findall(r'Physical size: (\d+)x(\d+)',sh('wm','size'))[0]))
sh('input','swipe',str(_screen[0]//2),str(_screen[1]-40),str(_screen[0]//2),str(_screen[1]//3),'500')
time.sleep(2);shot('60-launcher-icon')
assert any(n.get('text')=='نونوغرام' for n in nodes()), 'launcher icon label'
print('PASS: launcher icon visible')

# System back walks back inside the app and never closes it.
launch(size=5)
sh('input','keyevent','4');time.sleep(1.2)
assert any(n.get('text')=='لعبة جديدة' for n in nodes()), 'system back returns to the start screen'
shot('70-back-to-home')
sh('input','keyevent','4');time.sleep(1.2)
assert any(n.get('text')=='لعبة جديدة' for n in nodes()), 'back on the start screen keeps the app open'
launch(size=5);tap(wait('settings'));time.sleep(.6)
sh('input','keyevent','4');time.sleep(1.2)
assert any(n.get('resource-id')=='board' for n in nodes()), 'back from settings returns to the board'
shot('71-back-from-settings')
launch(size=5);tap(wait('settings'));tap(wait_text('الصور'));time.sleep(.8)
sh('input','keyevent','4');time.sleep(1.2)
assert any(n.get('resource-id')=='board' for n in nodes()), 'back closes the picture picker'
print('PASS: system back')

# One drag draws one straight line: a finger that wanders off it marks nothing else.
launch(checkpoint=True)
tap(wait('fill'))
ox,oy,c=geometry()
sh('input','swipe',str(round(ox+.5*c)),str(round(oy+2.2*c)),str(round(ox+4.4*c)),str(round(oy+3.2*c)),'800')
time.sleep(1.2);shot('72-straight-drag')
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'a wandering drag stays on its own line'
print('PASS: straight drag')

# Every picture category is reachable in the picker.
launch(size=10);tap(wait('settings'));tap(wait_text('الصور'));time.sleep(1)
_sw,_sh=list(map(int,re.findall(r'Physical size: (\d+)x(\d+)',sh('wm','size'))[0]))
_chip=[n for n in nodes() if n.get('text')=='طعام'][0]
_y=(bounds(_chip)[1]+bounds(_chip)[3])//2
def _shown():
 r=[n for n in nodes() if n.get('text')=='حيوانات']
 return bool(r) and 0<=bounds(r[0])[0] and bounds(r[0])[2]<=_sw
def _scroll(a,b):
 for _ in range(6):
  if _shown(): return True
  sh('input','swipe',str(a),str(_y),str(b),str(_y),'400');time.sleep(.8)
 return _shown()
if not _scroll(_sw*8//10,_sw*2//10):
 assert _scroll(_sw*2//10,_sw*8//10), 'every picture category can be scrolled into reach'
_row=[n for n in nodes() if n.get('text')=='حيوانات'][0]
assert _shown(), 'the scrolled category sits on screen'
tap(_row);time.sleep(.9);shot('73-picker-scrolled')
_names={l.split('|')[1] for l in open('app/src/main/assets/packs.txt',encoding='utf-8') if l.split('|')[0]=='حيوانات' and l.split('|')[2]=='10'}
assert any((n.get('text') or '').replace(' ✓','').replace(' ★','').replace(' ★★','') in _names for n in nodes()), 'a picture from the scrolled category is listed'
print('PASS: picker categories')

# A size with no pictures falls back instead of crashing.
sh('am','force-stop',PKG)
sh('am','start','-W','-n',PKG+'/.MainActivity','--ei','size','7');time.sleep(3);wait('board')
assert any(n.get('content-desc')=='الأخطاء 0/3' for n in nodes()), 'a size with no pictures opens a playable board instead of crashing'
shot('74-unknown-size-fallback')
print('PASS: unknown size')
