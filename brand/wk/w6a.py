from w4c import *

# ======================= SAT 2026-11-28 =======================
D='2026-11-28'
def tab(t,on=False,at='0'):
    st='border:2px solid rgba(217,178,95,.85);background:rgba(217,178,95,.16)' if on else 'opacity:.45'
    return f'<div class="glass" data-fx="rise" data-at="{at}" style="padding:20px 34px;font-size:38px;font-weight:800;{st}">📁 {t}</div>'
video('v28_1000','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="display:flex;gap:18px;flex-wrap:wrap;justify-content:center;width:900px">
  '''+''.join(f'<div class="glass" data-fx="pop" data-at="{.1+i*.15:.2f}" style="padding:18px 28px;font-size:34px;font-weight:800">📁 ملف {n}</div>' for i,n in enumerate(['1','2','3','4','5','6']))+'''
 </div>
 <div class="h1" data-fx="rise" data-at="1.1" style="font-size:72px;margin-top:40px">6 ملفات مفتوحة…<br>و<span class="gold">ولا واحد</span> خلص؟</div>
</div>
<div class="sc" data-a="3.4" data-b="7.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:34px">نصيحة تنظيم 📌</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:86px;margin-top:30px"><span class="gold">ملف واحد</span><br>في المرة</div>
</div>
<div class="sc" data-a="7.2" data-b="12.6">
 <div class="col" style="gap:22px;width:820px">
  '''+tab('ملف النهارده',True,'.2')+tab('ملف 2',False,'.5')+tab('ملف 3',False,'.8')+'''
 </div>
 <div class="lead" data-fx="rise" data-at="1.3" style="font-size:44px;margin-top:40px;color:var(--ink);font-weight:800">اقفل الباقي… <span class="gold">خلّص ده</span>… وبعدين اللي بعده ✅</div>
</div>
'''+END_P.format(a='12.4',line='تركيز أكتر… وشغل بيخلص'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v28_1000',D=16,preset='g',seed=2810,bpm=96,trans='3.4,7.2,12.4',pat=1),media=['v28_1000.mp4'],title='ملف واحد في المرة | ميزان برو',
 text='6 ملفات مفتوحة قدامك… ولا واحد فيهم خلص؟ 📂\n\nجرّب قاعدة "ملف واحد في المرة":\n1️⃣ اختار الملف الأهم النهارده\n2️⃣ اقفل الباقي وحطّه على جنب\n3️⃣ خلّصه… وبعدين اللي بعده\n\nالتنقل بين الملفات بيسرق تركيزك أكتر ما تتخيل ⏳\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='فيديو موشن نصيحة تنظيم: «ملف واحد في المرة» بدل 6 ملفات مفتوحة')

def goal(e,t,d,a=''):
    return f'<div class="glass center" style="padding:34px 22px;{a}"><div style="font-size:84px">{e}</div><div style="font-size:38px;font-weight:900;margin-top:10px;line-height:1.35">{t}</div><div style="font-size:24px;color:var(--mute);margin-top:8px;line-height:1.5">{d}</div></div>'
post('p28_1400','''
<div class="box center" style="top:160px"><div class="h1" style="font-size:62px">موكلك عايز إيه <span class="gold">بالظبط</span>؟ 🎯</div>
<div class="lead" style="margin-top:14px">الوقائع مهمة… بس الهدف أهم</div></div>
<div class="box" style="top:350px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px">
 '''+goal('🏆','حكم في صالحه','مهما خد وقت')+goal('⚡','يخلص بسرعة','ويقفل الموضوع')+goal('🤝','يوصل لحل ودّي','لو ده ممكن')+'''
</div>
<div class="box glass center" style="top:820px;padding:24px 30px;font-size:32px;font-weight:800">اسأله من أول مقابلة: <span class="gold">«إيه النتيجة اللي تريّحك؟»</span></div>''',pill='تعامل مع الموكلين 🤝')
add(date=D,time='14:00',kind='post',media=['p28_1400.png'],
 text='موكلك عايز إيه بالظبط؟ 🎯\n\nفيه موكل عايز حكم في صالحه مهما خد وقت،\nوموكل عايز الموضوع يخلص بسرعة،\nوموكل يفضّل يوصل لحل ودّي لو ده ممكن.\n\nاسأله من أول مقابلة: «إيه النتيجة اللي تريّحك؟»\nلما تعرف هدفه… كلامك معاه هيبقى أوضح، وتوقعاته هتبقى أقرب للواقع 👌\n\nشاركها مع زميل 👇\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: اعرف هدف موكلك (حكم / يخلص بسرعة / حل ودّي) من أول مقابلة')

post('p28_1900','''
<div class="box" style="top:150px"><div class="h1" style="font-size:58px">رفعت الدعوى…<br>والإعلان <span class="gold">اتأخر</span>؟ ⚠️</div></div>
<div class="box" style="top:375px;display:flex;gap:30px;align-items:center">
 <div style="flex:none;width:290px;height:290px;border-radius:50%;border:6px solid rgba(217,178,95,.7);display:grid;place-items:center;background:radial-gradient(circle,rgba(217,178,95,.16),transparent 70%)">
  <div class="center"><div class="gold" style="font-family:CairoL;font-weight:700;font-size:150px;line-height:1">3</div><div style="font-size:44px;font-weight:900">شهور</div></div>
 </div>
 <div class="glass" style="padding:28px 30px;font-size:31px;font-weight:700;line-height:1.7">لو المدعى عليه <b class="gold">متكلّفش بالحضور</b><br>خلال 3 شهور من تقديم الصحيفة<br>لقلم الكتاب، وده بسبب المدعي…<br><b>يجوز اعتبار الدعوى كأن لم تكن</b><br><span style="font-size:26px;color:var(--mute)">(بناءً على طلب المدعى عليه)</span></div>
</div>
<div class="box glass" style="top:725px;padding:24px 32px;font-size:28px;line-height:1.6;color:var(--mute)">📖 المادة 70 من قانون المرافعات المدنية والتجارية<br><span style="color:var(--ink);font-weight:800">تابع الإعلان من يوم إيداع الصحيفة 📌</span></div>''',pill='معلومة إجرائية ⚖️')
add(date=D,time='19:00',kind='post',media=['p28_1900.png'],
 text='معلومة إجرائية ⚖️ رفعت الدعوى… والإعلان اتأخر؟\n\nطبقًا للمادة 70 من قانون المرافعات المدنية والتجارية:\nيجوز، بناءً على طلب المدعى عليه، اعتبار الدعوى كأن لم تكن لو متمّش تكليفه بالحضور خلال ⏳ 3 شهور من تاريخ تقديم الصحيفة لقلم الكتاب، وكان التأخير راجع لفعل المدعي.\n\n📌 سجّل تاريخ إيداع الصحيفة في ملف القضية، وتابع الإعلان من أول يوم.\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='معلومة إجرائية: اعتبار الدعوى كأن لم تكن لعدم التكليف بالحضور خلال 3 شهور من تقديم الصحيفة (م.70 مرافعات)')

sflow('s28_1100','''
<div class="tag" style="font-size:36px;align-self:center">ذكاء اصطناعي بأمان 🤖</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">ملاحظاتك عن الوقائع<br>ملخبطة؟ اطلب منه<br><span class="gold">«رتّبها بالتاريخ»</span></div>
<div class="glass" style="padding:30px 40px;text-align:right">
 '''+''.join(f'<div style="display:flex;align-items:center;gap:22px;padding:12px 0"><span style="width:26px;height:26px;border-radius:50%;background:var(--gold);flex:none"></span><span style="font-size:42px;font-weight:800;color:var(--gold2)">{d}</span><span style="font-size:40px;color:var(--mute)">━━━━━━</span></div>' for d in ['تاريخ 1','تاريخ 2','تاريخ 3'])+'''
</div>
<div style="font-size:48px;font-weight:800;line-height:1.5">وراجع <span class="gold">كل تاريخ</span> على الأوراق ✅<br><span style="font-size:38px;color:var(--mute)">ومن غير بيانات شخصية</span></div>''',gap=46)
add(date=D,time='11:00',kind='story',media=['s28_1100.png'],idea='قصة ذكاء اصطناعي: اطلب منه يرتّب ملاحظات الوقائع بالتاريخ… وراجع كل تاريخ على الأوراق')

video('sv28_1500','''
<div class="sc" data-a="0" data-b="4.4">
 <div style="font-size:160px" data-fx="float" data-at=".1">🎧</div>
 <div style="font-size:88px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".5">وانت بتكتب<br>المذكرة…<br><span class="gold">بتسمع إيه؟</span></div>
</div>
<div class="sc" data-a="4.2" data-b="9.6">
 <div class="col" style="gap:30px;width:900px">
  '''+opt('أ','قرآن 🤍','.2')+opt('ب','موسيقى هادية 🎶','.6')+opt('ج','سكوت تام 🤫','1')+'''
 </div>
 <div style="font-size:46px;font-weight:800;margin-top:50px;color:var(--gold2)" data-fx="rise" data-at="1.6">ابعتلنا الحرف 📩</div>
</div>
'''+END_S.format(a='9.4',line='كل واحد<br><span class="gold">وطريقته</span> 😉'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv28_1500',D=12,preset='c',seed=2815,bpm=84,trans='4.2,9.4',pat=4),media=['sv28_1500.mp4'],idea='قصة فيديو سؤال: وانت بتكتب المذكرة بتسمع إيه؟ (قرآن / موسيقى هادية / سكوت تام)')

sflow('s28_2030','''
<div style="font-size:64px;font-weight:900;line-height:1.35">الاشتراك السنوي =<br><span class="gold">12 شهر بتمن 10</span> 🗓️</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:18px;padding:0 20px">
 '''+''.join(f'<div class="glass" style="height:120px;display:grid;place-items:center;font-size:44px;font-weight:900;{"border:2px solid rgba(217,178,95,.9);background:rgba(217,178,95,.2);color:var(--gold2)" if i>=10 else ""}">{"🎁" if i>=10 else i+1}</div>' for i in range(12))+'''
</div>
<div class="glass" style="padding:30px;font-size:46px;font-weight:800;line-height:1.6">سنوي <span class="gold">2000 ج</span> · شهري <span class="gold">200 ج</span><br><span style="font-size:40px;color:var(--mute)">وابدأ بـ 14 يوم مجانًا</span></div>''',gap=50)
add(date=D,time='20:30',kind='story',media=['s28_2030.png'],idea='قصة أسعار: السنوي 2000 ج = 12 شهر بتمن 10 (تقويم 12 خانة) + 14 يوم مجانًا')

# ======================= SUN 2026-11-29 =======================
D='2026-11-29'
post('p29_1000_1','''
<div class="box center" style="top:190px"><div class="tag" style="font-size:30px">آخر الشهر 🗓️</div>
<div class="h1" style="font-size:78px;margin-top:26px">مراجعة <span class="gold">كل قضاياك</span><br>في آخر الشهر</div>
<div class="lead" style="margin-top:20px">بتاخد منك قد إيه؟</div></div>
<div class="box center" style="top:720px;display:flex;justify-content:center;gap:40px;font-size:40px;font-weight:900">
 <div class="glass" style="padding:20px 40px"><span class="no">قبل</span> 📚</div><div class="glass" style="padding:20px 40px"><span class="ok">بعد</span> 💻</div>
</div>''',pill='قبل / بعد 🔁',foot='اسحب ←',dots=(1,3))
post('p29_1000_2','''
<div class="box" style="top:160px"><span class="tag" style="font-size:34px;background:rgba(252,165,165,.15);color:#fca5a5">قبل 😓 بالورق</span></div>
<div class="box col" style="top:270px;gap:24px">
 '''+li('🗄️','تفتح الدولاب ملف ملف','وتقلّب لحد ما تفتكر كل قضية وقفت فين',ts=38)+li('📝','تجمّع ملاحظاتك','من الأجندة والورق المتوزع',ts=38)+li('⏳','ساعات… وممكن حاجة تفوتك','',ts=38)+'''
</div>''',pill='قبل / بعد 🔁',foot='اسحب ←',dots=(2,3))
post('p29_1000_3','''
<div class="box" style="top:160px"><span class="tag" style="font-size:34px;background:rgba(134,239,172,.15);color:#86efac">بعد 😌 مع ميزان برو</span></div>
<div class="box col" style="top:270px;gap:24px">
 '''+li('📂','كل قضية ليها ملف','على نظام واحد لمكتبك كله',ts=38)+li('🤖','أوراقها ملخّصة بالذكاء الاصطناعي','والملخص مربوط بملف القضية',ts=38)+li('🔒','وحماية بياناتك أولوية','وسريتها كمان',ts=38)+'''
</div>
<div class="box center" style="top:850px"><span class="btn" style="font-size:32px">جرّب 14 يوم مجانًا</span></div>''',pill='قبل / بعد 🔁',dots=(3,3),foot='mezan.pro')
add(date=D,time='10:00',kind='post',media=['p29_1000_1.png','p29_1000_2.png','p29_1000_3.png'],
 text='مراجعة كل قضاياك في آخر الشهر… بتاخد منك قد إيه؟ 🗓️\n\nقبل 😓\n🗄️ تفتح الدولاب ملف ملف\n📝 تجمّع ملاحظاتك من الأجندة والورق المتوزع\n⏳ ساعات… وممكن حاجة تفوتك\n\nبعد 😌 مع ميزان برو\n📂 كل قضية ليها ملف على نظام واحد لمكتبك كله\n🤖 أوراقها ملخّصة بالذكاء الاصطناعي والملخص مربوط بملفها\n🔒 وحماية البيانات وسريتها أولوية\n\nجرّب 14 يوم مجانًا 👈 mezan.pro'+TAGS,
 idea='كاروسيل 3 صور قبل/بعد: مراجعة كل القضايا آخر الشهر — الدولاب والأجندة ضد ملف كل قضية وملخصها')

video('v29_1400','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="drop" data-at=".1">🚪</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">أول ما توصل<br>المكتب…</div>
</div>
<div class="sc" data-a="3.4" data-b="11.6">
 <div class="h2" data-fx="rise" data-at=".1" style="margin-bottom:34px">أول حاجة <span class="gold">بتعملها</span>؟</div>
 <div class="col" style="gap:20px;width:860px">
  '''+opt('أ','☕ قهوتك الأول','.5')+opt('ب','📱 الرسايل والمكالمات','.9')+opt('ج','🗓️ أجندة النهارده','1.3')+opt('د','📂 الملف المستعجل','1.7')+'''
 </div>
</div>
'''+END_P.format(a='11.4',line='قولنا الحرف في الكومنتات 👇'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v29_1400',D=16,preset='bm',seed=2914,bpm=104,trans='3.4,11.4',pat=0),media=['v29_1400.mp4'],title='أول حاجة بتعملها في المكتب؟ | ميزان برو',
 text='سؤال للمحامين 💬\nأول ما توصل المكتب… أول حاجة بتعملها إيه؟ 🚪\n\nأ) ☕ قهوتك الأول\nب) 📱 الرسايل والمكالمات\nج) 🗓️ أجندة النهارده\nد) 📂 الملف المستعجل\n\nقولنا الحرف في الكومنتات 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن سؤال تفاعلي: أول حاجة بتعملها لما توصل المكتب؟ (أ/ب/ج/د)')

post('p29_1900','''
<div class="glowc" style="width:800px;height:800px;left:140px;top:140px"></div>
<div class="box center" style="top:200px"><div style="font-family:Messiri;font-size:200px;line-height:.6" class="gold">“</div></div>
<div class="box center" style="top:350px"><div class="h1" style="font-size:66px;line-height:1.5">التعب اللي بتتعبه النهارده<br>في <span class="gold">الملف</span>…<br>هو الراحة اللي هتلاقيها<br>بكرة في <span class="gold">الجلسة</span></div></div>
<div class="box" style="top:850px;display:flex;justify-content:center"><div class="line" style="width:340px"></div></div>''',pill='جملة النهارده ✨')
add(date=D,time='19:00',kind='post',media=['p29_1900.png'],
 text='"التعب اللي بتتعبه النهارده في الملف… هو الراحة اللي هتلاقيها بكرة في الجلسة" ✨\n\nكمّل يا متر 💪\nشاركها مع زميل بيحضّر لجلسة 👇\nmezan.pro'+TAGS,
 idea='اقتباس تحفيزي: «التعب النهارده في الملف… هو الراحة بكرة في الجلسة»')

sflow('s29_1100','''
<div class="tag" style="font-size:36px;align-self:center">سؤال بيتكرر ❓</div>
<div class="glass" style="padding:34px 40px;font-size:56px;font-weight:900;line-height:1.45;text-align:right">«التجربة المجانية دي<br>لفترة محدودة؟» 🤔</div>
<div style="font-size:150px;font-weight:900;line-height:1"><span class="gold">لأ</span> 🙂</div>
<div style="font-size:58px;font-weight:900;line-height:1.45">الـ <span class="gold">14 يوم مجانًا</span><br>عرض دائم</div>
<div style="font-size:42px;color:var(--mute);font-weight:700">جرّب براحتك… وقرّر بعدها</div>''',gap=40)
add(date=D,time='11:00',kind='story',media=['s29_1100.png'],idea='قصة أسئلة شائعة: التجربة المجانية لفترة محدودة؟ لأ — 14 يوم مجانًا عرض دائم')

video('sv29_1500','''
<div class="sc" data-a="0" data-b="4.2">
 <div style="font-size:150px" data-fx="pop" data-at=".1">📖</div>
 <div style="font-size:84px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".5">وانت بتقرا الملف…<br>جالك <span class="gold">سؤال</span>؟</div>
</div>
<div class="sc" data-a="4" data-b="8.6">
 <div style="font-size:76px;font-weight:900;line-height:1.4" data-fx="rise" data-at=".1">اكتبه فورًا في<br><span class="gold">«أسئلة للموكل»</span></div>
 <div class="paper" data-fx="pop" data-at=".7" style="margin-top:50px;padding:34px 44px;width:860px;text-align:right;font-size:44px;font-weight:800;line-height:1.9">
  <div>❓ ━━━━━━━━</div><div>❓ ━━━━━━</div><div>❓ ━━━━━━━━━</div>
 </div>
</div>
'''+END_S.format(a='8.4',line='المقابلة الجاية<br><span class="gold">مش هيفوتك سؤال</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv29_1500',D=12,preset='dm',seed=2915,bpm=90,trans='4.0,8.4',pat=2),media=['sv29_1500.mp4'],idea='قصة فيديو تنظيم: ورقة «أسئلة للموكل» في كل ملف تكتب فيها أي سؤال وانت بتقرا')

sflow('s29_2030','''
<div style="font-size:62px;font-weight:900;line-height:1.4">موكل جديد؟ ابعتله<br><span class="gold">قايمة المستندات</span><br>المطلوبة منه مكتوبة 📋</div>
<div class="paper" style="padding:34px 44px;text-align:right">
 '''+''.join(f'<div style="display:flex;align-items:center;gap:22px;padding:10px 0;font-size:44px;font-weight:800"><span style="width:52px;height:52px;border-radius:12px;border:4px solid #b88d3a;display:grid;place-items:center;font-size:34px;color:#1f7a45">✔</span>مستند {i}</div>' for i in ['1','2','3'])+'''
</div>
<div style="font-size:46px;font-weight:800;line-height:1.5">أوضح ليه… <span class="gold">وأسرع ليك</span> ⚡</div>''',gap=46)
add(date=D,time='20:30',kind='story',media=['s29_2030.png'],idea='قصة تعامل مع الموكلين: ابعت لموكلك الجديد قايمة المستندات المطلوبة منه مكتوبة')

# ======================= MON 2026-11-30 =======================
D='2026-11-30'
def lawyer(n,lbl,c):
    return f'<div class="glass center" style="padding:24px 16px"><div style="font-size:70px">👤</div><div style="font-size:30px;font-weight:900">محامي {n}</div><div style="font-size:24px;color:{c};margin-top:6px;font-weight:700">{lbl}</div></div>'
post('p30_1000','''
<div class="box" style="top:150px"><div class="h1" style="font-size:56px">في المكتب 3 محامين…<br>وكل واحد بيرتّب <span class="gold">على مزاجه</span> 😅</div></div>
<div class="box" style="top:370px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px">
 '''+lawyer('1','ورق في دولابه','#fca5a5')+lawyer('2','على جهازه','#fca5a5')+lawyer('3','في الشنطة','#fca5a5')+'''
</div>
<div class="box glass" style="top:745px;padding:26px 32px;display:flex;align-items:center;gap:24px;border:2px solid rgba(217,178,95,.6)">
 <img src="../logo.svg" width="80"><div><div style="font-size:34px;font-weight:900"><span class="gold">نظام واحد</span> لمكتبك كله</div><div style="font-size:25px;color:var(--mute);margin-top:4px">وكل قضية ليها ملف بأوراقها وملخصها</div></div>
</div>''',pill='مشكلة وحلها 💡')
add(date=D,time='10:00',kind='post',media=['p30_1000.png'],
 text='في المكتب 3 محامين… وكل واحد بيرتّب على مزاجه 😅\n👤 واحد ورقه في دولابه\n👤 واحد على جهازه\n👤 وواحد في شنطته\n\nوأول ما حد يغيب… محدش لاقي حاجة 🤷\n\nالحل ✨\nنظام واحد لمكتبك كله، وكل قضية ليها ملف بأوراقها وملخصها.\n\nميزان برو: نظام إدارة متكامل (ERP) لمكاتب المحاماة.\nاعرف أكتر 👈 mezan.pro'+TAGS,
 idea='مشكلة وحلها: كل محامي في المكتب بيرتّب على مزاجه (دولاب/جهاز/شنطة) ← نظام واحد للمكتب كله')

def sect(n,t,at):
    return f'<div class="glass li" data-fx="right" data-at="{at}" style="padding:20px 34px;width:820px"><div class="num">{n}</div><div class="t" style="font-size:42px">{t}</div></div>'
video('v30_1400','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="drop" data-at=".1">📄</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:74px;margin-top:20px">قدامك ورقة فاضية<br>و<span class="gold">مذكرة</span> لازم تتكتب؟</div>
</div>
<div class="sc" data-a="3.4" data-b="7.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:34px">ذكاء اصطناعي بأمان 🤖</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:30px">خلّيه يقترح<br><span class="gold">الهيكل</span> بس</div>
</div>
<div class="sc" data-a="7.2" data-b="12.6">
 <div class="col" style="gap:18px">
  '''+sect('1','المقدمة','.2')+sect('2','الوقائع','.6')+sect('3','الدفوع','1')+sect('4','الطلبات','1.4')+'''
 </div>
 <div class="lead" data-fx="rise" data-at="2" style="font-size:42px;margin-top:34px;color:var(--ink);font-weight:800">والمضمون… <span class="gold">بقلمك وخبرتك</span> ✍️</div>
</div>
'''+END_P.format(a='12.4',line='أداة تساعدك… والقرار ليك'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v30_1400',D=16,preset='em',seed=3014,bpm=100,trans='3.4,7.2,12.4',pat=3),media=['v30_1400.mp4'],title='هيكل المذكرة بالذكاء الاصطناعي | ميزان برو',
 text='قدامك ورقة فاضية ومذكرة لازم تتكتب؟ 📄\n\nنصيحة ذكاء اصطناعي بأمان 🤖\nخلّي الأداة تقترح عليك هيكل المذكرة بس:\n1️⃣ المقدمة\n2️⃣ الوقائع\n3️⃣ الدفوع\n4️⃣ الطلبات\n\nوالمضمون والصياغة… بقلمك وخبرتك ✍️\nومن غير ما تحط بيانات شخصية لموكلك في أداة عامة 🔒\n\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='فيديو موشن ذكاء اصطناعي بأمان: خلّيه يقترح هيكل المذكرة (مقدمة/وقائع/دفوع/طلبات) والمضمون عليك')

post('p30_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:60px">اختار <span class="gold">كفّتك</span> ⚖️</div></div>
<svg style="position:absolute;left:140px;top:270px" width="800" height="420" viewBox="0 0 800 420">
 <defs><linearGradient id="gg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3d998"/><stop offset="1" stop-color="#b88d3a"/></linearGradient></defs>
 <rect x="392" y="40" width="16" height="330" rx="8" fill="url(#gg)"/>
 <rect x="300" y="360" width="200" height="22" rx="11" fill="url(#gg)"/>
 <circle cx="400" cy="40" r="22" fill="url(#gg)"/>
 <rect x="90" y="70" width="620" height="12" rx="6" fill="url(#gg)"/>
 <line x1="140" y1="80" x2="80" y2="210" stroke="#d9b25f" stroke-width="4"/><line x1="140" y1="80" x2="200" y2="210" stroke="#d9b25f" stroke-width="4"/>
 <line x1="660" y1="80" x2="600" y2="210" stroke="#d9b25f" stroke-width="4"/><line x1="660" y1="80" x2="720" y2="210" stroke="#d9b25f" stroke-width="4"/>
 <path d="M40 210 Q140 290 240 210 Z" fill="rgba(217,178,95,.35)" stroke="#d9b25f" stroke-width="4"/>
 <path d="M560 210 Q660 290 760 210 Z" fill="rgba(217,178,95,.35)" stroke="#d9b25f" stroke-width="4"/>
</svg>
<div style="position:absolute;top:580px;left:90px;width:340px" class="glass center"><div style="padding:22px"><div style="font-size:32px;font-weight:800;color:var(--mute)">سنوي</div><div class="gold" style="font-size:70px;font-weight:900;line-height:1.3">2000 ج</div><div style="font-size:24px;color:var(--mute)">لمدة سنة</div></div></div>
<div style="position:absolute;top:580px;right:90px;width:340px" class="glass center"><div style="padding:22px"><div style="font-size:32px;font-weight:800;color:var(--mute)">شهري</div><div class="gold" style="font-size:70px;font-weight:900;line-height:1.3">200 ج</div><div style="font-size:24px;color:var(--mute)">كل شهر</div></div></div>
<div class="box center" style="top:855px"><span class="btn" style="font-size:34px">ابدأ بـ 14 يوم مجانًا</span></div>''',pill='الأسعار 💳')
add(date=D,time='19:00',kind='post',media=['p30_1900.png'],
 text='اختار كفّتك ⚖️\n\n📅 شهري: 200 ج\n🗓️ سنوي: 2000 ج\n\nوقبل ما تختار… جرّب ميزان برو 14 يوم مجانًا 🎁\nنظام إدارة متكامل لمكاتب المحاماة، بيلخّص أوراق ومستندات القضايا بالذكاء الاصطناعي ويربط الملخص بملف القضية.\n\nابدأ من هنا 👈 mezan.pro'+TAGS,
 idea='تذكير بالأسعار بتصميم ميزان: كفّة شهري 200 ج وكفّة سنوي 2000 ج + 14 يوم مجانًا')

sflow('s30_1100','''
<div style="font-family:Messiri;font-size:220px;line-height:.5" class="gold">“</div>
<div style="font-size:76px;font-weight:900;line-height:1.5">الهدوء<br>قدّام <span class="gold">القاضي</span>…<br>بيبدأ من ترتيب<br><span class="gold">مكتبك</span></div>
<div class="line" style="width:300px;align-self:center"></div>''',gap=56)
add(date=D,time='11:00',kind='story',media=['s30_1100.png'],idea='قصة اقتباس: «الهدوء قدّام القاضي… بيبدأ من ترتيب مكتبك»')

video('sv30_1500','''
<div class="sc" data-a="0" data-b="4">
 <div style="font-size:84px;font-weight:900;line-height:1.4" data-fx="rise" data-at=".2">محتاج إيه<br>من نظام<br><span class="gold">لمكتبك</span>؟ 🤔</div>
</div>
<div class="sc" data-a="3.8" data-b="8.8">
 <div class="col" style="gap:30px;width:900px">
  '''+li('🗂️','يدير شغل المكتب كله','نظام إدارة متكامل (ERP)','.2','34px 40px',48)+li('🤖','يلخّص أوراق القضايا','والملخص مربوط بملفها','.8','34px 40px',48)+li('🔒','يحافظ على السرية','حماية البيانات أولوية','1.4','34px 40px',48)+'''
 </div>
</div>
'''+END_S.format(a='8.6',line='ده <span class="gold">ميزان برو</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv30_1500',D=12,preset='f',seed=3015,bpm=94,trans='3.8,8.6',pat=1),media=['sv30_1500.mp4'],idea='قصة فيديو ميزة: محتاج إيه من نظام لمكتبك؟ يدير المكتب · يلخّص الأوراق · يحافظ على السرية')

sflow('s30_2030','''
<div style="font-size:150px">⏱️</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">أطول وقت استنيته<br>على <span class="gold">رول الجلسة</span>؟</div>
'''+''.join(f'<div class="glass" style="padding:30px;font-size:56px;font-weight:900">{x}</div>' for x in ['ساعة 😌','ساعتين 😐','3 ساعات وأكتر 😵'])+'''
<div style="font-size:42px;font-weight:700;color:var(--gold2)">ابعتلنا إجابتك 📩</div>''',gap=36)
add(date=D,time='20:30',kind='story',media=['s30_2030.png'],idea='قصة سؤال: أطول وقت استنيته على رول الجلسة؟ (ساعة / ساعتين / 3 ساعات وأكتر)')

# ======================= TUE 2026-12-01 =======================
D='2026-12-01'
video('v01_1000','''
<div class="sc" data-a="0" data-b="3.8">
 <div class="glass" data-fx="pop" data-at=".1" style="padding:26px 40px;font-size:44px;font-weight:800;text-align:right">📱 «ممكن تبعتلي آخر<br>أخبار قضيتي كلها؟»</div>
 <div class="h1" data-fx="rise" data-at=".8" style="font-size:64px;margin-top:36px">موكل طالب <span class="gold">تحديث شامل</span></div>
</div>
<div class="sc" data-a="3.6" data-b="8">
 <span class="tag" data-fx="pop" data-at=".1" style="font-size:40px;background:rgba(252,165,165,.15);color:#fca5a5">قبل 😓 بالورق</span>
 <div class="col" style="gap:18px;margin-top:30px;width:840px">
  '''+li('🗄️','تقلّب الملف من أوله','',at='.4',ts=40)+li('📝','تجمّع من هنا ومن هنا','',at='.8',ts=40)+li('⏳','والرد ياخد يوم','',at='1.2',ts=40)+'''
 </div>
</div>
<div class="sc" data-a="7.8" data-b="12.6">
 <span class="tag" data-fx="pop" data-at=".1" style="font-size:40px;background:rgba(134,239,172,.15);color:#86efac">بعد 😌 مع ميزان برو</span>
 <div class="col" style="gap:18px;margin-top:30px;width:840px">
  '''+li('📂','تفتح ملف قضيته','',at='.4',ts=40)+li('🤖','الأوراق وملخصها قدامك','',at='.8',ts=40)+li('✅','وترد وانت مطمّن','',at='1.2',ts=40)+'''
 </div>
</div>
'''+END_P.format(a='12.4',line='نظام إدارة متكامل لمكاتب المحاماة'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v01_1000',D=16,preset='am2',seed=110,bpm=92,trans='3.6,7.8,12.4',pat=4),media=['v01_1000.mp4'],title='موكل طالب تحديث شامل | ميزان برو',
 text='📱 «ممكن تبعتلي آخر أخبار قضيتي كلها؟»\n\nقبل 😓 بالورق\nتقلّب الملف من أوله، وتجمّع من هنا ومن هنا… والرد ياخد يوم.\n\nبعد 😌 مع ميزان برو\nتفتح ملف قضيته، الأوراق وملخصها بالذكاء الاصطناعي قدامك… وترد وانت مطمّن ✅\n\nجرّب 14 يوم مجانًا 👈 mezan.pro'+TAGS,
 idea='فيديو موشن قبل/بعد: موكل طالب تحديث شامل عن قضيته — تقليب الملف ضد ملف قضيته وملخص أوراقها')

def court(n,items,c):
    return f'<div class="glass" style="padding:24px 26px"><div style="font-size:34px;font-weight:900;color:{c}">🏛️ محكمة {n}</div><div style="font-size:28px;color:var(--mute);margin-top:8px;line-height:1.6">{items}</div></div>'
post('p01_1400','''
<div class="box" style="top:150px"><div class="h1" style="font-size:58px">رتّب جلسات الأسبوع<br><span class="gold">حسب المحكمة</span> 🗺️</div>
<div class="lead" style="margin-top:12px">بدل ما تروح نفس المكان مرتين</div></div>
<div class="box" style="top:430px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px">
 '''+court('أ','جلسة الأحد<br>جلسة الأربع','var(--gold2)')+court('ب','جلسة الاتنين','var(--gold2)')+court('ج','جلسة التلات<br>جلسة الخميس','var(--gold2)')+'''
</div>
<div class="box glass" style="top:720px;padding:24px 32px;font-size:30px;font-weight:700;line-height:1.7">✅ شوف لو فيه مشوار يتجمّع مع جلسة<br>✅ اعرف هتكون فين كل يوم من أوله</div>''',pill='نصيحة تنظيم وقت ⏰')
add(date=D,time='14:00',kind='post',media=['p01_1400.png'],
 text='نصيحة تنظيم وقت ⏰\nرتّب جلسات الأسبوع حسب المحكمة 🗺️\n\nبص على أجندة الأسبوع، وجمّع الجلسات اللي في نفس المحكمة مع بعض:\n✅ تشوف لو فيه مشوار تاني ينفع يتجمّع مع جلسة\n✅ تعرف هتكون فين كل يوم من أوله\n✅ ووقت الطريق يقلّ\n\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='نصيحة تنظيم وقت: رتّب جلسات الأسبوع حسب المحكمة علشان تجمّع المشاوير')

post('p01_1900','''
<div class="box" style="top:160px"><div class="tag" style="font-size:30px">سؤال بيتكرر ❓</div>
<div class="h1" style="font-size:60px;margin-top:20px">«يعني الذكاء الاصطناعي<br>هيكتب لي <span class="gold">المذكرة</span>؟» 🤔</div></div>
<div class="box" style="top:470px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
 <div class="glass" style="padding:30px"><div style="font-size:30px;font-weight:900;color:var(--gold2)">🤖 ميزان برو</div><div style="font-size:30px;font-weight:700;line-height:1.6;margin-top:12px">بيلخّص أوراق ومستندات القضية<br>ويربط الملخص بملفها</div></div>
 <div class="glass" style="padding:30px"><div style="font-size:30px;font-weight:900;color:var(--gold2)">⚖️ إنت</div><div style="font-size:30px;font-weight:700;line-height:1.6;margin-top:12px">بخبرتك بتقرّر<br>وبقلمك بتكتب</div></div>
</div>
<div class="box center" style="top:790px;font-size:36px;font-weight:900">الملخص يوفّر عليك… <span class="gold">والمذكرة مذكرتك</span> ✍️</div>''',pill='أسئلة شائعة 💬')
add(date=D,time='19:00',kind='post',media=['p01_1900.png'],
 text='سؤال بيتكرر ❓\n«يعني الذكاء الاصطناعي في ميزان برو هيكتب لي المذكرة؟» 🤔\n\nالذكاء الاصطناعي في ميزان برو بيلخّص أوراق ومستندات القضية، ويربط الملخص بملف القضية 🤖\nوإنت بخبرتك بتقرّر، وبقلمك بتكتب ⚖️✍️\n\nالملخص يوفّر عليك… والمذكرة مذكرتك.\n\nجرّب 14 يوم مجانًا 👈 mezan.pro'+TAGS,
 idea='أسئلة شائعة: «الذكاء الاصطناعي هيكتب لي المذكرة؟» — بيلخّص الأوراق ويربطها بالملف، والكتابة والقرار ليك')

sflow('s01_1100','''
<div style="font-size:150px">😤</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">موكلك متعصّب؟</div>
<div class="glass" style="padding:40px;font-size:64px;font-weight:900;line-height:1.5"><span class="gold">اسمعه للآخر</span><br>قبل ما ترد 👂</div>
<div style="font-size:46px;font-weight:800;line-height:1.6;color:var(--mute)">ساعات اللي محتاجه…<br>حد يسمعه الأول</div>''',gap=46)
add(date=D,time='11:00',kind='story',media=['s01_1100.png'],idea='قصة تعامل مع الموكلين: موكلك متعصّب؟ اسمعه للآخر قبل ما ترد')

video('sv01_1500','''
<div class="sc" data-a="0" data-b="4.2">
 <div style="font-size:150px" data-fx="pop" data-at=".1">📋</div>
 <div style="font-size:82px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".5">قبل ما تنسخ<br>رد أداة<br><span class="gold">الذكاء الاصطناعي</span>…</div>
</div>
<div class="sc" data-a="4" data-b="8.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🗣️</div>
 <div style="font-size:84px;font-weight:900;line-height:1.35;margin-top:30px" data-fx="rise" data-at=".4">اقراه<br><span class="gold">بصوت عالي</span></div>
</div>
'''+END_S.format(a='8.4',line='لو مش شبه أسلوبك…<br><span class="gold">عدّله</span> ✍️'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv01_1500',D=12,preset='a',seed=115,bpm=86,trans='4.0,8.4',pat=0),media=['sv01_1500.mp4'],idea='قصة فيديو ذكاء اصطناعي: قبل ما تنسخ الرد اقراه بصوت عالي… ولو مش شبه أسلوبك عدّله')

def mcard(t,p,s,hl=False):
    b='border:3px solid rgba(217,178,95,.9);background:linear-gradient(135deg,rgba(217,178,95,.28),rgba(217,178,95,.06))' if hl else ''
    return f'<div class="glass" style="padding:24px 44px;text-align:right;position:relative;{b}"><div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:40px;font-weight:800;color:var(--mute)">{t}</span><img src="../logo.svg" width="60"></div><div class="gold" style="font-size:74px;font-weight:900;line-height:1.25;margin-top:4px">{p}</div><div style="font-size:34px;color:var(--mute)">{s}</div></div>'
sflow('s01_2030','''
<div style="font-size:64px;font-weight:900;line-height:1.35">كارت <span class="gold">ميزان برو</span> 💳<br><span style="font-size:44px;color:var(--mute)">اختار اللي يناسبك</span></div>
'''+mcard('تجربة','مجانًا','14 يوم',True)+mcard('شهري','200 ج','كل شهر')+mcard('سنوي','2000 ج','لمدة سنة'),gap=28)
add(date=D,time='20:30',kind='story',media=['s01_2030.png'],idea='قصة أسعار بشكل كروت عضوية: تجربة 14 يوم مجانًا · شهري 200 ج · سنوي 2000 ج')

json.dump(M,open('mw6a.json','w'),ensure_ascii=False,indent=1);print(len(M))
