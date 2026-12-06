# Colors for the pictures: name -> (base color, [(region in the picture's own unit coordinates, color), ...]). Later layers win.
from packs import C,E,R,P,L,U,S
RED='#D4453D';GREEN='#3F9B58';BROWN='#8A5A3C';YEL='#F2B632';BLUE='#3F7FD6';PUR='#8E5BD1';TEAL='#2F9C95';ORG='#EE8A36';CREAM='#EBD9B4'
COL={
'قلب':(RED,[]),'نجمة':(YEL,[]),'دائرة':(BLUE,[]),'حلقة':(ORG,[]),'معين':(PUR,[]),'مثلث':(GREEN,[]),'مربع':(TEAL,[]),'إطار':(BROWN,[]),
'زائد':(RED,[]),'علامة ضرب':('#B03A48',[]),'سهم لأعلى':(GREEN,[]),'سهم لليمين':(BLUE,[]),'هلال':(YEL,[]),'قلب مفرغ':(RED,[]),'نجمة مفرغة':(YEL,[]),
'منزل':('#E6C690',[(P((.5,.08),(.95,.48),(.05,.48)),'#C8503C')]),
'منزل بباب':('#E6C690',[(P((.5,.08),(.95,.48),(.05,.48)),'#C8503C'),(R(.42,.65,.58,.93),BROWN)]),
'شجرة':(GREEN,[(R(.42,.78,.58,.95),BROWN)]),
'شجرة مستديرة':(GREEN,[(R(.44,.7,.56,.95),BROWN)]),
'فنجان':('#C9744A',[]),'سمكة':(ORG,[]),'فراشة':(PUR,[(R(.46,.2,.54,.9),'#3D2B4F')]),
'شمس':('#F5B820',[]),'سحابة':('#6FAEE6',[]),'قطرة':('#3E8EDE',[]),'ورقة':('#5BAA4A',[(L(.5,.15,.5,.9,.03),'#3C7A33')]),
'جبل':('#6F8DA6',[(P((.35,.2),(.46,.45),(.24,.45)),'#EEF3F7')]),
'سيارة':(RED,[(C(.27,.78,.13),'#333A44'),(C(.73,.78,.13),'#333A44')]),
'كأس':('#E0A526',[]),'مظلة':(RED,[(R(.48,.5,.52,.85),'#333A44')]),'قلعة':('#A89684',[]),'كتاب':('#4B6FC6',[]),'قبعة':('#4A3A66',[]),
'عين':('#2F5E9E',[]),'ماسة':('#3CB4D8',[]),'قفل':('#B58B2A',[]),'ضحكة':('#F5C518',[]),
'تفاحة':(RED,[(R(.48,.1,.54,.3),BROWN),(E(.65,.2,.14,.07),GREEN)]),
'فطر':(CREAM,[(S(C(.5,.5,.45),R(0,.5,1,1)),RED)]),
'ثمرة':(RED,[(R(.48,.1,.54,.3),BROWN),(E(.65,.2,.14,.07),GREEN)]),'بيضة':('#E8B96A',[]),
'ساعة رملية':('#D9A441',[]),'تاج':('#E8B020',[]),'مغناطيس':(RED,[(R(.08,.5,.28,.8),'#B8C0CC'),(R(.72,.5,.92,.8),'#B8C0CC')]),
'زورق':(BROWN,[(P((.5,.08),(.5,.6),(.15,.6)),'#5AA0D6')]),
'قبة':(TEAL,[]),'مسجد':(TEAL,[(R(.04,.25,.16,.92),'#E0A526'),(R(.84,.25,.96,.92),'#E0A526')]),'برج':('#8C8C9A',[]),
'عنب':('#7A4AA8',[(R(.47,.05,.53,.2),GREEN)]),'نخلة':(GREEN,[(R(.46,.35,.54,.95),BROWN)]),'هاتف':('#3D4350',[]),'مفتاح':('#D9A441',[]),
'ساعة':(BLUE,[]),'سلم':('#A0693A',[]),'قمر ونجمة':(YEL,[]),'موجة':(BLUE,[]),'جزرة':(ORG,[]),'سمكتان':(ORG,[]),'نخلتان':(GREEN,[]),'صدفة':('#E39A8B',[]),
}
# hand drawn: name -> function (x,y)->color in grid coordinates (size-aware)
def H(name,n):
    f={
    'قلب':lambda x,y:RED,'نجمة':lambda x,y:YEL,'منزل':lambda x,y:'#C8503C' if y<=1 else '#E6C690','شجرة':lambda x,y:BROWN if y>=3 else GREEN,
    'وجه مبتسم':lambda x,y:'#F5C518','فطر':lambda x,y:RED if y<=1 else CREAM,'قطة':lambda x,y:'#B5835A','شمس':lambda x,y:'#F5B820','هلال':lambda x,y:YEL,
    'معين':lambda x,y:PUR,'سهم':lambda x,y:GREEN,'زائد':lambda x,y:RED,'مفتاح':lambda x,y:'#D9A441','تفاحة':lambda x,y:GREEN if y==0 else RED,
    'أرنب':lambda x,y:'#9AA3AD','سيارة':lambda x,y:'#333A44' if y==4 else BLUE,'إطار':lambda x,y:BROWN,
    'بطة':lambda x,y:ORG if (y==2 and x>=7) else '#F5C518',
    }
    if name=='أرنب' and n==10: return lambda x,y:'#F4A6B8' if (y==8 and x in (4,5)) else '#9AA3AD'
    if name=='قطة' and n==10: return lambda x,y:'#EE8A36'
    return f.get(name,lambda x,y:BLUE)
