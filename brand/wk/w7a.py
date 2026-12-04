from w4c import *

def circ(n,u,sz=290,fs=150):
    return f'<div style="flex:none;width:{sz}px;height:{sz}px;border-radius:50%;border:6px solid rgba(217,178,95,.7);display:grid;place-items:center;background:radial-gradient(circle,rgba(217,178,95,.16),transparent 70%)"><div class="center"><div class="gold" style="font-family:CairoL;font-weight:700;font-size:{fs}px;line-height:1">{n}</div><div style="font-size:44px;font-weight:900">{u}</div></div></div>'
def tile(l,e,t,at=None):
    a=f' data-fx="pop" data-at="{at}"' if at is not None else ''
    return f'<div class="glass"{a} style="padding:26px 24px;display:flex;align-items:center;gap:20px"><div class="num" style="width:64px;height:64px;font-size:34px">{l}</div><div style="font-size:54px">{e}</div><div style="font-size:34px;font-weight:800;line-height:1.35">{t}</div></div>'

# ======================= SAT 2026-12-05 =======================
D='2026-12-05'
video('v05_1000','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="drop" data-at=".1">🏛️</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">الجلسة خلصت…<br>وطالع من <span class="gold">القاعة</span>؟</div>
</div>
<div class="sc" data-a="3.4" data-b="9.2">
 <div class="h2" data-fx="rise" data-at=".1" style="margin-bottom:34px">اكتب <span class="gold">3 حاجات</span> قبل ما تمشي ✍️</div>
 <div class="col" style="gap:22px;width:860px">
  '''+li('⚖️','القرار اللي اتاخد',at='.6',ts=44)+li('📅','ميعاد الجلسة الجاية',at='1.1',ts=44)+li('📝','المطلوب منك قبلها',at='1.6',ts=44)+'''
 </div>
</div>
<div class="sc" data-a="9" data-b="12.4">
 <div class="h1" data-fx="rise" data-at=".2" style="font-size:72px">دقيقة <span class="gold">دلوقتي</span>…</div>
 <div class="lead" data-fx="rise" data-at=".7" style="font-size:44px;margin-top:24px;color:var(--ink);font-weight:800">أحسن من ساعة تفتكر فيها بعدين 😅</div>
</div>
'''+END_P.format(a='12.2',line='الملف المرتّب… بيبدأ من القاعة'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v05_1000',D=16,preset='eb',seed=510,bpm=100,trans='3.4,9,12.2',pat=2),media=['v05_1000.mp4'],title='قبل ما تخرج من القاعة | ميزان برو',
 text='الجلسة خلصت… وطالع من القاعة؟ 🏛️\n\nقبل ما تمشي، اكتب 3 حاجات:\n⚖️ القرار اللي اتاخد\n📅 ميعاد الجلسة الجاية\n📝 المطلوب منك قبلها\n\nدقيقة دلوقتي… أحسن من ساعة تفتكر فيها بعدين 😅\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='فيديو موشن نصيحة تنظيم: قبل ما تخرج من القاعة اكتب 3 حاجات (القرار · الجلسة الجاية · المطلوب قبلها)')

def drow(e,t,k,w,last=False):
    bd='' if last else 'border-bottom:2px dashed rgba(27,36,64,.18);'
    return f'<div style="display:grid;grid-template-columns:1.6fr 1fr 1fr;align-items:center;padding:20px 10px;{bd}font-size:34px;font-weight:800"><span>{e} {t}</span><span style="color:#8a6a2c">{k}</span><span>{w}</span></div>'
post('p05_1400','''
<div class="box" style="top:150px"><div class="h1" style="font-size:56px">محتاج مستندات<br>من موكلك؟ <span class="gold">ابعتها قايمة</span> 📋</div></div>
<div class="box paper" style="top:400px;padding:22px 36px">
 <div style="display:grid;grid-template-columns:1.6fr 1fr 1fr;padding:6px 10px 14px;font-size:27px;font-weight:900;color:#5b6477;border-bottom:3px solid #d9b25f"><span>المستند</span><span>أصل ولا صورة؟</span><span>آخر ميعاد</span></div>
 '''+drow('📄','العقد','أصل','الخميس')+drow('🧾','الإيصالات','صورة','الخميس')+drow('📑','الخطابات','صورة','السبت',True)+'''
</div>
<div class="box glass center" style="top:835px;padding:22px 30px;font-size:33px;font-weight:800">رسالة واحدة واضحة… <span class="gold">بدل 10 مكالمات</span> 📞</div>''',pill='تعامل مع الموكلين 🤝')
add(date=D,time='14:00',kind='post',media=['p05_1400.png'],
 text='محتاج مستندات من موكلك؟ ابعتها قايمة 📋\n\nلكل مستند اكتب:\n📄 اسمه بالظبط\n🔖 محتاجه أصل ولا صورة\n📅 آخر ميعاد تستلمه فيه\n\nرسالة واحدة واضحة… بدل 10 مكالمات ومستند ناقص في الآخر 😅\n\nشاركها مع زميل 👇\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: اطلب المستندات في قايمة واضحة (المستند · أصل ولا صورة · آخر ميعاد) بشكل جدول ورقي')

def q2(l,e,t,s):
    return f'<div class="glass center" style="padding:30px 20px"><div style="display:flex;justify-content:center;align-items:center;gap:16px"><div class="num">{l}</div><div style="font-size:66px">{e}</div></div><div style="font-size:38px;font-weight:900;margin-top:14px">{t}</div><div style="font-size:25px;color:var(--mute);margin-top:6px">{s}</div></div>'
post('p05_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:64px">بتكتب مذكراتك <span class="gold">إمتى</span>؟ ✍️</div></div>
<div class="box" style="top:320px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 '''+q2('أ','🌅','الصبح بدري','قبل ما اليوم يبدأ')+q2('ب','☀️','وسط اليوم','في المكتب')+q2('ج','🌙','بالليل','والدنيا هادية')+q2('د','⏰','آخر لحظة','😅 بصراحة')+'''
</div>''',pill='سؤال للمحامين 💬',foot='اكتب الحرف في الكومنتات 👇')
add(date=D,time='19:00',kind='post',media=['p05_1900.png'],
 text='سؤال للمحامين 💬\nبتكتب مذكراتك إمتى؟ ✍️\n\nأ) 🌅 الصبح بدري قبل ما اليوم يبدأ\nب) ☀️ وسط اليوم في المكتب\nج) 🌙 بالليل والدنيا هادية\nد) ⏰ آخر لحظة 😅\n\nاكتب الحرف في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي: بتكتب مذكراتك إمتى؟ (الصبح بدري / وسط اليوم / بالليل / آخر لحظة)')

def fstep(e,t,hl=False):
    st='border:2px solid rgba(217,178,95,.85);background:rgba(217,178,95,.16)' if hl else ''
    return f'<div class="glass" style="padding:30px 36px;display:flex;align-items:center;gap:30px;{st}"><div style="font-size:90px">{e}</div><div style="font-size:50px;font-weight:900;line-height:1.35;text-align:right">{t}</div></div>'
ARR='<div style="font-size:60px;color:var(--gold);line-height:1">⬇</div>'
sflow('s05_1100','''
<div style="font-size:66px;font-weight:900;line-height:1.35">ورق القضية <span class="gold">كتير</span>؟</div>
'''+fstep('📚','أوراق ومستندات القضية')+ARR+fstep('🤖','ملخص بالذكاء الاصطناعي')+ARR+fstep('📂','مربوط بملف القضية',True),gap=26)
add(date=D,time='11:00',kind='story',media=['s05_1100.png'],idea='قصة ميزة: ورق القضية كتير؟ أوراق ← ملخص بالذكاء الاصطناعي ← مربوط بملف القضية (أسهم رأسية)')

video('sv05_1500','''
<div class="sc" data-a="0" data-b="4.2">
 <div style="font-size:160px" data-fx="float" data-at=".1">🎙️</div>
 <div style="font-size:86px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".5">المرافعة الحلوة<br>بتبان في <span class="gold">دقايق</span>…</div>
</div>
<div class="sc" data-a="4" data-b="8.4">
 <div style="font-size:160px" data-fx="pop" data-at=".1">⏳</div>
 <div style="font-size:86px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".5">بس بتتحضّر<br>في <span class="gold">ساعات</span></div>
</div>
'''+END_S.format(a='8.2',line='حضّر كويس…<br><span class="gold">والباقي هييجي</span> 💪'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv05_1500',D=12,preset='d',seed=515,bpm=90,trans='4,8.2',pat=3),media=['sv05_1500.mp4'],idea='قصة فيديو تحفيزية: المرافعة الحلوة بتبان في دقايق… بس بتتحضّر في ساعات')

sflow('s05_2030','''
<div style="font-size:60px;font-weight:900;line-height:1.35">جرّب <span class="gold">ميزان برو</span></div>
<div style="display:flex;justify-content:center">'''+circ('14','يوم مجانًا',sz=520,fs=280)+'''</div>
<div class="glass" style="padding:30px;font-size:44px;font-weight:800;line-height:1.6">وبعدها: شهري <span class="gold">200 ج</span><br>أو سنوي <span class="gold">2000 ج</span></div>''',gap=56)
add(date=D,time='20:30',kind='story',media=['s05_2030.png'],idea='قصة أسعار: دايرة كبيرة «14 يوم مجانًا» + شهري 200 ج / سنوي 2000 ج')

# ======================= SUN 2026-12-06 =======================
D='2026-12-06'
def bad(n,rot):
    return f'<div class="glass center" style="padding:26px 20px;transform:rotate({rot}deg);position:relative"><div style="font-size:80px">📄</div><div class="url" style="font-size:30px;color:#fca5a5;margin-top:6px">{n}</div></div>'
post('p06_1000_1','''
<div class="box center" style="top:160px"><div class="tag" style="font-size:30px">تنظيم الملفات 📁</div>
<div class="h1" style="font-size:72px;margin-top:22px">اسم الملف…<br><span class="gold">نص التنظيم</span></div></div>
<div class="box" style="top:560px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px">'''+bad('final.pdf',-4)+bad('final2.pdf',3)+bad('new (3).pdf',-2)+'''</div>
<div class="box center lead" style="top:880px;font-size:34px">مألوفين؟ 😅 اسحب وشوف الحل</div>''',pill='نصيحة تنظيم 📌',foot='اسحب ←',dots=(1,3))
def part(e,t,s):
    return f'<div class="glass center" style="padding:26px 16px;flex:1"><div style="font-size:66px">{e}</div><div style="font-size:36px;font-weight:900;margin-top:8px">{t}</div><div style="font-size:24px;color:var(--mute);margin-top:4px">{s}</div></div>'
PLUS='<div style="font-size:50px;color:var(--gold);font-weight:900;align-self:center">+</div>'
post('p06_1000_2','''
<div class="box" style="top:160px"><div class="h2" style="font-size:54px">القاعدة: كل ملف اسمه فيه <span class="gold">3 حاجات</span></div></div>
<div class="box" style="top:330px;display:flex;gap:16px">'''+part('📅','التاريخ','سنة-شهر-يوم')+PLUS+part('📄','نوع المستند','مذكرة · عقد · حكم')+PLUS+part('📂','القضية','اسمها أو رقمها')+'''</div>
<div class="box paper" style="top:640px;padding:30px 36px;font-size:36px;font-weight:800;line-height:1.6">مثال ✅<br><span style="color:#8a6a2c"><span style="direction:ltr;unicode-bidi:isolate;font-family:CairoL">2026-12-06</span> · مذكرة دفاع · قضية الإيجار</span></div>''',pill='نصيحة تنظيم 📌',foot='اسحب ←',dots=(2,3))
post('p06_1000_3','''
<div class="box" style="top:160px"><div class="h2" style="font-size:54px">ليه الطريقة دي <span class="gold">بتفرق</span>؟</div></div>
<div class="box col" style="top:300px;gap:22px">
 '''+li('🗓️','التاريخ بالشكل ده بيرتّب الملفات لوحده','لما ترتّبها بالاسم… تطلع بالترتيب الزمني',ts=36)+li('🔎','تلاقي أي ملف من اسمه','من غير ما تفتح 10 ملفات',ts=36)+li('🤝','نفس الطريقة لكل المكتب','وأي زميل يفهم الملف من اسمه',ts=36)+'''
</div>
<div class="box center" style="top:860px;font-size:34px;font-weight:800">ومن النهارده… <span class="gold">وداعًا final2</span> 👋</div>''',pill='نصيحة تنظيم 📌',dots=(3,3),foot='احفظ البوست 🔖')
add(date=D,time='10:00',kind='post',media=['p06_1000_1.png','p06_1000_2.png','p06_1000_3.png'],
 text='final.pdf و final2.pdf و new (3).pdf… مألوفين؟ 😅📁\n\nسمّي ملفاتك بقاعدة ثابتة، كل اسم فيه 3 حاجات:\n📅 التاريخ (سنة-شهر-يوم)\n📄 نوع المستند (مذكرة · عقد · حكم)\n📂 القضية (اسمها أو رقمها)\n\nليه بتفرق؟\n🗓️ لما ترتّب الملفات بالاسم تطلع بالترتيب الزمني لوحدها\n🔎 تلاقي أي ملف من اسمه\n🤝 وكل المكتب يمشي على نفس الطريقة\n\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='كاروسيل 3 صور نصيحة تنظيم: سمّي ملفاتك صح (التاريخ + نوع المستند + القضية) بدل final2')

video('v06_1400','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="drop" data-at=".1">📂</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:78px;margin-top:20px">ملف على<br>مكتبك…</div>
</div>
<div class="sc" data-a="3.4" data-b="7.4">
 <div class="lead" data-fx="rise" data-at=".1" style="font-size:44px">بالنسبالك</div>
 <div class="h1" data-fx="pop" data-at=".5" style="font-size:96px;margin-top:10px">قضية ⚖️</div>
</div>
<div class="sc" data-a="7.2" data-b="12.4">
 <div class="lead" data-fx="rise" data-at=".1" style="font-size:44px">وبالنسبة لصاحبها</div>
 <div class="h1" data-fx="pop" data-at=".5" style="font-size:88px;margin-top:10px"><span class="gold">حياته كلها</span> 🤍</div>
</div>
'''+END_P.format(a='12.2',line='اشتغل عليه… كأنه بتاعك'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v06_1400',D=16,preset='gm',seed=614,bpm=86,trans='3.4,7.2,12.2',pat=0),media=['v06_1400.mp4'],title='ملف على مكتبك | ميزان برو',
 text='ملف على مكتبك… 📂\n\nبالنسبالك: قضية ⚖️\nوبالنسبة لصاحبها: حياته كلها 🤍\n\nاشتغل عليه… كأنه بتاعك.\n\nلو الجملة دي لمستك، شاركها مع زميل 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن جملة تحفيزية: ملف على مكتبك… بالنسبالك قضية، وبالنسبة لصاحبها حياته كلها')

def lockc(e,t):
    return f'<div class="glass center" style="padding:26px 16px"><div style="font-size:64px">{e}</div><div style="font-size:32px;font-weight:900;margin-top:8px;line-height:1.35">{t}</div><div style="font-size:34px;margin-top:6px">🔒</div></div>'
post('p06_1900','''
<div class="glowc" style="width:700px;height:700px;left:190px;top:120px"></div>
<div class="box center" style="top:150px"><div style="font-size:130px;line-height:1">🛡️</div>
<div class="h1" style="font-size:66px;margin-top:10px">أسرار موكلك… <span class="gold">أمانة</span></div>
<div class="lead" style="margin-top:12px">وفي ميزان برو: حماية البيانات وسريتها أولوية</div></div>
<div class="box" style="top:600px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px">'''+lockc('📂','ملفات القضايا')+lockc('📑','الأوراق والمستندات')+lockc('📝','ملخصاتها')+'''</div>''',pill='ميزة 🔒')
add(date=D,time='19:00',kind='post',media=['p06_1900.png'],
 text='أسرار موكلك… أمانة 🛡️\n\nملفات القضايا، الأوراق والمستندات، وملخصاتها…\nكلها حاجات موكلك ائتمنك عليها 🤝\n\nعلشان كده في ميزان برو: حماية البيانات وسريتها أولوية 🔒\n\nجرّبه 14 يوم مجانًا 👈 mezan.pro'+TAGS,
 idea='ميزة: أسرار موكلك أمانة — حماية البيانات وسريتها أولوية في ميزان برو (درع + 3 كروت بقفل)')

def pline(n):
    return f'<div class="glass" style="padding:34px 40px;display:flex;align-items:center;gap:30px"><div class="num" style="width:90px;height:90px;font-size:50px">{n}</div><div style="flex:1;border-bottom:4px dashed rgba(217,178,95,.45);height:50px"></div></div>'
sflow('s06_1100','''
<div style="font-size:120px">☀️</div>
<div style="font-size:64px;font-weight:900;line-height:1.4">أول الأسبوع…<br>اكتب <span class="gold">3 أولويات</span> بس</div>
'''+pline(1)+pline(2)+pline(3)+'''
<div style="font-size:46px;font-weight:800;color:var(--mute)">مش 20… <span class="gold">3</span> 😉</div>''',gap=36)
add(date=D,time='11:00',kind='story',media=['s06_1100.png'],idea='قصة تنظيم: أول الأسبوع اكتب 3 أولويات بس (3 سطور فاضية مرقّمة)')

video('sv06_1500','''
<div class="sc" data-a="0" data-b="5.4">
 <div style="font-size:84px;font-weight:900;line-height:1.35" data-fx="rise" data-at=".1">ورق القضية <span class="gold">فين</span>؟ 🤔</div>
 <div class="col" style="gap:26px;width:860px;margin-top:50px">
  '''+li('🎒','في الشنطة؟',at='.7',ts=52)+li('🗄️','في المكتب؟',at='1.3',ts=52)+li('📱','على الموبايل؟',at='1.9',ts=52)+'''
 </div>
</div>
<div class="sc" data-a="5.2" data-b="9.4">
 <div style="font-size:160px" data-fx="pop" data-at=".1">📂</div>
 <div style="font-size:76px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">في ميزان برو:<br><span class="gold">ملف لكل قضية</span><br>وملخص أوراقها جواه</div>
</div>
'''+END_S.format(a='9.2',line='كل حاجة<br><span class="gold">في مكانها</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv06_1500',D=12,preset='e',seed=615,bpm=112,trans='5.2,9.2',pat=1),media=['sv06_1500.mp4'],idea='قصة فيديو مشكلة وحل: ورق القضية فين؟ (الشنطة / المكتب / الموبايل) ← ملف لكل قضية وملخص أوراقها جواه')

sflow('s06_2030','''
<div style="font-size:64px;font-weight:900;line-height:1.4">قبل الجلسة…<br>تشرب <span class="gold">إيه</span>؟</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:30px">
 <div class="glass center" style="padding:60px 20px"><div style="font-size:170px">☕</div><div style="font-size:60px;font-weight:900;margin-top:20px">قهوة</div></div>
 <div class="glass center" style="padding:60px 20px"><div style="font-size:170px">🍵</div><div style="font-size:60px;font-weight:900;margin-top:20px">شاي</div></div>
</div>
<div style="font-size:48px;font-weight:800;color:var(--gold2)">ابعتلنا اختيارك 📩</div>''',gap=56)
add(date=D,time='20:30',kind='story',media=['s06_2030.png'],idea='قصة تفاعلية خفيفة: قبل الجلسة تشرب إيه؟ قهوة ولا شاي')

# ======================= MON 2026-12-07 =======================
D='2026-12-07'
video('v07_1000','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="drop" data-at=".1">📄</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:78px;margin-top:20px">مذكرتك <span class="gold">جاهزة</span>؟</div>
</div>
<div class="sc" data-a="3.4" data-b="8">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:34px">نصيحة ذكاء اصطناعي 🤖</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:26px">خلّيه يلعب دور <span class="gold">الخصم</span> ⚔️</div>
 <div class="glass" data-fx="rise" data-at="1" style="padding:26px 34px;margin-top:30px;font-size:40px;font-weight:800;line-height:1.5">«لو انت محامي الطرف التاني…<br>هترد على النقطة دي بإيه؟»</div>
</div>
<div class="sc" data-a="7.8" data-b="12.4">
 <div class="col" style="gap:22px;width:860px">
  '''+li('🔒','من غير أسماء أو بيانات شخصية',at='.2',ts=40)+li('✅','قيّم كل رد بنفسك',at='.7',ts=40)+li('💪','وقوّي دفاعك في النقط دي',at='1.2',ts=40)+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='اتمرّن على الرد… قبل الجلسة'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v07_1000',D=16,preset='bm',seed=710,bpm=106,trans='3.4,7.8,12.2',pat=3),media=['v07_1000.mp4'],title='خلّيه يلعب دور الخصم | ميزان برو',
 text='مذكرتك جاهزة؟ خلّي الذكاء الاصطناعي يلعب دور الخصم ⚔️🤖\n\nاسأله: «لو انت محامي الطرف التاني… هترد على النقطة دي بإيه؟»\n\n🔒 من غير أسماء أو بيانات شخصية\n✅ قيّم كل رد بنفسك… هو مساعد، والقرار ليك\n💪 وقوّي دفاعك في النقط دي\n\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='فيديو موشن نصيحة ذكاء اصطناعي بأمان: خلّيه يلعب دور الخصم علشان تتمرّن على الرد (من غير بيانات شخصية)')

def rule(e,t,d):
    return f'<div class="glass" style="padding:14px 28px;display:flex;align-items:center;gap:22px;border-radius:22px"><div style="font-size:46px;line-height:1">{e}</div><div style="font-size:33px;font-weight:900;line-height:1.35">{t}</div></div>'
post('p07_1400','''
<div class="box" style="top:145px"><div class="h1" style="font-size:58px">ميعاد <span class="gold">المسافة</span> 🛣️</div>
<div class="lead" style="font-size:30px;margin-top:6px">لما القانون يحدد ميعاد للحضور أو لمباشرة إجراء</div></div>
<div class="box" style="top:325px;display:flex;gap:28px;align-items:center">
 '''+circ('1','يوم',sz=250,fs=130)+'''
 <div style="font-size:44px;font-weight:900;line-height:1.5">بيتزاد على الميعاد<br>لكل <span class="gold">50 كيلو متر</span><br><span style="font-size:28px;color:var(--mute);font-weight:700">بين المكان اللي هتنتقل منه واللي هتنتقل له</span></div>
</div>
<div class="box col" style="top:600px;gap:12px">
 '''+rule('➕','الكسر اللي يزيد عن 30 كم = يوم زيادة','')+rule('🔝','ميعاد المسافة ميزيدش عن 4 أيام','')+rule('🗺️','ولمن موطنه في مناطق الحدود: 15 يوم','')+'''
</div>
<div class="box" style="top:880px;font-size:26px;color:var(--mute)">📖 المادة 16 من قانون المرافعات المدنية والتجارية</div>''',pill='معلومة إجرائية ⚖️')
add(date=D,time='14:00',kind='post',media=['p07_1400.png'],
 text='معلومة إجرائية ⚖️ ميعاد المسافة 🛣️\n\nطبقًا للمادة 16 من قانون المرافعات المدنية والتجارية:\nلو الميعاد محدد في القانون للحضور أو لمباشرة إجراء، بيتزاد عليه يوم لكل 50 كيلو متر بين المكان اللي لازم الانتقال منه والمكان اللي لازم الانتقال له.\n➕ والكسر اللي يزيد عن 30 كيلو متر بيتزاد له يوم\n🔝 وميعاد المسافة ميزيدش عن 4 أيام\n🗺️ ولمن موطنه في مناطق الحدود: ميعاد المسافة 15 يوم\n\n📌 احسب المواعيد بدقة وسجّلها في ملف القضية.\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='معلومة إجرائية: ميعاد المسافة — يوم لكل 50 كم، والكسر فوق 30 كم يوم، وبحد أقصى 4 أيام، و15 يوم لمناطق الحدود (م.16 مرافعات)')

def tstep(n,e,t,d):
    return f'<div class="glass center" style="padding:30px 16px;position:relative;flex:1"><div class="num" style="position:absolute;top:-28px;right:50%;transform:translateX(50%)">{n}</div><div style="font-size:72px;margin-top:16px">{e}</div><div style="font-size:34px;font-weight:900;margin-top:10px;line-height:1.35">{t}</div><div style="font-size:24px;color:var(--mute);margin-top:8px;line-height:1.5">{d}</div></div>'
post('p07_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:60px">موكل جديد قدامك؟<br><span class="gold">اسمع الأول</span> 👂</div>
<div class="lead" style="margin-top:12px">ابدأ بجملة واحدة: «احكيلي من الأول»</div></div>
<div class="box" style="top:500px;display:flex;gap:22px">
 '''+tstep(1,'👂','اسمع','من غير مقاطعة')+tstep(2,'❓','اسأل','عن التفاصيل اللي ناقصة')+tstep(3,'📝','لخّص','وأكّد معاه اللي فهمته')+'''
</div>
<div class="box glass center" style="top:845px;padding:20px 30px;font-size:31px;font-weight:800">الموكل اللي <span class="gold">اتسمع</span>… بيحكي تفاصيل أكتر 🤝</div>''',pill='تعامل مع الموكلين 🤝')
add(date=D,time='19:00',kind='post',media=['p07_1900.png'],
 text='موكل جديد قدامك؟ اسمع الأول 👂\n\nابدأ بجملة واحدة: «احكيلي من الأول»\n1️⃣ اسمع من غير مقاطعة\n2️⃣ اسأل عن التفاصيل اللي ناقصة\n3️⃣ لخّص اللي فهمته وأكّده معاه\n\nالموكل اللي اتسمع… بيحكي تفاصيل أكتر، وبيثق أكتر 🤝\n\nشاركها مع زميل 👇\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: «احكيلي من الأول» — اسمع ثم اسأل ثم لخّص (3 خطوات)')

sflow('s07_1100','''
<div style="font-size:62px;font-weight:900;line-height:1.4">اسأل موكلك من أول يوم:<br><span class="gold">«تحب نتواصل إزاي؟»</span></div>
<div class="col" style="gap:26px">
 '''+opt('📞','مكالمة','')+opt('💬','رسالة','')+opt('🤝','مقابلة','')+'''
</div>
<div style="font-size:46px;font-weight:800;line-height:1.5">سؤال صغير… <span class="gold">وتواصل أريح</span> 😌</div>''',gap=50)
add(date=D,time='11:00',kind='story',media=['s07_1100.png'],idea='قصة تعامل مع الموكلين: اسأل موكلك من أول يوم «تحب نتواصل إزاي؟» (مكالمة / رسالة / مقابلة)')

video('sv07_1500','''
<div class="sc" data-a="0" data-b="4">
 <div style="font-size:160px" data-fx="float" data-at=".1">🌊</div>
 <div style="font-size:90px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".5">المحامي<br><span class="gold">الهادي</span>…</div>
</div>
<div class="sc" data-a="3.8" data-b="8.4">
 <div style="font-size:88px;font-weight:900;line-height:1.5" data-fx="rise" data-at=".1">بيسمع <span class="gold">أكتر</span> 👂</div>
 <div style="font-size:88px;font-weight:900;line-height:1.5;margin-top:20px" data-fx="rise" data-at=".8">وبيرد <span class="gold">أدق</span> 🎯</div>
</div>
'''+END_S.format(a='8.2',line='خليك هادي…<br><span class="gold">وجاهز</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv07_1500',D=12,preset='am2',seed=715,bpm=80,trans='3.8,8.2',pat=2),media=['sv07_1500.mp4'],idea='قصة فيديو تحفيزية: المحامي الهادي بيسمع أكتر وبيرد أدق')

sflow('s07_2030','''
<div style="font-size:60px;font-weight:900;line-height:1.4">مكتبك على نظام<br><span class="gold">متكامل</span> بـ</div>
<div><span class="gold" style="font-family:CairoL;font-weight:700;font-size:260px;line-height:1">200</span><div style="font-size:64px;font-weight:900;margin-top:-10px">جنيه في الشهر</div></div>
<div class="glass" style="padding:30px;font-size:44px;font-weight:800;line-height:1.6">أو سنوي <span class="gold">2000 ج</span><br><span style="font-size:40px;color:var(--mute)">وابدأ بـ 14 يوم مجانًا 🎁</span></div>''',gap=50)
add(date=D,time='20:30',kind='story',media=['s07_2030.png'],idea='قصة أسعار: رقم كبير 200 ج في الشهر + سنوي 2000 ج + 14 يوم مجانًا')

# ======================= TUE 2026-12-08 =======================
D='2026-12-08'
post('p08_1000','''
<div class="box" style="top:150px"><div class="h1" style="font-size:56px">إنت في الجلسة…<br>والمكتب بيتصل 📞</div></div>
<div class="box" style="top:370px;display:flex;justify-content:flex-start">
 <div class="glass" style="padding:24px 30px;border-radius:28px 28px 28px 6px;max-width:700px;background:rgba(255,255,255,.1)"><div style="font-size:24px;color:var(--mute)">📱 مكالمة فايتة · المكتب</div><div style="font-size:40px;font-weight:900;margin-top:6px">«ملف القضية فين؟» 😰</div></div>
</div>
<div class="box glass" style="top:600px;padding:30px 34px;border:2px solid rgba(217,178,95,.7)">
 <div style="font-size:28px;font-weight:900;color:var(--gold2)">الحل ✅</div>
 <div style="font-size:40px;font-weight:900;margin-top:8px;line-height:1.4">كل قضية ليها <span class="gold">ملف واضح</span><br>على نظام واحد لمكتبك</div>
 <div style="font-size:26px;color:var(--mute);margin-top:8px">وملخص أوراقها بالذكاء الاصطناعي مربوط بيه</div>
</div>''',pill='مشكلة وحل 💡')
add(date=D,time='10:00',kind='post',media=['p08_1000.png'],
 text='إنت في الجلسة… والمكتب بيتصل: «ملف القضية فين؟» 📞😰\n\nالحل ✅\nكل قضية ليها ملف واضح على نظام واحد لمكتبك،\nوملخص أوراقها بالذكاء الاصطناعي مربوط بيه 📂🤖\n\nده ميزان برو: نظام إدارة متكامل لمكاتب المحاماة.\nجرّبه 14 يوم مجانًا 👈 mezan.pro'+TAGS,
 idea='مشكلة وحل: إنت في الجلسة والمكتب بيتصل «ملف القضية فين؟» ← ملف واضح لكل قضية على نظام واحد (شكل إشعار مكالمة)')

def side(c,ttl,items,at):
    its=''.join(f'<div style="font-size:34px;font-weight:800;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.1)">{x}</div>' for x in items)
    return f'<div class="glass" data-fx="rise" data-at="{at}" style="flex:1;padding:30px 28px;text-align:right"><div style="font-size:40px;font-weight:900;color:{c};margin-bottom:10px">{ttl}</div>{its}</div>'
video('v08_1400','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:130px" data-fx="drop" data-at=".1">🏢 🏢</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:78px;margin-top:20px">مكتبين…<br>و<span class="gold">نفس اليوم</span></div>
</div>
<div class="sc" data-a="3.4" data-b="12.4">
 <div class="row" style="gap:26px;width:940px;align-items:stretch">
  '''+side('#fca5a5','📚 بالورق',['🗄️ دوسيهات متكومة','📝 ملاحظات متفرقة','⏳ تدوير طويل'],'.2')+side('#86efac','💻 مع ميزان برو',['📂 ملف لكل قضية','🤖 ملخص أوراقها','🔒 سرية البيانات أولوية'],'2.2')+'''
 </div>
 <div class="h2" data-fx="rise" data-at="4.6" style="margin-top:44px;font-size:56px">إنت في <span class="gold">أنهي مكتب</span>؟ 🤔</div>
</div>
'''+END_P.format(a='12.2',line='جرّب 14 يوم مجانًا'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v08_1400',D=16,preset='cm',seed=814,bpm=116,trans='3.4,12.2',pat=4),media=['v08_1400.mp4'],title='مكتبين ونفس اليوم | ميزان برو',
 text='مكتبين… ونفس اليوم 🏢🏢\n\n📚 بالورق:\n🗄️ دوسيهات متكومة\n📝 ملاحظات متفرقة\n⏳ تدوير طويل\n\n💻 مع ميزان برو:\n📂 ملف لكل قضية\n🤖 ملخص أوراقها بالذكاء الاصطناعي\n🔒 وحماية البيانات وسريتها أولوية\n\nإنت في أنهي مكتب؟ 🤔\nجرّب 14 يوم مجانًا 👈 mezan.pro'+TAGS,
 idea='فيديو موشن قبل/بعد: مكتبين ونفس اليوم — بالورق ضد مع ميزان برو (عمودين جنب بعض)')

def ring(l,e,t):
    return f'<div class="center"><div style="width:220px;height:220px;margin:0 auto;border-radius:50%;border:5px solid rgba(217,178,95,.6);display:grid;place-items:center;background:radial-gradient(circle,rgba(217,178,95,.14),transparent 70%);position:relative"><div style="font-size:96px">{e}</div><div class="num" style="position:absolute;top:-6px;right:-6px">{l}</div></div><div style="font-size:34px;font-weight:900;margin-top:16px">{t}</div></div>'
post('p08_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:58px">إيه <span class="gold">أصعب</span> جزء<br>في القضية بالنسبالك؟</div></div>
<div class="box" style="top:420px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px">
 '''+ring('أ','📚','قراءة الملف')+ring('ب','✍️','كتابة المذكرة')+ring('ج','📅','متابعة المواعيد')+ring('د','📞','التواصل مع الموكل')+'''
</div>''',pill='سؤال للمحامين 💬',foot='اكتب الحرف في الكومنتات 👇')
add(date=D,time='19:00',kind='post',media=['p08_1900.png'],
 text='سؤال للمحامين 💬\nإيه أصعب جزء في القضية بالنسبالك؟\n\nأ) 📚 قراءة الملف\nب) ✍️ كتابة المذكرة\nج) 📅 متابعة المواعيد\nد) 📞 التواصل مع الموكل\n\nاكتب الحرف في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي: إيه أصعب جزء في القضية؟ (قراءة الملف / كتابة المذكرة / متابعة المواعيد / التواصل مع الموكل)')

def bub(t,me=False):
    st='background:linear-gradient(160deg,var(--gold2),var(--gold));color:var(--navy);border-radius:36px 36px 8px 36px;align-self:flex-start' if me else 'background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.15);border-radius:36px 36px 36px 8px;align-self:flex-end'
    return f'<div style="padding:28px 36px;font-size:42px;font-weight:800;line-height:1.5;text-align:right;max-width:860px;{st}">{t}</div>'
sflow('s08_1100','''
<div class="tag" style="font-size:36px;align-self:center">ذكاء اصطناعي بأمان 🤖</div>
<div style="font-size:60px;font-weight:900;line-height:1.4">اطلب <span class="gold">صيغتين</span>…<br>واختار انت</div>
<div style="display:flex;flex-direction:column;gap:24px">
 '''+bub('اكتبلي رسالة لموكل بميعاد الجلسة الجاية… في صيغتين',True)+bub('✉️ صيغة 1: رسمية<br>✉️ صيغة 2: بسيطة')+'''
</div>
<div style="font-size:46px;font-weight:800;line-height:1.5">اختار وعدّل ✅<br><span style="color:var(--mute);font-size:40px">ومن غير بيانات شخصية 🔒</span></div>''',gap=44)
add(date=D,time='11:00',kind='story',media=['s08_1100.png'],idea='قصة ذكاء اصطناعي بأمان: اطلب صيغتين للرسالة واختار وعدّل انت (شكل محادثة)')

video('sv08_1500','''
<div class="sc" data-a="0" data-b="4.2">
 <div style="font-size:160px" data-fx="pop" data-at=".1">💬</div>
 <div style="font-size:84px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".5">موكلك بعت رسالة…<br>ومش <span class="gold">فاضي</span>؟</div>
</div>
<div class="sc" data-a="4" data-b="8.6">
 <div style="font-size:52px;font-weight:800;color:var(--mute)" data-fx="rise" data-at=".1">رد بجملة واحدة:</div>
 <div class="glass" data-fx="pop" data-at=".6" style="padding:44px 46px;margin-top:34px;font-size:64px;font-weight:900;line-height:1.5">«وصلتني ✅<br>وهرد عليك<br><span class="gold">بالتفصيل بكرة</span>»</div>
</div>
'''+END_S.format(a='8.4',line='رد قصير…<br><span class="gold">أحسن من سكوت طويل</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv08_1500',D=12,preset='f',seed=815,bpm=98,trans='4,8.4',pat=0),media=['sv08_1500.mp4'],idea='قصة فيديو تعامل مع الموكلين: مش فاضي ترد؟ «وصلتني وهرد عليك بالتفصيل بكرة» — رد قصير أحسن من سكوت طويل')

sflow('s08_2030','''
<div style="font-size:120px">🌙</div>
<div style="font-size:64px;font-weight:900;line-height:1.4">قبل ما تقفل يومك…</div>
<div style="align-self:center;width:720px;padding:50px 44px;background:linear-gradient(160deg,#f3d998,#d9b25f);color:var(--navy);border-radius:10px;transform:rotate(-3deg);box-shadow:0 30px 60px rgba(0,0,0,.4);text-align:right">
 <div style="font-size:38px;font-weight:900;opacity:.75">📌 بكرة أول حاجة:</div>
 <div style="height:4px;background:rgba(11,22,48,.25);margin:46px 0 40px"></div>
 <div style="height:4px;background:rgba(11,22,48,.25)"></div>
</div>
<div style="font-size:50px;font-weight:900;line-height:1.5">اكتب <span class="gold">أول مهمة</span><br>وابدأ بيها الصبح ☀️</div>''',gap=46)
add(date=D,time='20:30',kind='story',media=['s08_2030.png'],idea='قصة تنظيم: قبل ما تقفل يومك اكتب أول مهمة لبكرة (ورقة لاصقة دهبي)')

json.dump(M,open('mw7a.json','w'),ensure_ascii=False,indent=1);print(len(M))
