from w9a import *
M.clear()

# ======================= WED 2026-12-23 =======================
D='2026-12-23'
post('p23_1000','''
<div class="box" style="top:150px;display:flex;gap:30px;align-items:center">
 <div style="flex:none;width:150px;height:150px;border-radius:40px;display:grid;place-items:center;font-size:110px;font-weight:900;color:var(--navy);background:linear-gradient(160deg,var(--gold2),var(--gold) 60%,#b88d3a)">؟</div>
 <div class="h1" style="font-size:54px">الملخص بالذكاء الاصطناعي<br><span class="gold">بيغني عن قراية الورق؟</span></div>
</div>
<div class="box glass" style="top:420px;padding:44px 46px;border:2px solid rgba(217,178,95,.6)">
 <div style="font-size:90px;font-weight:900;color:#fca5a5;line-height:1">لأ 🙅</div>
 <div style="font-size:40px;font-weight:800;line-height:1.65;margin-top:20px">الملخص بيديك <span class="gold">الصورة بسرعة</span> 🗺️<br>ويوجّهك للمهم في الملف…<br>و<span class="gold">المراجعة على الأصل</span> عليك ✅</div>
</div>''',pill='أسئلة شائعة ❓')
add(date=D,time='10:00',kind='post',media=['p23_1000.png'],
 text='سؤال بيتسأل كتير ❓\nالملخص بالذكاء الاصطناعي بيغني عن قراية الورق؟\n\nلأ 🙅\nفي ميزان برو، الملخص بيديك الصورة بسرعة 🗺️ ويكون مربوط بملف القضية…\nوالمراجعة على الأصل عليك ✅\n\nالذكاء الاصطناعي مساعد… والمحامي هو اللي بيقرر ⚖️\nmezan.pro'+TAGS,
 idea='أسئلة شائعة: الملخص بالذكاء الاصطناعي بيغني عن قراية الورق؟ لأ — بيديك الصورة بسرعة والمراجعة على الأصل عليك')

video('v23_1400','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">⚽</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:76px;margin-top:20px">لو مكتبك <span class="gold">فريق كورة</span>…<br>إنت بتلعب فين؟</div>
</div>
<div class="sc" data-a="3.4" data-b="12.4">
 <div class="col" style="gap:22px;width:880px">
  '''+opt('أ','🧤 حارس: بحمي الملفات',.3)+opt('ب','🛡️ دفاع: بلاقي الثغرات',.8)+opt('ج','🎯 وسط: بنظّم الشغل',1.3)+opt('د','⚡ هجوم: المرافعة عليّا',1.8)+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='قولنا مركزك في الكومنتات 👇'),D=16)
add(date=D,time='14:00',kind='post',video=dict(src='v23_1400',D=16,preset='a',seed=2314,bpm=122,trans='3.4,12.2',pat=3),media=['v23_1400.mp4'],title='لو مكتبك فريق كورة | ميزان برو',
 text='لو مكتبك فريق كورة ⚽… إنت بتلعب فين؟\n\nأ) 🧤 حارس: بحمي الملفات\nب) 🛡️ دفاع: بلاقي الثغرات\nج) 🎯 وسط: بنظّم الشغل\nد) ⚡ هجوم: المرافعة عليّا\n\nاكتب الحرف… ومنشن زميلك اللي بيلعب في المركز التاني 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن سؤال تفاعلي: لو مكتبك فريق كورة إنت بتلعب فين؟ (حارس / دفاع / وسط / هجوم)')

def fac(e,t,d):
    return f'<div class="glass center" style="padding:34px 16px"><div style="font-size:80px">{e}</div><div style="font-size:40px;font-weight:900;margin-top:10px">{t}</div><div style="font-size:26px;color:var(--mute);margin-top:6px;line-height:1.45">{d}</div></div>'
post('p23_1900','''
<div class="box center" style="top:150px"><div class="h1" style="font-size:54px">موكلك بيقارن قضيته<br>بـ<span class="gold">قضية جاره</span>؟ 🏘️</div></div>
<div class="box center" style="top:375px"><div class="lead" style="font-size:36px">اشرحله بهدوء: كل قضية ليها 👇</div></div>
<div class="box" style="top:460px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px">
 '''+fac('📜','وقائعها','اللي حصل فعلًا')+fac('📑','مستنداتها','اللي في إيدنا')+fac('⚖️','ظروفها','وتفاصيلها الخاصة')+'''
</div>
<div class="box center" style="top:850px;font-size:34px;font-weight:800">المقارنة بتقلقه… <span class="gold">والشرح بيطمّنه</span> 🤝</div>''',pill='مع الموكلين 🤝')
add(date=D,time='19:00',kind='post',media=['p23_1900.png'],
 text='موكلك بيقارن قضيته بقضية جاره؟ 🏘️\n«بس جاري قضيته خلصت في شهرين!»\n\nاشرحله بهدوء إن كل قضية ليها:\n📜 وقائعها\n📑 مستنداتها\n⚖️ وظروفها الخاصة\n\nالمقارنة بتقلقه… والشرح بيطمّنه 🤝\nحصلت معاك قبل كده؟ قولنا 👇\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: موكلك بيقارن قضيته بقضية جاره؟ اشرحله إن كل قضية ليها وقائعها ومستنداتها وظروفها')

sflow('s23_1100','''
<div style="width:300px;height:300px;margin:0 auto;border-radius:50%;border:10px solid rgba(217,178,95,.85);display:grid;place-items:center;background:rgba(217,178,95,.08)"><div class="center"><div class="gold" style="font-size:150px;font-weight:900;line-height:1">5</div><div style="font-size:44px;font-weight:900">دقايق</div></div></div>
<div style="font-size:66px;font-weight:900;line-height:1.4">قبل ما تدخل<br>الجلسة… ⏳</div>
<div class="glass" style="padding:40px 30px;border:2px solid rgba(217,178,95,.7)"><div style="font-size:58px;font-weight:900;line-height:1.45">اقرا <span class="gold">آخر ملاحظة</span><br>في ملف القضية 📝</div></div>''',gap=50)
add(date=D,time='11:00',kind='story',media=['s23_1100.png'],idea='قصة تنظيم: 5 دقايق قبل الجلسة — اقرا آخر ملاحظة في ملف القضية (ساعة إيقاف)')

video('sv23_1500','''
<div class="sc" data-a="0" data-b="4.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🗓️</div>
 <div style="font-size:92px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">الجلسة<br><span class="gold">اتأجلت</span>؟</div>
</div>
<div class="sc" data-a="4.4" data-b="9.4">
 <div class="gold" style="font-family:Messiri;font-size:260px;line-height:.7;height:150px" data-fx="fade" data-at=".1">“</div>
 <div style="font-size:84px;font-weight:900;line-height:1.45" data-fx="rise" data-at=".4">كل تأجيل…<br><span class="gold">فرصة تتحضّر</span><br>أحسن 💪</div>
</div>
'''+END_S.format(a='9.2',line='يومك طيب<br><span class="gold">يا متر</span> 🤍'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv23_1500',D=12,preset='bm',seed=2315,bpm=90,trans='4.4,9.2',pat=0),media=['sv23_1500.mp4'],idea='قصة فيديو اقتباس: «كل تأجيل… فرصة تتحضّر أحسن»')

def notif(e,t,s,tm):
    return f'<div style="background:rgba(255,255,255,.92);color:#1b2440;border-radius:36px;padding:30px 34px;display:flex;gap:26px;align-items:center;text-align:right;box-shadow:0 16px 40px rgba(0,0,0,.35)"><div style="flex:none;width:100px;height:100px;border-radius:24px;background:#0b1630;display:grid;place-items:center;font-size:56px">{e}</div><div style="flex:1"><div style="display:flex;justify-content:space-between"><div style="font-size:30px;font-weight:800;color:#6a7593">تذكير</div><div style="font-size:26px;color:#8a93ab">{tm}</div></div><div style="font-size:46px;font-weight:900;margin-top:4px">{t}</div><div style="font-size:34px;font-weight:700;color:#3a4566">{s}</div></div></div>'
sflow('s23_2030','''
<div style="font-size:66px;font-weight:900;line-height:1.35">عندك <span class="gold">3 تنبيهات</span> 🔔</div>
'''+notif('🎁','14 يوم مجانًا','جرّب الأول… وبعدين قرّر','دلوقتي')+notif('🗓️','شهري: 200 ج','لو بتحب تمشي شهر بشهر','دلوقتي')+notif('🗓️','سنوي: 2000 ج','السنة كلها مرة واحدة','دلوقتي'),gap=40)
add(date=D,time='20:30',kind='story',media=['s23_2030.png'],idea='قصة أسعار بشكل إشعارات موبايل: 14 يوم مجانًا · شهري 200 ج · سنوي 2000 ج')

# ======================= THU 2026-12-24 =======================
D='2026-12-24'
post('p24_1000','''
<div class="box" style="top:150px"><div class="h1" style="font-size:52px">موكلك بيسأل: «الورق اللي ادتهولك<br><span class="gold">فيه إيه؟</span>» 😅</div><div class="lead" style="font-size:32px;margin-top:8px">وانت لسه مقريتهوش كله</div></div>
<div class="box row" style="top:400px;gap:14px;align-items:stretch">
 <div class="glass center" style="flex:1;padding:30px 16px"><div style="font-size:64px">📄📄</div><div style="font-size:32px;font-weight:900;margin-top:12px;line-height:1.4">أوراق<br>القضية</div></div>
 <div style="display:grid;place-items:center;font-size:60px;color:var(--gold)">←</div>
 <div class="glass center" style="flex:1;padding:30px 16px;border:2px solid rgba(217,178,95,.75)"><div style="font-size:64px">🤖</div><div style="font-size:32px;font-weight:900;margin-top:12px;line-height:1.4">ملخص بالذكاء<br>الاصطناعي</div></div>
 <div style="display:grid;place-items:center;font-size:60px;color:var(--gold)">←</div>
 <div class="glass center" style="flex:1;padding:30px 16px"><div style="font-size:64px">📂</div><div style="font-size:32px;font-weight:900;margin-top:12px;line-height:1.4">مربوط بملف<br>القضية</div></div>
</div>
<div class="box center" style="top:800px;font-size:33px;font-weight:800;line-height:1.6">تبص على الملخص وتطمّنه بالصورة العامة…<br><span class="gold">وتراجع الأصل بالتفصيل</span> ✅</div>''',pill='مشكلة وحلها 💡')
add(date=D,time='10:00',kind='post',media=['p24_1000.png'],
 text='موكلك بيسأل: «الورق اللي ادتهولك فيه إيه؟» 😅\nوانت لسه مقريتهوش كله…\n\nفي ميزان برو:\n📄 أوراق ومستندات القضية\n🤖 بتتلخّص بالذكاء الاصطناعي\n📂 والملخص مربوط بملف القضية\n\nتبص على الملخص وتطمّن موكلك بالصورة العامة… وتراجع الأصل بالتفصيل ✅\n\nجرّب 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='مشكلة وحلها: موكلك بيسأل الورق فيه إيه وانت لسه مقريتهوش ← ملخص بالذكاء الاصطناعي مربوط بملف القضية (3 خانات بأسهم)')

def pl(k,v):
    return f'<div style="display:flex;gap:20px;align-items:baseline"><span style="flex:none;font-size:28px;font-weight:900;color:#fff;background:#0b1630;border-radius:10px;padding:4px 16px">{k}</span><span style="font-size:33px;font-weight:700;line-height:1.55">{v}</span></div>'
post('p24_1400','''
<div class="box" style="top:150px"><div class="h1" style="font-size:54px">طلب واضح = <span class="gold">رد أحسن</span> 🎯</div><div class="lead" style="font-size:32px;margin-top:6px">حدّد للذكاء الاصطناعي 3 حاجات:</div></div>
<div class="box paper" style="top:350px;padding:40px 44px">
 <div class="col" style="gap:26px">
 '''+pl('الدور','«إنت مساعد في مكتب محاماة»')+pl('المطلوب','«اكتب رسالة لموكل إن الجلسة اتأجلت»')+pl('الشكل','«في 4 سطور… بالعامية المهذبة»')+'''
 </div>
</div>
<div class="box glass" style="top:770px;padding:24px 32px;font-size:30px;font-weight:800;line-height:1.55">🔒 من غير أسماء أو بيانات موكلين… <span class="gold">وراجع قبل ما تبعت</span></div>''',pill='ذكاء اصطناعي بأمان 🛡️')
add(date=D,time='14:00',kind='post',media=['p24_1400.png'],
 text='طلب واضح = رد أحسن 🎯\nحدّد للذكاء الاصطناعي 3 حاجات:\n\n👤 الدور: «إنت مساعد في مكتب محاماة»\n📝 المطلوب: «اكتب رسالة لموكل إن الجلسة اتأجلت»\n📐 الشكل: «في 4 سطور… بالعامية المهذبة»\n\n🔒 من غير أسماء أو بيانات موكلين… وراجع قبل ما تبعت.\nاحفظ البوست 🔖\nmezan.pro'+TAGS,
 idea='نصيحة ذكاء اصطناعي بأمان: طلب واضح = رد أحسن — حدّد الدور · المطلوب · الشكل (مثال مكتوب على ورقة)')

video('v24_1900','''
<div class="sc" data-a="0" data-b="3.2">
 <img src="../logo.svg" width="150" data-fx="spin" data-at=".1">
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:80px;margin-top:20px">ميزان برو<br>في <span class="gold">3 كلمات</span></div>
</div>
<div class="sc" data-a="3" data-b="6.2">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🗂️</div>
 <div class="gold" data-fx="stamp" data-at=".4" style="font-family:Messiri;font-size:130px;line-height:1.4">منظّم</div>
 <div class="lead" data-fx="rise" data-at=".8" style="font-size:44px">نظام إدارة متكامل لمكتبك</div>
</div>
<div class="sc" data-a="6" data-b="9.2">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤖</div>
 <div class="gold" data-fx="stamp" data-at=".4" style="font-family:Messiri;font-size:130px;line-height:1.4">ملخّص</div>
 <div class="lead" data-fx="rise" data-at=".8" style="font-size:44px">أوراق القضايا بالذكاء الاصطناعي</div>
</div>
<div class="sc" data-a="9" data-b="12.4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🔒</div>
 <div class="gold" data-fx="stamp" data-at=".4" style="font-family:Messiri;font-size:130px;line-height:1.4">محمي</div>
 <div class="lead" data-fx="rise" data-at=".8" style="font-size:44px">حماية البيانات وسريتها أولوية</div>
</div>
'''+END_P.format(a='12.2',line='جرّبه 14 يوم مجانًا'),D=16)
add(date=D,time='19:00',kind='post',video=dict(src='v24_1900',D=16,preset='fm',seed=2419,bpm=96,trans='3,6,9,12.2',pat=2),media=['v24_1900.mp4'],title='ميزان برو في 3 كلمات',
 text='ميزان برو في 3 كلمات ⚖️\n\n🗂️ منظّم: نظام إدارة متكامل (ERP) لمكتب المحاماة\n🤖 ملخّص: أوراق ومستندات القضايا بتتلخّص بالذكاء الاصطناعي ومربوطة بملف القضية\n🔒 محمي: حماية البيانات وسريتها أولوية\n\nجرّبه 14 يوم مجانًا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن ميزة: ميزان برو في 3 كلمات (منظّم · ملخّص · محمي)')

sflow('s24_1100','''
<div style="font-size:150px;line-height:1">🔊</div>
<div style="font-size:66px;font-weight:900;line-height:1.4">أكتر صوت بتسمعه<br>في <span class="gold">المحكمة</span>؟</div>
'''+opt('1','📢 النداء على الرول',None).replace(' data-fx="right" data-at="None"','')+opt('2','📱 رنّة الموبايلات',None).replace(' data-fx="right" data-at="None"','')+opt('3','🗣️ الزحمة والكلام',None).replace(' data-fx="right" data-at="None"','')+'''
<div style="font-size:44px;font-weight:700;color:#c9d4ea">ابعتلنا رقمك في رسالة 📩</div>''',gap=34)
add(date=D,time='11:00',kind='story',media=['s24_1100.png'],idea='قصة سؤال: أكتر صوت بتسمعه في المحكمة؟ (النداء على الرول / رنّة الموبايلات / الزحمة)')

video('sv24_1500','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:160px" data-fx="drop" data-at=".1">🗄️</div>
 <div style="font-size:80px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">الدرج الأخير<br>في مكتبك… <span class="gold">فيه إيه؟</span></div>
</div>
<div class="sc" data-a="3.4" data-b="8.6">
 <div style="font-size:64px;font-weight:900;line-height:1.45" data-fx="rise" data-at=".1">قبل السنة الجديدة<br><span class="gold">10 دقايق</span> تفضّيه 🧹</div>
 <div class="col" style="width:100%;gap:28px;margin-top:50px">
  '''+li('📂','اللي يتحفظ ← في ملفه',at='.7',ts=52,pad='30px 36px')+li('🗑️','واللي ملوش لازمة ← برا',at='1.3',ts=52,pad='30px 36px')+'''
 </div>
</div>
'''+END_S.format(a='8.4',line='درج فاضي…<br><span class="gold">دماغ رايقة</span> ✨'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv24_1500',D=12,preset='dm',seed=2415,bpm=108,trans='3.4,8.4',pat=3),media=['sv24_1500.mp4'],idea='قصة فيديو تنظيم: الدرج الأخير في مكتبك فيه إيه؟ 10 دقايق تفضّيه قبل السنة الجديدة')

sflow('s24_2030','''
<div class="tag" style="font-size:40px;align-self:center">سؤال بيتسأل كتير ❓</div>
<div style="font-size:72px;font-weight:900;line-height:1.4">بيانات موكليني<br><span class="gold">في أمان</span>؟</div>
<div style="width:340px;height:340px;margin:0 auto;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle,rgba(217,178,95,.3),rgba(217,178,95,.05) 70%);border:6px solid rgba(217,178,95,.85);font-size:170px">🔒</div>
<div style="font-size:56px;font-weight:800;line-height:1.55">في ميزان برو…<br><span class="gold">حماية البيانات وسريتها</span><br>أولوية</div>''',gap=40)
add(date=D,time='20:30',kind='story',media=['s24_2030.png'],idea='قصة أسئلة شائعة: بيانات موكليني في أمان؟ حماية البيانات وسريتها أولوية في ميزان برو (قفل في دايرة)')

# ======================= FRI 2026-12-25 =======================
D='2026-12-25'
video('v25_1000','''
<div class="sc" data-a="0" data-b="3.6">
 <div style="font-size:150px" data-fx="pop" data-at=".1">🤲</div>
 <div class="h1" data-fx="rise" data-at=".4" style="font-size:80px;margin-top:20px">جمعة مباركة<br><span class="gold">يا متر</span> 🤍</div>
</div>
<div class="sc" data-a="3.4" data-b="12.4">
 <div class="h2" data-fx="rise" data-at=".1" style="font-size:58px;margin-bottom:36px">أمنياتنا ليك في <span class="gold">2027</span> ✨</div>
 <div class="col" style="gap:22px;width:860px">
  '''+li('📂','قضايا أوضح… وملفات مترتّبة',at='.6',ts=42)+li('🤝','موكلين متفهّمين',at='1.2',ts=42)+li('⚖️','حق بيرجع لأصحابه',at='1.8',ts=42)+li('👨‍👩‍👧','ووقت أكتر للعيلة',at='2.4',ts=42)+'''
 </div>
</div>
'''+END_P.format(a='12.2',line='إنت تتمنّى إيه؟ قولنا 👇'),D=16)
add(date=D,time='10:00',kind='post',video=dict(src='v25_1000',D=16,preset='em',seed=2510,bpm=84,trans='3.4,12.2',pat=0),media=['v25_1000.mp4'],title='أمنيات 2027 للمحامي | ميزان برو',
 text='جمعة مباركة يا متر 🤍\n\nأمنياتنا ليك في 2027 ✨\n📂 قضايا أوضح… وملفات مترتّبة\n🤝 موكلين متفهّمين\n⚖️ حق بيرجع لأصحابه\n👨‍👩‍👧 ووقت أكتر للعيلة\n\nوإنت بتتمنّى إيه للسنة الجديدة؟ قولنا 👇\nmezan.pro'+TAGS,
 idea='فيديو موشن جملة الجمعة: أمنياتنا للمحامي في 2027 (ملفات مترتّبة · موكلين متفهّمين · حق بيرجع · وقت للعيلة)')

def chip(l,t,rot):
    return f'<div class="glass center" style="padding:20px 10px;transform:rotate({rot}deg)"><div class="num" style="width:60px;height:60px;font-size:32px;margin:0 auto">{l}</div><div class="gold" style="font-family:Messiri;font-size:76px;line-height:1.4;margin-top:4px">{t}</div></div>'
post('p25_1400','''
<div class="box center" style="top:150px"><div class="tag" style="font-size:30px">2026 بتخلص ⏳</div><div class="h1" style="font-size:58px;margin-top:20px">اختار <span class="gold">كلمة واحدة</span><br>توصف السنة في شغلك</div></div>
<div class="box" style="top:420px;display:grid;grid-template-columns:1fr 1fr;gap:26px">
 '''+chip('أ','تعب',-2)+chip('ب','تعلّم',2)+chip('ج','إنجاز',2)+chip('د','صبر',-2)+'''
</div>''',pill='سؤال للمحامين 💬',foot='اكتب الحرف… أو كلمتك 👇')
add(date=D,time='14:00',kind='post',media=['p25_1400.png'],
 text='2026 بتخلص ⏳\nلو هتختار كلمة واحدة توصف السنة دي في شغلك؟\n\nأ) تعب\nب) تعلّم\nج) إنجاز\nد) صبر\n\nاكتب الحرف… أو اكتب كلمتك إنت 👇\nmezan.pro'+TAGS,
 idea='سؤال تفاعلي: اختار كلمة واحدة توصف 2026 في شغلك (تعب / تعلّم / إنجاز / صبر)')

def ph2(t):
    return f'<span style="background:rgba(217,178,95,.3);color:#7a5a1c;border-radius:8px;padding:0 10px;font-weight:900">{t}</span>'
post('p25_1900','''
<div class="box" style="top:150px"><div class="h1" style="font-size:54px">رسالة آخر السنة<br><span class="gold">لموكلينك</span> 💌</div></div>
<div class="box paper" style="top:380px;padding:44px 50px;border-top:14px solid #c9a04e">
 <div style="font-size:36px;font-weight:700;line-height:1.95">أهلًا يا '''+ph2('الاسم')+''' 🤍<br>مع آخر السنة حابب أشكرك على <b>ثقتك</b>…<br>وكل سنة وإنت طيب، ونكمّل مع بعض في 2027 💪</div>
</div>
<div class="box center" style="top:850px;font-size:32px;font-weight:800">سطرين بيفرقوا… <span class="gold">وبيفتكروهم</span></div>''',pill='مع الموكلين 🤝',foot='احفظ القالب 🔖')
add(date=D,time='19:00',kind='post',media=['p25_1900.png'],
 text='رسالة آخر السنة لموكلينك 💌\n\n«أهلًا يا [الاسم] 🤍\nمع آخر السنة حابب أشكرك على ثقتك…\nوكل سنة وإنت طيب، ونكمّل مع بعض في 2027 💪»\n\nسطرين بيفرقوا… وبيفتكروهم.\nاحفظ القالب 🔖 وابعته الأسبوع ده\nmezan.pro'+TAGS,
 idea='نصيحة تعامل مع الموكلين: قالب رسالة شكر آخر السنة لموكلينك (تصميم كارت)')

sflow('s25_1100','''
<div style="font-size:200px;line-height:1">🎄</div>
<div style="font-size:84px;font-weight:900;line-height:1.45">كل سنة<br>وانتو <span class="gold">طيبين</span></div>
<div style="font-size:52px;font-weight:800;color:#c9d4ea;line-height:1.6">لكل اللي بيحتفلوا<br>بعيد الميلاد المجيد ✨</div>''',gap=50)
add(date=D,time='11:00',kind='story',media=['s25_1100.png'],idea='قصة تهنئة: كل سنة وانتو طيبين لكل اللي بيحتفلوا بعيد الميلاد (25 ديسمبر)')

video('sv25_1500','''
<div class="sc" data-a="0" data-b="3.4">
 <div style="font-size:150px" data-fx="pop" data-at=".1">📆</div>
 <div style="font-size:84px;font-weight:900;line-height:1.4;margin-top:30px" data-fx="rise" data-at=".5">مكتبك<br>في <span class="gold">يناير 2027</span>…</div>
</div>
<div class="sc" data-a="3.2" data-b="6.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:44px;background:rgba(252,165,165,.15);color:#fca5a5">زي كل سنة؟ 😓</div>
 <div style="font-size:150px;margin-top:30px" data-fx="pop" data-at=".3">🗄️</div>
 <div style="font-size:66px;font-weight:900;line-height:1.45;margin-top:20px" data-fx="rise" data-at=".6">نفس الدواليب<br>ونفس <span class="gold">التدوير</span></div>
</div>
<div class="sc" data-a="6.2" data-b="9.4">
 <div class="tag" data-fx="pop" data-at=".1" style="font-size:44px;background:rgba(134,239,172,.15);color:#86efac">ولا بداية جديدة؟ 😌</div>
 <div style="font-size:150px;margin-top:30px" data-fx="pop" data-at=".3">📂</div>
 <div style="font-size:66px;font-weight:900;line-height:1.45;margin-top:20px" data-fx="rise" data-at=".6">نظام واحد<br>و<span class="gold">ملف لكل قضية</span></div>
</div>
'''+END_S.format(a='9.2',line='جرّب<br><span class="gold">ميزان برو</span>'),D=12,story=True)
add(date=D,time='15:00',kind='story',video=dict(src='sv25_1500',D=12,preset='gm',seed=2515,bpm=104,trans='3.2,6.2,9.2',pat=4),media=['sv25_1500.mp4'],idea='قصة فيديو قبل/بعد: مكتبك في يناير 2027 — نفس الدواليب والتدوير ضد نظام واحد وملف لكل قضية')

story('s25_2030','''
<div class="center" style="position:absolute;top:360px;left:70px;right:70px;padding:60px 30px;border-radius:40px;border:4px solid #f3d998;box-shadow:0 0 30px rgba(243,217,152,.6),inset 0 0 30px rgba(243,217,152,.35)">
 <div style="font-size:58px;font-weight:900;color:#fff;text-shadow:0 0 18px rgba(243,217,152,.9)">ابدأ بـ</div>
 <div style="font-size:190px;font-weight:900;line-height:1.1;color:#fff7dc;text-shadow:0 0 30px #f3d998,0 0 60px rgba(217,178,95,.8)">14 يوم</div>
 <div style="font-size:90px;font-weight:900;color:#fff;text-shadow:0 0 22px rgba(243,217,152,.9)">مجانًا 🎁</div>
</div>
<div style="position:absolute;top:1060px;left:90px;right:90px;display:flex;gap:30px">
 <div class="glass center" style="flex:1;padding:36px 10px"><div style="font-size:42px;font-weight:800">شهري</div><div class="gold" style="font-size:92px;font-weight:900;line-height:1.2">200 ج</div></div>
 <div class="glass center" style="flex:1;padding:36px 10px"><div style="font-size:42px;font-weight:800">سنوي</div><div class="gold" style="font-size:92px;font-weight:900;line-height:1.2">2000 ج</div></div>
</div>
<div class="url center" style="position:absolute;top:1570px;left:0;right:0;font-size:62px;color:var(--gold2)">mezan.pro</div>''')
add(date=D,time='20:30',kind='story',media=['s25_2030.png'],idea='قصة أسعار بتصميم لافتة نيون: 14 يوم مجانًا + شهري 200 ج · سنوي 2000 ج')

json.dump(M,open('mw9b.json','w'),ensure_ascii=False,indent=1);print(len(M))
