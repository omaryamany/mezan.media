from w8a import *

# ======================= WED 2026-12-16 =======================
D='2026-12-16'
video('v16_1000','''
<div class="sc" data-a="0" data-b="3.8">
 <div style="font-size:150px" data-fx="pop" data-at=".1">⚖️</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:78px;margin-top:20px">فاكر <span class="gold">أول قضية</span><br>مسكتها؟</div>
</div>
<div class="sc" data-a="3.6" data-b="12.4">
 <div class="h2" data-fx="rise" data-at=".1" style="font-size:60px;margin-bottom:36px">كان إحساسك إيه؟</div>
 <div class="col" style="gap:22px;width:860px">
  '''+opt('أ','رهبة 😰',.5)+opt('ب','حماس 🔥',.9)+opt('ج','الاتنين مع بعض 😅',1.3)+opt('د','مش فاكر خلاص 🤔',1.7)+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='احكيلنا في الكومنتات 👇'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v16_1000',D=16,preset='d',seed=1610,bpm=112,trans='3.6,12.2',pat=1),media=['v16_1000.mp4'],title='فاكر أول قضية؟ | ميزان برو',
 text='فاكر أول قضية مسكتها؟ ⚖️\nكان إحساسك إيه؟\n\nأ) رهبة 😰\nب) حماس 🔥\nج) الاتنين مع بعض 😅\nد) مش فاكر خلاص 🤔\n\nاكتب الحرف… واحكيلنا الموقف في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن سؤال تفاعلي: فاكر أول قضية مسكتها؟ كان إحساسك إيه؟ (رهبة / حماس / الاتنين / مش فاكر)')

def ph(t):
    return f'<span style="background:rgba(217,178,95,.28);color:#7a5a1c;border-radius:8px;padding:0 10px;font-weight:900">{t}</span>'
post('p16_1400','''
<div class="box" style="top:150px"><div class="h1" style="font-size:54px">رسايل بتتكرر كل يوم؟<br><span class="gold">خلّي الذكاء الاصطناعي يعملك قالب</span> 🤖</div></div>
<div class="box paper" style="top:410px;padding:34px 40px">
 <div style="font-size:26px;font-weight:900;color:#8a6a2c;margin-bottom:12px">📋 قالب: تأكيد ميعاد</div>
 <div style="font-size:34px;font-weight:700;line-height:1.9">أهلًا يا '''+ph('الاسم')+''' 👋<br>بنأكّد ميعادنا يوم '''+ph('اليوم')+''' الساعة '''+ph('الساعة')+'''<br>ياريت تجيب معاك '''+ph('المستندات')+'''</div>
</div>
<div class="box glass" style="top:800px;padding:24px 32px;font-size:30px;font-weight:800;line-height:1.55">🔒 القالب فاضي… والبيانات الحقيقية <span class="gold">إنت اللي بتملاها بنفسك</span></div>''',pill='ذكاء اصطناعي بأمان 🛡️')
add(date=D,time='14:00',kind='post',media=['p16_1400.png'],
 text='رسايل بتتكرر كل يوم؟ خلّي الذكاء الاصطناعي يعملك قالب 🤖📋\n\nزي: تأكيد ميعاد، طلب مستندات، تحديث بعد جلسة…\nاطلب منه القالب بخانات فاضية مكان الاسم والتاريخ والتفاصيل.\n\n🔒 القالب فاضي… والبيانات الحقيقية إنت اللي بتملاها بنفسك، من غير ما تحطها في أي أداة.\n\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='نصيحة ذكاء اصطناعي بأمان: خليه يعمل قوالب للرسايل المتكررة بخانات فاضية وإنت تملا البيانات بنفسك')

def mrow(t,p,s=''):
    ss=f'<div style="font-size:26px;color:#6b7280;font-weight:700">{s}</div>' if s else ''
    return f'<div style="display:flex;align-items:flex-end;gap:16px;padding:16px 0"><div><div style="font-size:42px;font-weight:900">{t}</div>{ss}</div><div style="flex:1;border-bottom:4px dotted rgba(27,36,64,.3);margin-bottom:14px"></div><div style="font-size:46px;font-weight:900;color:#a37a26">{p}</div></div>'
post('p16_1900','''
<div class="box paper" style="top:140px;padding:30px 56px;border:3px double #c9a04e">
 <div class="center"><img src="../logo.svg" width="70" style="filter:brightness(.4) sepia(1) saturate(3)"><div style="font-family:Messiri;font-size:56px;color:#1b2440;margin-top:6px">منيو ميزان برو ☕</div><div style="height:3px;background:linear-gradient(90deg,transparent,#c9a04e,transparent);margin:16px 0 6px"></div></div>
 '''+mrow('🎁 تجربة','مجانًا','14 يوم')+mrow('📅 اشتراك شهري','200 ج')+mrow('🗓️ اشتراك سنوي','2000 ج')+'''
</div>
<div class="box center" style="top:895px;font-size:34px;font-weight:800">اطلب من <span class="url" style="color:var(--gold2)">mezan.pro</span> 👇</div>''',pill='الأسعار 🏷️',foot='ابدأ بالتجربة المجانية')
add(date=D,time='19:00',kind='post',media=['p16_1900.png'],
 text='منيو ميزان برو ☕\n\n🎁 تجربة 14 يوم… مجانًا\n📅 اشتراك شهري… 200 ج\n🗓️ اشتراك سنوي… 2000 ج\n\nنظام إدارة متكامل لمكتب المحاماة، وتلخيص الأوراق بالذكاء الاصطناعي، وسرية البيانات أولوية.\nابدأ بالتجربة المجانية 👇\nmezan.pro'+TAGS,
 idea='تذكير بالأسعار بشكل منيو: تجربة 14 يوم مجانًا · شهري 200 ج · سنوي 2000 ج')

sflow('s16_1100','''
<div style="font-size:150px;line-height:1">⏰</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">هتتأخر على<br>ميعاد مع موكلك؟</div>
<div class="glass" style="padding:40px 30px;border:2px solid rgba(217,178,95,.7)"><div style="font-size:58px;font-weight:900;line-height:1.5">ابعتله <span class="gold">قبلها</span>…<br>مش بعدها 📲</div></div>
<div style="font-size:46px;font-weight:700;color:#c9d4ea;line-height:1.6">رسالة قبل الميعاد…<br>بتحافظ على ثقته</div>''',gap=50)
add(date=D,time='11:00',kind='story',media=['s16_1100.png'],idea='قصة تعامل مع الموكلين: هتتأخر على ميعاد مع موكلك؟ ابعتله قبلها مش بعدها')

video('sv16_1500','''
<div class="sc" data-a="0" data-b="4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🔎</div>
 <div style="font-size:80px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">لو احتجت قضية<br><span class="gold">دلوقتي حالًا</span>…<br>هتلاقيها فين؟</div>
</div>
<div class="sc" data-a="3.8" data-b="8.8">
 <div style="font-size:70px;font-weight:900" data-fx="rise" data-at=".1">في ميزان برو 👇</div>
 <div class="col" style="width:100%;gap:28px;margin-top:50px">
  <div class="glass li" data-fx="right" data-at=".5" style="padding:34px 40px"><div class="ic" style="width:96px;height:96px;font-size:54px">📂</div><div class="t" style="font-size:54px">ملف لكل قضية</div></div>
  <div class="glass li" data-fx="right" data-at="1" style="padding:34px 40px"><div class="ic" style="width:96px;height:96px;font-size:54px">🤖</div><div class="t" style="font-size:54px">ملخص أوراقها جوّاه</div></div>
  <div class="glass li" data-fx="right" data-at="1.5" style="padding:34px 40px"><div class="ic" style="width:96px;height:96px;font-size:54px">🔒</div><div class="t" style="font-size:54px">وسريتها أولوية</div></div>
 </div>
</div>
'''+END_S.format(a='8.6',line='مكتبك<br><span class="gold">في نظام واحد</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv16_1500',D=12,preset='eb',seed=1615,bpm=118,trans='3.8,8.6',pat=4),media=['sv16_1500.mp4'],idea='قصة فيديو ميزة: لو احتجت قضية دلوقتي هتلاقيها فين؟ ← ملف لكل قضية وملخص أوراقها جواه')

sflow('s16_2030','''
<div style="font-size:64px;font-weight:900;line-height:1.4">النهارده <span class="gold">نص الأسبوع</span> ⚖️</div>
<div style="position:relative;height:60px;margin:0 30px"><div style="position:absolute;top:24px;left:0;right:0;height:12px;border-radius:8px;background:rgba(255,255,255,.12)"></div><div style="position:absolute;top:24px;right:0;width:50%;height:12px;border-radius:8px;background:linear-gradient(90deg,var(--gold),var(--gold2))"></div><div style="position:absolute;top:6px;right:calc(50% - 24px);width:48px;height:48px;border-radius:50%;background:var(--gold2)"></div></div>
<div class="glass" style="padding:40px 36px;text-align:right"><div style="font-size:48px;font-weight:900;margin-bottom:20px">بص على قايمة الأسبوع:</div><div style="font-size:44px;font-weight:800;line-height:1.8">✅ اللي خلص… علّم عليه<br>➡️ اللي مش هيلحق… انقله<br>🎯 وركّز في الباقي</div></div>''',gap=50)
add(date=D,time='20:30',kind='story',media=['s16_2030.png'],idea='قصة تنظيم: نص الأسبوع — راجع قايمة الأسبوع (علّم اللي خلص · انقل اللي مش هيلحق · ركّز في الباقي)')

# ======================= THU 2026-12-17 =======================
D='2026-12-17'
def acc(q,a,open_=False):
    st='border:2px solid rgba(217,178,95,.75);background:rgba(217,178,95,.1)' if open_ else ''
    ans=f'<div style="font-size:28px;font-weight:700;color:#c9d4ea;line-height:1.5;margin-top:8px">{a}</div>'
    return f'<div class="glass" style="padding:18px 30px;{st}"><div style="display:flex;justify-content:space-between;align-items:center;gap:20px"><div style="font-size:33px;font-weight:900">{q}</div><div class="gold" style="font-size:40px;font-weight:900">{"−" if open_ else "+"}</div></div>{ans}</div>'
post('p17_1000','''
<div class="box" style="top:150px"><div class="h1" style="font-size:58px">أسئلة <span class="gold">بتوصلنا كتير</span> ❓</div></div>
<div class="box col" style="top:250px;gap:14px">
 '''+acc('الذكاء الاصطناعي بيعمل إيه في ميزان برو؟','بيلخّص أوراق ومستندات القضايا، والملخص بيترِبط بملف القضية.',True)+acc('بيانات موكليني؟','حماية البيانات وسريتها أولوية في النظام 🔒')+acc('أقدر أجرّب الأول؟','أيوه… 14 يوم مجانًا 🎁')+acc('الاشتراك بكام؟','شهري 200 ج · سنوي 2000 ج')+'''
</div>''',pill='أسئلة شائعة 💬',foot='عندك سؤال تاني؟ اكتبه في الكومنتات 👇')
add(date=D,time='10:00',kind='post',media=['p17_1000.png'],
 text='أسئلة بتوصلنا كتير ❓\n\n🤖 الذكاء الاصطناعي بيعمل إيه في ميزان برو؟\nبيلخّص أوراق ومستندات القضايا، والملخص بيترِبط بملف القضية.\n\n🔒 بيانات موكليني؟\nحماية البيانات وسريتها أولوية في النظام.\n\n🎁 أقدر أجرّب الأول؟\nأيوه… 14 يوم مجانًا.\n\n💳 الاشتراك بكام؟\nشهري 200 ج · سنوي 2000 ج\n\nعندك سؤال تاني؟ اكتبه في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='أسئلة شائعة بتصميم أكورديون: الذكاء الاصطناعي بيعمل إيه؟ · البيانات؟ · أجرّب الأول؟ · بكام؟')

video('v17_1400','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="drop" data-at=".1">🚪</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">موكلك جاي المكتب<br><span class="gold">كمان ساعة</span>…</div>
</div>
<div class="sc" data-a="3.4" data-b="7.8">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:40px;background:rgba(252,165,165,.15);color:#fca5a5">قبل 😓</div>
 <div class="col" style="gap:22px;width:860px;margin-top:34px">
  '''+li('🏃','تجري تلمّ الورق من كذا مكان',at='.5',ts=42)+li('🤯','وتحاول تفتكر وصلتوا لفين',at='1',ts=42)+'''
 </div>
</div>
<div class="sc" data-a="7.6" data-b="12.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:40px;background:rgba(134,239,172,.15);color:#86efac">بعد مع ميزان برو 😌</div>
 <div class="col" style="gap:22px;width:860px;margin-top:34px">
  '''+li('📂','تفتح ملف قضيته',at='.5',ts=42)+li('🤖','وتقرا ملخص أوراقها',at='1',ts=42)+li('☕','وتستقبله وانت جاهز',at='1.5',ts=42)+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='جاهز لموكلك… في أي وقت'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v17_1400',D=16,preset='c',seed=1714,bpm=96,trans='3.4,7.6,12.2',pat=3),media=['v17_1400.mp4'],title='موكلك جاي كمان ساعة | ميزان برو',
 text='موكلك جاي المكتب كمان ساعة… 🚪\n\nقبل 😓\n🏃 تجري تلمّ الورق من كذا مكان\n🤯 وتحاول تفتكر وصلتوا لفين\n\nبعد مع ميزان برو 😌\n📂 تفتح ملف قضيته\n🤖 وتقرا ملخص أوراقها\n☕ وتستقبله وانت جاهز\n\nجرّب 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن قبل/بعد: موكلك جاي المكتب كمان ساعة — تلمّ الورق من كذا مكان ضد ملف قضيته وملخص أوراقها')

def vbar(l,t,h):
    return f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:14px"><div class="num" style="width:60px;height:60px;font-size:32px">{l}</div><div style="width:150px;height:{h}px;border-radius:20px 20px 6px 6px;background:linear-gradient(180deg,rgba(243,217,152,.9),rgba(217,178,95,.35));box-shadow:0 0 30px rgba(217,178,95,.25)"></div><div style="font-size:31px;font-weight:900;text-align:center;line-height:1.35;height:90px">{t}</div></div>'
post('p17_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:60px">أطول مذكرة <span class="gold">كتبتها</span>… كام صفحة؟</div></div>
<div class="box" style="top:300px;height:560px;display:flex;gap:16px;align-items:flex-end;border-bottom:3px solid rgba(217,178,95,.5)">
 '''+vbar('أ','أقل من 10',140)+vbar('ب','من 10 لـ 20',240)+vbar('ج','من 20 لـ 50',340)+vbar('د','أكتر من 50 😅',430)+'''
</div>''',pill='سؤال للمحامين 💬',foot='اكتب الحرف في الكومنتات 👇')
add(date=D,time='19:00',kind='post',media=['p17_1900.png'],
 text='سؤال للمحامين 💬\nأطول مذكرة كتبتها… كام صفحة؟ 📝\n\nأ) أقل من 10\nب) من 10 لـ 20\nج) من 20 لـ 50\nد) أكتر من 50 😅\n\nاكتب الحرف في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي بشكل أعمدة متدرجة: أطول مذكرة كتبتها كام صفحة؟')

sflow('s17_1100','''
<div class="gold" style="font-family:Messiri;font-size:300px;line-height:.7;height:170px">“</div>
<div style="font-size:92px;font-weight:900;line-height:1.4"><span class="gold">الهدوء</span> في الرد…<br>بيكسب أكتر من<br>الصوت العالي</div>
<div class="line" style="width:320px;margin:10px auto"></div>
<div style="font-size:46px;color:#c9d4ea;font-weight:700">صباحك هادي يا متر 🤍</div>''',gap=40)
add(date=D,time='11:00',kind='story',media=['s17_1100.png'],idea='قصة اقتباس: «الهدوء في الرد… بيكسب أكتر من الصوت العالي»')

def no(t,at):
    return f'<div class="glass li" data-fx="right" data-at="{at}" style="padding:30px 36px;border-color:rgba(252,165,165,.4)"><div class="ic" style="width:90px;height:90px;font-size:50px;background:rgba(252,165,165,.14);border-color:rgba(252,165,165,.35)">✋</div><div class="t" style="font-size:48px;text-align:right">{t}</div></div>'
video('sv17_1500','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤖</div>
 <div style="font-size:78px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5"><span class="gold">3 حاجات</span><br>متطلبهاش من<br>الذكاء الاصطناعي</div>
</div>
<div class="sc" data-a="3.2" data-b="9">
 <div class="col" style="width:100%;gap:30px">
  '''+no('القرار النهائي في القضية','.3')+no('رقم مادة من غير ما تراجعه','1.2')+no('تحليل بيانات موكل حقيقية','2.1')+'''
 </div>
</div>
'''+END_S.format(a='8.8',line='مساعد كويس…<br><span class="gold">والقرار ليك</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv17_1500',D=12,preset='e',seed=1715,bpm=106,trans='3.2,8.8',pat=1),media=['sv17_1500.mp4'],idea='قصة فيديو ذكاء اصطناعي بأمان: 3 حاجات متطلبهاش منه (القرار النهائي · رقم مادة من غير مراجعة · بيانات موكل حقيقية)')

sflow('s17_2030','''
<div style="font-size:60px;font-weight:900;line-height:1.4">السنة الجديدة <span class="gold">قرّبت</span> 🎉</div>
<div style="align-self:center;display:flex;gap:20px;direction:ltr">'''+''.join(f'<div class="glass" style="width:170px;height:220px;display:grid;place-items:center;font-family:CairoL;font-weight:700;font-size:150px;color:var(--gold2)">{c}</div>' for c in '2027')+'''</div>
<div style="font-size:54px;font-weight:900;line-height:1.45">ابدأها ومكتبك <span class="gold">منظّم</span></div>
<div class="glass" style="padding:32px;font-size:44px;font-weight:800;line-height:1.6">🎁 جرّب 14 يوم مجانًا<br>وبعدها شهري <span class="gold">200 ج</span> أو سنوي <span class="gold">2000 ج</span></div>''',gap=46)
add(date=D,time='20:30',kind='story',media=['s17_2030.png'],idea='قصة أسعار: السنة الجديدة قرّبت (2027) ابدأها ومكتبك منظّم — 14 يوم مجانًا + 200 ج / 2000 ج')

# ======================= FRI 2026-12-18 =======================
D='2026-12-18'
video('v18_1000','''
<div class="sc" data-a="0" data-b="3.6">
 <div class="pill" data-fx="rise" data-at=".1" style="font-size:30px">جملة الجمعة ✨</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:88px;margin-top:30px">قيمة المحامي…</div>
</div>
<div class="sc" data-a="3.4" data-b="7.6">
 <div class="lead" data-fx="rise" data-at=".1" style="font-size:50px">مش في</div>
 <div class="h1" data-fx="pop" data-at=".5" style="font-size:96px;margin-top:10px"><span style="position:relative">عدد القضايا<span data-fx="strike" data-at="1.3" style="position:absolute;left:-10px;right:-10px;top:52%;height:10px;background:#fca5a5;border-radius:6px;transform-origin:right"></span></span></div>
</div>
<div class="sc" data-a="7.4" data-b="12.4">
 <div class="lead" data-fx="rise" data-at=".1" style="font-size:50px">لكن في</div>
 <div class="h1" data-fx="pop" data-at=".5" style="font-size:88px;margin-top:10px"><span class="gold">اهتمامه بكل واحدة</span> 🤍</div>
</div>
'''+END_P.format(a='12.2',line='جمعة مباركة يا متر 🤍'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v18_1000',D=16,preset='f',seed=1810,bpm=84,trans='3.4,7.4,12.2',pat=2),media=['v18_1000.mp4'],title='جملة الجمعة | ميزان برو',
 text='«قيمة المحامي مش في عدد القضايا… لكن في اهتمامه بكل واحدة» 🤍\n\nكل ملف وراه إنسان مستني ومطمّن فيك.\n\nجمعة مباركة يا متر 🤍\nmezan.pro'+TAGS,
 idea='فيديو موشن جملة الجمعة: «قيمة المحامي مش في عدد القضايا… لكن في اهتمامه بكل واحدة»')

post('p18_1400','''
<div class="glowc" style="width:900px;height:900px;left:90px;top:120px"></div>
<div class="center" style="position:absolute;top:170px;left:60px;right:60px">
 <div class="tag" style="font-size:30px">18 ديسمبر</div>
 <div class="h1" style="font-size:66px;margin-top:24px">اليوم العالمي<br><span class="gold">للغة العربية</span></div>
 <div style="font-family:Messiri;font-size:200px;line-height:1.1;margin-top:10px" class="gold">ض</div>
 <div class="lead" style="font-size:36px;margin-top:6px">لغتنا… أداة شغلنا كل يوم<br>في كل مذكرة ومرافعة ✍️</div>
</div>''',pill='مناسبة 🎉',foot='كل سنة ولغتنا الجميلة بخير')
add(date=D,time='14:00',kind='post',media=['p18_1400.png'],
 text='النهارده 18 ديسمبر… اليوم العالمي للغة العربية 🎉\n\nلغتنا هي أداة شغلنا كل يوم… في كل مذكرة ومرافعة ✍️\nكل سنة ولغتنا الجميلة بخير 🤍\n\nإيه أكتر كلمة عربية بتحبها في لغة القانون؟ قولنا 👇\nmezan.pro'+TAGS,
 idea='تهنئة مناسبة: اليوم العالمي للغة العربية 18 ديسمبر — لغتنا أداة شغلنا في كل مذكرة ومرافعة')

def fold(e,t,s):
    return f'<div style="flex:1;display:flex;flex-direction:column"><div style="width:55%;height:36px;border-radius:14px 14px 0 0;background:rgba(217,178,95,.55)"></div><div class="glass center" style="border-radius:0 18px 18px 18px;padding:30px 14px;border-color:rgba(217,178,95,.45)"><div style="font-size:72px">{e}</div><div style="font-size:34px;font-weight:900;margin-top:8px">{t}</div><div style="font-size:24px;color:var(--mute);margin-top:4px;line-height:1.5">{s}</div></div></div>'
post('p18_1900','''
<div class="box" style="top:150px"><div class="h1" style="font-size:56px">اعمل <span class="gold">ركن مراجع</span> في مكتبك 📚</div><div class="lead" style="font-size:32px;margin-top:6px">ومتبدأش أي مذكرة من صفحة فاضية</div></div>
<div class="box" style="top:400px;display:flex;gap:22px">
 '''+fold('📝','صيغ مذكراتك','مرتّبة حسب نوع القضية')+fold('📋','قوالب الرسايل','للموكلين والزملاء')+fold('✅','تشيك ليستات','لكل إجراء بتكرّره')+'''
</div>
<div class="box glass center" style="top:810px;padding:22px 30px;font-size:31px;font-weight:800">🔒 شيل منها أي بيانات موكلين… <span class="gold">وخليها قوالب نضيفة</span></div>''',pill='نصيحة تنظيم 📌',foot='احفظ البوست 🔖')
add(date=D,time='19:00',kind='post',media=['p18_1900.png'],
 text='اعمل «ركن مراجع» في مكتبك 📚… ومتبدأش أي مذكرة من صفحة فاضية\n\nفيه:\n📝 صيغ مذكراتك مرتّبة حسب نوع القضية\n📋 قوالب الرسايل للموكلين والزملاء\n✅ تشيك ليستات لكل إجراء بتكرّره\n\n🔒 وشيل منها أي بيانات موكلين… وخليها قوالب نضيفة.\n\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='نصيحة تنظيم: اعمل «ركن مراجع» في مكتبك (صيغ مذكرات · قوالب رسايل · تشيك ليستات) من غير بيانات موكلين')

sflow('s18_1100','''
<div style="align-self:center;width:300px;height:300px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,rgba(217,178,95,.3),rgba(217,178,95,.05) 70%);border:4px solid rgba(217,178,95,.8);font-size:160px">🔐</div>
<div style="font-size:70px;font-weight:900;line-height:1.4">أسرار موكلينك<br><span class="gold">أمانة</span></div>
<div class="glass" style="padding:36px;font-size:48px;font-weight:800;line-height:1.55">وفي ميزان برو<br>حماية البيانات وسريتها<br><span class="gold">أولوية</span> 🔒</div>''',gap=50)
add(date=D,time='11:00',kind='story',media=['s18_1100.png'],idea='قصة ميزة: أسرار موكلينك أمانة — حماية البيانات وسريتها أولوية (قفل في دايرة دهبي)')

video('sv18_1500','''
<div class="sc" data-a="0" data-b="3.8">
 <div style="font-size:150px" data-fx="pop" data-at=".1">📲</div>
 <div style="font-size:80px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">قبل ما تقفل<br><span class="gold">الأسبوع</span>…</div>
</div>
<div class="sc" data-a="3.6" data-b="8.8">
 <div style="font-size:58px;font-weight:900;line-height:1.45" data-fx="rise" data-at=".1">موكل جلسته <span class="gold">الأسبوع الجاي</span>؟<br>ابعتله سطرين 👇</div>
 <div data-fx="rise" data-at=".8" style="margin-top:50px;background:#dcf8c6;color:#1b2440;border-radius:30px 30px 8px 30px;padding:36px 40px;font-size:50px;font-weight:800;line-height:1.6;text-align:right;box-shadow:0 14px 40px rgba(0,0,0,.3)">جلستك يوم ……… 📅<br>ولو فيه أي جديد هبلّغك 🤝</div>
</div>
'''+END_S.format(a='8.6',line='سطرين…<br><span class="gold">وموكلك مطمّن</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv18_1500',D=12,preset='a',seed=1815,bpm=92,trans='3.6,8.6',pat=0),media=['sv18_1500.mp4'],idea='قصة فيديو تعامل مع الموكلين: قبل ما تقفل الأسبوع ابعت سطرين لأي موكل جلسته الأسبوع الجاي')

sflow('s18_2030','''
<div class="tag" style="font-size:40px;align-self:center">سؤال بيتسأل كتير ❓</div>
<div class="glass" style="padding:40px 36px"><div style="font-size:66px;font-weight:900;line-height:1.4">أبدأ مع<br>ميزان برو <span class="gold">منين</span>؟</div></div>
<div class="col" style="gap:26px">
 <div style="font-size:54px;font-weight:800"><span class="num" style="display:inline-grid;width:70px;height:70px;font-size:38px;vertical-align:middle;margin-left:16px">1</span>ادخل الموقع 👇</div>
 <div style="font-size:54px;font-weight:800"><span class="num" style="display:inline-grid;width:70px;height:70px;font-size:38px;vertical-align:middle;margin-left:16px">2</span>جرّب <span class="gold">14 يوم مجانًا</span> 🎁</div>
</div>''',gap=50)
add(date=D,time='20:30',kind='story',media=['s18_2030.png'],idea='قصة أسئلة شائعة: أبدأ مع ميزان برو منين؟ ادخل الموقع ← جرّب 14 يوم مجانًا')

json.dump(M,open('mw8.json','w'),ensure_ascii=False,indent=1);print(len(M))
