from w4c import *

def chk(on,t,s=''):
    box='<div style="flex:none;width:96px;height:96px;border-radius:22px;display:grid;place-items:center;font-size:62px;font-weight:900;'+('background:linear-gradient(160deg,var(--gold2),var(--gold) 60%,#b88d3a);color:var(--navy)">✓' if on else 'border:4px solid rgba(255,255,255,.35)">')+'</div>'
    ss=f'<div style="font-size:34px;color:var(--mute);margin-top:4px">{s}</div>' if s else ''
    st='border:3px solid rgba(217,178,95,.85);background:rgba(217,178,95,.14)' if on else ''
    return f'<div class="glass" style="padding:34px 40px;display:flex;align-items:center;gap:36px;text-align:right;{st}">{box}<div><div style="font-size:56px;font-weight:900">{t}</div>{ss}</div></div>'

# ======================= SAT 2026-12-12 =======================
D='2026-12-12'
def stat(e,t,at):
    return f'<div class="glass center" data-fx="pop" data-at="{at}" style="padding:34px 20px"><div style="font-size:96px">{e}</div><div style="font-size:46px;font-weight:900;margin-top:10px">{t}</div></div>'
video('v12_1000','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="drop" data-at=".1">📋</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:78px;margin-top:20px">عندك قضايا كتير…<br>وكل واحدة <span class="gold">واقفة فين</span>؟</div>
</div>
<div class="sc" data-a="3.4" data-b="9.8">
 <div class="h2" data-fx="rise" data-at=".1" style="margin-bottom:40px">قسّمها على <span class="gold">4 خانات</span> 🗂️</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;width:840px">
  '''+stat('🆕','جديدة','.6')+stat('⚙️','شغّالة','1.1')+stat('⏳','مستنية حكم','1.6')+stat('✅','خلصت','2.1')+'''
 </div>
</div>
<div class="sc" data-a="9.6" data-b="12.4">
 <div class="h1" data-fx="rise" data-at=".2" style="font-size:80px">بصّة واحدة…</div>
 <div class="h1" data-fx="rise" data-at=".7" style="font-size:80px;margin-top:10px"><span class="gold">وتعرف مكتبك فين</span> 👀</div>
</div>
'''+END_P.format(a='12.2',line='مكتبك كله… في نظام واحد'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v12_1000',D=16,preset='a',seed=1210,bpm=98,trans='3.4,9.6,12.2',pat=1),media=['v12_1000.mp4'],title='4 خانات لكل قضاياك | ميزان برو',
 text='عندك قضايا كتير… وكل واحدة واقفة فين؟ 📋\n\nقسّمها على 4 خانات:\n🆕 جديدة\n⚙️ شغّالة\n⏳ مستنية حكم\n✅ خلصت\n\nوكل ما قضية تتحرك… انقلها لخانتها.\nبصّة واحدة وتعرف مكتبك فين 👀\n\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='فيديو موشن نصيحة تنظيم: قسّم قضاياك على 4 خانات حسب حالتها (جديدة · شغّالة · مستنية حكم · خلصت)')

def bagopt(l,e,t):
    return f'<div class="glass center" style="padding:34px 10px 30px;display:flex;flex-direction:column;align-items:center;gap:14px"><div class="num" style="width:64px;height:64px;font-size:34px">{l}</div><div style="font-size:92px;line-height:1.1">{e}</div><div style="font-size:34px;font-weight:900;line-height:1.35">{t}</div></div>'
post('p12_1400','''
<div class="box center" style="top:165px"><div style="font-size:110px;line-height:1">🎒</div><div class="h1" style="font-size:62px;margin-top:16px">يوم الجلسة…<br>إيه اللي <span class="gold">مستحيل تنساه</span>؟</div></div>
<div class="box" style="top:520px;display:grid;grid-template-columns:repeat(4,1fr);gap:20px">
 '''+bagopt('أ','📒','الأجندة')+bagopt('ب','🔋','الشاحن')+bagopt('ج','📄','صورة<br>التوكيل')+bagopt('د','🖊️','القلم<br>بتاعي')+'''
</div>''',pill='سؤال للمحامين 💬',foot='اكتب الحرف في الكومنتات 👇')
add(date=D,time='14:00',kind='post',media=['p12_1400.png'],
 text='سؤال للمحامين 💬\nيوم الجلسة… إيه اللي مستحيل تنساه؟ 🎒\n\nأ) 📒 الأجندة\nب) 🔋 الشاحن\nج) 📄 صورة التوكيل\nد) 🖊️ القلم بتاعي\n\nاكتب الحرف في الكومنتات 👇 ولو عندك حاجة تانية قولنا عليها\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي: يوم الجلسة إيه اللي مستحيل تنساه؟ (الأجندة / الشاحن / صورة التوكيل / القلم)')

def sat(x,y,e,t):
    return f'<div class="glass center" style="position:absolute;left:{x}px;top:{y}px;width:300px;padding:22px 16px"><div style="font-size:64px">{e}</div><div style="font-size:30px;font-weight:900;line-height:1.35;margin-top:6px">{t}</div></div>'
post('p12_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:60px">ميزان برو… <span class="gold">مكتبك في دايرة واحدة</span></div></div>
<div style="position:absolute;left:290px;top:330px;width:500px;height:500px;border:3px dashed rgba(217,178,95,.45);border-radius:50%"></div>
<div style="position:absolute;left:420px;top:460px;width:240px;height:240px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,rgba(217,178,95,.28),rgba(217,178,95,.06) 70%);border:3px solid rgba(217,178,95,.8)"><div class="center"><img src="../logo.svg" width="96"><div class="gold" style="font-family:Messiri;font-size:34px;margin-top:4px">مكتبك</div></div></div>
'''+sat(80,330,'🗂️','إدارة متكاملة<br>(ERP)')+sat(700,330,'📂','ملف<br>لكل قضية')+sat(80,690,'🤖','تلخيص الأوراق<br>بالذكاء الاصطناعي')+sat(700,690,'🔒','سرية البيانات<br>أولوية'),pill='ميزة ✨')
add(date=D,time='19:00',kind='post',media=['p12_1900.png'],
 text='ميزان برو… مكتبك كله في دايرة واحدة ⚖️\n\n🗂️ نظام إدارة متكامل (ERP) لمكتب المحاماة\n📂 ملف لكل قضية\n🤖 تلخيص أوراق ومستندات القضية بالذكاء الاصطناعي… والملخص مربوط بملفها\n🔒 وحماية البيانات وسريتها أولوية\n\nجرّبه 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='ميزة بتصميم دايرة: المكتب في النص وحواليه (ERP · ملف لكل قضية · تلخيص بالذكاء الاصطناعي · سرية البيانات)')

sflow('s12_1100','''
<div class="gold" style="font-family:Messiri;font-size:300px;line-height:.7;height:170px">“</div>
<div style="font-size:96px;font-weight:900;line-height:1.4">المحامي الكويس<br><span class="gold">بيسأل كتير</span><br>قبل ما يتكلم</div>
<div class="line" style="width:320px;margin:10px auto"></div>
<div style="font-size:46px;color:#c9d4ea;font-weight:700">صباح الخير يا متر ☀️</div>''',gap=40)
add(date=D,time='11:00',kind='story',media=['s12_1100.png'],idea='قصة اقتباس: «المحامي الكويس بيسأل كتير قبل ما يتكلم»')

video('sv12_1500','''
<div class="sc" data-a="0" data-b="4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤔</div>
 <div style="font-size:84px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">موكلك مش فاهم<br><span class="gold">المصطلح</span>؟</div>
</div>
<div class="sc" data-a="3.8" data-b="8.4">
 <div style="font-size:72px;font-weight:900;line-height:1.4" data-fx="rise" data-at=".1">اشرحه <span class="gold">بكلام بسيط</span> 💬</div>
 <div class="glass" data-fx="rise" data-at=".8" style="margin-top:60px;padding:46px 40px;width:100%">
  <div style="font-size:46px;color:var(--mute);font-weight:700">مثلًا:</div>
  <div style="font-size:66px;font-weight:900;margin-top:16px"><span class="gold">الاستئناف</span></div>
  <div style="font-size:56px;font-weight:800;line-height:1.5;margin-top:10px">محكمة أعلى<br>بتنظر القضية تاني</div>
 </div>
</div>
'''+END_S.format(a='8.2',line='الموكل اللي فاهم…<br><span class="gold">بيطمّن أكتر</span> 🤝'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv12_1500',D=12,preset='g',seed=1215,bpm=114,trans='3.8,8.2',pat=2),media=['sv12_1500.mp4'],idea='قصة فيديو تعامل مع الموكلين: موكلك مش فاهم المصطلح؟ اشرحه بكلام بسيط (مثال: الاستئناف)')

sflow('s12_2030','''
<div style="font-size:66px;font-weight:900;line-height:1.35">خطتك مع<br><span class="gold">ميزان برو</span> 📝</div>
'''+chk(True,'ابدأ بـ 14 يوم مجانًا','جرّب الأول')+chk(False,'شهري <span class="gold">200 ج</span>')+chk(False,'سنوي <span class="gold">2000 ج</span>')+'''
<div style="font-size:42px;font-weight:700;color:#c9d4ea">وبعد التجربة… اختار اللي يناسبك</div>''',gap=34)
add(date=D,time='20:30',kind='story',media=['s12_2030.png'],idea='قصة أسعار بشكل مربعات اختيار: ☑ 14 يوم مجانًا ☐ شهري 200 ج ☐ سنوي 2000 ج')

# ======================= SUN 2026-12-13 =======================
D='2026-12-13'
def bub(t,me=True,st=''):
    bg='background:#dcf8c6;color:#1b2440;border-radius:26px 26px 6px 26px' if me else 'background:#fff;color:#1b2440;border-radius:26px 26px 26px 6px'
    return f'<div style="{bg};padding:22px 28px;font-size:31px;font-weight:700;line-height:1.6;box-shadow:0 10px 30px rgba(0,0,0,.25);{st}">{t}</div>'
def lab(n,t):
    return f'<div style="display:flex;align-items:center;gap:16px"><div class="num" style="width:54px;height:54px;font-size:28px">{n}</div><div style="font-size:31px;font-weight:800">{t}</div></div>'
post('p13_1000','''
<div class="box" style="top:150px"><div class="h1" style="font-size:58px">الجلسة اتأجلت؟<br><span class="gold">ابعت لموكلك رسالة فيها 3 حاجات</span></div></div>
<div class="box row" style="top:400px;gap:34px;align-items:center">
 <div class="col" style="flex:none;width:330px;gap:44px">'''+lab(1,'الميعاد الجديد')+lab(2,'السبب باختصار')+lab(3,'المطلوب منه')+'''</div>
 <div style="flex:1;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:30px;padding:30px 28px">
  '''+bub('أهلًا يا فندم 👋<br><b>1)</b> الجلسة اتأجلت لـ ……… 📅<br><b>2)</b> علشان ……… (باختصار)<br><b>3)</b> محتاجين منك ……… قبلها 📄')+'''
  <div style="font-size:22px;color:var(--mute);margin-top:10px;text-align:left">✓✓</div>
 </div>
</div>
<div class="box center" style="top:860px;font-size:32px;font-weight:800">رسالة في دقيقة… <span class="gold">وموكلك مطمّن</span> 🤍</div>''',pill='مع الموكلين 🤝',foot='احفظ القالب 🔖')
add(date=D,time='10:00',kind='post',media=['p13_1000.png'],
 text='الجلسة اتأجلت؟ ابعت لموكلك رسالة فيها 3 حاجات 📩\n\n1️⃣ الميعاد الجديد 📅\n2️⃣ السبب باختصار\n3️⃣ المطلوب منه قبلها 📄\n\nرسالة في دقيقة… وموكلك مطمّن ومش هيتصل يسأل 🤍\nاحفظ القالب 🔖\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: الجلسة اتأجلت؟ رسالة للموكل فيها 3 حاجات (الميعاد الجديد · السبب · المطلوب منه) بشكل فقاعة شات')

video('v13_1400','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤖✍️</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">عايز الذكاء الاصطناعي<br>يكتب <span class="gold">بأسلوبك</span>؟</div>
</div>
<div class="sc" data-a="3.4" data-b="7.2">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">1</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:64px">اديله <span class="gold">مثال قصير</span><br>من كتابتك</div>
</div>
<div class="sc" data-a="7" data-b="10.2">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">2</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:64px">⚠️ من غير <span class="gold">أسماء</span><br>أو أرقام أو بيانات موكلين</div>
</div>
<div class="sc" data-a="10" data-b="12.4">
 <div class="num" data-fx="pop" data-at=".1" style="width:100px;height:100px;font-size:54px">3</div>
 <div class="h2" data-fx="rise" data-at=".4" style="margin-top:30px;font-size:64px">وراجع اللي يكتبه…<br><span class="gold">والقرار ليك</span> ✅</div>
</div>
'''+END_P.format(a='12.2',line='الذكاء الاصطناعي مساعد… وإنت المحامي'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v13_1400',D=16,preset='e',seed=1314,bpm=104,trans='3.4,7,10,12.2',pat=0),media=['v13_1400.mp4'],title='خلّي الذكاء الاصطناعي يكتب بأسلوبك | ميزان برو',
 text='عايز الذكاء الاصطناعي يكتب بأسلوبك؟ 🤖✍️\n\n1️⃣ اديله مثال قصير من كتابتك\n2️⃣ ⚠️ من غير أسماء أو أرقام أو أي بيانات موكلين\n3️⃣ وراجع اللي يكتبه… والقرار ليك ✅\n\nالذكاء الاصطناعي مساعد… وإنت المحامي.\nشاركها مع زميل 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن ذكاء اصطناعي بأمان: اديله مثال قصير من كتابتك علشان يكتب بأسلوبك — من غير بيانات موكلين — وراجع')

def side2(tag,c,items,bg):
    its=''.join(f'<div style="font-size:31px;font-weight:700;line-height:1.5">{i}</div>' for i in items)
    return f'<div class="glass" style="flex:1;padding:30px 30px;{bg}"><div class="tag" style="font-size:30px;{c}">{tag}</div><div class="col" style="margin-top:22px;gap:20px">{its}</div></div>'
post('p13_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:58px">قضية فيها <span class="gold">5 أطراف</span>… 😵‍💫</div><div class="lead" style="font-size:32px;margin-top:6px">ولكل طرف ورق ومستندات</div></div>
<div class="box row" style="top:390px;gap:26px">
 '''+side2('قبل 😓','background:rgba(252,165,165,.15);color:#fca5a5',['📄 ورق كل طرف في دوسيه','🔍 تقلّب علشان تفتكر مين قال إيه','🧠 والصورة الكاملة في دماغك بس'],'border-color:rgba(252,165,165,.35)')+side2('بعد 😌','background:rgba(134,239,172,.15);color:#86efac',['📂 ملف واحد للقضية','🤖 ملخص أوراقها بالذكاء الاصطناعي','🔗 والملخص مربوط بملفها'],'border:2px solid rgba(134,239,172,.45)')+'''
</div>
<div class="box center" style="top:860px;font-size:32px;font-weight:800">القضية المعقّدة… <span class="gold">محتاجة ملف منظّم</span></div>''',pill='قبل / بعد ⚖️')
add(date=D,time='19:00',kind='post',media=['p13_1900.png'],
 text='قضية فيها 5 أطراف… ولكل طرف ورق ومستندات 😵‍💫\n\nقبل 😓\n📄 ورق كل طرف في دوسيه\n🔍 تقلّب علشان تفتكر مين قال إيه\n🧠 والصورة الكاملة في دماغك بس\n\nبعد مع ميزان برو 😌\n📂 ملف واحد للقضية\n🤖 ملخص أوراقها بالذكاء الاصطناعي\n🔗 والملخص مربوط بملفها\n\nجرّبه 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='قبل/بعد: قضية فيها 5 أطراف — دوسيه لكل طرف ضد ملف واحد وملخص أوراقها مربوط بيه')

sflow('s13_1100','''
<div style="font-size:64px;font-weight:900;line-height:1.4">أي ورقة توصلك…<br><span class="gold">اكتب عليها تاريخ استلامها</span></div>
<div style="align-self:center;transform:rotate(-6deg);border:8px solid #c0473f;border-radius:24px;padding:30px 50px;color:#e0665c">
 <div style="font-size:70px;font-weight:900">استُلم ✓</div>
 <div class="url" style="font-size:66px;margin-top:6px;color:#e0665c">__ / __ / ____</div>
</div>
<div style="font-size:48px;font-weight:700;color:#c9d4ea;line-height:1.6">ثانية واحدة دلوقتي…<br>بتوفّر عليك <span class="gold">سؤال</span> بعدين</div>''',gap=70)
add(date=D,time='11:00',kind='story',media=['s13_1100.png'],idea='قصة تنظيم: اكتب تاريخ الاستلام على أي ورقة توصلك (ختم «استُلم»)')

video('sv13_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">😮‍💨</div>
 <div style="font-size:84px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">تعبت في<br><span class="gold">نص اليوم</span>…</div>
</div>
<div class="sc" data-a="3.4" data-b="8.6">
 <div style="font-size:66px;font-weight:900" data-fx="rise" data-at=".1">بتعمل إيه؟</div>
 <div class="col" style="width:100%;gap:28px;margin-top:50px">
  '''+opt(1,'تتمشى شوية 🚶',.5)+opt(2,'فنجان قهوة ☕',.9)+opt(3,'تكلّم زميل 📞',1.3)+opt(4,'تكمّل عادي 😅',1.7)+'''
 </div>
</div>
'''+END_S.format(a='8.4',line='ابعتلنا <span class="gold">رقمك</span><br>في رسالة 📩'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv13_1500',D=12,preset='f',seed=1315,bpm=120,trans='3.4,8.4',pat=3),media=['sv13_1500.mp4'],idea='قصة فيديو سؤال: تعبت في نص اليوم… بتعمل إيه؟ (تتمشى / قهوة / تكلّم زميل / تكمّل)')

sflow('s13_2030','''
<div style="font-size:180px;line-height:1">🗺️</div>
<div style="font-size:72px;font-weight:900;line-height:1.4">ملخص القضية<br>= <span class="gold">الخريطة</span></div>
<div style="font-size:48px;font-weight:700;color:#c9d4ea;line-height:1.6">شوف الخريطة الأول…<br>وبعدين ادخل في التفاصيل</div>
<div class="glass" style="padding:30px;font-size:42px;font-weight:800;line-height:1.6">🤖 ملخص بالذكاء الاصطناعي<br>📂 مربوط بملف القضية</div>''',gap=44)
add(date=D,time='20:30',kind='story',media=['s13_2030.png'],idea='قصة ميزة: ملخص القضية = الخريطة — شوفها الأول وبعدين ادخل في التفاصيل')

# ======================= MON 2026-12-14 =======================
D='2026-12-14'
video('v14_1000b','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:150px" data-fx="drop" data-at=".1">📓</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">لخّصت القضية بإيدك<br>في <span class="gold">كشكول</span>…</div>
</div>
<div class="sc" data-a="3.2" data-b="6.6">
 <div style="font-size:160px" data-fx="pop" data-at=".1">😱</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:84px;margin-top:20px">والكشكول <span class="gold">ضاع</span></div>
</div>
<div class="sc" data-a="6.4" data-b="12.4">
 <div class="lead" data-fx="rise" data-at=".1" style="font-size:44px">الحل؟ 👇</div>
 <div class="col" style="gap:24px;width:860px;margin-top:30px">
  '''+li('🤖','ملخص الأوراق بالذكاء الاصطناعي',at='.5',ts=44)+li('📂','محفوظ في ملف القضية',at='1',ts=44)+li('🔒','وسرية البيانات أولوية',at='1.5',ts=44)+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='ملخصك في مكانه… دايمًا'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v14_1000b',D=16,preset='gm',seed=1410,bpm=94,trans='3.2,6.4,12.2',pat=4),media=['v14_1000b.mp4'],title='الكشكول ضاع؟ | ميزان برو',
 text='لخّصت القضية بإيدك في كشكول… والكشكول ضاع 😱📓\n\nفي ميزان برو:\n🤖 أوراق ومستندات القضية بتتلخّص بالذكاء الاصطناعي\n📂 والملخص محفوظ في ملف القضية نفسها\n🔒 وحماية البيانات وسريتها أولوية\n\nملخصك في مكانه… دايمًا.\nجرّب 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن مشكلة وحلها: لخّصت القضية في كشكول والكشكول ضاع ← ملخص بالذكاء الاصطناعي محفوظ في ملف القضية')

post('p14_1400_1','''
<div class="glowc" style="width:800px;height:800px;left:140px;top:200px"></div>
<div class="center" style="position:absolute;top:190px;left:60px;right:60px">
 <div style="display:inline-grid;place-items:center;width:190px;height:190px;border-radius:40px;background:rgba(217,178,95,.12);border:2px solid rgba(217,178,95,.5);font-size:100px">⏳</div>
 <div class="h1" style="font-size:70px;margin-top:30px">قضية <span class="gold">واقفة</span><br>من فترة طويلة؟</div>
 <div class="lead" style="margin-top:16px;font-size:34px">فيه ميعاد لازم تكون عارفه 👇</div>
</div>''',pill='معلومة إجرائية ⚖️',foot='اسحب ←',dots=(1,3))
post('p14_1400_2','''
<div class="box" style="top:170px"><div class="tag" style="font-size:28px">قانون المرافعات · المادة 140</div><div class="h2" style="font-size:54px;margin-top:20px">انقضاء الخصومة</div></div>
<div class="box paper" style="top:390px;padding:40px 44px">
 <div style="font-size:40px;font-weight:800;line-height:1.75">«فى جميع الأحوال تنقضي الخصومة<br>بمضي <span style="color:#a37a26;font-weight:900">سنتين</span> على آخر إجراء صحيح فيها»</div>
</div>
<div class="box glass" style="top:720px;padding:26px 34px;font-size:32px;font-weight:700;line-height:1.6">📌 ومع ذلك… الحكم ده <span class="gold">ما بيسريش</span> على الطعن بطريق النقض.</div>''',pill='معلومة إجرائية ⚖️',foot='اسحب ←',dots=(2,3))
post('p14_1400_3','''
<div class="box" style="top:170px"><div class="h2" style="font-size:54px">إزاي <span class="gold">متتفاجئش</span>؟ 💡</div></div>
<div class="box col" style="top:320px;gap:24px">
 '''+li('📅','اكتب تاريخ آخر إجراء في ملف كل قضية','وحدّثه مع كل خطوة',ts=36)+li('🔎','راجع القضايا الواقفة مرة كل شهر','واسأل: آخر إجراء كان إمتى؟',ts=36)+li('📖','ارجع للنص والأحكام في حالتك','قبل أي قرار',ts=36)+'''
</div>''',pill='معلومة إجرائية ⚖️',dots=(3,3),foot='احفظ البوست 🔖')
add(date=D,time='14:00',kind='post',media=['p14_1400_1.png','p14_1400_2.png','p14_1400_3.png'],
 text='معلومة إجرائية ⚖️ — انقضاء الخصومة\n\nالمادة 140 من قانون المرافعات:\n«فى جميع الأحوال تنقضي الخصومة بمضي سنتين على آخر إجراء صحيح فيها»\nومع ذلك، الحكم ده ما بيسريش على الطعن بطريق النقض.\n\nإزاي متتفاجئش؟\n📅 اكتب تاريخ آخر إجراء في ملف كل قضية وحدّثه مع كل خطوة\n🔎 راجع القضايا الواقفة مرة كل شهر\n📖 وارجع للنص والأحكام في حالتك قبل أي قرار\n\nاحفظ البوست 🔖 وشاركه مع زميل\nmezan.pro'+TAGS,
 idea='كاروسيل 3 صور معلومة إجرائية: انقضاء الخصومة بمضي سنتين على آخر إجراء صحيح (م.140 مرافعات) ولا يسري على النقض + تابع تاريخ آخر إجراء')

post('p14_1900','''
<div class="glowc" style="width:900px;height:900px;left:90px;top:120px"></div>
<div class="box paper" style="top:190px;padding:60px 56px 50px;transform:rotate(-1.5deg)">
 <div style="font-family:Messiri;font-size:160px;line-height:.6;height:70px;color:#c9a04e">“</div>
 <div style="font-size:56px;font-weight:900;line-height:1.6;color:#1b2440">المحامي اللي بيكتب<br>كل حاجة…<br>عمره ما بيقول <span style="color:#a37a26">«كنت فاكر»</span></div>
</div>
<div class="box center" style="top:860px"><div class="lead" style="font-size:34px">اكتب… وريّح دماغك ✍️</div></div>''',pill='جملة للمحامي ✨')
add(date=D,time='19:00',kind='post',media=['p14_1900.png'],
 text='«المحامي اللي بيكتب كل حاجة… عمره ما بيقول "كنت فاكر"» ✍️\n\nميعاد، مكالمة، طلب من موكل، ملاحظة في جلسة…\nاكتبها في ملف قضيتها وريّح دماغك.\n\nإنت من فريق «بكتب كل حاجة» ولا «بعتمد على الذاكرة»؟ قولنا 👇\nmezan.pro'+TAGS,
 idea='جملة تحفيزية بتصميم ورقة: «المحامي اللي بيكتب كل حاجة… عمره ما بيقول كنت فاكر»')

sflow('s14_1100','''
<div style="font-size:150px;line-height:1">🤖</div>
<div style="font-size:64px;font-weight:900;line-height:1.4">وانت بتسأل<br>الذكاء الاصطناعي…</div>
<div class="glass" style="padding:40px 36px;border:2px solid rgba(217,178,95,.7)"><div style="font-size:40px;color:var(--mute);font-weight:700">زوّد الجملة دي في طلبك:</div><div style="font-size:60px;font-weight:900;margin-top:14px;line-height:1.4">«لو <span class="gold">مش متأكد</span>…<br>قول مش متأكد»</div></div>
<div style="font-size:44px;font-weight:700;color:#c9d4ea;line-height:1.6">وبرضه راجع كل معلومة بنفسك ✅</div>''',gap=44)
add(date=D,time='11:00',kind='story',media=['s14_1100.png'],idea='قصة ذكاء اصطناعي: زوّد في طلبك «لو مش متأكد قول مش متأكد» وراجع بنفسك')

video('sv14_1500','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🌙</div>
 <div style="font-size:84px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">ليلة<br><span class="gold">الجلسة</span>…</div>
</div>
<div class="sc" data-a="3.2" data-b="6.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:44px;background:rgba(252,165,165,.15);color:#fca5a5">قبل 😓</div>
 <div style="font-size:150px;margin-top:30px" data-fx="pop" data-at=".3">📚</div>
 <div style="font-size:70px;font-weight:900;line-height:1.4;margin-top:20px" data-fx="rise" data-at=".6">تقرا الملف كله<br>من <span class="gold">أول ورقة</span></div>
</div>
<div class="sc" data-a="6.2" data-b="9.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:44px;background:rgba(134,239,172,.15);color:#86efac">بعد 😌</div>
 <div style="font-size:150px;margin-top:30px" data-fx="pop" data-at=".3">📂</div>
 <div style="font-size:70px;font-weight:900;line-height:1.4;margin-top:20px" data-fx="rise" data-at=".6">تبدأ بـ<span class="gold">ملخص الأوراق</span><br>وتركّز على المهم</div>
</div>
'''+END_S.format(a='9.2',line='جرّب<br><span class="gold">ميزان برو</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv14_1500',D=12,preset='cm',seed=1415,bpm=100,trans='3.2,6.2,9.2',pat=0),media=['sv14_1500.mp4'],idea='قصة فيديو قبل/بعد: ليلة الجلسة — تقرا الملف كله من أول ورقة ضد تبدأ بملخص الأوراق وتركّز على المهم')

sflow('s14_2030','''
<div class="tag" style="font-size:40px;align-self:center">سؤال بيتسأل كتير ❓</div>
<div class="glass" style="padding:40px 36px"><div style="font-size:64px;font-weight:900;line-height:1.4">ميزان برو<br>بيلخّص الأوراق <span class="gold">بس</span>؟</div></div>
<div style="font-size:120px;font-weight:900;color:#fca5a5;line-height:1">لأ</div>
<div style="font-size:52px;font-weight:800;line-height:1.55">ده <span class="gold">نظام إدارة متكامل</span><br>لمكتب المحاماة…<br>والتلخيص بالذكاء الاصطناعي<br>جزء منه 🤖</div>''',gap=40)
add(date=D,time='20:30',kind='story',media=['s14_2030.png'],idea='قصة أسئلة شائعة: ميزان برو بيلخّص بس؟ لأ — نظام إدارة متكامل والتلخيص جزء منه')

# ======================= TUE 2026-12-15 =======================
D='2026-12-15'
post('p15_1000_1','''
<div class="glowc" style="width:800px;height:800px;left:140px;top:200px"></div>
<div class="center" style="position:absolute;top:200px;left:60px;right:60px">
 <div style="font-size:130px;line-height:1">🏃‍♂️⏰</div>
 <div class="h1" style="font-size:76px;margin-top:30px">يومك <span class="gold">بيجري منك</span>؟</div>
 <div class="lead" style="margin-top:16px;font-size:34px">قسّمه 3 فترات… وكل فترة ليها شغلها</div>
</div>''',pill='نصيحة تنظيم 🗓️',foot='اسحب ←',dots=(1,3))
def blk(e,t,s,w):
    return f'<div class="glass" style="padding:24px 36px;display:flex;align-items:center;gap:30px"><div style="font-size:72px">{e}</div><div style="flex:1"><div style="font-size:44px;font-weight:900">{t}</div><div style="font-size:28px;color:var(--mute);margin-top:4px">{s}</div></div><div class="tag" style="font-size:26px">{w}</div></div>'
post('p15_1000_2','''
<div class="box" style="top:160px"><div class="h2" style="font-size:52px">مثال لتقسيمة اليوم 👇</div></div>
<div class="box col" style="top:265px;gap:20px">
 '''+blk('🏛️','المحكمة','الجلسات والمشاوير','الصبح')+blk('✍️','الكتابة','مذكرات وقراية ملفات','بعد الضهر')+blk('📞','التواصل','مكالمات ورسايل الموكلين','آخر اليوم')+'''
</div>
<div class="box center small" style="top:900px;font-size:27px">غيّر الترتيب على حسب يومك… المهم كل نوع شغل في فترته</div>''',pill='نصيحة تنظيم 🗓️',foot='اسحب ←',dots=(2,3))
post('p15_1000_3','''
<div class="box" style="top:170px"><div class="h2" style="font-size:54px">علشان التقسيمة <span class="gold">تنجح</span> 💪</div></div>
<div class="box col" style="top:320px;gap:24px">
 '''+li('🔕','في فترة الكتابة… الإشعارات على الصامت','والرسايل تستنى فترتها',ts=36)+li('📌','الرسايل اللي توصل بدري','سجّلها وردّ عليها في فترة التواصل',ts=36)+li('🛟','سيب هامش صغير للطوارئ','علشان اليوم ميقعش من أول مفاجأة',ts=36)+'''
</div>''',pill='نصيحة تنظيم 🗓️',dots=(3,3),foot='احفظ البوست 🔖')
add(date=D,time='10:00',kind='post',media=['p15_1000_1.png','p15_1000_2.png','p15_1000_3.png'],
 text='يومك بيجري منك؟ 🏃‍♂️⏰ قسّمه 3 فترات وكل فترة ليها شغلها:\n\n🏛️ المحكمة: الجلسات والمشاوير\n✍️ الكتابة: مذكرات وقراية ملفات\n📞 التواصل: مكالمات ورسايل الموكلين\n\nوعلشان التقسيمة تنجح:\n🔕 في فترة الكتابة الإشعارات على الصامت\n📌 الرسايل اللي توصل بدري سجّلها وردّ عليها في فترة التواصل\n🛟 وسيب هامش صغير للطوارئ\n\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='كاروسيل 3 صور نصيحة تنظيم وقت: قسّم يومك 3 فترات (المحكمة · الكتابة · التواصل) + 3 قواعد علشان تنجح')

video('v15_1400','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:140px" data-fx="drop" data-at=".1">🏢</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">مكتبك فيه قضايا كتير…<br>و<span class="gold">ورق أكتر</span></div>
</div>
<div class="sc" data-a="3.4" data-b="7">
 <div class="h1" data-fx="rise" data-at=".1" style="font-size:80px">محتاج <span class="gold">نظام واحد</span><br>يجمع كل ده 🧩</div>
</div>
<div class="sc" data-a="6.8" data-b="12.4">
 <img src="../logo.svg" width="130" data-fx="spin" data-at=".1">
 <div class="h2" data-fx="rise" data-at=".4" style="font-size:56px;margin:20px 0 34px">ميزان برو</div>
 <div class="col" style="gap:22px;width:860px">
  '''+li('🗂️','نظام إدارة متكامل (ERP)',at='.8',ts=42)+li('🤖','تلخيص الأوراق بالذكاء الاصطناعي',at='1.3',ts=42)+li('🔒','سرية البيانات أولوية',at='1.8',ts=42)+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='جرّبه 14 يوم مجانًا'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v15_1400',D=16,preset='bm',seed=1514,bpm=108,trans='3.4,6.8,12.2',pat=2),media=['v15_1400.mp4'],title='نظام واحد لمكتبك | ميزان برو',
 text='مكتبك فيه قضايا كتير… وورق أكتر 🏢\nمحتاج نظام واحد يجمع كل ده 🧩\n\nميزان برو:\n🗂️ نظام إدارة متكامل (ERP) لمكاتب المحاماة\n🤖 تلخيص أوراق ومستندات القضايا بالذكاء الاصطناعي ومربوط بملف القضية\n🔒 وحماية البيانات وسريتها أولوية\n\nجرّبه 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن ميزة: مكتبك محتاج نظام واحد يجمع كل ده ← ميزان برو (ERP · تلخيص · سرية)')

def resp(t,items,hl=False):
    its=''.join(f'<div style="font-size:31px;font-weight:700;line-height:1.5">{i}</div>' for i in items)
    st='border:2px solid rgba(217,178,95,.7)' if hl else ''
    return f'<div class="glass" style="flex:1;padding:30px;{st}"><div style="font-size:38px;font-weight:900" class="{"gold" if hl else ""}">{t}</div><div class="col" style="margin-top:20px;gap:18px">{its}</div></div>'
post('p15_1900','''
<div class="box" style="top:150px"><div class="h1" style="font-size:56px">من أول مقابلة… <span class="gold">وضّحوا مين عليه إيه</span></div></div>
<div class="box row" style="top:330px;gap:26px">
 '''+resp('عليّا أنا ⚖️',['📄 أحضّر وأكتب','🏛️ أحضر الجلسات','📲 أبلّغك بالجديد'],True)+resp('عليك إنت 🙋',['📑 تجيب المستندات المطلوبة','📞 تبلّغني لو رقمك أو عنوانك اتغيّر','🗓️ تحضر لما يكون حضورك مطلوب'])+'''
</div>
<div class="box center" style="top:860px;font-size:32px;font-weight:800">كل واحد عارف دوره… <span class="gold">والقضية ماشية</span></div>''',pill='مع الموكلين 🤝')
add(date=D,time='19:00',kind='post',media=['p15_1900.png'],
 text='من أول مقابلة… وضّحوا مين عليه إيه 🤝\n\nعليّا أنا ⚖️\n📄 أحضّر وأكتب\n🏛️ أحضر الجلسات\n📲 أبلّغك بالجديد\n\nعليك إنت 🙋\n📑 تجيب المستندات المطلوبة\n📞 تبلّغني لو رقمك أو عنوانك اتغيّر\n🗓️ تحضر لما يكون حضورك مطلوب\n\nكل واحد عارف دوره… والقضية ماشية.\nشاركها مع زميل 👇\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: من أول مقابلة وضّحوا مين عليه إيه (عمودين: عليّا أنا / عليك إنت)')

sflow('s15_1100','''
<div style="font-size:150px;line-height:1">🔁</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">كل جلسة…<br>بتلخّص <span class="gold">نفس القضية</span><br>من الأول؟</div>
<div class="line" style="width:300px;margin:0 auto"></div>
<div class="glass" style="padding:40px 30px;border:2px solid rgba(217,178,95,.7)"><div style="font-size:54px;font-weight:900;line-height:1.5">ملخص واحد<br><span class="gold">محفوظ في ملف القضية</span> 📂</div><div style="font-size:38px;color:var(--mute);margin-top:12px">بالذكاء الاصطناعي في ميزان برو</div></div>''',gap=44)
add(date=D,time='11:00',kind='story',media=['s15_1100.png'],idea='قصة مشكلة وحلها: بتلخّص نفس القضية قبل كل جلسة؟ ← ملخص واحد محفوظ في ملف القضية')

video('sv15_1500','''
<div class="sc" data-a="0" data-b="5.4">
 <div class="gold" style="font-family:Messiri;font-size:260px;line-height:.7;height:150px" data-fx="fade" data-at=".1">“</div>
 <div style="font-size:92px;font-weight:900;line-height:1.4" data-fx="rise" data-at=".4"><span class="gold">الصبر</span><br>في المحكمة…</div>
</div>
<div class="sc" data-a="5.2" data-b="9.4">
 <div style="font-size:92px;font-weight:900;line-height:1.4" data-fx="rise" data-at=".1">و<span class="gold">السرعة</span><br>في المتابعة ⚡</div>
</div>
'''+END_S.format(a='9.2',line='يومك سعيد<br><span class="gold">يا متر</span> 🤍'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv15_1500',D=12,preset='am2',seed=1515,bpm=88,trans='5.2,9.2',pat=3),media=['sv15_1500.mp4'],idea='قصة فيديو اقتباس: «الصبر في المحكمة… والسرعة في المتابعة»')

def ptag(t,p,s,rot,hl=False):
    st='border:3px solid rgba(217,178,95,.9);background:rgba(217,178,95,.16)' if hl else ''
    return f'<div style="display:flex;flex-direction:column;align-items:center;transform:rotate({rot}deg)"><div style="width:4px;height:60px;background:rgba(217,178,95,.6)"></div><div class="glass" style="padding:34px 50px;border-radius:30px 30px 30px 30px;position:relative;{st}"><div style="position:absolute;top:16px;left:50%;margin-left:-14px;width:28px;height:28px;border-radius:50%;background:var(--navy);border:3px solid rgba(217,178,95,.6)"></div><div style="font-size:42px;font-weight:800;margin-top:26px">{t}</div><div style="font-size:84px;font-weight:900;line-height:1.2" class="gold">{p}</div><div style="font-size:34px;color:var(--mute)">{s}</div></div></div>'
story('s15_2030','''
<div class="center" style="position:absolute;top:360px;left:60px;right:60px"><div style="font-size:68px;font-weight:900;line-height:1.35">أسعار <span class="gold">ميزان برو</span> 🏷️</div></div>
<div style="position:absolute;top:500px;left:0;right:0;height:6px;background:linear-gradient(90deg,transparent,rgba(217,178,95,.7),transparent)"></div>
<div style="position:absolute;top:500px;left:60px;right:60px;display:flex;justify-content:space-around">
 '''+ptag('شهري','200 ج','كل شهر',-4)+ptag('سنوي','2000 ج','السنة كلها',4)+'''
</div>
<div class="center" style="position:absolute;top:1130px;left:80px;right:80px"><div class="glass" style="padding:36px;border:2px solid rgba(217,178,95,.8)"><div style="font-size:58px;font-weight:900">🎁 وابدأ بـ <span class="gold">14 يوم مجانًا</span></div></div></div>
<div class="url center" style="position:absolute;top:1570px;left:0;right:0;font-size:62px;color:var(--gold2)">mezan.pro</div>''')
add(date=D,time='20:30',kind='story',media=['s15_2030.png'],idea='قصة أسعار بشكل تيكت أسعار متعلّق: شهري 200 ج · سنوي 2000 ج + 14 يوم مجانًا')
