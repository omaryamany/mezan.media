from w4c import *

def qa(q,a,ic):
    return f'''<div style="display:flex;align-items:stretch;gap:18px">
 <div class="glass" style="flex:1;padding:24px 26px;display:flex;align-items:center;gap:16px"><div style="font-size:48px">{ic}</div><div style="font-size:34px;font-weight:900;line-height:1.35">{q}</div></div>
 <div style="flex:none;display:grid;place-items:center;font-size:44px;color:var(--gold)">←</div>
 <div class="glass" style="flex:1.25;padding:24px 26px;border:2px solid rgba(217,178,95,.7);display:flex;align-items:center"><div style="font-size:31px;font-weight:800;line-height:1.45">{a}</div></div>
</div>'''

# ======================= SAT 2026-12-26 =======================
D='2026-12-26'
video('v26_1000','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:140px" data-fx="drop" data-at=".1">📝</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">قاعد قدّام مذكرة<br>و<span class="gold">مش عارف تبدأ</span>؟</div>
</div>
<div class="sc" data-a="3.2" data-b="6.8">
 <div class="lead" data-fx="rise" data-at=".1" style="font-size:44px">جرّب تبدأ من</div>
 <div class="gold" data-fx="pop" data-at=".3" style="font-family:Messiri;font-size:140px;line-height:1.35">الآخر</div>
 <div class="h2" data-fx="rise" data-at=".8" style="font-size:52px">اكتب <span class="gold">الطلبات</span> الأول… وارجع لورا ↩️</div>
</div>
<div class="sc" data-a="6.6" data-b="11">
 <div class="col" style="gap:20px;width:880px">
  '''+li('1','<span class="gold">الطلبات</span>: إنت عايز توصل لإيه؟',at='.2',ts=42)+li('2','<span class="gold">الدفوع</span> اللي بتخدم الطلبات دي',at='.8',ts=42)+li('3','<span class="gold">الوقائع والمستندات</span> اللي بتسندها',at='1.4',ts=42)+'''
 </div>
</div>
<div class="sc" data-a="10.8" data-b="13.4">
 <div style="font-size:130px" data-fx="pop" data-at=".1">🎯</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:66px;margin-top:20px">كل سطر في المذكرة<br><span class="gold">بيخدم هدف واضح</span></div>
</div>
'''+END_P.format(a='13.2',line='اعرف رايح فين… والطريق يبان'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v26_1000',D=16,preset='am2',seed=2610,bpm=98,trans='3.2,6.6,10.8,13.2',pat=1),media=['v26_1000.mp4'],title='ابدأ مذكرتك من الطلبات | ميزان برو',
 text='قاعد قدّام مذكرة ومش عارف تبدأ؟ 📝\n\nجرّب تبدأ من الآخر ↩️\n1️⃣ الطلبات: إنت عايز توصل لإيه؟\n2️⃣ الدفوع اللي بتخدم الطلبات دي\n3️⃣ الوقائع والمستندات اللي بتسندها\n\nكده كل سطر في المذكرة بيخدم هدف واضح 🎯\nجرّبها في مذكرتك الجاية وقولنا رأيك 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن نصيحة شغل: ابدأ المذكرة من الطلبات وارجع لورا (الطلبات ← الدفوع ← الوقائع والمستندات)')

def grad(l,e,t):
    return f'<div class="glass" style="padding:22px 20px;display:flex;align-items:center;gap:16px"><div class="num" style="width:58px;height:58px;font-size:32px">{l}</div><div style="font-size:46px">{e}</div><div style="font-size:31px;font-weight:900;white-space:nowrap">{t}</div></div>'
post('p26_1400','''
<div class="box center" style="top:140px">
 <div style="font-size:100px;line-height:1">🎓</div>
 <div class="h1" style="font-size:52px;margin-top:10px">لو هتدّي محامي <span class="gold">لسه متخرّج</span><br>نصيحة واحدة… تقوله إيه؟</div>
</div>
<div class="box" style="top:450px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px">
 '''+grad('أ','✍️','اكتب كل حاجة')+grad('ب','🏛️','احضر جلسات كتير')+grad('ج','🤝','اسأل اللي أقدم منك')+grad('د','🗂️','نظّم ملفاتك بدري')+'''
</div>
<div class="box center" style="top:820px;font-size:32px;font-weight:700;color:#c9d4ea">ولا عندك نصيحة تانية؟ اكتبها… يمكن تفرق مع حد 💬</div>''',pill='سؤال للمحامين 💬',foot='اكتب الحرف أو نصيحتك 👇')
add(date=D,time='14:00',kind='post',media=['p26_1400.png'],
 text='سؤال للمحامين 💬\nلو هتدّي محامي لسه متخرّج نصيحة واحدة… تقوله إيه؟ 🎓\n\nأ) ✍️ اكتب كل حاجة\nب) 🏛️ احضر جلسات كتير\nج) 🤝 اسأل اللي أقدم منك\nد) 🗂️ نظّم ملفاتك بدري\n\nاكتب الحرف… أو اكتب نصيحتك إنت، يمكن تفرق مع حد لسه بادئ 👇\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي: نصيحة واحدة لمحامي لسه متخرّج (اكتب كل حاجة / احضر جلسات / اسأل اللي أقدم / نظّم ملفاتك)')

post('p26_1900','''
<div class="box center" style="top:140px"><div class="h1" style="font-size:54px">3 أسئلة بتتسأل <span class="gold">كل يوم</span> في المكتب…</div><div class="lead" style="font-size:32px;margin-top:6px">وإجابتها مع ميزان برو 👇</div></div>
<div class="box col" style="top:360px;gap:26px">
 '''+qa('الورقة دي<br>فين؟','في <span class="gold">ملف قضيتها</span> على النظام','📄')+qa('فيها<br>إيه؟','<span class="gold">ملخصها بالذكاء الاصطناعي</span> مربوط بملف القضية','🤔')+qa('بياناتي<br>في أمان؟','<span class="gold">حماية البيانات وسريتها</span> أولوية في النظام','🔒')+'''
</div>''',pill='ميزان برو ⚖️',foot='جرّبه 14 يوم مجانًا')
add(date=D,time='19:00',kind='post',media=['p26_1900.png'],
 text='3 أسئلة بتتسأل كل يوم في المكتب… 🗂️\n\n📄 «الورقة دي فين؟» ← في ملف قضيتها على النظام\n🤔 «فيها إيه؟» ← ملخصها بالذكاء الاصطناعي مربوط بملف القضية\n🔒 «بياناتي في أمان؟» ← حماية البيانات وسريتها أولوية\n\nميزان برو نظام إدارة متكامل (ERP) لمكاتب المحاماة ⚖️\nجرّبه 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='ميزة بتصميم سؤال ← جواب: الورقة فين؟ فيها إيه؟ بياناتي في أمان؟')

sflow('s26_1100','''
<div style="font-size:150px;line-height:1">☀️📂</div>
<div style="font-size:78px;font-weight:900;line-height:1.45">أول ساعة<br>في يومك…<br><span class="gold">لأهم ملف</span></div>
<div class="line" style="width:320px;margin:0 auto"></div>
<div style="font-size:46px;font-weight:700;color:#c9d4ea;line-height:1.6">والرسايل والمكالمات<br>تستنى شوية 📵</div>''',gap=44)
add(date=D,time='11:00',kind='story',media=['s26_1100.png'],idea='قصة جملة تحفيزية: أول ساعة في يومك لأهم ملف… والرسايل تستنى')

video('sv26_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤖</div>
 <div style="font-size:72px;font-weight:900;line-height:1.45;margin-top:30px" data-fx="rise" data-at=".5">مذكرتك فيها<br>«المدعي» و«الطالب»<br>و«موكلنا»… 😵</div>
</div>
<div class="sc" data-a="3.4" data-b="8.6">
 <div style="font-size:60px;font-weight:900;line-height:1.5" data-fx="rise" data-at=".1">اطلب من الذكاء الاصطناعي:</div>
 <div class="glass" data-fx="rise" data-at=".6" style="margin-top:40px;padding:44px 40px;border:2px solid rgba(217,178,95,.8)">
  <div style="font-size:58px;font-weight:900;line-height:1.55">«طلّعلي أي <span class="gold">مسمّى</span> اتكتب<br>بأكتر من طريقة»</div>
 </div>
 <div style="font-size:44px;font-weight:700;color:#c9d4ea;margin-top:40px;line-height:1.6" data-fx="rise" data-at="1.2">🔒 من غير أسماء أو بيانات حقيقية</div>
</div>
'''+END_S.format(a='8.4',line='مسمّى واحد لكل طرف…<br><span class="gold">ومذكرة أوضح</span> ✅'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv26_1500',D=12,preset='d',seed=2615,bpm=112,trans='3.4,8.4',pat=3),media=['sv26_1500.mp4'],idea='قصة فيديو ذكاء اصطناعي: خلّيه يطلّعلك المسميات المكتوبة بأكتر من طريقة في المذكرة (من غير بيانات)')

def chk(t,on=False):
    box='background:linear-gradient(160deg,var(--gold2),var(--gold));color:var(--navy)' if on else 'border:4px solid #8a93a8'
    mark='✓' if on else ''
    st='font-weight:900' if on else 'font-weight:700;color:#c9d4ea'
    return f'<div style="display:flex;align-items:center;gap:28px;padding:18px 0"><div style="flex:none;width:72px;height:72px;border-radius:16px;display:grid;place-items:center;font-size:50px;font-weight:900;{box}">{mark}</div><div style="font-size:52px;{st}">{t}</div></div>'
story('s26_2030','''
<div class="center" style="position:absolute;top:370px;left:60px;right:60px"><div style="font-size:72px;font-weight:900;line-height:1.35">قايمة قرارات <span class="gold">2027</span> 📝</div></div>
<div class="paper" style="position:absolute;top:560px;left:110px;right:110px;padding:30px 50px;background:#f4f1e8">
 <div style="color:#1b2440">'''+chk('<span style="color:#1b2440">رياضة 🏃</span>')+chk('<span style="color:#1b2440">قراية أكتر 📚</span>')+'''
 <div style="display:flex;align-items:center;gap:28px;padding:18px 0"><div style="flex:none;width:72px;height:72px;border-radius:16px;display:grid;place-items:center;font-size:50px;font-weight:900;background:linear-gradient(160deg,#e9c97a,#c99a3e);color:#0b1630">✓</div><div style="font-size:52px;font-weight:900;color:#0b1630">مكتب منظّم ⚖️</div></div></div>
</div>
<div class="center" style="position:absolute;top:1110px;left:80px;right:80px">
 <div style="font-size:56px;font-weight:900;line-height:1.5">ابدأه بـ <span class="gold">14 يوم مجانًا</span> 🎁</div>
 <div style="font-size:46px;font-weight:800;margin-top:24px;color:#c9d4ea">شهري <span class="gold">200 ج</span> · سنوي <span class="gold">2000 ج</span></div>
</div>
<div class="url center" style="position:absolute;top:1570px;left:0;right:0;font-size:62px;color:var(--gold2)">mezan.pro</div>''')
add(date=D,time='20:30',kind='story',media=['s26_2030.png'],idea='قصة أسعار بتصميم قايمة قرارات 2027 (رياضة · قراية · ✓ مكتب منظّم) + 14 يوم مجانًا · 200 ج / 2000 ج')

# ======================= SUN 2026-12-27 =======================
D='2026-12-27'
post('p27_1000_1','''
<div class="glowc" style="width:800px;height:800px;left:140px;top:180px"></div>
<div class="center" style="position:absolute;top:190px;left:60px;right:60px">
 <div style="display:inline-flex;gap:14px;direction:ltr">'''+''.join(f'<div class="glass" style="width:110px;height:130px;display:grid;place-items:center;font-size:56px;font-weight:900;{"border:3px solid var(--gold);color:var(--gold2)" if i==0 else "opacity:.75"}">{d}</div>' for i,d in enumerate(['10','11','12','13']))+'''</div>
 <div class="h1" style="font-size:66px;margin-top:44px">الميعاد بيتحسب<br><span class="gold">من إمتى</span> بالظبط؟ 🤔</div>
 <div class="lead" style="margin-top:16px;font-size:34px">قاعدة المادة 15 من قانون المرافعات 👇</div>
</div>''',pill='معلومة إجرائية ⚖️',foot='اسحب ←',dots=(1,3))
post('p27_1000_2','''
<div class="box" style="top:160px"><div class="tag" style="font-size:28px">القاعدة الأولى</div><div class="h2" style="font-size:54px;margin-top:16px">اليوم اللي بيبدأ منه الميعاد<br><span class="gold">مبيتحسبش</span> ❌</div></div>
<div class="box paper" style="top:450px;padding:34px 42px">
 <div style="font-size:34px;font-weight:800;line-height:1.8">لو القانون حدّد ميعاد بالأيام أو الشهور أو السنين، <span style="color:#a37a26;font-weight:900">مبيتحسبش منه يوم الإعلان</span> أو يوم حدوث الأمر اللي القانون بيعتبره بداية الميعاد.</div>
</div>
<div class="box glass" style="top:800px;padding:22px 32px;font-size:32px;font-weight:800;line-height:1.5">📌 يعني: اتعلنت يوم 10 ← العد يبدأ من <span class="gold">يوم 11</span></div>''',pill='معلومة إجرائية ⚖️',foot='اسحب ←',dots=(2,3))
post('p27_1000_3','''
<div class="box" style="top:160px"><div class="tag" style="font-size:28px">القاعدة التانية</div><div class="h2" style="font-size:54px;margin-top:16px">الميعاد بيخلص<br><span class="gold">بانقضاء آخر يوم</span> فيه ⏳</div></div>
<div class="box col" style="top:440px;gap:22px">
 '''+li('🗓️','الإجراء ينفع يتعمل لحد آخر يوم في الميعاد','لما يكون الميعاد لازم الإجراء يحصل خلاله',ts=36)+li('🏖️','ولو آخر يوم صادف عطلة رسمية','الميعاد يمتد لأول يوم عمل بعدها (م.18)',ts=36)+'''
</div>
<div class="box center" style="top:810px;font-size:30px;font-weight:700;color:#c9d4ea">💡 سجّل تاريخ البداية وآخر يوم في ملف القضية… وارجع للنص في حالتك</div>''',pill='معلومة إجرائية ⚖️',dots=(3,3),foot='احفظ البوست 🔖')
add(date=D,time='10:00',kind='post',media=['p27_1000_1.png','p27_1000_2.png','p27_1000_3.png'],
 text='الميعاد بيتحسب من إمتى بالظبط؟ 🤔 ⚖️\n\nالمادة 15 من قانون المرافعات حطّت قاعدتين:\n\n1️⃣ لو القانون حدّد ميعاد بالأيام أو الشهور أو السنين، مبيتحسبش منه يوم الإعلان أو يوم حدوث الأمر اللي القانون بيعتبره بداية الميعاد.\n📌 يعني: اتعلنت يوم 10 ← العد يبدأ من يوم 11.\n\n2️⃣ والميعاد بينقضي بانقضاء آخر يوم فيه، لما يكون الإجراء لازم يحصل خلاله.\n🏖️ ولو آخر يوم صادف عطلة رسمية، الميعاد يمتد لأول يوم عمل بعدها (م.18).\n\n💡 سجّل تاريخ البداية وآخر يوم في ملف القضية أول بأول… وارجع للنص في حالتك.\nاحفظ البوست 🔖 وشاركه مع زميل\nmezan.pro'+TAGS,
 idea='كاروسيل 3 صور معلومة إجرائية: حساب المواعيد (م.15 مرافعات) — يوم الإعلان مبيتحسبش، والميعاد بينقضي بانقضاء آخر يوم')

video('v27_1400','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:140px" data-fx="drop" data-at=".1">⏳</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:70px;margin-top:20px">«هي القضية<br>هتخلص <span class="gold">إمتى</span>؟»</div>
</div>
<div class="sc" data-a="3.2" data-b="6.6">
 <div class="h2" data-fx="rise" data-at=".1" style="font-size:58px">من أول مقابلة…<br>وضّح لموكلك <span class="gold">3 حاجات</span> 👇</div>
</div>
<div class="sc" data-a="6.4" data-b="11.2">
 <div class="col" style="gap:22px;width:880px">
  '''+li('⚖️','القضايا بتاخد وقت… والمدة مش في إيدنا',at='.2',ts=38)+li('🔁','التأجيل وارد وطبيعي… مش معناه إن فيه مشكلة',at='.9',ts=38)+li('📲','وأنا هبلّغك بكل جلسة وإيه اللي حصل فيها',at='1.6',ts=38)+'''
 </div>
</div>
<div class="sc" data-a="11" data-b="13.4">
 <div style="font-size:130px" data-fx="pop" data-at=".1">😌</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:66px;margin-top:20px">التوقعات الواضحة<br><span class="gold">بتريّح الطرفين</span></div>
</div>
'''+END_P.format(a='13.2',line='موكل فاهم… موكل مطمّن'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v27_1400',D=16,preset='bm',seed=2714,bpm=92,trans='3.2,6.4,11,13.2',pat=2),media=['v27_1400.mp4'],title='وضّح لموكلك مدة القضية من الأول | ميزان برو',
 text='«هي القضية هتخلص إمتى؟» ⏳\n\nمن أول مقابلة… وضّح لموكلك 3 حاجات:\n⚖️ القضايا بتاخد وقت… والمدة مش في إيدنا\n🔁 التأجيل وارد وطبيعي… مش معناه إن فيه مشكلة\n📲 وأنا هبلّغك بكل جلسة وإيه اللي حصل فيها\n\nالتوقعات الواضحة بتريّح الطرفين 😌\nشاركه مع زميل 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن تعامل مع الموكلين: «القضية هتخلص إمتى؟» — وضّح من أول مقابلة (المدة مش في إيدنا · التأجيل وارد · هبلّغك بكل جلسة)')

post('p27_1900','''
<div class="glowc" style="width:900px;height:900px;left:90px;top:120px"></div>
<div style="position:absolute;top:150px;right:90px;font-family:Messiri;font-size:260px;line-height:1;color:rgba(217,178,95,.35)">”</div>
<div class="box center" style="top:330px">
 <div class="h1" style="font-size:70px;line-height:1.5">الحق مش بيضيع…<br>بس محتاج حد<br><span class="gold">يعرف يطالب بيه صح</span></div>
 <div class="line" style="width:360px;margin:40px auto 24px"></div>
 <div style="font-size:38px;font-weight:800;color:#c9d4ea">وده شغلك يا متر ⚖️</div>
</div>''',pill='جملة للمحامي ✨',foot='منشن زميل يستاهلها 👇')
add(date=D,time='19:00',kind='post',media=['p27_1900.png'],
 text='«الحق مش بيضيع… بس محتاج حد يعرف يطالب بيه صح» ⚖️\n\nوده شغلك يا متر:\nتحضير… ومتابعة… وكلمة في وقتها 💪\n\nمنشن زميل يستاهلها 👇\nmezan.pro'+TAGS,
 idea='جملة تحفيزية: «الحق مش بيضيع… بس محتاج حد يعرف يطالب بيه صح»')

def bar3(e,t):
    return f'<div class="glass" style="padding:34px 40px;display:flex;align-items:center;gap:30px"><div style="font-size:76px">{e}</div><div style="font-size:54px;font-weight:900">{t}</div></div>'
sflow('s27_1100','''
<div class="tag" style="font-size:40px;align-self:center">سؤال سريع 💬</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">أول حاجة بتبصّلها<br>لما تفتح <span class="gold">ملف قضية</span>؟</div>
<div class="col" style="gap:26px">'''+bar3('⚖️','آخر قرار')+bar3('🗓️','الجلسة الجاية')+bar3('📑','المستندات')+'''</div>''',gap=46)
add(date=D,time='11:00',kind='story',media=['s27_1100.png'],idea='قصة سؤال: أول حاجة بتبصّلها لما تفتح ملف قضية؟ (آخر قرار / الجلسة الجاية / المستندات)')

video('sv27_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">📄❓</div>
 <div style="font-size:70px;font-weight:900;line-height:1.45;margin-top:30px" data-fx="rise" data-at=".5">موكلك جايبلك ورقة<br>و<span class="gold">مش فاكر</span><br>إذا كانت عندك؟</div>
</div>
<div class="sc" data-a="3.4" data-b="8.6">
 <div style="font-size:64px;font-weight:900;line-height:1.5" data-fx="rise" data-at=".1">افتح <span class="gold">ملف قضيته</span><br>على ميزان برو 📂</div>
 <div class="col" style="gap:24px;width:860px;margin-top:50px">
  '''+li('📑','أوراق القضية في مكانها',at='.7',ts=46)+li('🤖','وملخصها بالذكاء الاصطناعي',at='1.3',ts=46)+'''
 </div>
</div>
'''+END_S.format(a='8.4',line='من غير تقليب…<br><span class="gold">تعرف عندك إيه</span> ✅'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv27_1500',D=12,preset='a',seed=2715,bpm=120,trans='3.4,8.4',pat=4),media=['sv27_1500.mp4'],idea='قصة فيديو مشكلة وحلها: موكلك جايبلك ورقة ومش فاكر إذا كانت عندك ← ملف قضيته فيه أوراقها وملخصها')

sflow('s27_2030','''
<div style="font-size:160px;line-height:1">👜➡️🗂️</div>
<div style="font-size:76px;font-weight:900;line-height:1.45">آخر اليوم…<br><span class="gold">فضّي شنطتك</span></div>
<div class="glass" style="padding:40px 30px"><div style="font-size:52px;font-weight:800;line-height:1.6">كل ورقة ترجع<br><span class="gold">لملف قضيتها</span><br>قبل ما تروّح 🌙</div></div>''',gap=46)
add(date=D,time='20:30',kind='story',media=['s27_2030.png'],idea='قصة تنظيم: آخر اليوم فضّي شنطتك — كل ورقة ترجع لملف قضيتها')

# ======================= MON 2026-12-28 =======================
D='2026-12-28'
video('v28_1000','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:130px" data-fx="drop" data-at=".1">☕🗂️</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:66px;margin-top:20px">الإتنين الصبح…<br>و<span class="gold">6 قضايا</span> محتاج تعرف<br>كل واحدة واقفة فين</div>
</div>
<div class="sc" data-a="3.2" data-b="7">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:40px;background:rgba(252,165,165,.15);color:#fca5a5">بالورق بس 😓</div>
 <div class="h2" data-fx="rise" data-at=".4" style="font-size:56px;margin-top:30px;line-height:1.5">6 دوسيهات…<br>تقليب في كل واحد<br>و<span class="gold">القهوة بردت</span></div>
</div>
<div class="sc" data-a="6.8" data-b="11">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:40px;background:rgba(134,239,172,.15);color:#86efac">مع ميزان برو 😌</div>
 <div class="col" style="gap:20px;width:860px;margin-top:30px">
  '''+li('📂','كل قضية ليها ملف على النظام',at='.5',ts=40)+li('🤖','وملخص أوراقها مربوط بالملف',at='1.1',ts=40)+'''
 </div>
</div>
<div class="sc" data-a="10.8" data-b="13.4">
 <div style="font-size:130px" data-fx="pop" data-at=".1">☕</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:66px;margin-top:20px">تبدأ أسبوعك<br><span class="gold">والقهوة لسه سخنة</span></div>
</div>
'''+END_P.format(a='13.2',line='نظام إدارة متكامل لمكاتب المحاماة'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v28_1000',D=16,preset='em',seed=2810,bpm=110,trans='3.2,6.8,10.8,13.2',pat=4),media=['v28_1000.mp4'],title='بداية الأسبوع بالورق ولا مع ميزان برو؟',
 text='الإتنين الصبح… و6 قضايا محتاج تعرف كل واحدة واقفة فين ☕🗂️\n\n😓 بالورق بس: 6 دوسيهات… تقليب في كل واحد… والقهوة بردت\n😌 مع ميزان برو: كل قضية ليها ملف على النظام، وملخص أوراقها بالذكاء الاصطناعي مربوط بالملف\n\nتبدأ أسبوعك والقهوة لسه سخنة ☕\nجرّب 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن قبل/بعد: الإتنين الصبح و6 قضايا — 6 دوسيهات وتقليب ضد ملف لكل قضية وملخص أوراقها')

post('p28_1400','''
<div class="box" style="top:140px;display:flex;align-items:center;gap:30px">
 <div style="flex:none;font-size:120px;line-height:1">🌐</div>
 <div><div class="h1" style="font-size:54px">مستند بلغة <span class="gold">أجنبية</span><br>في قضيتك؟</div></div>
</div>
<div class="box col" style="top:380px;gap:22px">
 '''+li('🤖','استخدم الذكاء الاصطناعي علشان تفهم الفكرة العامة','ترجمة مبدئية تساعدك تعرف المستند بيتكلم عن إيه',ts=34)+li('🔒','شيل الأسماء والأرقام والبيانات الشخصية الأول','بيانات موكلك أمانة',ts=34)+li('📜','وللتقديم الرسمي… ترجمة معتمدة','الترجمة الآلية للفهم بس مش للتقديم',ts=34)+'''
</div>''',pill='ذكاء اصطناعي بأمان 🤖',foot='احفظ البوست 🔖')
add(date=D,time='14:00',kind='post',media=['p28_1400.png'],
 text='مستند بلغة أجنبية في قضيتك؟ 🌐\n\n🤖 استخدم الذكاء الاصطناعي علشان تفهم الفكرة العامة… ترجمة مبدئية تعرّفك المستند بيتكلم عن إيه\n🔒 بس شيل الأسماء والأرقام والبيانات الشخصية الأول\n📜 وللتقديم الرسمي… ترجمة معتمدة، لأن الترجمة الآلية للفهم بس\n\nاحفظ البوست 🔖 وشاركه مع زميل\nmezan.pro'+TAGS,
 idea='نصيحة ذكاء اصطناعي بأمان: مستند بلغة أجنبية — افهم الفكرة بترجمة مبدئية، شيل البيانات، وللتقديم ترجمة معتمدة')

post('p28_1900','''
<div class="box" style="top:140px;display:flex;gap:44px;align-items:center">
 <div style="flex:none;width:330px;border-radius:26px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.45);background:#f4f1e8">
  <div style="background:linear-gradient(160deg,#c94a43,#9e2f2a);color:#fff;text-align:center;font-size:40px;font-weight:900;padding:14px 0">يناير 2027</div>
  <div style="text-align:center;color:#0b1630;font-size:190px;font-weight:900;line-height:1.15;font-family:CairoL">1</div>
  <div style="text-align:center;color:#3a4566;font-size:32px;font-weight:800;padding-bottom:20px">صفحة جديدة</div>
 </div>
 <div><div class="h1" style="font-size:58px">ابدأ السنة<br>و<span class="gold">مكتبك منظّم</span></div><div class="lead" style="font-size:34px;margin-top:14px">مع ميزان برو ⚖️</div></div>
</div>
<div class="box" style="top:620px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px">
 <div class="glass center" style="padding:28px 10px;border:2px solid rgba(217,178,95,.8)"><div style="font-size:30px;font-weight:800">تجربة</div><div class="gold" style="font-size:62px;font-weight:900;line-height:1.3">14 يوم</div><div style="font-size:30px;font-weight:800">مجانًا</div></div>
 <div class="glass center" style="padding:28px 10px"><div style="font-size:30px;font-weight:800">شهري</div><div class="gold" style="font-size:62px;font-weight:900;line-height:1.3">200 ج</div><div style="font-size:30px;font-weight:700;color:var(--mute)">في الشهر</div></div>
 <div class="glass center" style="padding:28px 10px"><div style="font-size:30px;font-weight:800">سنوي</div><div class="gold" style="font-size:62px;font-weight:900;line-height:1.3">2000 ج</div><div style="font-size:30px;font-weight:700;color:var(--mute)">في السنة</div></div>
</div>''',pill='الأسعار 💳')
add(date=D,time='19:00',kind='post',media=['p28_1900.png'],
 text='يناير 2027 قرّب… صفحة جديدة 🗓️\nابدأ السنة ومكتبك منظّم مع ميزان برو ⚖️\n\n🎁 تجربة 14 يوم مجانًا\n💳 شهري 200 ج\n📅 سنوي 2000 ج\n\nادخل جرّب النهارده 👇\nmezan.pro'+TAGS,
 idea='تذكير بالأسعار بتصميم ورقة نتيجة «1 يناير 2027 — صفحة جديدة» + 14 يوم مجانًا · 200 ج · 2000 ج')

sflow('s28_1100','''
<div style="font-size:150px;line-height:1">📝🤝</div>
<div style="font-size:70px;font-weight:900;line-height:1.45">قبل مقابلة موكلك…<br>قوله: «<span class="gold">اكتب أسئلتك</span><br>في ورقة وهاتها»</div>
<div class="glass" style="padding:36px 30px"><div style="font-size:48px;font-weight:800;line-height:1.6">مقابلة أقصر ⏱️<br>ومفيش سؤال بيتنسي ✅</div></div>''',gap=44)
add(date=D,time='11:00',kind='story',media=['s28_1100.png'],idea='قصة تعامل مع الموكلين: خلّي موكلك يكتب أسئلته قبل المقابلة')

video('sv28_1500','''
<div class="sc" data-a="0" data-b="4.2">
 <div style="font-size:150px" data-fx="pop" data-at=".1">⚖️</div>
 <div style="font-size:80px;font-weight:900;line-height:1.45;margin-top:30px" data-fx="rise" data-at=".5">المحامي<br>بيتعرف من <span class="gold">ملفه</span>…</div>
</div>
<div class="sc" data-a="4" data-b="8.6">
 <div style="font-size:80px;font-weight:900;line-height:1.45" data-fx="rise" data-at=".1">قبل ما يتعرف<br>من <span class="gold">مرافعته</span> 🎙️</div>
 <div style="font-size:46px;font-weight:700;color:#c9d4ea;margin-top:40px" data-fx="rise" data-at=".8">التحضير بيبان… حتى لو محدش شافه</div>
</div>
'''+END_S.format(a='8.4',line='صباح التحضير<br><span class="gold">يا متر</span> ☀️'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv28_1500',D=12,preset='gm',seed=2815,bpm=88,trans='4,8.4',pat=1),media=['sv28_1500.mp4'],idea='قصة فيديو اقتباس: «المحامي بيتعرف من ملفه… قبل ما يتعرف من مرافعته»')

sflow('s28_2030','''
<div style="font-size:72px;font-weight:900;line-height:1.4">ميزان برو<br><span class="gold">بيشيل عنك</span> سؤال:</div>
<div class="paper" style="padding:46px 30px;transform:rotate(-2deg)"><div style="font-size:84px;font-weight:900;color:#1b2440;position:relative;display:inline-block">«فين الورقة؟»<div style="position:absolute;left:-10px;right:-10px;top:52%;height:10px;background:#c94a43;border-radius:6px;transform:rotate(-4deg)"></div></div></div>
<div style="font-size:54px;font-weight:800;line-height:1.6">كل ورقة في <span class="gold">ملف قضيتها</span><br>وملخصها مربوط بيها 📂</div>''',gap=56)
add(date=D,time='20:30',kind='story',media=['s28_2030.png'],idea='قصة ميزة: ميزان برو بيشيل عنك سؤال «فين الورقة؟» (مشطوب) — كل ورقة في ملف قضيتها')

json.dump(M,open('mw10a.json','w'),ensure_ascii=False,indent=1);print(len(M))
