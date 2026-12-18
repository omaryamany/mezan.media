from w4c import *

def letter(l,e,t,sub=''):
    s=f'<div style="font-size:26px;color:var(--mute);margin-top:4px">{sub}</div>' if sub else ''
    return f'<div class="glass" style="padding:30px 30px;display:flex;align-items:center;gap:26px"><div class="num" style="width:70px;height:70px;font-size:38px">{l}</div><div style="font-size:66px;line-height:1">{e}</div><div><div style="font-size:36px;font-weight:900;white-space:nowrap">{t}</div>{s}</div></div>'
def bubble(t,me=True,fs=37):
    bg='background:#dcf8c6;color:#1b2440;border-radius:26px 26px 6px 26px;align-self:flex-start' if me else 'background:#fff;color:#1b2440;border-radius:26px 26px 26px 6px;align-self:flex-end'
    return f'<div style="{bg};padding:22px 30px;font-size:{fs}px;font-weight:800;line-height:1.55;box-shadow:0 10px 30px rgba(0,0,0,.25)">{t}</div>'

# ======================= SAT 2026-12-19 =======================
D='2026-12-19'
video('v19_1000','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:150px" data-fx="drop" data-at=".1">⏱️</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:78px;margin-top:20px">مهام صغيرة كتير…<br>و<span class="gold">بتأجّلها</span>؟</div>
</div>
<div class="sc" data-a="3.2" data-b="6.8">
 <div class="lead" data-fx="rise" data-at=".1" style="font-size:44px">جرّب قاعدة</div>
 <div class="gold" data-fx="pop" data-at=".3" style="font-family:Messiri;font-size:150px;line-height:1.3">الدقيقتين</div>
 <div class="h2" data-fx="rise" data-at=".8" style="font-size:52px">لو المهمة تخلص في أقل من دقيقتين…<br><span class="gold">اعملها حالًا</span> ✅</div>
</div>
<div class="sc" data-a="6.6" data-b="10.8">
 <div class="h2" data-fx="rise" data-at=".1" style="font-size:56px;margin-bottom:34px">زي إيه؟ 👇</div>
 <div class="col" style="gap:22px;width:860px">
  '''+li('🗓️','تسجّل ميعاد جلسة جديد',at='.5',ts=42)+li('📩','ترد «وصلتني» على موكل',at='1',ts=42)+li('🗂️','تحط الورقة في ملفها',at='1.5',ts=42)+'''
 </div>
</div>
<div class="sc" data-a="10.6" data-b="13.4">
 <div style="font-size:130px" data-fx="pop" data-at=".1">🗓️</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:70px;margin-top:20px">والمهام الأكبر؟<br><span class="gold">حدّدلها ميعاد</span> في أجندتك</div>
</div>
'''+END_P.format(a='13.2',line='الحاجات الصغيرة متتراكمش… واليوم يخف'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v19_1000',D=16,preset='c',seed=1910,bpm=106,trans='3.2,6.6,10.6,13.2',pat=3),media=['v19_1000.mp4'],title='قاعدة الدقيقتين | ميزان برو',
 text='مهام صغيرة كتير… وبتأجّلها؟ ⏱️\n\nجرّب «قاعدة الدقيقتين»:\nلو المهمة تخلص في أقل من دقيقتين… اعملها حالًا ✅\n\n🗓️ تسجّل ميعاد جلسة جديد\n📩 ترد «وصلتني» على موكل\n🗂️ تحط الورقة في ملفها\n\nوالمهام الأكبر؟ حدّدلها ميعاد في أجندتك 🗓️\nجرّبها النهارده وقولنا الفرق 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن نصيحة تنظيم: قاعدة الدقيقتين — المهمة الصغيرة اعملها حالًا والكبيرة حدّدلها ميعاد')

def clk(l,e,t):
    return f'''<div class="glass center" style="padding:30px 20px;position:relative">
 <div class="num" style="position:absolute;top:22px;right:22px;width:62px;height:62px;font-size:34px">{l}</div>
 <div style="width:150px;height:150px;margin:0 auto;border-radius:50%;border:5px solid rgba(217,178,95,.7);display:grid;place-items:center;font-size:76px;background:rgba(217,178,95,.08)">{e}</div>
 <div style="font-size:40px;font-weight:900;margin-top:18px">{t}</div></div>'''
post('p19_1400','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:56px">إيه أكتر حاجة <span class="gold">بتاكل وقتك</span><br>في الأسبوع؟ ⏳</div></div>
<div class="box" style="top:370px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 '''+clk('أ','🚗','المشاوير')+clk('ب','📄','التدوير على الورق')+clk('ج','📞','المكالمات')+clk('د','🪑','الانتظار في المحكمة')+'''
</div>''',pill='سؤال للمحامين 💬',foot='اكتب الحرف في الكومنتات 👇')
add(date=D,time='14:00',kind='post',media=['p19_1400.png'],
 text='سؤال للمحامين 💬\nإيه أكتر حاجة بتاكل وقتك في الأسبوع؟ ⏳\n\nأ) 🚗 المشاوير\nب) 📄 التدوير على الورق\nج) 📞 المكالمات\nد) 🪑 الانتظار في المحكمة\n\nاكتب الحرف في الكومنتات 👇 ولو عندك حاجة تانية قولنا\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي بتصميم ساعات: إيه أكتر حاجة بتاكل وقتك؟ (المشاوير / التدوير على الورق / المكالمات / الانتظار في المحكمة)')

def scat(x,y,r,e,t):
    return f'<div class="glass center" style="position:absolute;left:{x}px;top:{y}px;width:250px;padding:20px 10px;transform:rotate({r}deg);opacity:.9"><div style="font-size:60px">{e}</div><div style="font-size:30px;font-weight:800;margin-top:4px">{t}</div></div>'
post('p19_1900','''
<div class="box center" style="top:145px"><div class="h1" style="font-size:54px">تفاصيل مكتبك <span class="gold">متوزّعة</span>؟ 🧩</div></div>
'''+scat(70,290,-6,'📒','دفاتر')+scat(330,260,4,'🗄️','دواليب')+scat(590,295,-3,'💻','فولدرات')+scat(800,270,6,'🗒️','ورق متساب')+'''
<div style="position:absolute;left:0;right:0;top:500px;text-align:center;font-size:80px;color:var(--gold)">⬇</div>
<div class="box glass center" style="top:620px;padding:40px 30px;border:2px solid rgba(217,178,95,.8);display:flex;align-items:center;justify-content:center;gap:34px">
 <img src="../logo.svg" width="110">
 <div style="text-align:right"><div class="gold" style="font-family:Messiri;font-size:56px">ميزان برو</div><div style="font-size:36px;font-weight:800;margin-top:4px">نظام إدارة متكامل واحد لمكتبك</div></div>
</div>''',pill='ميزة ✨')
add(date=D,time='19:00',kind='post',media=['p19_1900.png'],
 text='تفاصيل مكتبك متوزّعة؟ 🧩\nدفاتر… دواليب… فولدرات… وورق متساب هنا وهناك.\n\nجمّعها في نظام واحد ⚖️\nميزان برو نظام إدارة متكامل (ERP) لمكاتب المحاماة،\nوبيلخّص أوراق ومستندات القضايا بالذكاء الاصطناعي ويربط الملخص بملف القضية 🤖\n\nجرّبه 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='ميزة بتصميم أشياء متبعترة (دفاتر · دواليب · فولدرات · ورق) ← نظام إدارة متكامل واحد')

sflow('s19_1100','''
<div style="font-size:150px;line-height:1">🤖💬</div>
<div style="font-size:64px;font-weight:900;line-height:1.4">قبل ما تطلب من<br>الذكاء الاصطناعي يكتب…</div>
<div class="glass" style="padding:40px 30px;border:2px solid rgba(217,178,95,.75)"><div style="font-size:40px;color:var(--mute);font-weight:700">قوله:</div><div style="font-size:64px;font-weight:900;margin-top:12px;line-height:1.4">«<span class="gold">اسألني 3 أسئلة</span><br>الأول»</div></div>
<div style="font-size:44px;font-weight:700;color:#c9d4ea;line-height:1.6">وجاوب من غير أسماء<br>أو بيانات موكلين 🔒</div>''',gap=44)
add(date=D,time='11:00',kind='story',media=['s19_1100.png'],idea='قصة ذكاء اصطناعي: قبل ما يكتب قوله «اسألني 3 أسئلة الأول» وجاوب من غير بيانات موكلين')

video('sv19_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤝</div>
 <div style="font-size:86px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">موكل<br><span class="gold">جديد</span>؟</div>
</div>
<div class="sc" data-a="3.4" data-b="8.6">
 <div style="font-size:66px;font-weight:900;line-height:1.45" data-fx="rise" data-at=".1">اتفقوا على الأتعاب<br><span class="gold">كتابة</span> من أول يوم ✍️</div>
 <div class="paper" data-fx="rise" data-at=".8" style="margin-top:56px;padding:44px 50px;width:100%;text-align:right">
  <div style="font-size:54px;font-weight:900;line-height:1.9">💰 المبلغ<br>💳 طريقة الدفع<br>🗓️ المواعيد</div>
 </div>
</div>
'''+END_S.format(a='8.4',line='الوضوح من الأول…<br><span class="gold">راحة للطرفين</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv19_1500',D=12,preset='eb',seed=1915,bpm=96,trans='3.4,8.4',pat=2),media=['sv19_1500.mp4'],idea='قصة فيديو تعامل مع الموكلين: اتفقوا على الأتعاب كتابة من أول يوم (المبلغ · طريقة الدفع · المواعيد)')

story('s19_2030','''
<div class="center" style="position:absolute;top:380px;left:60px;right:60px"><div style="font-size:70px;font-weight:900;line-height:1.35">اختار خطتك<br>في <span class="gold">ميزان برو</span></div></div>
<div style="position:absolute;top:640px;left:110px;right:110px;height:150px;border-radius:99px;background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.18);display:flex;padding:12px">
 <div style="flex:1;border-radius:99px;display:grid;place-items:center;font-size:54px;font-weight:900;color:var(--navy);background:linear-gradient(160deg,var(--gold2),var(--gold) 60%,#b88d3a)">شهري</div>
 <div style="flex:1;border-radius:99px;display:grid;place-items:center;font-size:54px;font-weight:900">سنوي</div>
</div>
<div style="position:absolute;top:850px;left:110px;right:110px;display:flex;gap:30px">
 <div class="glass center" style="flex:1;padding:40px 10px;border:2px solid rgba(217,178,95,.8)"><div style="font-size:44px;font-weight:800">شهري</div><div class="gold" style="font-size:100px;font-weight:900;line-height:1.2">200 ج</div></div>
 <div class="glass center" style="flex:1;padding:40px 10px"><div style="font-size:44px;font-weight:800">سنوي</div><div class="gold" style="font-size:100px;font-weight:900;line-height:1.2">2000 ج</div></div>
</div>
<div class="center" style="position:absolute;top:1220px;left:80px;right:80px;font-size:58px;font-weight:900;line-height:1.5">🎁 والبداية <span class="gold">14 يوم مجانًا</span></div>
<div class="url center" style="position:absolute;top:1570px;left:0;right:0;font-size:62px;color:var(--gold2)">mezan.pro</div>''')
add(date=D,time='20:30',kind='story',media=['s19_2030.png'],idea='قصة أسعار بتصميم زرار تبديل شهري/سنوي: شهري 200 ج · سنوي 2000 ج + 14 يوم مجانًا')

# ======================= SUN 2026-12-20 =======================
D='2026-12-20'
post('p20_1000_1','''
<div class="glowc" style="width:800px;height:800px;left:140px;top:200px"></div>
<div class="center" style="position:absolute;top:200px;left:60px;right:60px">
 <div style="display:inline-block;position:relative;font-size:140px;line-height:1">🤞<div style="position:absolute;left:-20px;right:-20px;top:50%;height:12px;background:#e0665c;transform:rotate(-30deg);border-radius:6px"></div></div>
 <div class="h1" style="font-size:72px;margin-top:40px">«القضية <span class="gold">مضمونة</span>»</div>
 <div class="lead" style="margin-top:16px;font-size:36px">جملة بلاش تقولها لموكلك… حتى لو واثق 👇</div>
</div>''',pill='مع الموكلين 🤝',foot='اسحب ←',dots=(1,3))
post('p20_1000_2','''
<div class="box" style="top:160px"><div class="h2" style="font-size:56px">قول بدلها 💬</div></div>
<div class="box col" style="top:300px;gap:46px">
 '''+bubble('«هعمل كل اللي أقدر عليه في قضيتك» 💪')+bubble('«دي نقط القوة… ودي النقط اللي محتاجة شغل» 📋')+bubble('«وهبلّغك بكل جديد أول بأول» 📲')+'''
</div>''',pill='مع الموكلين 🤝',foot='اسحب ←',dots=(2,3))
post('p20_1000_3','''
<div class="box" style="top:170px"><div class="h2" style="font-size:56px">ليه؟ 🤔</div></div>
<div class="box col" style="top:310px;gap:24px">
 '''+li('⚖️','الحكم في الآخر للمحكمة','وإنت بتوعد باللي في إيدك: شغلك',ts=38)+li('🤝','الصراحة بتبني ثقة أطول','من وعد ممكن ميتحققش',ts=38)+li('😌','الموكل بيطمّن لما يفهم الصورة','بنقط قوتها ونقط ضعفها',ts=38)+'''
</div>''',pill='مع الموكلين 🤝',dots=(3,3),foot='شاركه مع زميل 👇')
add(date=D,time='10:00',kind='post',media=['p20_1000_1.png','p20_1000_2.png','p20_1000_3.png'],
 text='«القضية مضمونة» 🤞… جملة بلاش تقولها لموكلك حتى لو واثق.\n\nقول بدلها 💬\n• «هعمل كل اللي أقدر عليه في قضيتك» 💪\n• «دي نقط القوة… ودي النقط اللي محتاجة شغل» 📋\n• «وهبلّغك بكل جديد أول بأول» 📲\n\nليه؟\n⚖️ الحكم في الآخر للمحكمة\n🤝 الصراحة بتبني ثقة أطول من وعد ممكن ميتحققش\n😌 والموكل بيطمّن لما يفهم الصورة كاملة\n\nشاركه مع زميل 👇\nmezan.pro'+TAGS,
 idea='كاروسيل 3 صور تعامل مع الموكلين: بلاش «القضية مضمونة» — قول بدلها 3 جمل صريحة + ليه')

video('v20_1400','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:140px" data-fx="pop" data-at=".1">🗓️🤝</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">عندك مقابلة<br>مع موكل <span class="gold">بكرة</span>؟</div>
</div>
<div class="sc" data-a="3.2" data-b="7">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">1</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:60px">اكتب للذكاء الاصطناعي<br><span class="gold">نوع القضية بشكل عام</span></div>
 <div class="lead" data-fx="rise" data-at=".8" style="font-size:40px;margin-top:14px">🔒 من غير أسماء أو بيانات</div>
</div>
<div class="sc" data-a="6.8" data-b="10.4">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">2</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:58px">واسأله:<br>«إيه الأسئلة اللي<br><span class="gold">ممكن الموكل يسألها</span>؟»</div>
</div>
<div class="sc" data-a="10.2" data-b="13.4">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">3</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:62px">جهّز إجاباتك…<br><span class="gold">والرد النهائي منك</span> ✅</div>
</div>
'''+END_P.format(a='13.2',line='تحضير أحسن… ومقابلة أهدى'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v20_1400',D=16,preset='f',seed=2014,bpm=100,trans='3.2,6.8,10.2,13.2',pat=4),media=['v20_1400.mp4'],title='جهّز لمقابلة الموكل بالذكاء الاصطناعي | ميزان برو',
 text='عندك مقابلة مع موكل بكرة؟ 🗓️🤝\n\n1️⃣ اكتب للذكاء الاصطناعي نوع القضية بشكل عام 🔒 من غير أسماء أو بيانات\n2️⃣ واسأله: «إيه الأسئلة اللي ممكن الموكل يسألها؟»\n3️⃣ جهّز إجاباتك… والرد النهائي منك ✅\n\nتحضير أحسن… ومقابلة أهدى.\nاحفظ الفكرة 🔖\nmezan.pro'+TAGS,
 idea='فيديو موشن ذكاء اصطناعي بأمان: قبل مقابلة الموكل اطلب منه يتوقّع أسئلة الموكل (من غير بيانات) وجهّز إجاباتك')

post('p20_1900','''
<div class="box" style="top:150px;display:flex;align-items:center;gap:40px">
 <div style="flex:none;width:300px;height:300px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,rgba(217,178,95,.25),rgba(217,178,95,.05) 70%);border:4px solid rgba(217,178,95,.8)"><div class="center"><div class="gold" style="font-size:150px;font-weight:900;line-height:1">40</div><div style="font-size:42px;font-weight:900">يوم</div></div></div>
 <div><div class="tag" style="font-size:26px">قانون المرافعات · المادة 227</div><div class="h1" style="font-size:66px;margin-top:16px">ميعاد<br><span class="gold">الاستئناف</span></div></div>
</div>
<div class="box paper" style="top:500px;padding:36px 44px">
 <div style="font-size:38px;font-weight:800;line-height:1.75">«ميعاد الاستئناف <span style="color:#a37a26;font-weight:900">أربعون يومًا</span> ما لم ينص القانون على غير ذلك»</div>
 <div style="font-size:32px;font-weight:700;line-height:1.6;margin-top:10px;color:#3a4566">⚡ والميعاد <b>15 يوم</b> في المواد المستعجلة</div>
</div>
<div class="box glass" style="top:810px;padding:22px 32px;font-size:29px;font-weight:700;line-height:1.55">📌 فيه قوانين خاصة ليها مواعيد مختلفة… <span class="gold">ارجع للنص في حالتك</span></div>''',pill='معلومة إجرائية ⚖️',foot='احفظ البوست 🔖')
add(date=D,time='19:00',kind='post',media=['p20_1900.png'],
 text='معلومة إجرائية ⚖️ — ميعاد الاستئناف\n\nالمادة 227 من قانون المرافعات:\n«ميعاد الاستئناف أربعون يومًا ما لم ينص القانون على غير ذلك»\n⚡ والميعاد 15 يوم في المواد المستعجلة.\n\n📌 فيه قوانين خاصة ليها مواعيد مختلفة… فارجع للنص في حالتك قبل أي قرار.\n💡 ونصيحة: اكتب تاريخ الحكم وآخر يوم للطعن في ملف القضية أول ما الحكم يصدر.\n\nاحفظ البوست 🔖 وشاركه مع زميل\nmezan.pro'+TAGS,
 idea='معلومة إجرائية برقم كبير: ميعاد الاستئناف 40 يوم (م.227 مرافعات) و15 يوم في المواد المستعجلة')

sflow('s20_1100','''
<div style="font-size:160px;line-height:1">📁✅</div>
<div style="font-size:84px;font-weight:900;line-height:1.45">الملف اللي <span class="gold">تقفله صح</span><br>النهارده…<br>مش هيرجع يقلقك بكرة</div>
<div style="font-size:46px;font-weight:700;color:#c9d4ea">صباح الخير يا متر ☀️</div>''',gap=40)
add(date=D,time='11:00',kind='story',media=['s20_1100.png'],idea='قصة اقتباس: «الملف اللي تقفله صح النهارده… مش هيرجع يقلقك بكرة»')

video('sv20_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:170px" data-fx="drop" data-at=".1">☕</div>
 <div style="font-size:80px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">القهوة <span class="gold">اتقلبت</span><br>على ورق القضية 😱</div>
</div>
<div class="sc" data-a="3.4" data-b="6.8">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:44px;background:rgba(252,165,165,.15);color:#fca5a5">بالورق بس 😓</div>
 <div style="font-size:70px;font-weight:900;line-height:1.45;margin-top:40px" data-fx="rise" data-at=".4">الملاحظات <span class="gold">باظت</span><br>وتبدأ تلخّص<br>من الأول</div>
</div>
<div class="sc" data-a="6.6" data-b="9.6">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:44px;background:rgba(134,239,172,.15);color:#86efac">مع ميزان برو 😌</div>
 <div style="font-size:70px;font-weight:900;line-height:1.45;margin-top:40px" data-fx="rise" data-at=".4">ملخص الأوراق<br><span class="gold">مربوط بملف القضية</span><br>على النظام 📂</div>
</div>
'''+END_S.format(a='9.4',line='اشرب قهوتك…<br><span class="gold">وملفك في أمان</span> ☕'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv20_1500',D=12,preset='g',seed=2015,bpm=118,trans='3.4,6.6,9.4',pat=0),media=['sv20_1500.mp4'],idea='قصة فيديو قبل/بعد: القهوة اتقلبت على ورق القضية — الملاحظات باظت ضد ملخص الأوراق مربوط بملف القضية')

sflow('s20_2030','''
<div class="tag" style="font-size:40px;align-self:center">سؤال بيتسأل كتير ❓</div>
<div class="glass" style="padding:40px 36px"><div style="font-size:64px;font-weight:900;line-height:1.4">ميزان برو<br>للمكاتب <span class="gold">الكبيرة</span> بس؟</div></div>
<div style="font-size:120px;font-weight:900;color:#fca5a5;line-height:1">لأ</div>
<div style="font-size:56px;font-weight:800;line-height:1.55">معمول <span class="gold">للمحامين</span><br>و<span class="gold">مكاتب المحاماة</span><br>في مصر ⚖️</div>''',gap=40)
add(date=D,time='20:30',kind='story',media=['s20_2030.png'],idea='قصة أسئلة شائعة: ميزان برو للمكاتب الكبيرة بس؟ لأ — للمحامين ومكاتب المحاماة في مصر')

# ======================= MON 2026-12-21 =======================
D='2026-12-21'
flakes=''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;font-size:{s}px;opacity:.5">❄</div>' for x,y,s in [(90,180,40),(950,230,34),(150,520,28),(930,560,44),(80,840,36),(960,860,30),(480,150,26)])
post('p21_1000','''
'''+flakes+'''
<div style="position:absolute;left:390px;top:150px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff7dc,#f3d998 45%,#c9a04e);box-shadow:0 0 120px rgba(243,217,152,.45)"></div>
<div style="position:absolute;left:470px;top:130px;width:300px;height:300px;border-radius:50%;background:#0e1c3d"></div>
<div class="box center" style="top:490px">
 <div class="tag" style="font-size:28px">أول أيام الشتاء ❄️</div>
 <div class="h1" style="font-size:62px;margin-top:22px">ليالي الشتاء <span class="gold">طويلة</span>…</div>
 <div class="h2" style="font-size:46px;margin-top:14px;line-height:1.5">خلّيها للقراية والتحضير 📚<br>مش للتدوير على الورق</div>
</div>''',pill='جملة للمحامي ✨')
add(date=D,time='10:00',kind='post',media=['p21_1000.png'],
 text='أول أيام الشتاء ❄️\n\nليالي الشتاء طويلة…\nخلّيها للقراية والتحضير 📚 مش للتدوير على الورق.\n\nفنجان شاي، ملف مترتّب، ودماغ رايقة ☕\nشتاء دافي يا متر 🤍\nmezan.pro'+TAGS,
 idea='مناسبة/جملة تحفيزية: أول أيام الشتاء — ليالي الشتاء طويلة خلّيها للقراية والتحضير مش للتدوير على الورق (قمر ونجوم)')

video('v21_1400','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">😵‍💫</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:72px;margin-top:20px">مستندات القضية<br>جاتلك <span class="gold">من كل حتة</span>؟</div>
</div>
<div class="sc" data-a="3.2" data-b="7.4">
 <div class="col" style="gap:24px;width:860px">
  '''+li('📱','صور على الموبايل',at='.2',ts=46)+li('📧','مرفقات على الإيميل',at='.7',ts=46)+li('📄','ورق في إيدك',at='1.2',ts=46)+'''
 </div>
 <div class="h2" data-fx="rise" data-at="1.9" style="font-size:52px;margin-top:40px">وتدوّر في التلاتة 🔍</div>
</div>
<div class="sc" data-a="7.2" data-b="10.4">
 <div style="font-size:150px" data-fx="drop" data-at=".1">📂</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:70px;margin-top:20px">جمّعها في<br><span class="gold">ملف القضية</span> على ميزان برو</div>
</div>
<div class="sc" data-a="10.2" data-b="13.4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤖</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:66px;margin-top:20px">وملخص الأوراق بالذكاء الاصطناعي<br><span class="gold">مربوط بنفس الملف</span></div>
</div>
'''+END_P.format(a='13.2',line='قضيتك كلها… في مكان واحد'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v21_1400',D=16,preset='am2',seed=2114,bpm=110,trans='3.2,7.2,10.2,13.2',pat=1),media=['v21_1400.mp4'],title='مستندات من كل حتة؟ | ميزان برو',
 text='مستندات القضية جاتلك من كل حتة؟ 😵‍💫\n📱 صور على الموبايل\n📧 مرفقات على الإيميل\n📄 وورق في إيدك\n…وكل مرة تدوّر في التلاتة 🔍\n\nفي ميزان برو:\n📂 جمّعها في ملف القضية\n🤖 وملخص أوراقها بالذكاء الاصطناعي مربوط بنفس الملف\n\nجرّب 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن مشكلة وحلها: مستندات القضية جاية من كل حتة (موبايل · إيميل · ورق) ← ملف القضية وملخصها مربوط بيه')

post('p21_1900','''
<div class="box center" style="top:140px">
 <div style="display:inline-block;padding:16px 50px;border-radius:24px;background:#050b1c;border:3px solid rgba(217,178,95,.6);box-shadow:0 0 50px rgba(217,178,95,.25)"><span class="url" style="font-size:110px;color:var(--gold2);letter-spacing:6px">25:00</span></div>
 <div class="h1" style="font-size:54px;margin-top:24px">لو اليوم زاد <span class="gold">ساعة</span>…<br>هتعمل فيها إيه؟</div>
</div>
<div class="box" style="top:560px;display:grid;grid-template-columns:1fr 1fr;gap:20px">
 '''+letter('أ','📖','أقرا ملف')+letter('ب','✍️','أخلّص مذكرة')+letter('ج','😴','أنام!')+letter('د','👨‍👩‍👧','مع العيلة')+'''
</div>''',pill='سؤال للمحامين 💬',foot='اكتب الحرف في الكومنتات 👇')
add(date=D,time='19:00',kind='post',media=['p21_1900.png'],
 text='سؤال للمحامين 💬\nلو اليوم زاد ساعة… هتعمل فيها إيه؟ ⏰\n\nأ) 📖 أقرا ملف\nب) ✍️ أخلّص مذكرة\nج) 😴 أنام!\nد) 👨‍👩‍👧 أقضيها مع العيلة\n\nاكتب الحرف في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي بساعة ديجيتال 25:00: لو اليوم زاد ساعة هتعمل فيها إيه؟ (أقرا ملف / مذكرة / أنام / العيلة)')

sflow('s21_1100','''
<div style="font-size:64px;font-weight:900;line-height:1.4">قبل ما ترجّع <span class="gold">الأصل</span><br>لموكلك… 📑</div>
'''+'''<div class="glass" style="padding:36px 40px;display:flex;align-items:center;gap:30px;text-align:right"><div style="font-size:90px">📸</div><div style="font-size:58px;font-weight:900">صوّره</div></div>
<div class="glass" style="padding:36px 40px;display:flex;align-items:center;gap:30px;text-align:right"><div style="font-size:90px">✍️</div><div><div style="font-size:58px;font-weight:900">سجّل إنك رجّعته</div><div style="font-size:38px;color:var(--mute);margin-top:4px">وإمتى… في ملف القضية</div></div></div>
<div style="font-size:46px;font-weight:700;color:#c9d4ea;line-height:1.6">ولو اتسألت بعدين…<br><span class="gold">الإجابة جاهزة</span> ✅</div>''',gap=40)
add(date=D,time='11:00',kind='story',media=['s21_1100.png'],idea='قصة تنظيم: قبل ما ترجّع الأصل لموكلك صوّره وسجّل إنك رجّعته وإمتى')

video('sv21_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">💬📄</div>
 <div style="font-size:78px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">بتبعت ورق القضية<br>في <span class="gold">الجروبات</span>؟</div>
</div>
<div class="sc" data-a="3.4" data-b="7.4">
 <div style="font-size:160px" data-fx="stamp" data-at=".1">🔒</div>
 <div style="font-size:76px;font-weight:900;line-height:1.45;margin-top:30px" data-fx="rise" data-at=".5">ورق موكلك<br><span class="gold">أمانة</span></div>
</div>
<div class="sc" data-a="7.2" data-b="9.6">
 <div style="font-size:64px;font-weight:900;line-height:1.5" data-fx="rise" data-at=".1">في ميزان برو…<br><span class="gold">حماية البيانات وسريتها</span><br>أولوية 🛡️</div>
</div>
'''+END_S.format(a='9.4',line='اعرف أكتر 👇'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv21_1500',D=12,preset='cm',seed=2115,bpm=86,trans='3.4,7.2,9.4',pat=4),media=['sv21_1500.mp4'],idea='قصة فيديو ميزة سرية: بتبعت ورق القضية في الجروبات؟ ورق موكلك أمانة — حماية البيانات وسريتها أولوية في ميزان برو')

def sticky(x,y,r,bg,t,p,s):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:430px;padding:40px 30px;background:{bg};color:#1b2440;transform:rotate({r}deg);box-shadow:0 20px 40px rgba(0,0,0,.4);text-align:center"><div style="position:absolute;top:-22px;left:50%;margin-left:-22px;width:44px;height:44px;border-radius:50%;background:#c0473f;box-shadow:0 4px 8px rgba(0,0,0,.4)"></div><div style="font-size:44px;font-weight:800">{t}</div><div style="font-size:92px;font-weight:900;line-height:1.2">{p}</div><div style="font-size:34px;font-weight:700">{s}</div></div>'
story('s21_2030','''
<div class="center" style="position:absolute;top:360px;left:60px;right:60px"><div style="font-size:68px;font-weight:900">على <span class="gold">لوحة مكتبك</span> 📌</div></div>
'''+sticky(325,560,-3,'#f3d998','ابدأ بـ','14 يوم','مجانًا 🎁')+sticky(90,960,4,'#fde7b0','شهري','200 ج','كل شهر')+sticky(560,990,-5,'#f7d27f','سنوي','2000 ج','السنة كلها')+'''
<div class="url center" style="position:absolute;top:1570px;left:0;right:0;font-size:62px;color:var(--gold2)">mezan.pro</div>''')
add(date=D,time='20:30',kind='story',media=['s21_2030.png'],idea='قصة أسعار بشكل ورق لاصق متدبّس: 14 يوم مجانًا · شهري 200 ج · سنوي 2000 ج')

# ======================= TUE 2026-12-22 =======================
D='2026-12-22'
def colx(tag,c,items,bc,at):
    its=''.join(f'<div style="font-size:37px;font-weight:800;line-height:1.4;white-space:nowrap">{i}</div>' for i in items)
    return f'<div class="glass" data-fx="rise" data-at="{at}" style="flex:1;padding:34px 30px;text-align:right;{bc}"><div class="tag" style="font-size:38px;{c}">{tag}</div><div class="col" style="margin-top:26px;gap:22px">{its}</div></div>'
video('v22_1000','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:150px" data-fx="drop" data-at=".1">📦</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:80px;margin-top:20px">آخر السنة…<br><span class="gold">وقت الجرد</span></div>
</div>
<div class="sc" data-a="3.2" data-b="12.4">
 <div class="h2" data-fx="rise" data-at=".1" style="font-size:56px;margin-bottom:36px">جرد القضايا… <span class="gold">إزاي؟</span></div>
 <div class="row" style="width:920px;gap:26px">
  '''+colx('بالورق 😓','background:rgba(252,165,165,.15);color:#fca5a5',['🗄️ تفتح كل دولاب','🔢 تعدّ الدوسيهات','❓ ودي خلصت ولا لسه؟'],'border-color:rgba(252,165,165,.35)','.6')+colx('مع ميزان برو 😌','background:rgba(134,239,172,.15);color:#86efac',['📂 كل قضية ليها ملف','🗂️ نظام واحد للمكتب','🤖 وملخص أوراقها جواه'],'border:2px solid rgba(134,239,172,.45)','2.4')+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='ابدأ 2027 ومكتبك مترتّب ✨'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v22_1000',D=16,preset='d',seed=2210,bpm=102,trans='3.2,12.2',pat=2),media=['v22_1000.mp4'],title='جرد آخر السنة | ميزان برو',
 text='آخر السنة… وقت الجرد 📦\n\nبالورق 😓\n🗄️ تفتح كل دولاب\n🔢 تعدّ الدوسيهات\n❓ وتسأل: دي خلصت ولا لسه؟\n\nمع ميزان برو 😌\n📂 كل قضية ليها ملف\n🗂️ نظام إدارة متكامل واحد للمكتب\n🤖 وملخص أوراقها بالذكاء الاصطناعي جواه\n\nابدأ 2027 ومكتبك مترتّب ✨\nجرّب 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن قبل/بعد: جرد القضايا آخر السنة — دواليب ودوسيهات ضد ملف لكل قضية ونظام واحد')

post('p22_1400','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:58px">تذكرتك لـ <span class="gold">مكتب منظّم</span> 🎫</div></div>
<div class="box" style="top:300px;display:flex;border-radius:30px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.45)">
 <div style="flex:1;background:#f4f1e8;color:#1b2440;padding:40px 44px">
  <div style="display:flex;justify-content:space-between;align-items:center"><div><div style="font-size:24px;color:#6a7593;font-weight:700">من</div><div style="font-size:40px;font-weight:900">📄 مكتب الورق</div></div><div style="font-size:54px;color:#a37a26">←</div><div><div style="font-size:24px;color:#6a7593;font-weight:700">إلى</div><div style="font-size:40px;font-weight:900">⚖️ مكتب منظّم</div></div></div>
  <div style="height:3px;background:repeating-linear-gradient(90deg,#c9b98f 0 14px,transparent 14px 26px);margin:30px 0"></div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;text-align:center">
   <div><div style="font-size:26px;color:#6a7593;font-weight:700">أول 14 يوم</div><div style="font-size:50px;font-weight:900;color:#1f7a4a">مجانًا</div></div>
   <div><div style="font-size:26px;color:#6a7593;font-weight:700">شهري</div><div style="font-size:50px;font-weight:900;color:#a37a26">200 ج</div></div>
   <div><div style="font-size:26px;color:#6a7593;font-weight:700">سنوي</div><div style="font-size:50px;font-weight:900;color:#a37a26">2000 ج</div></div>
  </div>
 </div>
 <div style="flex:none;width:170px;background:linear-gradient(160deg,var(--gold2),var(--gold) 60%,#b88d3a);border-right:4px dashed rgba(11,22,48,.35);display:grid;place-items:center"><img src="../logo.svg" width="100"></div>
</div>
<div class="box center" style="top:770px"><div class="lead" style="font-size:36px">احجز تذكرتك… وابدأ <span class="gold">بالتجربة المجانية</span> 👇</div></div>''',pill='الأسعار 🏷️')
add(date=D,time='14:00',kind='post',media=['p22_1400.png'],
 text='تذكرتك من «مكتب الورق» لـ «مكتب منظّم» 🎫\n\n🎁 أول 14 يوم: مجانًا\n💳 شهري: 200 ج\n🗓️ سنوي: 2000 ج\n\nميزان برو… نظام إدارة متكامل لمكاتب المحاماة ⚖️\nابدأ بالتجربة المجانية 👇\nmezan.pro'+TAGS,
 idea='تذكير بالأسعار بتصميم تذكرة سفر: من مكتب الورق إلى مكتب منظّم — 14 يوم مجانًا · 200 ج شهري · 2000 ج سنوي')

def stepc(n,t,d):
    return f'<div class="glass" style="padding:60px 44px;display:flex;gap:34px;align-items:flex-start"><div class="num" style="width:110px;height:110px;font-size:58px">{n}</div><div><div style="font-size:54px;font-weight:900;line-height:1.35">{t}</div><div style="font-size:36px;color:var(--mute);margin-top:14px;line-height:1.5">{d}</div></div></div>'
post('p22_1900_1','''
<div class="glowc" style="width:800px;height:800px;left:140px;top:200px"></div>
<div class="center" style="position:absolute;top:200px;left:60px;right:60px">
 <div style="font-size:130px;line-height:1">🗓️✨</div>
 <div class="h1" style="font-size:76px;margin-top:30px">خطة آخر السنة<br><span class="gold">لمكتبك</span></div>
 <div class="lead" style="margin-top:16px;font-size:36px">4 خطوات قبل 2027</div>
</div>''',pill='نصيحة تنظيم 🗓️',foot='اسحب ←',dots=(1,4))
post('p22_1900_2','''
<div class="box col" style="top:215px;gap:50px">
 '''+stepc(1,'اقفل الملفات اللي <span class="gold">خلصت</span>','سطر بالنتيجة… ورجّع الأصول لأصحابها')+stepc(2,'حدّث حالة كل قضية <span class="gold">شغّالة</span>','آخر إجراء… والخطوة الجاية')+'''
</div>''',pill='نصيحة تنظيم 🗓️',foot='اسحب ←',dots=(2,4))
post('p22_1900_3','''
<div class="box col" style="top:215px;gap:50px">
 '''+stepc(3,'جهّز أجندة <span class="gold">يناير</span>','الجلسات والمواعيد اللي معروفة من دلوقتي')+stepc(4,'نضّف <span class="gold">الأرشيف</span>','اللي يتحفظ في مكانه… واللي ملوش لازمة يخرج')+'''
</div>''',pill='نصيحة تنظيم 🗓️',foot='اسحب ←',dots=(3,4))
post('p22_1900_4','''
<div class="glowc" style="width:800px;height:800px;left:140px;top:160px"></div>
<div class="center" style="position:absolute;top:230px;left:60px;right:60px">
 <div style="font-size:130px;line-height:1">🎯</div>
 <div class="h1" style="font-size:70px;margin-top:30px">وابدأ السنة الجديدة<br><span class="gold">خفيف</span> ✨</div>
 <div class="lead" style="margin-top:20px;font-size:36px">احفظ البوست 🔖 · <span class="url">mezan.pro</span></div>
</div>''',pill='نصيحة تنظيم 🗓️',foot='',dots=(4,4))
add(date=D,time='19:00',kind='post',media=['p22_1900_1.png','p22_1900_2.png','p22_1900_3.png','p22_1900_4.png'],
 text='خطة آخر السنة لمكتبك 🗓️✨ — 4 خطوات قبل 2027:\n\n1️⃣ اقفل الملفات اللي خلصت: سطر بالنتيجة ورجّع الأصول لأصحابها\n2️⃣ حدّث حالة كل قضية شغّالة: آخر إجراء والخطوة الجاية\n3️⃣ جهّز أجندة يناير بالجلسات والمواعيد اللي معروفة من دلوقتي\n4️⃣ نضّف الأرشيف: اللي يتحفظ في مكانه… واللي ملوش لازمة يخرج\n\nوابدأ السنة الجديدة خفيف 🎯\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='كاروسيل 4 صور نصيحة تنظيم: خطة آخر السنة لمكتبك (اقفل اللي خلص · حدّث الشغّال · أجندة يناير · نضّف الأرشيف)')

sflow('s22_1100','''
<div style="font-size:150px;line-height:1">🎙️</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">موكلك بعت<br><span class="gold">فويس 5 دقايق</span>؟</div>
<div class="glass" style="padding:40px 34px;border:2px solid rgba(217,178,95,.75)"><div style="font-size:56px;font-weight:900;line-height:1.5">اكتب منه <span class="gold">أهم 3 نقط</span><br>في ملف القضية 📝</div></div>
<div style="font-size:44px;font-weight:700;color:#c9d4ea;line-height:1.6">علشان متسمعوش<br>تاني كل مرة 😅</div>''',gap=44)
add(date=D,time='11:00',kind='story',media=['s22_1100.png'],idea='قصة تعامل مع الموكلين: موكلك بعت فويس 5 دقايق؟ اكتب أهم 3 نقط منه في ملف القضية')

video('sv22_1500','''
<div class="sc" data-a="0" data-b="3.8">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤖📜</div>
 <div style="font-size:74px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">رد الذكاء الاصطناعي<br><span class="gold">طويل ومليان كلام</span>؟</div>
</div>
<div class="sc" data-a="3.6" data-b="8.6">
 <div style="font-size:60px;font-weight:900" data-fx="rise" data-at=".1">حدّد الطول في طلبك 👇</div>
 <div class="glass" data-fx="pop" data-at=".7" style="margin-top:50px;padding:50px 40px;width:100%;border:2px solid rgba(217,178,95,.8)"><div style="font-size:80px;font-weight:900">«في <span class="gold">5 نقط</span> بس»</div></div>
 <div style="font-size:48px;font-weight:700;color:#c9d4ea;margin-top:40px" data-fx="rise" data-at="1.4">وراجع كل نقطة بنفسك ✅</div>
</div>
'''+END_S.format(a='8.4',line='طلب واضح…<br><span class="gold">رد مفيد</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv22_1500',D=12,preset='e',seed=2215,bpm=124,trans='3.6,8.4',pat=1),media=['sv22_1500.mp4'],idea='قصة فيديو ذكاء اصطناعي: رده طويل؟ حدّد الطول في طلبك «في 5 نقط بس» وراجع بنفسك')

sflow('s22_2030','''
<div class="gold" style="font-family:Messiri;font-size:300px;line-height:.7;height:170px">“</div>
<div style="font-size:90px;font-weight:900;line-height:1.45">اللي بيتابع<br><span class="gold">أول بأول</span>…<br>عمره ما بيجري<br>ورا الوقت</div>
<div class="line" style="width:320px;margin:10px auto"></div>
<div style="font-size:46px;color:#c9d4ea;font-weight:700">مساء الخير يا متر 🌙</div>''',gap=40)
add(date=D,time='20:30',kind='story',media=['s22_2030.png'],idea='قصة اقتباس: «اللي بيتابع أول بأول… عمره ما بيجري ورا الوقت»')

json.dump(M,open('mw9a.json','w'),ensure_ascii=False,indent=1);print(len(M))
