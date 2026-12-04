from w4c import *

# ======================= WED 2026-12-09 =======================
D='2026-12-09'
def mark(pos,e,t,s,gold=False):
    c='var(--gold2)' if gold else 'var(--ink)'
    return f'<div style="position:absolute;right:{pos}%;top:0;transform:translateX(50%);text-align:center;width:250px"><div style="width:110px;height:110px;margin:0 auto;border-radius:50%;display:grid;place-items:center;font-size:56px;background:{"linear-gradient(160deg,var(--gold2),var(--gold))" if gold else "rgba(217,178,95,.16)"};border:3px solid rgba(217,178,95,.7)">{e}</div><div style="font-size:34px;font-weight:900;margin-top:16px;color:{c}">{t}</div><div style="font-size:24px;color:var(--mute);margin-top:4px">{s}</div></div>'
post('p09_1000','''
<div class="box" style="top:150px"><div class="h1" style="font-size:60px">كل ميعاد مهم…<br>حط له <span class="gold">تذكيرين</span> ⏰</div>
<div class="lead" style="margin-top:12px">واحد بيفكّرك… والتاني بيأكّد</div></div>
<div class="box" style="top:520px;height:300px">
 <div style="position:absolute;top:53px;right:10%;left:10%;height:6px;border-radius:6px;background:linear-gradient(270deg,rgba(217,178,95,.3),var(--gold))"></div>
 '''+mark(10,'🔔','قبل أسبوع','وقت تجهّز فيه')+mark(50,'🔔','قبل يوم','مراجعة أخيرة')+mark(90,'⚖️','الميعاد','وإنت جاهز',True)+'''
</div>
<div class="box glass center" style="top:845px;padding:20px 30px;font-size:31px;font-weight:800">جلسة · ميعاد طعن · تسليم مذكرة… <span class="gold">كله ليه تذكيرين</span></div>''',pill='نصيحة تنظيم 📌')
add(date=D,time='10:00',kind='post',media=['p09_1000.png'],
 text='كل ميعاد مهم… حط له تذكيرين ⏰\n\n🔔 قبل أسبوع: وقت كفاية تجهّز فيه\n🔔 قبل يوم: مراجعة أخيرة\n⚖️ يوم الميعاد: وإنت جاهز\n\nجلسة، ميعاد طعن، تسليم مذكرة… كله يستاهل تذكيرين، مش واحد 😉\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='نصيحة تنظيم: تذكيرين لكل ميعاد مهم (قبل أسبوع + قبل يوم) بشكل خط زمني')

video('v09_1400','''
<div class="sc" data-a="0" data-b="4">
 <div style="font-size:150px" data-fx="drop" data-at=".1">😵‍💫</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:72px;margin-top:20px">قريت <span class="gold">40 صفحة</span>…<br>ونسيت أول 10؟</div>
</div>
<div class="sc" data-a="3.8" data-b="8.2">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:34px">الحل في ميزان برو 💡</div>
 <div class="row" style="gap:30px;align-items:center;margin-top:40px">
  <div class="glass center" data-fx="right" data-at=".4" style="padding:30px 34px"><div style="font-size:90px">📚</div><div style="font-size:34px;font-weight:900;margin-top:8px">أوراق القضية</div></div>
  <div class="gold" data-fx="fade" data-at="1" style="font-size:80px;font-weight:900">←</div>
  <div class="glass center" data-fx="right" data-at="1.3" style="padding:30px 34px;border:2px solid rgba(217,178,95,.8)"><div style="font-size:90px">🤖</div><div style="font-size:34px;font-weight:900;margin-top:8px">ملخص بالذكاء الاصطناعي</div></div>
 </div>
</div>
<div class="sc" data-a="8" data-b="12.4">
 <div style="font-size:140px" data-fx="pop" data-at=".1">📂</div>
 <div class="h2" data-fx="rise" data-at=".5" style="margin-top:20px">والملخص <span class="gold">مربوط بملف القضية</span></div>
 <div class="lead" data-fx="rise" data-at="1" style="font-size:40px;margin-top:20px">ارجع له في أي وقت… وكمّل شغلك</div>
</div>
'''+END_P.format(a='12.2',line='جرّب 14 يوم مجانًا'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v09_1400',D=16,preset='a',seed=914,bpm=104,trans='3.8,8,12.2',pat=1),media=['v09_1400.mp4'],title='قريت 40 صفحة ونسيت أول 10؟ | ميزان برو',
 text='قريت 40 صفحة… ونسيت أول 10؟ 😵‍💫\n\nفي ميزان برو:\n📚 أوراق ومستندات القضية\n🤖 بتتلخّص بالذكاء الاصطناعي\n📂 والملخص مربوط بملف القضية… ترجع له في أي وقت وتكمّل شغلك\n\nجرّب 14 يوم مجانًا 👈 mezan.pro'+TAGS,
 idea='فيديو موشن مشكلة وحل: قريت 40 صفحة ونسيت أول 10؟ ← ملخص بالذكاء الاصطناعي مربوط بملف القضية')

post('p09_1900','''
<div class="box" style="top:160px;display:flex;align-items:center;gap:26px">
 <div style="flex:none;width:130px;height:130px;border-radius:32px;display:grid;place-items:center;font-size:84px;font-weight:900;color:var(--navy);background:linear-gradient(160deg,var(--gold2),var(--gold))">؟</div>
 <div class="h1" style="font-size:62px">ميزان برو <span class="gold">لمين</span>؟</div>
</div>
<div class="box glass" style="top:360px;padding:34px 38px;border-right:8px solid var(--gold)">
 <div style="font-size:44px;font-weight:900;line-height:1.5">للمحامين ومكاتب المحاماة في مصر ⚖️</div>
 <div style="font-size:31px;color:#c9d4ea;font-weight:700;line-height:1.7;margin-top:14px">نظام إدارة متكامل (ERP) لمكتبك،<br>بيلخّص أوراق ومستندات القضايا بالذكاء الاصطناعي<br>ويربط الملخص بملف القضية 📂</div>
</div>
<div class="box center" style="top:810px"><span class="btn" style="font-size:34px">جرّب 14 يوم مجانًا 🎁</span></div>''',pill='أسئلة شائعة ❓')
add(date=D,time='19:00',kind='post',media=['p09_1900.png'],
 text='❓ «ميزان برو لمين بالظبط؟»\n\nللمحامين ومكاتب المحاماة في مصر ⚖️\nنظام إدارة متكامل (ERP) لمكتبك، بيلخّص أوراق ومستندات القضايا بالذكاء الاصطناعي ويربط الملخص بملف القضية 📂\nوحماية البيانات وسريتها أولوية 🔒\n\nعندك سؤال تاني؟ اكتبه في الكومنتات 👇\nجرّب 14 يوم مجانًا 👈 mezan.pro'+TAGS,
 idea='أسئلة شائعة: ميزان برو لمين؟ للمحامين ومكاتب المحاماة في مصر (كارت سؤال وجواب)')

sflow('s09_1100','''
<div style="font-size:62px;font-weight:900;line-height:1.4">بتحضّر للجلسة على…</div>
<div style="display:flex;align-items:center;justify-content:space-between;padding:0 10px">
 <div class="center"><div style="font-size:160px">📄</div><div style="font-size:56px;font-weight:900">ورق</div></div>
 <div style="font-size:60px;font-weight:900;color:var(--gold)">ولا</div>
 <div class="center"><div style="font-size:160px">💻</div><div style="font-size:56px;font-weight:900">لابتوب</div></div>
</div>
<div style="height:24px;border-radius:24px;background:linear-gradient(270deg,#f4f1e8,var(--gold),#7aa2ff);position:relative;margin:20px 30px"><div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:80px;height:80px;border-radius:50%;background:#fff;box-shadow:0 8px 30px rgba(0,0,0,.4);display:grid;place-items:center;font-size:44px">🤔</div></div>
<div style="font-size:48px;font-weight:800;color:var(--gold2)">ابعتلنا إجابتك 📩</div>''',gap=60)
add(date=D,time='11:00',kind='story',media=['s09_1100.png'],idea='قصة تفاعلية: بتحضّر للجلسة على ورق ولا لابتوب؟ (شريط اختيار)')

video('sv09_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:86px;font-weight:900;line-height:1.4" data-fx="rise" data-at=".1"><span class="gold">ميزان برو</span><br>في جملة واحدة؟</div>
</div>
<div class="sc" data-a="3.4" data-b="9.6">
 <div class="col" style="gap:30px;width:900px">
  '''+li('🗂️','نظام إدارة متكامل لمكاتب المحاماة',at='.2',ts=46,pad='34px 36px')+li('🤖','بيلخّص أوراق القضايا بالذكاء الاصطناعي',at='1.2',ts=46,pad='34px 36px')+li('🔒','وسرية بياناتك أولوية',at='2.2',ts=46,pad='34px 36px')+'''
 </div>
</div>
'''+END_S.format(a='9.4',line='جرّبه<br><span class="gold">14 يوم مجانًا</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv09_1500',D=12,preset='eb',seed=915,bpm=120,trans='3.4,9.4',pat=4),media=['sv09_1500.mp4'],idea='قصة فيديو ميزة: ميزان برو في جملة واحدة (إدارة متكاملة · تلخيص بالذكاء الاصطناعي · سرية البيانات)')

sflow('s09_2030','''
<div class="gold" style="font-family:'Liberation Serif',serif;font-size:300px;line-height:.7;margin-top:60px;height:150px">”</div>
<div style="font-size:84px;font-weight:900;line-height:1.5">اللي بيرتّب <span class="gold">ورقه</span>…<br>بيرتّب <span class="gold">أفكاره</span></div>
<div style="width:220px;height:6px;margin:0 auto;border-radius:6px;background:linear-gradient(90deg,transparent,var(--gold),transparent)"></div>
<div style="font-size:44px;font-weight:700;color:var(--mute)">تصبح على مكتب مرتّب 🌙</div>''',gap=60)
add(date=D,time='20:30',kind='story',media=['s09_2030.png'],idea='قصة جملة تحفيزية: اللي بيرتّب ورقه… بيرتّب أفكاره')

# ======================= THU 2026-12-10 =======================
D='2026-12-10'
post('p10_1000_1','''
<div class="box center" style="top:170px">
 <div style="font-size:110px;letter-spacing:10px">📞📱📞</div>
 <div class="h1" style="font-size:66px;margin-top:20px">موكلك… وأخوه… وابن عمه<br><span class="gold">كلهم بيتصلوا</span>؟ 😅</div>
 <div class="lead" style="margin-top:18px">ونفس السؤال بيتسأل 4 مرات</div>
</div>''',pill='تعامل مع الموكلين 🤝',foot='اسحب ←',dots=(1,3))
def big2(e,t,d):
    return f'<div class="glass" style="padding:34px 36px;display:flex;align-items:center;gap:28px"><div style="font-size:90px">{e}</div><div><div style="font-size:42px;font-weight:900;line-height:1.35">{t}</div><div style="font-size:27px;color:var(--mute);margin-top:6px">{d}</div></div></div>'
post('p10_1000_2','''
<div class="box" style="top:160px"><div class="h2" style="font-size:54px">اتفق من <span class="gold">أول يوم</span> على حاجتين:</div></div>
<div class="box col" style="top:320px;gap:28px">
 '''+big2('👤','شخص واحد للتواصل','هو اللي يسأل… وهو اللي يبلّغ الباقيين')+big2('📅','ميعاد ثابت للتحديث','مثلًا: مكالمة كل أسبوع في يوم محدد')+'''
</div>''',pill='تعامل مع الموكلين 🤝',foot='اسحب ←',dots=(2,3))
post('p10_1000_3','''
<div class="box" style="top:160px"><div class="h2" style="font-size:52px">وقولها <span class="gold">كده</span> 💬</div></div>
<div class="box paper" style="top:290px;padding:40px 44px;font-size:38px;font-weight:800;line-height:1.75">«علشان المعلومة توصل صح ومحدش يتلخبط…<br>خلّينا نتفق إن <span style="color:#8a6a2c">(فلان)</span> هو اللي يتابع معايا،<br>وأنا هكلمه كل <span style="color:#8a6a2c">(يوم)</span> بآخر الأخبار 🤝»</div>
<div class="box center" style="top:820px;font-size:34px;font-weight:800">وقت أقل في المكالمات… و<span class="gold">موكل مطمّن أكتر</span></div>''',pill='تعامل مع الموكلين 🤝',dots=(3,3),foot='شاركها مع زميل 👇')
add(date=D,time='10:00',kind='post',media=['p10_1000_1.png','p10_1000_2.png','p10_1000_3.png'],
 text='موكلك… وأخوه… وابن عمه… كلهم بيتصلوا يسألوا نفس السؤال؟ 😅📞\n\nاتفق من أول يوم على حاجتين:\n👤 شخص واحد للتواصل: هو اللي يسأل، وهو اللي يبلّغ الباقيين\n📅 ميعاد ثابت للتحديث: مثلًا مكالمة كل أسبوع في يوم محدد\n\nوقولها كده 💬\n«علشان المعلومة توصل صح ومحدش يتلخبط… خلّينا نتفق إن (فلان) هو اللي يتابع معايا، وأنا هكلمه كل (يوم) بآخر الأخبار 🤝»\n\nشاركها مع زميل 👇\nmezan.pro'+TAGS,
 idea='كاروسيل 3 صور تعامل مع الموكلين: العيلة كلها بتتصل؟ اتفق على شخص واحد للتواصل وميعاد ثابت للتحديث + جملة جاهزة')

video('v10_1400','''
<div class="sc" data-a="0" data-b="3.8">
 <div style="font-size:150px" data-fx="drop" data-at=".1">🤷</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:70px;margin-top:20px">مصطلح قانوني…<br>وموكلك <span class="gold">مش فاهمه</span>؟</div>
</div>
<div class="sc" data-a="3.6" data-b="8.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:34px">نصيحة ذكاء اصطناعي 🤖</div>
 <div class="glass" data-fx="rise" data-at=".5" style="padding:34px 40px;margin-top:34px;font-size:44px;font-weight:800;line-height:1.6">اطلب منه:<br><span class="gold">«اشرح المصطلح ده بكلام بسيط<br>لحد مش محامي»</span></div>
</div>
<div class="sc" data-a="8.2" data-b="12.4">
 <div class="col" style="gap:22px;width:860px">
  '''+li('✅','راجع الشرح بنفسك قبل ما تبعته',at='.2',ts=40)+li('🔒','ومن غير أي بيانات من القضية',at='.8',ts=40)+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='كلام بسيط… وموكل فاهم'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v10_1400',D=16,preset='d',seed=1014,bpm=94,trans='3.6,8.2,12.2',pat=2),media=['v10_1400.mp4'],title='بسّط المصطلح لموكلك | ميزان برو',
 text='مصطلح قانوني… وموكلك مش فاهمه؟ 🤷\n\nاطلب من الذكاء الاصطناعي:\n«اشرح المصطلح ده بكلام بسيط لحد مش محامي» 🤖\n\n✅ راجع الشرح بنفسك قبل ما تبعته\n🔒 ومن غير أي بيانات من القضية\n\nكلام بسيط… وموكل فاهم 🤝\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='فيديو موشن نصيحة ذكاء اصطناعي بأمان: اطلب منه يشرح المصطلح القانوني بكلام بسيط لموكلك، وراجعه بنفسك')

def tnode(e,t,s,hl=False):
    st='background:linear-gradient(160deg,var(--gold2),var(--gold));color:var(--navy)' if hl else 'background:rgba(217,178,95,.16);border:3px solid rgba(217,178,95,.7)'
    return f'<div class="center" style="width:260px"><div style="width:130px;height:130px;margin:0 auto;border-radius:50%;display:grid;place-items:center;font-size:64px;{st}">{e}</div><div style="font-size:36px;font-weight:900;margin-top:16px">{t}</div><div style="font-size:25px;color:var(--mute);margin-top:4px">{s}</div></div>'
post('p10_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:60px">تجرّب الأول…<br>و<span class="gold">بعدين</span> تختار</div></div>
<div class="box" style="top:420px">
 <div style="position:absolute;top:63px;right:130px;left:130px;height:6px;border-radius:6px;background:linear-gradient(270deg,var(--gold),rgba(217,178,95,.3))"></div>
 <div style="display:flex;justify-content:space-between;position:relative">'''+tnode('▶️','اليوم 1','ابدأ التجربة')+tnode('🎁','14 يوم','مجانًا')+tnode('✅','اختار خطتك','',True)+'''</div>
</div>
<div class="box" style="top:760px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 <div class="glass center" style="padding:22px"><div style="font-size:28px;color:var(--mute)">شهري</div><div style="font-size:48px;font-weight:900"><span class="gold">200</span> ج</div></div>
 <div class="glass center" style="padding:22px"><div style="font-size:28px;color:var(--mute)">سنوي</div><div style="font-size:48px;font-weight:900"><span class="gold">2000</span> ج</div></div>
</div>''',pill='الأسعار 🏷️')
add(date=D,time='19:00',kind='post',media=['p10_1900.png'],
 text='تجرّب الأول… وبعدين تختار ✅\n\n▶️ ابدأ التجربة\n🎁 14 يوم مجانًا\n✅ وبعدها اختار خطتك:\n• شهري 200 ج\n• سنوي 2000 ج\n\nابدأ تجربتك 👈 mezan.pro'+TAGS,
 idea='تذكير بالأسعار: خط زمني «ابدأ ← 14 يوم مجانًا ← اختار خطتك» + شهري 200 ج / سنوي 2000 ج')

sflow('s10_1100','''
<div style="font-size:150px">🔍</div>
<div style="font-size:64px;font-weight:900;line-height:1.4">دوّرت <span class="gold">20 دقيقة</span><br>على ورقة واحدة؟</div>
<div class="glass" style="padding:40px 40px;border:2px solid rgba(217,178,95,.7)">
 <div style="font-size:40px;font-weight:900;color:var(--gold2)">في ميزان برو ✅</div>
 <div style="font-size:50px;font-weight:900;line-height:1.5;margin-top:14px">📂 ملف لكل قضية<br>📝 وملخص أوراقها جواه</div>
</div>''',gap=50)
add(date=D,time='11:00',kind='story',media=['s10_1100.png'],idea='قصة مشكلة وحل: دوّرت 20 دقيقة على ورقة؟ ← ملف لكل قضية وملخص أوراقها جواه')

video('sv10_1500','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:160px" data-fx="pop" data-at=".1">🏷️</div>
 <div style="font-size:90px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".5">ميزان برو<br><span class="gold">بكام</span>؟</div>
</div>
<div class="sc" data-a="3.2" data-b="9.6">
 <div class="glass" data-fx="right" data-at=".2" style="padding:40px;width:820px"><div style="font-size:44px;color:var(--mute);font-weight:800">شهري</div><div style="font-size:110px;font-weight:900;line-height:1.2"><span class="gold">200</span> ج</div></div>
 <div class="glass" data-fx="right" data-at="1" style="padding:40px;width:820px;margin-top:34px"><div style="font-size:44px;color:var(--mute);font-weight:800">سنوي</div><div style="font-size:110px;font-weight:900;line-height:1.2"><span class="gold">2000</span> ج</div></div>
 <div data-fx="rise" data-at="2" style="font-size:56px;font-weight:900;margin-top:44px">وأول <span class="gold">14 يوم مجانًا</span> 🎁</div>
</div>
'''+END_S.format(a='9.4',line='ابدأ تجربتك<br><span class="gold">النهارده</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv10_1500',D=12,preset='gm',seed=1015,bpm=110,trans='3.2,9.4',pat=0),media=['sv10_1500.mp4'],idea='قصة فيديو أسعار: ميزان برو بكام؟ شهري 200 ج / سنوي 2000 ج وأول 14 يوم مجانًا')

sflow('s10_2030','''
<div style="font-size:120px">✍️</div>
<div style="font-size:60px;font-weight:900;line-height:1.4">كمّل الجملة:</div>
<div class="glass" style="padding:50px 44px;font-size:62px;font-weight:900;line-height:1.6">«أحلى إحساس للمحامي<br>لما <span style="display:inline-block;width:300px;border-bottom:6px dashed var(--gold);height:56px;vertical-align:middle"></span>»</div>
<div style="font-size:48px;font-weight:800;color:var(--gold2)">ابعتلنا إجابتك 📩</div>''',gap=56)
add(date=D,time='20:30',kind='story',media=['s10_2030.png'],idea='قصة تفاعلية: كمّل الجملة «أحلى إحساس للمحامي لما ___»')

# ======================= FRI 2026-12-11 =======================
D='2026-12-11'
video('v11_1000','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="drop" data-at=".1">⏱️</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px"><span class="gold">15 دقيقة</span><br>تقفل بيها الأسبوع</div>
</div>
<div class="sc" data-a="3.4" data-b="9.6">
 <div class="col" style="gap:22px;width:860px">
  '''+li('✅','إيه اللي خلص؟',at='.2',ts=46)+li('⏳','إيه اللي لسه مستني؟',at='.9',ts=46)+li('📅','جلسات ومواعيد الأسبوع الجاي',at='1.6',ts=46)+'''
 </div>
</div>
<div class="sc" data-a="9.4" data-b="12.4">
 <div class="h1" data-fx="rise" data-at=".2" style="font-size:78px">وبعدها… <span class="gold">ارتاح</span> 😌</div>
 <div class="lead" data-fx="rise" data-at=".7" style="font-size:42px;margin-top:20px">وإنت عارف الأسبوع الجاي هيبدأ إزاي</div>
</div>
'''+END_P.format(a='12.2',line='جمعة مباركة يا متر 🤍'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v11_1000',D=16,preset='e',seed=1110,bpm=88,trans='3.4,9.4,12.2',pat=3),media=['v11_1000.mp4'],title='15 دقيقة تقفل بيها الأسبوع | ميزان برو',
 text='15 دقيقة تقفل بيها الأسبوع ⏱️\n\n✅ إيه اللي خلص؟\n⏳ إيه اللي لسه مستني؟\n📅 جلسات ومواعيد الأسبوع الجاي\n\nوبعدها… ارتاح 😌 وإنت عارف الأسبوع الجاي هيبدأ إزاي.\n\nجمعة مباركة يا متر 🤍\nmezan.pro'+TAGS,
 idea='فيديو موشن نصيحة تنظيم: 15 دقيقة آخر الأسبوع (إيه اللي خلص · إيه اللي مستني · مواعيد الأسبوع الجاي) + جمعة مباركة')

def ccard(n,e,t,d):
    return f'<div class="glass" style="padding:28px 30px;display:flex;align-items:center;gap:26px"><div class="num" style="width:70px;height:70px;font-size:38px">{n}</div><div style="font-size:64px">{e}</div><div><div style="font-size:38px;font-weight:900;line-height:1.35">{t}</div><div style="font-size:26px;color:var(--mute);margin-top:4px">{d}</div></div></div>'
post('p11_1400','''
<div class="box" style="top:150px"><div class="h1" style="font-size:58px">القضية خلصت؟<br><span class="gold">اقفلها مع موكلك</span> صح 🤝</div></div>
<div class="box col" style="top:400px;gap:24px">
 '''+ccard(1,'📝','رسالة بالنتيجة','وإيه اللي اتعمل… بكلام بسيط')+ccard(2,'📂','رجّعله أصول مستنداته','واحتفظ بصورة منها في الملف')+ccard(3,'🙏','اشكره على ثقته','الجملة دي بتفضل معاه')+'''
</div>''',pill='تعامل مع الموكلين 🤝')
add(date=D,time='14:00',kind='post',media=['p11_1400.png'],
 text='القضية خلصت؟ اقفلها مع موكلك صح 🤝\n\n1️⃣ 📝 ابعتله رسالة بالنتيجة وإيه اللي اتعمل… بكلام بسيط\n2️⃣ 📂 رجّعله أصول مستنداته، واحتفظ بصورة منها في الملف\n3️⃣ 🙏 اشكره على ثقته\n\nآخر انطباع… هو اللي بيفضل في دماغه 🤍\nشاركها مع زميل 👇\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: القضية خلصت؟ اقفلها صح (رسالة بالنتيجة · رجّع الأصول · اشكره على ثقته)')

post('p11_1900','''
<div class="glowc" style="width:760px;height:760px;left:160px;top:150px"></div>
<div class="box center" style="top:170px">
 <div class="gold" style="font-family:'Liberation Serif',serif;font-size:280px;line-height:.7;height:130px">”</div>
 <div style="font-size:66px;font-weight:900;line-height:1.55;margin-top:20px">كل قضية بتعلّمك حاجة…<br><span class="gold">حتى اللي مكسبتهاش</span></div>
 <div style="width:240px;height:5px;margin:46px auto 0;border-radius:5px;background:linear-gradient(90deg,transparent,var(--gold),transparent)"></div>
 <div class="lead" style="margin-top:30px;font-size:34px">اكتب الدرس… وخده معاك للقضية الجاية 📚</div>
</div>''',pill='جملة النهارده ✨')
add(date=D,time='19:00',kind='post',media=['p11_1900.png'],
 text='«كل قضية بتعلّمك حاجة… حتى اللي مكسبتهاش» 📚\n\nبعد ما أي قضية تخلص، اكتب لنفسك سطر واحد: «المرة الجاية هعمل إيه أحسن؟» ✍️\nوخده معاك للقضية الجاية 💪\n\nإيه أهم درس اتعلمته من قضية؟ شاركنا في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='جملة تحفيزية: كل قضية بتعلّمك حاجة… حتى اللي مكسبتهاش (تصميم اقتباس)')

sflow('s11_1100','''
<div style="font-size:130px">🌿</div>
<div style="font-size:64px;font-weight:900;line-height:1.4">النهارده إجازة؟<br>اقفل إشعارات الشغل<br><span class="gold">ساعتين بس</span></div>
<div style="align-self:center;display:flex;align-items:center;gap:30px;padding:30px 50px" class="glass">
 <div style="font-size:90px">🔕</div>
 <div style="width:170px;height:90px;border-radius:90px;background:rgba(255,255,255,.15);position:relative"><div style="position:absolute;right:10px;top:10px;width:70px;height:70px;border-radius:50%;background:#cbd5e1"></div></div>
</div>
<div style="font-size:50px;font-weight:900;line-height:1.5">وارجع <span class="gold">أقوى</span> 💪</div>''',gap=50)
add(date=D,time='11:00',kind='story',media=['s11_1100.png'],idea='قصة تنظيم: النهارده إجازة؟ اقفل إشعارات الشغل ساعتين بس وارجع أقوى (مفتاح مقفول)')

video('sv11_1500','''
<div class="sc" data-a="0" data-b="4.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:40px;background:rgba(252,165,165,.15);color:#fca5a5">قبل 😓</div>
 <div style="font-size:170px;margin-top:30px" data-fx="drop" data-at=".3">🗄️</div>
 <div style="font-size:80px;font-weight:900;line-height:1.4;margin-top:20px" data-fx="rise" data-at=".6">دوسيه تقيل…<br>وتقليب ورق</div>
</div>
<div class="sc" data-a="4.2" data-b="8.8">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:40px;background:rgba(134,239,172,.15);color:#86efac">بعد 😌</div>
 <div style="font-size:170px;margin-top:30px" data-fx="pop" data-at=".3">📂</div>
 <div style="font-size:76px;font-weight:900;line-height:1.4;margin-top:20px" data-fx="rise" data-at=".6">ملف القضية<br>و<span class="gold">ملخص أوراقها</span><br>بالذكاء الاصطناعي</div>
</div>
'''+END_S.format(a='8.6',line='الفرق<br><span class="gold">واضح</span> 😉'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv11_1500',D=12,preset='fm',seed=1115,bpm=102,trans='4.2,8.6',pat=1),media=['sv11_1500.mp4'],idea='قصة فيديو قبل/بعد: دوسيه تقيل وتقليب ورق ← ملف القضية وملخص أوراقها بالذكاء الاصطناعي')

sflow('s11_2030','''
<div style="font-size:62px;font-weight:900;line-height:1.4">الأسبوع الجاي…<br>ابدأه <span class="gold">بتجربة مجانية</span></div>
<div class="glass center" style="padding:50px 30px;border:2px solid rgba(217,178,95,.8)">
 <div style="font-size:120px">🎁</div>
 <div style="font-size:90px;font-weight:900;margin-top:10px"><span class="gold">14</span> يوم</div>
 <div style="font-size:46px;font-weight:800;color:var(--mute)">جرّب ميزان برو مجانًا</div>
</div>
<div style="align-self:center"><span class="btn" style="font-size:52px;padding:22px 60px">ادخل الموقع 👇</span></div>''',gap=54)
add(date=D,time='20:30',kind='story',media=['s11_2030.png'],idea='قصة تجربة مجانية: الأسبوع الجاي ابدأه بتجربة مجانية 14 يوم (هدية + زرار)')

json.dump(M,open('mw7b.json','w'),ensure_ascii=False,indent=1);print(len(M))
