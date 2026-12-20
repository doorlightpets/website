# Builds doorlightpets.com/start: the one page a rescue follows from "yes" to its animals live, in English and Arabic.
# It reuses the help pages' look, header, footer and language switch, and adds a type chooser and a checklist that
# remember their state on the visitor's device. The spreadsheet template next to it (start/doorlight-animals.csv) is
# the app's own template (src/lib/bulkUpload.ts, TEMPLATE_CSV); regenerate both together if the columns change.
# Run from the repo root: python3 _start-src/build.py
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, '_help-src'))
from build import EXTRA, FOOTER, LOCKUP, SCRIPT, STYLE, UI  # noqa: E402

COLUMNS = json.load(open(os.path.join(ROOT, '_start-src', 'columns.json'), encoding='utf-8'))

COL_AR = {
    'name': 'اسم الحيوان كما يراه الراغبون في التبنّي، حتى 40 حرفاً.',
    'species': 'قطة أو كلب.',
    'sex': 'ذكر أو أنثى.',
    'age': 'العمر بالأشهر، أو بالسنوات مع كلمة years. ويكفي تقديركم لعمر الحيوان المُنقَذ.',
    'size': 'الحجم عند البلوغ، أو الحجم الحالي للحيوان البالغ.',
    'breed': 'سلالة من قائمة التطبيق، أو mixed. واتركوا الخانة فارغة إن لم تعرفوها.',
    'about': 'الطباع والروتين والاحتياجات، أي ما ينبغي للمتبنّي معرفته. من دون أسعار أو رسوم أو طلبات تبرّع.',
    'vaccinated': 'من سجلات الحيوان، ولا تخمّنوا أبداً: إن لم تكونوا متأكدين، فأجّلوا إضافة هذا الحيوان.',
    'microchipped': 'من سجلات الحيوان.',
    'neutered': 'التعقيم، من السجلات.',
    'good_with_children': 'اتركوا الخانة فارغة أو اكتبوا not sure إن لم تلاحظوا ذلك.',
    'good_with_cats': 'كما سبق.',
    'good_with_dogs': 'كما سبق.',
    'house_trained': 'استخدام صندوق الفضلات للقطط، وقضاء الحاجة في المكان المخصّص للكلاب.',
    'special_needs': 'أي حالة صحية أو رعاية مستمرة، مع شرحها في خانة about.',
    'energy': 'مستوى نشاط الحيوان.',
    'coat': 'طول الفراء.',
    'tags': 'حتى 5 من كلمات الطباع الموجودة في التطبيق، تفصل بينها فاصلة منقوطة (;).',
}

T = {
    'en': {
        'title': 'Get started on Doorlight',
        'lede': 'For animal rescues and shelters in the UAE, and for independent rescuers. Follow these steps to join, get verified, and add your animals. Doorlight is free.',
        'progress': '<span data-count>0</span> of 7 steps done',
        'reset': 'Start again',
        'who': 'Which describes you?',
        'whoHint': 'Choose one, and the steps below show what applies to you.',
        'types': {
            'licensed': ('A licensed organisation', 'You hold a licence or registration from a UAE authority, work under another organisation’s licence, or run a shelter under a written agreement with a UAE government body.'),
            'government': ('A government shelter', 'A shelter run by a municipality or another government body.'),
            'independent': ('An independent rescuer', 'You rescue and rehome cats or dogs in your own name, and the vet who treats your animals can vouch for you.'),
        },
        'choose': 'Choose who you are above to see the details for you.',
        'done': 'Done',
        'about': 'About {m}',
        'help': 'Stuck at any step? Email <a href="mailto:hello@doorlightpets.com">hello@doorlightpets.com</a> or reply to our message, and we will help. If you prefer, we can set it up with you on a short call.',
        'more': 'Full details: <a href="/help/rescues/">help for rescues and shelters</a> · <a href="/help/independent-rescuers/">help for independent rescuers</a>',
        'colHead': ('Column', 'What to write', 'Allowed', 'Required'),
        'yes': 'Yes', 'no': 'No',
    },
    'ar': {
        'title': 'ابدأوا مع دورلايت',
        'lede': 'لجهات الإنقاذ والملاجئ في دولة الإمارات، ولمنقذي الحيوانات المستقلين. اتّبعوا هذه الخطوات للانضمام والتحقّق وإضافة حيواناتكم. ودورلايت مجاني.',
        'progress': 'أنجزتم <span data-count>0</span> من 7 خطوات',
        'reset': 'البدء من جديد',
        'who': 'أيّ مما يلي يصفكم؟',
        'whoHint': 'اختاروا واحداً، فتعرض الخطوات أدناه ما ينطبق عليكم.',
        'types': {
            'licensed': ('جهة إنقاذ مرخّصة', 'لديكم ترخيص أو تسجيل من جهة حكومية في دولة الإمارات، أو تعملون بموجب ترخيص جهة أخرى، أو تديرون ملجأً بموجب اتفاقية مكتوبة مع جهة حكومية في الدولة.'),
            'government': ('ملجأ حكومي', 'ملجأ تديره بلدية أو جهة حكومية أخرى.'),
            'independent': ('منقذ حيوانات مستقل', 'تنقذون القطط أو الكلاب وتجدون لها بيوتاً بأسمائكم الشخصية، ويمكن للطبيب البيطري الذي يعالج حيواناتكم أن يزكّيكم.'),
        },
        'choose': 'اختاروا ما يصفكم في الأعلى لتظهر لكم التفاصيل الخاصة بكم.',
        'done': 'تمّت',
        'about': 'نحو {m}',
        'help': 'هل واجهتم صعوبة في أي خطوة؟ راسلونا على <a href="mailto:hello@doorlightpets.com">hello@doorlightpets.com</a> أو ردّوا على رسالتنا، وسنساعدكم. ويمكننا أيضاً، إن رغبتم، إعداد كل شيء معكم في مكالمة قصيرة.',
        'more': 'التفاصيل الكاملة: <a href="/help/rescues/">المساعدة لجهات الإنقاذ والملاجئ</a> · <a href="/help/independent-rescuers/">المساعدة لمنقذي الحيوانات المستقلين</a>',
        'colHead': ('العمود', 'ما يُكتب فيه', 'القيم المسموح بها', 'إلزامي'),
        'yes': 'نعم', 'no': 'لا',
    },
}


def b(text):
    """An app label, kept in its own direction inside Arabic text."""
    return f'<bdi><strong>{text}</strong></bdi>'


def li(items):
    return ''.join(f'<li class="{c}">{t}</li>' if c else f'<li>{t}</li>' for c, t in items)


def steps(lang):
    a = lang == 'ar'
    arrow = ' ← ' if a else ' › '
    lic, gov, ind = 't licensed', 't government', 't independent'
    none = 't none'
    if not a:
        s = [
            ('Have these ready', 5, li([
                ('', 'An email address you check. Your sign-in code goes there.'),
                (lic, 'A clear photo or PDF of your licence or registration. If you work under another organisation’s licence, have that licence ready: we confirm with that organisation before approving you.'),
                (gov, 'The name, role, and official email address of a contact at the shelter.'),
                (ind, 'Your full legal name and mobile number, and your vet clinic’s name and your vet’s name.'),
                (ind, 'A rescue record of 12 months or more, or a verified Doorlight organisation that knows your work.'),
                ('', 'For each animal: its details and 1 to 5 photos.'),
                (none, 'Choose who you are above to see the details for you.'),
            ])),
            ('Install Doorlight', 3, f"""<p><strong>On a laptop or computer</strong>, the easiest way to add many animals at once: open Doorlight in your browser.</p>
<a class="btn" href="https://doorlight.expo.app">Open doorlight.expo.app</a>
<p><strong>Android:</strong> download the app (APK file, about 58 MB), open the file and allow your phone to install it. Android may ask you to allow installs from your browser: this is expected for apps from outside Google Play.</p>
<a class="btn" href="/beta/doorlight-android.apk">Download for Android</a>
<p><strong>iPhone:</strong> install Apple’s <strong>TestFlight</strong> app from the App Store, then open this link on your iPhone and tap <strong>Accept</strong>, then <strong>Install</strong>.</p>
<a class="btn" href="https://testflight.apple.com/join/a5AxfKbM">Join the iPhone beta</a>
<p class="small">If the TestFlight link says the beta is not accepting new testers, use the laptop version: everything works there.</p>"""),
            ('Sign in', 2, f"""<ol><li>Open {b('Profile')} and tap {b('Sign in')}.</li>
<li>Enter your email and tap {b('Send code')}. Type the 6-digit code from the email (check spam if it has not arrived within a minute).</li>
<li>Confirm you are 18 or older and accept the Terms of Use and Privacy Policy.</li></ol>"""),
            ('Register your rescue', 5, '<ol>' + li([
                ('', f'Open {b("Profile")}{arrow}{b("Register a rescue or shelter")}.'),
                (lic, f'Under {b("Type of rescue")}, choose {b("Non-government organisation")}, then add your organisation’s name, emirate, and area.'),
                (gov, f'Under {b("Type of rescue")}, choose {b("Government shelter")}, then add the shelter’s name, emirate, and area.'),
                (ind, f'Under {b("Type of rescue")}, choose {b("Independent rescuer")}, then add your rescue name (what adopters see), emirate, and area.'),
                (lic, f'Tap {b("Upload licence (PDF or photo)")}. A clear photo is enough: we read the details from it.'),
                (gov, f'Under {b("Official contact")}, add the contact’s name, role, and official email.'),
                (ind, f'Add your full legal name and mobile. Under {b("Your vet reference")}, choose {b("Online (recommended)")}, find your clinic, or tap {b("My clinic is not listed")} and type its name. Add your vet’s name.'),
                ('', 'Accept the Rescue Partner Terms and Code of Conduct, and send.'),
                (none, 'Choose who you are above to see the details for you.'),
            ]) + '</ol>'),
            ('We verify your rescue', None, '<ul>' + li([
                (lic, 'We check your licence. If you work under another organisation’s licence, we confirm with that organisation through its public contact.'),
                (gov, 'We confirm the shelter with your official contact.'),
                (ind, 'We email your clinic a link, and your vet confirms online in about two minutes, with no app or account. If your clinic is not on our list, we check it first, usually within a working day.'),
                ('', 'We tell you in the app. Nothing you list is shown to adopters before you are verified.'),
                ('', '<strong>While you wait, prepare your spreadsheet</strong> (next step), so your animals are ready to upload.'),
            ]) + '</ul>'),
            ('Prepare your animals’ spreadsheet', 3, f"""<p>One row per animal, up to 100 animals in each upload. Fill it in Excel, Google Sheets, or Numbers, and save it as CSV. The first row is an example: delete it.</p>
<a class="btn" href="/start/doorlight-animals.csv" download>Download the template</a>
<p>Vaccinated, microchipped, and neutered come from each animal’s records, never from a guess. In the app, the same guide explains every column.</p>
<details><summary>What goes in each column</summary>{{COLS}}</details>"""),
            ('Add your animals', 5, '<ol>' + li([
                ('', f'Once you are verified, open {b("Profile")}{arrow}{b("Rescue tools")}{arrow}{b("Listings")}.'),
                ('', f'<strong>Many at once:</strong> tap {b("Add many animals at once")} and upload your spreadsheet. The app checks every row and tells you exactly what to fix. Then add each animal’s photos, check each one, and publish it.'),
                ('', f'<strong>One at a time:</strong> tap {b("New listing")}. Add the photos first, and the app suggests the details. Up to 15 new listings a day.'),
                ('', 'Each photo is checked before adopters see it. Animals you do not publish within 30 days are deleted with their photos.'),
                (ind, 'Independent rescuers can have up to 10 open listings at a time, and for the first 90 days we review each new listing before adopters see it.'),
            ]) + '</ol><p class="small">Adoption only: no prices, fees, donation requests, or “for sale” wording. Cats and dogs only.</p>'),
            ('When someone applies', None, f"""<ul><li>Each application arrives in {b('Applications')}, with the adopter’s home profile. You decide who adopts.</li>
<li>Arrange a home visit or video call if you want one, approve the application, and send the adoption agreement in the app.</li>
<li>Record the handover. Doorlight then checks in with the adopter after 3 days, 3 weeks, and 3 months.</li>
<li>Keep listings current: confirm them every 30 days (any edit counts), and mark a pet Reserved or Adopted from its listing.</li></ul>"""),
        ]
    else:
        s = [
            ('جهّزوا ما يلي', 5, li([
                ('', 'بريداً إلكترونياً تتابعونه، إذ يصلكم عليه رمز تسجيل الدخول.'),
                (lic, 'صورة واضحة لترخيصكم أو تسجيلكم، أو ملف PDF له. وإن كنتم تعملون بموجب ترخيص جهة أخرى، فجهّزوا ذلك الترخيص، إذ نتحقّق مع تلك الجهة قبل اعتمادكم.'),
                (gov, 'اسم مسؤول في الملجأ ومسمّاه الوظيفي وبريده الإلكتروني الرسمي.'),
                (ind, 'اسمكم القانوني الكامل ورقم هاتفكم المحمول، واسم عيادتكم البيطرية واسم طبيبكم البيطري.'),
                (ind, 'سجلّاً في إنقاذ الحيوانات لا يقلّ عن 12 شهراً، أو جهة موثّقة على دورلايت تعرف عملكم.'),
                ('', 'لكل حيوان: تفاصيله ومن صورة واحدة إلى 5 صور.'),
                (none, 'اختاروا ما يصفكم في الأعلى لتظهر لكم التفاصيل الخاصة بكم.'),
            ])),
            ('ثبّتوا دورلايت', 3, f"""<p><strong>على الحاسوب</strong>، وهو الأسهل لإضافة عدد كبير من الحيوانات دفعة واحدة: افتحوا دورلايت في المتصفح.</p>
<a class="btn" href="https://doorlight.expo.app">افتحوا <bdi>doorlight.expo.app</bdi></a>
<p><strong>Android:</strong> نزّلوا التطبيق (ملف APK، نحو 58 ميغابايت)، ثم افتحوا الملف واسمحوا لهاتفكم بتثبيته. وقد يطلب Android السماح بالتثبيت من المتصفح، وهذا متوقّع للتطبيقات من خارج Google Play.</p>
<a class="btn" href="/beta/doorlight-android.apk">التنزيل على Android</a>
<p><strong>iPhone:</strong> ثبّتوا تطبيق <bdi>TestFlight</bdi> من Apple عبر App Store، ثم افتحوا هذا الرابط على هاتفكم واضغطوا {b('Accept')} ثم {b('Install')}.</p>
<a class="btn" href="https://testflight.apple.com/join/a5AxfKbM">الانضمام إلى النسخة التجريبية على iPhone</a>
<p class="small">إذا ظهر عند فتح رابط TestFlight أن النسخة التجريبية لا تقبل مختبرين جدداً، فاستخدموا نسخة الحاسوب، إذ تعمل فيها جميع الخطوات.</p>"""),
            ('سجّلوا الدخول', 2, f"""<ol><li>افتحوا "حسابي" واضغطوا "تسجيل الدخول".</li>
<li>أدخلوا بريدكم الإلكتروني واضغطوا "إرسال الرمز"، ثم اكتبوا الرمز المكوّن من 6 أرقام الوارد في الرسالة (وتحقّقوا من مجلد الرسائل غير المرغوب فيها إن لم تصلكم خلال دقيقة).</li>
<li>أكّدوا أن أعماركم 18 سنة أو أكثر، ووافقوا على شروط الاستخدام وسياسة الخصوصية.</li></ol>"""),
            ('سجّلوا جهة الإنقاذ', 5, '<ol>' + li([
                ('', 'افتحوا "حسابي" ← "تسجيل جهة إنقاذ أو ملجأ". وتظهر الشاشة التالية باللغة الإنجليزية.'),
                (lic, f'تحت {b("Type of rescue")} اختاروا {b("Non-government organisation")}، ثم أضيفوا اسم جهتكم والإمارة والمنطقة.'),
                (gov, f'تحت {b("Type of rescue")} اختاروا {b("Government shelter")}، ثم أضيفوا اسم الملجأ والإمارة والمنطقة.'),
                (ind, f'تحت {b("Type of rescue")} اختاروا {b("Independent rescuer")}، ثم أضيفوا اسم جهة الإنقاذ الذي يراه المتبنّون، والإمارة والمنطقة.'),
                (lic, f'اضغطوا {b("Upload licence (PDF or photo)")}. وتكفي صورة واضحة، إذ نقرأ التفاصيل منها.'),
                (gov, f'تحت {b("Official contact")} أضيفوا اسم المسؤول ومسمّاه الوظيفي وبريده الإلكتروني الرسمي.'),
                (ind, f'أضيفوا اسمكم القانوني الكامل ورقم هاتفكم المحمول. وتحت {b("Your vet reference")} اختاروا {b("Online (recommended)")}، ثم ابحثوا عن عيادتكم، أو اضغطوا {b("My clinic is not listed")} واكتبوا اسمها. وأضيفوا اسم طبيبكم البيطري.'),
                ('', 'وافقوا على شروط شركاء الإنقاذ وميثاق السلوك، ثم أرسلوا الطلب.'),
                (none, 'اختاروا ما يصفكم في الأعلى لتظهر لكم التفاصيل الخاصة بكم.'),
            ]) + '</ol>'),
            ('نتحقّق من جهة الإنقاذ', None, '<ul>' + li([
                (lic, 'نتحقّق من ترخيصكم. وإن كنتم تعملون بموجب ترخيص جهة أخرى، فإننا نتحقّق مع تلك الجهة عبر وسيلة التواصل المعلنة لديها.'),
                (gov, 'نتحقّق من الملجأ مع المسؤول الذي حدّدتموه.'),
                (ind, 'نرسل إلى عيادتكم رابطاً بالبريد الإلكتروني، فيؤكّد طبيبكم التزكية عبر الإنترنت في نحو دقيقتين، من دون تطبيق أو حساب. وإن لم تكن عيادتكم ضمن قائمتنا، فإننا نتحقّق منها أولاً، وعادةً خلال يوم عمل.'),
                ('', 'نبلغكم بالنتيجة داخل التطبيق. ولا يظهر أي إعلان للمتبنّين قبل اكتمال التحقّق.'),
                ('', '<strong>وفي أثناء الانتظار، جهّزوا جدول البيانات</strong> (الخطوة التالية)، لتكون حيواناتكم جاهزة للرفع.'),
            ]) + '</ul>'),
            ('جهّزوا جدول بيانات حيواناتكم', 3, f"""<p>صفّ لكل حيوان، وحتى 100 حيوان في كل رفع. املؤوه في Excel أو Google Sheets أو Numbers، ثم احفظوه بصيغة CSV. والصفّ الأول مثال، فاحذفوه.</p>
<a class="btn" href="/start/doorlight-animals.csv" download>تنزيل النموذج</a>
<p>تؤخذ معلومات التطعيم والشريحة الإلكترونية والتعقيم من سجلات كل حيوان، ولا تُكتب تخميناً أبداً. وعناوين الأعمدة والقيم باللغة الإنجليزية، ويقبل التطبيق أيضاً نعم ولا، وقطة وكلب، وذكر وأنثى.</p>
<details><summary>ما يُكتب في كل عمود</summary>{{COLS}}</details>"""),
            ('أضيفوا حيواناتكم', 5, '<ol>' + li([
                ('', f'بعد اكتمال التحقّق، افتحوا "حسابي" ← "أدوات جهة الإنقاذ" ← {b("Listings")}.'),
                ('', f'<strong>دفعة واحدة:</strong> اضغطوا {b("Add many animals at once")} وارفعوا جدول البيانات. ويفحص التطبيق كل صفّ ويوضّح لكم ما يلزم تصحيحه بالتحديد. ثم أضيفوا صور كل حيوان، وراجعوه وانشروه.'),
                ('', f'<strong>حيواناً تلو الآخر:</strong> اضغطوا {b("New listing")}. أضيفوا الصور أولاً، فيقترح التطبيق التفاصيل. ويمكنكم إضافة حتى 15 إعلاناً جديداً في اليوم.'),
                ('', 'تُفحص كل صورة قبل أن يراها المتبنّون. وتُحذف الحيوانات التي لا تنشرونها خلال 30 يوماً مع صورها.'),
                (ind, 'يمكن لمنقذ الحيوانات المستقل أن يكون لديه حتى 10 إعلانات مفتوحة في الوقت نفسه، ونراجع كل إعلان جديد له قبل أن يراه المتبنّون خلال أول 90 يوماً.'),
            ]) + '</ol><p class="small">للتبنّي فقط: لا أسعار ولا رسوم ولا طلبات تبرّع ولا عبارات بيع. القطط والكلاب فقط.</p>'),
            ('عندما يتقدّم أحدهم بطلب', None, f"""<ul><li>يصل كل طلب إلى {b('Applications')} مع الملف المنزلي للمتبنّي، والقرار في التبنّي لكم.</li>
<li>رتّبوا زيارة منزلية أو مكالمة فيديو إن رغبتم، ثم اعتمدوا الطلب وأرسلوا اتفاقية التبنّي من داخل التطبيق.</li>
<li>سجّلوا التسليم، فيتابع دورلايت مع المتبنّي بعد 3 أيام و3 أسابيع و3 أشهر.</li>
<li>حدّثوا إعلاناتكم: أكّدوها كل 30 يوماً (وأي تعديل يُحتسب تأكيداً)، وحدّدوا حالة الحيوان محجوزاً أو مُتبنّى من صفحة إعلانه.</li></ul>"""),
        ]
    return s


def cols(lang):
    t = T[lang]
    head = ''.join(f'<th>{h}</th>' for h in t['colHead'])
    rows = ''
    for c in COLUMNS:
        what = html.escape(c['what']) if lang == 'en' else COL_AR[c['key']]
        allowed = html.escape(c.get('allowed', '')) if c.get('allowed') else ''
        req = t['yes'] if c['required'] else t['no']
        rows += f'<tr><td><bdi><code>{html.escape(c["header"])}</code></bdi></td><td>{what}</td><td><bdi>{allowed}</bdi></td><td>{req}</td></tr>'
    return f'<div class="tablewrap"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'


def body(lang):
    t = T[lang]
    types = ''.join(
        f'<button type="button" class="type" data-type="{k}" aria-pressed="false"><strong>{n}</strong><span>{d}</span></button>'
        for k, (n, d) in t['types'].items())
    out = [f'<h1>{t["title"]}</h1><p class="lede">{t["lede"]}</p>',
           f'<div class="progress" aria-live="polite"><div class="bar"><span data-bar></span></div>'
           f'<p>{t["progress"]} · <button type="button" class="linkbtn" data-reset>{t["reset"]}</button></p></div>',
           f'<section class="who"><h2>{t["who"]}</h2><p class="small">{t["whoHint"]}</p><div class="types">{types}</div></section>']
    for i, (title, mins, content) in enumerate(steps(lang), 1):
        content = content.replace('{COLS}', cols(lang))
        meta = f'<span class="mins">{t["about"].format(m=(f"{mins} minutes" if lang == "en" else "دقيقتين" if mins == 2 else f"{mins} دقائق" if mins <= 10 else f"{mins} دقيقة"))}</span>' if mins else ''
        out.append(f'<section class="step" data-step="{i}"><div class="stephead"><span class="num">{i}</span>'
                   f'<h2>{title}</h2>{meta}' + (f'<label class="tick"><input type="checkbox" data-tick="{i}"> {t["done"]}</label>' if i <= 7 else '') + f'</div>{content}</section>')
    out.append(f'<section class="ask"><p>{t["help"]}</p></section><p class="small" style="margin-top:20px">{t["more"]}</p>')
    return '\n'.join(out)


CSS = """
.progress{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 0 6px;margin:0 0 8px;border-bottom:1px solid var(--line)}
.progress p{margin:6px 0 0;font-size:15px;color:var(--ink2)} .progress .bar{height:8px;border-radius:99px;background:var(--line);overflow:hidden}
.progress .bar span{display:block;height:100%;width:0;background:var(--amber);transition:width .2s}
.linkbtn{background:none;border:0;padding:0;color:var(--link);text-decoration:underline;font:inherit;cursor:pointer}
.who h2{margin-top:24px!important}
.types{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:12px 0 4px}
.type{display:flex;flex-direction:column;gap:6px;text-align:start;background:var(--surface);color:var(--ink);border:2px solid var(--line);border-radius:16px;padding:16px 18px;font:inherit;cursor:pointer;min-height:44px}
.type span{color:var(--ink2);font-size:15px;line-height:1.5} .type[aria-pressed="true"]{border-color:var(--amber);box-shadow:0 0 0 3px rgba(255,181,71,.35)}
.step{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:18px 22px;margin:16px 0}
.stephead{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px}
.stephead h2{margin:0!important;font-size:20px!important;flex:1 1 auto}
.num{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:50%;background:#13213C;color:#FFF6E6;font-weight:600;flex:0 0 auto}
.mins{color:var(--ink2);font-size:14px}
.tick{display:inline-flex;align-items:center;gap:8px;font-size:15px;font-weight:600;cursor:pointer;min-height:44px}
.tick input{width:22px;height:22px;accent-color:#13213C}
.step.is-done{opacity:.72} .step.is-done .num{background:var(--amber);color:#13213C}
.step ol,.step ul{padding-inline-start:22px;margin:10px 0 0} .step li{margin:7px 0}
.step .btn{display:inline-block;margin:4px 0 6px;padding:12px 18px;border-radius:14px;background:#13213C;color:#FFF6E6;text-decoration:none;font-weight:600}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .step .btn,:root:not([data-theme="light"]) .num{background:#FFB547;color:#13213C}}
.small{font-size:15px;color:var(--ink2)}
details{margin-top:10px} summary{cursor:pointer;font-weight:600;min-height:44px;display:flex;align-items:center}
.step table{font-size:14.5px} code{font-size:13.5px;white-space:normal}
.step bdi,.type bdi{display:inline}
.t{display:none}
html:not([data-type]) .t.none,html[data-type="licensed"] .t.licensed,html[data-type="government"] .t.government,html[data-type="independent"] .t.independent{display:revert}
"""

JS = """<script>
(function(){
  var KEY = 'doorlight-start', st = {type: null, done: {}};
  try { st = Object.assign(st, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) {}
  var q = new URLSearchParams(location.search).get('type');
  if (q === 'licensed' || q === 'government' || q === 'independent') st.type = q;
  function save(){ try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function paint(){
    var d = document.documentElement;
    if (st.type) d.dataset.type = st.type; else delete d.dataset.type;
    document.querySelectorAll('.type').forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.type === st.type ? 'true' : 'false'); });
    var n = 0;
    for (var i = 1; i <= 7; i++) if (st.done[i]) n++;
    document.querySelectorAll('[data-tick]').forEach(function(c){ c.checked = !!st.done[c.dataset.tick]; });
    document.querySelectorAll('.step').forEach(function(s){ s.classList.toggle('is-done', !!st.done[s.dataset.step]); });
    document.querySelectorAll('[data-count]').forEach(function(x){ x.textContent = n; });
    document.querySelectorAll('[data-bar]').forEach(function(x){ x.style.width = (n / 7 * 100) + '%'; });
  }
  document.addEventListener('DOMContentLoaded', function(){
    document.querySelectorAll('.type').forEach(function(b){ b.addEventListener('click', function(){ st.type = b.dataset.type; save(); paint(); }); });
    document.querySelectorAll('[data-tick]').forEach(function(c){ c.addEventListener('change', function(){ st.done[c.dataset.tick] = c.checked; save(); paint(); }); });
    document.querySelectorAll('[data-reset]').forEach(function(r){ r.addEventListener('click', function(){ st = {type: null, done: {}}; save(); paint(); }); });
    paint();
  });
  paint();
})();
</script>"""


def build():
    bar = (f'<header class="bar"><div class="wrap">{LOCKUP}<nav><a class="home" href="/">'
           f'<span class="l-en">{UI["en"]["home"]}</span><span class="l-ar">{UI["ar"]["home"]}</span></a>'
           f'<button class="langbtn" id="lang" type="button"><span class="l-en" lang="ar">{UI["en"]["lang"]}</span>'
           f'<span class="l-ar" lang="en">{UI["ar"]["lang"]}</span></button></nav></div></header>')
    page = f"""<!doctype html> <html lang="en" dir="ltr"> <head> <meta charset="utf-8"> <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"> <title>Get started · Doorlight</title> <meta name="description" content="How rescues and shelters in the UAE join Doorlight, get verified, and add their animals."> <meta name="robots" content="noindex, nofollow"> <meta name="theme-color" content="#13213C"> <link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"> {SCRIPT} {JS} <style>{STYLE}{EXTRA}{CSS}</style> </head> <body> {bar} <main class="doc" id="main"><div class="wrap">
<div class="l-en" lang="en" dir="ltr">
{body('en')}
</div>
<div class="l-ar" lang="ar" dir="rtl">
{body('ar')}
</div>
</div></main> {FOOTER} </body> </html>
"""
    os.makedirs(os.path.join(ROOT, 'start'), exist_ok=True)
    open(os.path.join(ROOT, 'start', 'index.html'), 'w', encoding='utf-8').write(page)
    print('built start/index.html')


if __name__ == '__main__':
    build()
