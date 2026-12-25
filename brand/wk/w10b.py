from w4c import *

def bar3(e,t):
    return f'<div class="glass" style="padding:32px 40px;display:flex;align-items:center;gap:30px"><div style="font-size:72px">{e}</div><div style="font-size:52px;font-weight:900">{t}</div></div>'
FW=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;font-size:{s}px;opacity:{o}">{e}</div>' for x,y,s,o,e in [(80,170,60,.6,'✨'),(930,200,54,.6,'🎆'),(120,620,44,.45,'✨'),(940,640,50,.5,'✨'),(500,120,36,.4,'⭐')])

# ======================= TUE 2026-12-29 =======================
D='2026-12-29'
video('v29_1000','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:130px" data-fx="drop" data-at=".1">🪞</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:70px;margin-top:20px">اسأل نفسك<br><span class="gold">3 أسئلة</span> عن مكتبك 👇</div>
</div>
<div class="sc" data-a="3.2" data-b="5.8">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">1</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:58px">لو احتجت ورقة<br>من قضية قديمة…<br><span class="gold">هتلاقيها بسهولة؟</span></div>
</div>
<div class="sc" data-a="5.6" data-b="8.2">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">2</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:58px">لو ملف تقيل وصلك…<br><span class="gold">تعرف فيه إيه</span><br>من غير ما تقرا كل ورقة؟</div>
</div>
<div class="sc" data-a="8" data-b="10.6">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">3</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:58px">بيانات موكلينك…<br><span class="gold">في مكان آمن؟</span></div>
</div>
<div class="sc" data-a="10.4" data-b="13.4">
 <div class="lead" data-fx="rise" data-at=".1" style="font-size:42px">لو فيه «لأ» واحدة… ميزان برو ⚖️</div>
 <div class="col" style="gap:18px;width:880px;margin-top:26px">
  '''+li('🗂️','نظام إدارة متكامل لمكتبك',at='.4',ts=38,pad='20px 30px')+li('🤖','تلخيص الأوراق بالذكاء الاصطناعي',at='.8',ts=38,pad='20px 30px')+li('🔒','وحماية البيانات وسريتها أولوية',at='1.2',ts=38,pad='20px 30px')+'''
 </div>
</div>
'''+END_P.format(a='13.2',line='جرّبه 14 يوم مجانًا'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v29_1000',D=16,preset='c',seed=2910,bpm=114,trans='3.2,5.6,8,10.4,13.2',pat=2),media=['v29_1000.mp4'],title='3 أسئلة اسألها لنفسك عن مكتبك | ميزان برو',
 text='اسأل نفسك 3 أسئلة عن مكتبك 🪞\n\n1️⃣ لو احتجت ورقة من قضية قديمة… هتلاقيها بسهولة؟\n2️⃣ لو ملف تقيل وصلك… تعرف فيه إيه من غير ما تقرا كل ورقة؟\n3️⃣ بيانات موكلينك… في مكان آمن؟\n\nلو فيه «لأ» واحدة… ميزان برو ⚖️\n🗂️ نظام إدارة متكامل لمكتبك\n🤖 تلخيص أوراق ومستندات القضايا بالذكاء الاصطناعي، والملخص مربوط بملف القضية\n🔒 وحماية البيانات وسريتها أولوية\n\nجرّبه 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن ميزة: اسأل نفسك 3 أسئلة عن مكتبك (هتلاقي الورقة؟ تعرف الملف فيه إيه؟ البيانات في أمان؟) ← ميزان برو')

def no(e,t,d):
    return f'''<div class="glass" style="padding:24px 30px;display:flex;align-items:center;gap:24px">
 <div style="flex:none;width:96px;height:96px;border-radius:50%;display:grid;place-items:center;font-size:38px;font-weight:900;color:#fca5a5;border:3px solid rgba(252,165,165,.6);background:rgba(252,165,165,.08)">لأ</div>
 <div><div style="font-size:35px;font-weight:900;line-height:1.35">{e} {t}</div><div style="font-size:26px;color:var(--mute);margin-top:4px;line-height:1.5">{d}</div></div></div>'''
post('p29_1400','''
<div class="box" style="top:140px"><div class="h1" style="font-size:56px">إمتى تقول لموكلك<br>«<span class="gold">لأ</span>»… بهدوء؟ 🤝</div></div>
<div class="box col" style="top:370px;gap:22px">
 '''+no('📜','لو طلب حاجة مخالفة للقانون','«ده مش هينفع… بس خلّينا نشوف البديل الصح»')+no('🎯','لو عايز وعد بنتيجة','«أوعدك بشغلي… والحكم للمحكمة»')+no('🌙','لو بيتصل في أي وقت','«هرد عليك بكرة الصبح أول حاجة»')+'''
</div>''',pill='مع الموكلين 🤝',foot='الحدود الواضحة بتحمي الثقة')
add(date=D,time='14:00',kind='post',media=['p29_1400.png'],
 text='إمتى تقول لموكلك «لأ»… بهدوء؟ 🤝\n\n📜 لو طلب حاجة مخالفة للقانون:\n«ده مش هينفع… بس خلّينا نشوف البديل الصح»\n\n🎯 لو عايز وعد بنتيجة:\n«أوعدك بشغلي… والحكم للمحكمة»\n\n🌙 لو بيتصل في أي وقت:\n«هرد عليك بكرة الصبح أول حاجة»\n\nالحدود الواضحة بتحمي الثقة… مش بتهدّها 💪\nإنت بتقول «لأ» في أنهي موقف كمان؟ 👇\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: إمتى تقول لموكلك «لأ» بهدوء (طلب مخالف · وعد بنتيجة · اتصال في أي وقت) + جملة بديلة')

def bub(l,t,c):
    return f'<div style="display:flex;align-items:center;gap:18px"><div class="num" style="width:62px;height:62px;font-size:34px">{l}</div><div style="flex:1;padding:22px 30px;border-radius:28px 28px 28px 8px;background:{c};font-size:38px;font-weight:900;color:#1b2440;box-shadow:0 14px 34px rgba(0,0,0,.3)">{t}</div></div>'
post('p29_1900','''
<div class="box center" style="top:140px"><div style="font-size:90px;line-height:1">🗣️</div><div class="h1" style="font-size:52px;margin-top:10px">إيه أكتر جملة<br>بتقولها <span class="gold">في يومك</span>؟ 😄</div></div>
<div class="box col" style="top:450px;gap:22px">
 '''+bub('أ','«حاضر يا فندم»','#f4f1e8')+bub('ب','«الجلسة اتأجلت»','#f3d998')+bub('ج','«ابعتلي صورة الورقة»','#f4f1e8')+bub('د','«خمس دقايق وأكون عندك»','#f3d998')+'''
</div>''',pill='سؤال خفيف 😄',foot='اكتب الحرف… أو جملتك إنت 👇')
add(date=D,time='19:00',kind='post',media=['p29_1900.png'],
 text='سؤال خفيف 😄\nإيه أكتر جملة بتقولها في يومك؟ 🗣️\n\nأ) «حاضر يا فندم»\nب) «الجلسة اتأجلت»\nج) «ابعتلي صورة الورقة»\nد) «خمس دقايق وأكون عندك»\n\nاكتب الحرف… أو اكتب جملتك إنت 👇\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي خفيف بفقاعات كلام: أكتر جملة بتقولها في يومك؟ (حاضر يا فندم / الجلسة اتأجلت / ابعتلي صورة الورقة / خمس دقايق وأكون عندك)')

sflow('s29_1100','''
<div style="font-size:66px;font-weight:900;line-height:1.4">جنب قايمة المهام…<br>اكتب قايمة <span class="gold">«مش هعمل»</span> 🚫</div>
<div class="paper" style="padding:40px 50px;text-align:right;transform:rotate(1.5deg)">
 <div style="font-size:50px;font-weight:900;color:#1b2440;line-height:1.9">✗ مش هفتح الجروبات كل شوية<br>✗ مش همسك 3 ملفات مع بعض<br>✗ مش هأجّل الرد على موكل</div>
</div>
<div style="font-size:46px;font-weight:700;color:#c9d4ea">اللي بتشيله… بيوفّر وقت ✨</div>''',gap=50)
add(date=D,time='11:00',kind='story',media=['s29_1100.png'],idea='قصة تنظيم: اكتب قايمة «مش هعمل» جنب قايمة المهام (الجروبات · 3 ملفات مع بعض · تأجيل الرد)')

video('sv29_1500','''
<div class="sc" data-a="0" data-b="4.2">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🔁</div>
 <div style="font-size:74px;font-weight:900;line-height:1.45;margin-top:30px" data-fx="rise" data-at=".5">الجلسة اتأجلت<br>للمرة <span class="gold">الخامسة</span>…<br>رد فعلك؟ 😅</div>
</div>
<div class="sc" data-a="4" data-b="9.6">
 <div class="col" style="gap:26px;width:900px">
  '''+opt('أ','😊 ابتسامة وخلاص',at='.1')+opt('ب','😮‍💨 نفس عميق',at='.6')+opt('ج','☕ قهوة تانية',at='1.1')+opt('د','📝 أكتب الميعاد وأكمّل',at='1.6')+'''
 </div>
</div>
'''+END_S.format(a='9.4',line='ردّ علينا بالحرف 👇'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv29_1500',D=12,preset='f',seed=2915,bpm=126,trans='4,9.4',pat=0),media=['sv29_1500.mp4'],idea='قصة فيديو تفاعلية: الجلسة اتأجلت للمرة الخامسة… رد فعلك؟ (ابتسامة / نفس عميق / قهوة تانية / أكتب الميعاد وأكمّل)')

story('s29_2030','''
<div class="center" style="position:absolute;top:380px;left:60px;right:60px"><div style="font-size:70px;font-weight:900;line-height:1.4">مفتاح البداية 🔑</div></div>
<div style="position:absolute;top:560px;left:240px;width:600px;height:600px;border-radius:50%;border:6px dashed rgba(217,178,95,.6);display:grid;place-items:center;background:radial-gradient(circle,rgba(217,178,95,.22),transparent 70%)">
 <div class="center"><div class="gold" style="font-size:230px;font-weight:900;line-height:1;font-family:CairoL">14</div><div style="font-size:64px;font-weight:900">يوم مجانًا</div></div>
</div>
<div class="center" style="position:absolute;top:1230px;left:60px;right:60px">
 <div style="font-size:46px;font-weight:800;line-height:1.6;color:#c9d4ea">وبعدها اختار:</div>
 <div style="font-size:56px;font-weight:900;margin-top:10px">شهري <span class="gold">200 ج</span> · سنوي <span class="gold">2000 ج</span></div>
</div>
<div class="url center" style="position:absolute;top:1570px;left:0;right:0;font-size:62px;color:var(--gold2)">mezan.pro</div>''')
add(date=D,time='20:30',kind='story',media=['s29_2030.png'],idea='قصة أسعار: «مفتاح البداية» دايرة 14 يوم مجانًا + شهري 200 ج · سنوي 2000 ج')

# ======================= WED 2026-12-30 =======================
D='2026-12-30'
video('v30_1000','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:130px" data-fx="drop" data-at=".1">💬🗑️</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:66px;margin-top:20px">تفاصيل مهمة في القضية<br>كانت في <span class="gold">شات</span>…<br>والشات اتمسح 😱</div>
</div>
<div class="sc" data-a="3.2" data-b="6.8">
 <div class="h2" data-fx="rise" data-at=".1" style="font-size:58px;line-height:1.5">الشات مش <span class="gold">أرشيف</span> 🙅</div>
 <div class="lead" data-fx="rise" data-at=".6" style="font-size:42px;margin-top:20px">أي معلومة مهمة توصلك من موكل…</div>
</div>
<div class="sc" data-a="6.6" data-b="10.8">
 <div class="col" style="gap:20px;width:880px">
  '''+li('📝','اكتب المهم منها في سطرين',at='.2',ts=42)+li('📂','وحطّه في ملف القضية على النظام',at='.8',ts=42)+li('📄','والمستندات نفسها تترفع في ملفها',at='1.4',ts=42)+'''
 </div>
</div>
<div class="sc" data-a="10.6" data-b="13.4">
 <div style="font-size:130px" data-fx="pop" data-at=".1">😌</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:66px;margin-top:20px">الموبايل يتغيّر…<br><span class="gold">وملف القضية فاكر</span></div>
</div>
'''+END_P.format(a='13.2',line='كل قضية ليها ملف على ميزان برو'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v30_1000',D=16,preset='eb',seed=3010,bpm=104,trans='3.2,6.6,10.6,13.2',pat=0),media=['v30_1000.mp4'],title='الشات مش أرشيف | ميزان برو',
 text='تفاصيل مهمة في القضية كانت في شات… والشات اتمسح 😱\n\nالشات مش أرشيف 🙅\nأي معلومة مهمة توصلك من موكل:\n📝 اكتب المهم منها في سطرين\n📂 وحطّه في ملف القضية على النظام\n📄 والمستندات نفسها تترفع في ملفها\n\nالموبايل يتغيّر… وملف القضية فاكر 😌\nمع ميزان برو كل قضية ليها ملف 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن مشكلة وحلها: تفاصيل القضية كانت في شات واتمسح ← الشات مش أرشيف، المهم يتكتب في ملف القضية')

def rq2(items):
    return '<div class="box col" style="top:170px;gap:40px">'+''.join(f'''<div class="glass" style="padding:44px 40px;display:flex;align-items:center;gap:34px">
 <div class="num" style="width:96px;height:96px;font-size:52px">{n}</div><div style="font-size:90px;line-height:1">{e}</div>
 <div class="h2" style="font-size:50px;line-height:1.45">{q}</div></div>''' for n,e,q in items)+'</div>'
post('p30_1400_1','''
<div class="glowc" style="width:800px;height:800px;left:140px;top:180px"></div>
<div class="center" style="position:absolute;top:200px;left:60px;right:60px">
 <div style="display:inline-flex;align-items:center;gap:30px;direction:ltr;font-family:CairoL;font-weight:700;font-size:130px"><span style="opacity:.4">2026</span><span style="font-size:80px;color:var(--gold)">→</span><span class="gold">2027</span></div>
 <div class="h1" style="font-size:66px;margin-top:40px">قبل ما السنة تخلص…<br><span class="gold">4 أسئلة</span> لنفسك</div>
 <div class="lead" style="margin-top:16px;font-size:34px">خد 10 دقايق وجاوبهم بصراحة 👇</div>
</div>''',pill='مراجعة السنة 📝',foot='اسحب ←',dots=(1,3))
post('p30_1400_2',rq2([('1','📚','أكتر قضية<br><span class="gold">اتعلمت منها</span> السنة دي؟'),('2','🚫','عادة في شغلك<br>عايز <span class="gold">تبطّلها</span>؟')]),pill='مراجعة السنة 📝',foot='اسحب ←',dots=(2,3))
post('p30_1400_3',rq2([('3','🎯','مهارة عايز<br><span class="gold">تتعلمها</span> في 2027؟'),('4','🗂️','حاجة واحدة هتغيّرها<br>في <span class="gold">تنظيم مكتبك</span>؟')]),pill='مراجعة السنة 📝',dots=(3,3),foot='شاركنا إجابتك 👇')
add(date=D,time='14:00',kind='post',media=['p30_1400_1.png','p30_1400_2.png','p30_1400_3.png'],
 text='قبل ما السنة تخلص… 4 أسئلة لنفسك 📝\nخد 10 دقايق وجاوبهم بصراحة:\n\n1️⃣ 📚 أكتر قضية اتعلمت منها السنة دي؟\n2️⃣ 🚫 عادة في شغلك عايز تبطّلها؟\n3️⃣ 🎯 مهارة عايز تتعلمها في 2027؟\n4️⃣ 🗂️ حاجة واحدة هتغيّرها في تنظيم مكتبك؟\n\nاحفظ البوست 🔖 وشاركنا إجابة سؤال واحد على الأقل 👇\nmezan.pro'+TAGS,
 idea='كاروسيل 3 صور نصيحة: مراجعة السنة في 4 أسئلة (قضية اتعلمت منها · عادة تبطّلها · مهارة تتعلمها · تغيير في تنظيم المكتب)')

post('p30_1900','''
<div class="box center" style="top:140px"><div class="h1" style="font-size:52px">موكلك مسافر وطلب <span class="gold">صورة مستند</span> 📲</div></div>
<div class="box" style="top:300px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 <div class="glass" style="padding:30px 28px;border-color:rgba(252,165,165,.35)">
  <div class="tag" style="font-size:28px;background:rgba(252,165,165,.15);color:#fca5a5">بالورق 😓</div>
  <div style="font-size:33px;font-weight:800;line-height:1.9;margin-top:20px">🗄️ تفتح الدولاب<br>📚 تقلّب الدوسيه<br>❓ «كانت هنا…»<br>⏳ وترد بالليل</div>
 </div>
 <div class="glass" style="padding:30px 28px;border:2px solid rgba(217,178,95,.75)">
  <div class="tag" style="font-size:28px;background:rgba(134,239,172,.15);color:#86efac">مع ميزان برو 😌</div>
  <div style="font-size:33px;font-weight:800;line-height:1.9;margin-top:20px">📂 تفتح ملف قضيته<br>📄 الورقة في مكانها<br>🤖 وملخصها جنبها<br>✅ وترد على طول</div>
 </div>
</div>
<div class="box center" style="top:780px"><div style="font-size:36px;font-weight:900">نفس الطلب… <span class="gold">يوم مختلف تمامًا</span></div></div>''',pill='قبل / بعد',foot='جرّب 14 يوم مجانًا')
add(date=D,time='19:00',kind='post',media=['p30_1900.png'],
 text='موكلك مسافر وطلب صورة مستند 📲\n\n😓 بالورق: تفتح الدولاب… تقلّب الدوسيه… «كانت هنا!»… وترد بالليل\n😌 مع ميزان برو: تفتح ملف قضيته… الورقة في مكانها وملخصها بالذكاء الاصطناعي جنبها… وترد على طول ✅\n\nنفس الطلب… يوم مختلف تمامًا.\nجرّب 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='قبل/بعد بعمودين: موكل مسافر طلب صورة مستند — الدولاب والدوسيه ضد ملف قضيته والورقة في مكانها')

sflow('s30_1100','''
<div style="font-size:150px;line-height:1">🔍✨</div>
<div style="font-size:80px;font-weight:900;line-height:1.45">آخر السنة<br>مش <span class="gold">نهاية</span>…</div>
<div style="font-size:80px;font-weight:900;line-height:1.45">دي <span class="gold">مراجعة</span> 📝</div>
<div style="font-size:46px;font-weight:700;color:#c9d4ea;line-height:1.6">خد اللي اتعلمته…<br>وسيب اللي تعبك</div>''',gap=40)
add(date=D,time='11:00',kind='story',media=['s30_1100.png'],idea='قصة جملة تحفيزية: «آخر السنة مش نهاية… دي مراجعة»')

video('sv30_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">✈️🌍</div>
 <div style="font-size:78px;font-weight:900;line-height:1.45;margin-top:30px" data-fx="rise" data-at=".5">موكلك<br>عايش <span class="gold">برّه مصر</span>؟</div>
</div>
<div class="sc" data-a="3.4" data-b="8.6">
 <div style="font-size:60px;font-weight:900;line-height:1.5" data-fx="rise" data-at=".1">اتفقوا من الأول على 👇</div>
 <div class="col" style="gap:24px;width:900px;margin-top:40px">
  '''+li('📱','وسيلة تواصل واحدة',at='.6',ts=46)+li('🕐','وقت مناسب للطرفين (فرق التوقيت)',at='1.1',ts=42)+li('📝','وملخص مكتوب بعد كل جلسة',at='1.6',ts=46)+'''
 </div>
</div>
'''+END_S.format(a='8.4',line='المسافة بعيدة…<br><span class="gold">والتواصل قريب</span> 🤝'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv30_1500',D=12,preset='dm',seed=3015,bpm=96,trans='3.4,8.4',pat=4),media=['sv30_1500.mp4'],idea='قصة فيديو تعامل مع الموكلين: موكلك عايش برّه مصر؟ وسيلة واحدة · وقت مناسب لفرق التوقيت · ملخص مكتوب بعد كل جلسة')

sflow('s30_2030','''
<div style="font-size:150px;line-height:1">🔕📱</div>
<div style="font-size:70px;font-weight:900;line-height:1.45">قبل 2027…<br><span class="gold">نضّف موبايلك</span></div>
<div class="glass" style="padding:40px 36px;text-align:right"><div style="font-size:48px;font-weight:800;line-height:1.85">🗑️ اخرج من الجروبات اللي مبتفيدكش<br>🔕 اكتم اللي مش للشغل<br>📌 ثبّت الأهم فوق</div></div>''',gap=48)
add(date=D,time='20:30',kind='story',media=['s30_2030.png'],idea='قصة تنظيم: قبل 2027 نضّف موبايلك (اخرج من الجروبات اللي مبتفيدكش · اكتم · ثبّت الأهم)')

# ======================= THU 2026-12-31 =======================
D='2026-12-31'
post('p31_1000','''
'''+FW+'''
<div class="box center" style="top:150px">
 <div style="font-family:CairoL;font-weight:700;font-size:170px;line-height:1;direction:ltr"><span style="opacity:.35">202</span><span class="gold">6</span></div>
 <div class="tag" style="font-size:30px;margin-top:20px">آخر يوم في السنة</div>
 <div class="h1" style="font-size:58px;margin-top:30px;line-height:1.45">شكرًا لكل محامي<br>شال <span class="gold">همّ موكل</span> السنة دي<br>كأنه همّه 🤍</div>
 <div style="font-size:36px;font-weight:800;color:#c9d4ea;margin-top:24px">وكل سنة وإنت أقرب لأهدافك ⚖️</div>
</div>''',pill='آخر 2026 ✨')
add(date=D,time='10:00',kind='post',media=['p31_1000.png'],
 text='آخر يوم في 2026 ✨\n\nشكرًا لكل محامي شال همّ موكل السنة دي كأنه همّه 🤍\nلكل جلسة استنيت فيها… ولكل مذكرة سهرت عليها… ولكل موكل طمّنته.\n\nوكل سنة وإنت أقرب لأهدافك ⚖️\nاكتب لنا: إيه أحلى لحظة في شغلك السنة دي؟ 👇\nmezan.pro'+TAGS,
 idea='مناسبة آخر يوم في 2026: شكرًا لكل محامي شال همّ موكل كأنه همّه')

video('v31_1400','''
<div class="sc" data-a="0" data-b="3">
 <div class="h2" data-fx="rise" data-at=".1" style="font-size:56px">العد التنازلي لـ 2027 بدأ ⏳</div>
 <div class="gold" data-fx="pop" data-at=".5" style="font-family:CairoL;font-weight:700;font-size:300px;line-height:1.1">3</div>
</div>
<div class="sc" data-a="2.8" data-b="5.4">
 <div class="gold" data-fx="pop" data-at=".1" style="font-family:CairoL;font-weight:700;font-size:300px;line-height:1.1">2</div>
 <div class="h2" data-fx="rise" data-at=".4" style="font-size:54px">ودّع الدوسيهات المتبعترة 🗂️</div>
</div>
<div class="sc" data-a="5.2" data-b="7.8">
 <div class="gold" data-fx="pop" data-at=".1" style="font-family:CairoL;font-weight:700;font-size:300px;line-height:1.1">1</div>
 <div class="h2" data-fx="rise" data-at=".4" style="font-size:54px">وابدأ بمكتب <span class="gold">منظّم</span> ⚖️</div>
</div>
<div class="sc" data-a="7.6" data-b="13.4">
 <div class="h1" data-fx="rise" data-at=".1" style="font-size:64px">ابدأ 2027 مع ميزان برو 🎆</div>
 <div class="row" style="gap:22px;margin-top:40px">
  <div class="glass center" data-fx="pop" data-at=".6" style="width:280px;padding:28px 10px;border:2px solid rgba(217,178,95,.8)"><div style="font-size:32px;font-weight:800">تجربة</div><div class="gold" style="font-size:66px;font-weight:900;line-height:1.3">14 يوم</div><div style="font-size:32px;font-weight:800">مجانًا</div></div>
  <div class="glass center" data-fx="pop" data-at="1" style="width:280px;padding:28px 10px"><div style="font-size:32px;font-weight:800">شهري</div><div class="gold" style="font-size:66px;font-weight:900;line-height:1.3">200 ج</div></div>
  <div class="glass center" data-fx="pop" data-at="1.4" style="width:280px;padding:28px 10px"><div style="font-size:32px;font-weight:800">سنوي</div><div class="gold" style="font-size:66px;font-weight:900;line-height:1.3">2000 ج</div></div>
 </div>
</div>
'''+END_P.format(a='13.2',line='سنة جديدة… ومكتب منظّم'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v31_1400',D=16,preset='g',seed=3114,bpm=128,trans='2.8,5.2,7.6,13.2',pat=3),media=['v31_1400.mp4'],title='العد التنازلي لـ 2027 | ميزان برو',
 text='العد التنازلي لـ 2027 بدأ ⏳\n3️⃣… 2️⃣ ودّع الدوسيهات المتبعترة 🗂️… 1️⃣ وابدأ بمكتب منظّم ⚖️\n\nابدأ السنة الجديدة مع ميزان برو 🎆\n🎁 تجربة 14 يوم مجانًا\n💳 شهري 200 ج\n📅 سنوي 2000 ج\n\nادخل جرّب 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن تذكير بالأسعار: عدّ تنازلي 3-2-1 لـ 2027 ← 14 يوم مجانًا · شهري 200 ج · سنوي 2000 ج')

post('p31_1900','''
<div class="box center" style="top:140px"><div style="font-size:90px;line-height:1">🎯</div><div class="h1" style="font-size:54px;margin-top:10px">هدفك المهني في <span class="gold">2027</span><br>في كلمة واحدة؟</div></div>
<div class="box" style="top:450px;display:flex;flex-wrap:wrap;justify-content:center;gap:22px">
 '''+''.join(f'<div class="glass" style="padding:22px 40px;font-size:42px;font-weight:900;{s}">{w}</div>' for w,s in [('تنظيم 🗂️','border:2px solid rgba(217,178,95,.8)'),('تعلّم 📚',''),('توسّع 🏢',''),('توازن ⚖️','border:2px solid rgba(217,178,95,.8)'),('تخصّص 🎓',''),('هدوء 😌','')])+'''
</div>
<div class="box center" style="top:800px;font-size:32px;font-weight:700;color:#c9d4ea">ولا كلمتك مش هنا؟ اكتبها 👇</div>''',pill='سؤال للمحامين 💬',foot='اكتب كلمتك في الكومنتات')
add(date=D,time='19:00',kind='post',media=['p31_1900.png'],
 text='سؤال للمحامين 💬\nهدفك المهني في 2027… في كلمة واحدة؟ 🎯\n\nتنظيم 🗂️ · تعلّم 📚 · توسّع 🏢\nتوازن ⚖️ · تخصّص 🎓 · هدوء 😌\n\nولا كلمتك مش هنا؟ اكتبها في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي بكلمات: هدفك المهني في 2027 في كلمة؟ (تنظيم / تعلّم / توسّع / توازن / تخصّص / هدوء)')

sflow('s31_1100','''
<div style="font-size:150px;line-height:1">🤖🎯</div>
<div style="font-size:64px;font-weight:900;line-height:1.45">عندك هدف لـ 2027؟<br>اطلب من الذكاء الاصطناعي:</div>
<div class="glass" style="padding:40px 30px;border:2px solid rgba(217,178,95,.75)"><div style="font-size:54px;font-weight:900;line-height:1.5">«قسّملي الهدف ده<br>لـ <span class="gold">خطوات شهرية</span>»</div></div>
<div style="font-size:44px;font-weight:700;color:#c9d4ea;line-height:1.6">وإنت تعدّل الخطة<br>على حسب ظروفك ✅</div>''',gap=44)
add(date=D,time='11:00',kind='story',media=['s31_1100.png'],idea='قصة ذكاء اصطناعي: اطلب منه يقسّم هدفك لـ 2027 لخطوات شهرية… وإنت تعدّل')

video('sv31_1500','''
<div class="sc" data-a="0" data-b="2.4">
 <div class="gold" data-fx="pop" data-at=".1" style="font-family:CairoL;font-weight:700;font-size:340px;line-height:1">3</div>
</div>
<div class="sc" data-a="2.2" data-b="4.2">
 <div class="gold" data-fx="pop" data-at=".1" style="font-family:CairoL;font-weight:700;font-size:340px;line-height:1">2</div>
</div>
<div class="sc" data-a="4" data-b="6">
 <div class="gold" data-fx="pop" data-at=".1" style="font-family:CairoL;font-weight:700;font-size:340px;line-height:1">1</div>
</div>
<div class="sc" data-a="5.8" data-b="9.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🎆</div>
 <div class="gold" data-fx="pop" data-at=".3" style="font-family:CairoL;font-weight:700;font-size:200px;line-height:1.1">2027</div>
 <div style="font-size:70px;font-weight:900;line-height:1.45;margin-top:20px" data-fx="rise" data-at=".7">سنة سعيدة<br>يا متر 🤍</div>
</div>
'''+END_S.format(a='9.4',line='كل سنة وإنت طيب ✨'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv31_1500',D=12,preset='a',seed=3115,bpm=132,trans='2.2,4,5.8,9.4',pat=2),media=['sv31_1500.mp4'],idea='قصة فيديو مناسبة: عدّ تنازلي 3-2-1 ← 2027 سنة سعيدة يا متر')

story('s31_2030','''
'''+FW.replace('top:620px','top:1300px').replace('top:640px','top:1350px')+'''
<div class="center" style="position:absolute;top:380px;left:60px;right:60px">
 <div style="font-size:60px;font-weight:900;color:#c9d4ea">ليلة رأس السنة 🌙</div>
 <div style="font-size:80px;font-weight:900;line-height:1.4;margin-top:30px">بكرة صفحة جديدة…<br>خلّيها <span class="gold">منظّمة</span> 📂</div>
</div>
<div class="glass center" style="position:absolute;top:860px;left:120px;right:120px;padding:50px 30px;border:2px solid rgba(217,178,95,.8)">
 <div style="font-size:52px;font-weight:800">ابدأ بـ</div>
 <div class="gold" style="font-size:120px;font-weight:900;line-height:1.25">14 يوم مجانًا</div>
 <div style="font-size:46px;font-weight:800;margin-top:10px">شهري <span class="gold">200 ج</span> · سنوي <span class="gold">2000 ج</span></div>
</div>
<div class="url center" style="position:absolute;top:1570px;left:0;right:0;font-size:62px;color:var(--gold2)">mezan.pro</div>''')
add(date=D,time='20:30',kind='story',media=['s31_2030.png'],idea='قصة أسعار ليلة رأس السنة: بكرة صفحة جديدة خلّيها منظّمة — 14 يوم مجانًا + 200 ج / 2000 ج')

# ======================= FRI 2027-01-01 =======================
D='2027-01-01'
video('v01_1000','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:130px" data-fx="pop" data-at=".1">🎆</div>
 <div class="gold" data-fx="pop" data-at=".4" style="font-family:CairoL;font-weight:700;font-size:200px;line-height:1.1">2027</div>
 <div class="h1" data-fx="rise" data-at=".8" style="font-size:66px">سنة سعيدة يا متر 🤍</div>
</div>
<div class="sc" data-a="3.4" data-b="10.6">
 <div class="h2" data-fx="rise" data-at=".1" style="font-size:54px;margin-bottom:30px">نتمنّالك فيها 👇</div>
 <div class="col" style="gap:20px;width:860px">
  '''+li('⚖️','قضايا بتتكسب بالحق',at='.6',ts=42)+li('📚','وقت للتعلّم والقراية',at='1.4',ts=42)+li('🤝','موكلين بيقدّروا تعبك',at='2.2',ts=42)+li('🏡','وجمعة هادية مع اللي بتحبهم',at='3',ts=42)+'''
 </div>
</div>
<div class="sc" data-a="10.4" data-b="13.4">
 <div style="font-size:120px" data-fx="pop" data-at=".1">🕌</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:72px;margin-top:20px">وجمعة <span class="gold">مباركة</span></div>
</div>
'''+END_P.format(a='13.2',line='كل سنة وإنت طيب'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v01_1000',D=16,preset='d',seed=110,bpm=100,trans='3.4,10.4,13.2',pat=1),media=['v01_1000.mp4'],title='سنة سعيدة يا متر | ميزان برو',
 text='سنة سعيدة يا متر 🎆🤍\nأول يوم في 2027… وجمعة مباركة 🕌\n\nنتمنّالك فيها:\n⚖️ قضايا بتتكسب بالحق\n📚 وقت للتعلّم والقراية\n🤝 موكلين بيقدّروا تعبك\n🏡 وجمعة هادية مع اللي بتحبهم\n\nكل سنة وإنت طيب… قولنا إنت بتتمنّى إيه 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن مناسبة: سنة سعيدة 2027 + جمعة مباركة — أمنيات (قضايا بالحق · تعلّم · موكلين بيقدّروا · وقت للعيلة)')

post('p01_1400','''
<div class="box" style="top:140px;display:flex;align-items:center;gap:30px">
 <div style="flex:none;font-size:120px;line-height:1">📒</div>
 <div class="h1" style="font-size:54px">أجندة <span class="gold">2027</span> فاضية؟<br>املاها بالترتيب ده 👇</div>
</div>
<div class="box" style="top:400px">
 <div style="position:absolute;right:38px;top:40px;bottom:40px;width:4px;background:linear-gradient(180deg,var(--gold),rgba(217,178,95,.2))"></div>
 <div class="col" style="gap:26px">
  '''+''.join(f'<div style="display:flex;align-items:center;gap:30px"><div class="num" style="width:80px;height:80px;font-size:42px;position:relative;z-index:2">{n}</div><div class="glass" style="flex:1;padding:22px 30px"><div style="font-size:36px;font-weight:900">{t}</div><div style="font-size:26px;color:var(--mute);margin-top:2px">{d}</div></div></div>' for n,t,d in [('1','الجلسات والمواعيد الثابتة 🏛️','اللي مينفعش تتحرك'),('2','إجازاتك ووقت العيلة 🏖️','قبل ما الشغل ياكلها'),('3','وقت للتعلّم والقراية 📚','ساعة ثابتة في الأسبوع')])+'''
 </div>
</div>''',pill='تنظيم الوقت ⏰',foot='احفظ البوست 🔖')
add(date=D,time='14:00',kind='post',media=['p01_1400.png'],
 text='أجندة 2027 فاضية؟ 📅\nاملاها بالترتيب ده 👇\n\n1️⃣ الجلسات والمواعيد الثابتة 🏛️ اللي مينفعش تتحرك\n2️⃣ إجازاتك ووقت العيلة 🏖️ قبل ما الشغل ياكلها\n3️⃣ وقت للتعلّم والقراية 📚 ساعة ثابتة في الأسبوع\n\nوبعدها الباقي يترتّب حواليهم ✨\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='نصيحة تنظيم وقت بخط زمني: املا أجندة 2027 بالترتيب (الجلسات الثابتة · الإجازات ووقت العيلة · وقت للتعلّم)')

post('p01_1900','''
<div class="glowc" style="width:900px;height:900px;left:90px;top:100px"></div>
<div class="box center" style="top:140px"><div class="tag" style="font-size:28px">2027 مع ميزان برو</div><div class="h1" style="font-size:58px;margin-top:20px">سنة فيها… 👇</div></div>
<div class="box" style="top:380px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px">
 '''+''.join(f'<div class="glass center" style="padding:40px 14px;{s}"><div style="font-size:90px;line-height:1">{e}</div><div style="font-size:30px;font-weight:700;color:var(--mute);margin-top:20px">{a}</div><div class="gold" style="font-size:44px;font-weight:900;line-height:1.35;margin-top:6px">{b}</div></div>' for e,a,b,s in [('📂','لكل قضية','ملف','') ,('🤖','لكل ورقة','ملخص','border:2px solid rgba(217,178,95,.8)'),('🔒','لكل موكل','سرية','')])+'''
</div>
<div class="box center" style="top:800px"><div style="font-size:34px;font-weight:800;line-height:1.5">نظام إدارة متكامل لمكاتب المحاماة ⚖️</div></div>''',pill='ميزان برو ⚖️',foot='جرّبه 14 يوم مجانًا')
add(date=D,time='19:00',kind='post',media=['p01_1900.png'],
 text='2027 مع ميزان برو… سنة فيها 👇\n\n📂 لكل قضية ملف\n🤖 لكل ورقة ملخص بالذكاء الاصطناعي مربوط بملف قضيتها\n🔒 ولكل موكل سرية… لأن حماية البيانات وسريتها أولوية\n\nنظام إدارة متكامل (ERP) لمكاتب المحاماة ⚖️\nجرّبه 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='ميزة بتصميم 3 كروت: 2027 فيها لكل قضية ملف · لكل ورقة ملخص · لكل موكل سرية')

sflow('s01_1100','''
<div class="tag" style="font-size:40px;align-self:center">أول سؤال في 2027 💬</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">يناير عندك<br>بيبدأ <span class="gold">بإيه</span>؟</div>
<div class="col" style="gap:26px">'''+bar3('🏛️','جلسات ورا بعض')+bar3('✍️','مذكرات متأجّلة')+bar3('🏖️','لسه في الإجازة')+'''</div>''',gap=46)
add(date=D,time='11:00',kind='story',media=['s01_1100.png'],idea='قصة سؤال: يناير عندك بيبدأ بإيه؟ (جلسات ورا بعض / مذكرات متأجّلة / لسه في الإجازة)')

video('sv01_1500','''
<div class="sc" data-a="0" data-b="4.4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">✨</div>
 <div style="font-size:84px;font-weight:900;line-height:1.45;margin-top:30px" data-fx="rise" data-at=".5">سنة جديدة…</div>
 <div style="font-size:84px;font-weight:900;line-height:1.45" data-fx="rise" data-at="1.1">نفس <span class="gold">الضمير</span> 🤍</div>
</div>
<div class="sc" data-a="4.2" data-b="8.6">
 <div style="font-size:84px;font-weight:900;line-height:1.45" data-fx="rise" data-at=".1">بس <span class="gold">أدوات أحسن</span></div>
 <div style="font-size:84px;font-weight:900;line-height:1.45" data-fx="rise" data-at=".6">وتنظيم أهدى ⚖️</div>
</div>
'''+END_S.format(a='8.4',line='2027 سعيدة<br><span class="gold">يا متر</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv01_1500',D=12,preset='fm',seed=115,bpm=82,trans='4.2,8.4',pat=3),media=['sv01_1500.mp4'],idea='قصة فيديو اقتباس: «سنة جديدة… نفس الضمير، بس أدوات أحسن وتنظيم أهدى»')

sflow('s01_2030','''
<div class="paper" style="padding:60px 40px;transform:rotate(-1.5deg)">
 <div style="font-size:46px;font-weight:800;color:#3a4566">صفحة 1 من 365 📄</div>
 <div style="font-size:76px;font-weight:900;color:#1b2440;line-height:1.45;margin-top:20px">ابدأها ومكتبك<br>على <span style="color:#a37a26">نظام واحد</span></div>
</div>
<div class="col" style="gap:22px">'''+li('🗂️','نظام إدارة متكامل',ts=46)+li('🤖','تلخيص الأوراق بالذكاء الاصطناعي',ts=42)+li('🔒','حماية البيانات وسريتها أولوية',ts=42)+'''</div>''',gap=60)
add(date=D,time='20:30',kind='story',media=['s01_2030.png'],idea='قصة ميزة: «صفحة 1 من 365» ابدأها ومكتبك على نظام واحد (إدارة متكاملة · تلخيص · سرية)')

json.dump(M,open('mw10b.json','w'),ensure_ascii=False,indent=1);print(len(M))
