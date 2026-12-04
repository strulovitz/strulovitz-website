PART 3A OF 6 — THE DESIGN RULES AND THE FRONT PAGE HTML 🎨

Nir, I split Part 3 in two so that no block gets cut in the middle: 3A is the rules and the front page, 3B is the about page. Each page is one single block.

THE DESIGN RULES (for DeepSeek)

1. No CSS file, no theme change and no PHP. The HTML uses only the Bootstrap 5 classes that the Boost theme of Moodle 5 already ships, plus a few simple inline colors.

2. Phones and computers. On a computer a scene is a picture beside its text, alternating sides; on a phone the same scene stacks, picture first. Every picture shrinks to the screen width.

3. Right-to-left comes from Moodle itself. The HTML has no direction settings, except the phone number and the email, which are marked left-to-right.

4. Where it goes. The front page block goes into the Text and media area on the site home, above the course list. The about page block (Part 3B) goes into a Moodle Page.

5. Pictures. Every picture is 16:9 landscape, about 1600 pixels wide, saved as JPG or WebP under about 300 KB. The important content sits in the middle of the picture, because Moodle course cards crop the edges. The same 12 category and course pictures also go into Moodle's own category and course image fields.

6. Three things to replace in the block:
- PICTURES/ is the folder of the pictures. Replace it with the real Moodle path, or with the folder of each style in the preview pages.
- ABOUT_URL is the address of the about page, known after the Page is created.
- Two colors, per style. Headings: #24507a for Impressionist, #a3151c for superheroes, #2e6b4a for anime. Soft panels: #f6f1e4 for Impressionist, #eef1f8 for superheroes, #eef7ee for anime.

7. The three preview pages for the choice. Put the same block inside an ordinary HTML page with dir="rtl" and lang="he" and the Bootstrap 5.3 RTL stylesheet, once per style, each with its own pictures folder and its two colors.

8. One thing to test after pasting. As far as I know, Moodle shows a Text and media area and a Page without cleaning the HTML. I checked in Moodle's source that when cleaning is on, it removes "tel:" links and "id" attributes. So test the "call" button and the "private tutoring" jump button once. If they are dead, the "forceclean" setting is on; then delete the tel button (the WhatsApp button stays) and point the jump button to the WhatsApp link.

9. Headings start at h2, because Moodle already prints the site name as the h1.

THE FRONT PAGE HTML

```html
<!-- STRULOVITZ FRONT PAGE - Fable 5.2 - Part 3A - replace PICTURES/ and ABOUT_URL -->
<div>

<!-- SCENE 01 - THE HERO - P01 -->
<div class="text-center mb-5">
<img src="PICTURES/P01.jpg" class="img-fluid w-100 rounded-3 shadow" alt="סטרולוביץ - קסם ה-AI" />
<h2 class="display-5 fw-bold mt-4" style="color:#24507a">סטרולוביץ - קסם ה-AI ✨🪔</h2>
<p class="lead fw-bold">לכל אחד ואחת מכם יש היום ג'יני בכיס 🧞 כאן לומדים איך לבקש ממנו משאלות 🌟</p>
<p class="fs-5">שלום וברוכים הבאים! 👋😊 אני ניר סטרולוביץ, ממציא מחיפה 🌊⛰️</p>
<p class="fs-5">בניתי את האתר הזה כדי להראות לכם, צעד קטן אחרי צעד קטן 👣, איך בינה מלאכותית יכולה לשפר את החיים שלכם: בבית הספר 🎒, לקראת הצבא 🪖, בקריירה 💼 ובחיים עצמם 💡</p>
<p class="fs-5">לא צריך ידע קודם 🙌 לא צריך ציוד מיוחד 🖥️ לא צריך תקציב 💸 צריך רק סקרנות 🔍✨</p>
<p class="mt-4">
<a class="btn btn-primary btn-lg m-1" href="https://www.strulovitz.org/course/view.php?id=2">🎮 מתחילים בחינם</a>
<a class="btn btn-outline-primary btn-lg m-1" href="#tutoring">📞 שיעור פרטי עם ניר</a>
</p>
<p class="text-muted fst-italic">🪔 משפשפים את המנורה, והמסע מתחיל ✨</p>
</div>

<!-- SCENE 02 - THE GENIE - P02 -->
<div class="row align-items-center g-4 mb-5">
<div class="col-md-6"><img src="PICTURES/P02.jpg" class="img-fluid w-100 rounded-3 shadow" alt="הג'יני והמשאלה המקורית" loading="lazy" /></div>
<div class="col-md-6">
<h3 class="fw-bold" style="color:#24507a">🧞 לכולם יש ג'יני. אז מה מבקשים?</h3>
<p class="fs-5">פעם, בסיפורים, רק לאחד היה ג'יני במנורה 🪔 היום לכל אחד מכם יש אחד כזה: בטלפון 📱, במחשב 💻, ולפעמים לגמרי בחינם 🎁 הוא כותב ✍️, מצייר 🎨, מתכנת 👨‍💻, מסביר 💬 ובונה 🛠️</p>
<p class="fs-5">אבל יש כאן מלכודת 🪤 אם כולם מבקשים מהג'יני בדיוק את אותו הדבר, אף אחד לא מרוויח 🤷 הקסם האמיתי הוא לדעת מה לבקש ואיך לבקש: משאלה מקורית, שאף אחד עוד לא חשב עליה, ושכולם יוצאים ממנה מורווחים 🤝✨</p>
<p class="fs-5">את זה אני מלמד כאן 🎯 אני בעצמי לא יודע לתכנת 🙈 אני מביא את הרעיון ואת התוכנית 📝, והג'יני בונה 🧞 כך נבנו כל הפרויקטים שלי, וכך נבנה גם האתר הזה. אם אני מצליח, גם אתם תצליחו 💪😊</p>
<p class="text-muted fst-italic">🧞 המחסום האחרון הוא לא הכסף ולא הידע. המחסום האחרון הוא המשאלה 🌠</p>
</div>
</div>

<!-- SCENE 03 - THE FOUR DOORS -->
<div class="text-center mx-auto mb-5" style="max-width:48rem">
<h3 class="fw-bold" style="color:#24507a">🚪🚪🚪🚪 ארבע דלתות, לפי הדרך שלכם בחיים</h3>
<p class="fs-5">בכל דלת מחכים לכם שני קורסים: אחד חינם 🎁 ואחד בתשלום 🪙</p>
<p class="fs-5">בקורס החינמי תמצאו סרטוני וידאו שלי 🎬, פתוחים לכולם, בלי הרשמה 🔓</p>
<p class="fs-5">בקורס בתשלום תמצאו צעצועים אינטראקטיביים שמפעילים בידיים 🕹️ וחידונים עם שאלות אמריקאיות וניקוד 🎯, שהג'יני ואני הכנו בשבילכם 🧞❤️</p>
<p class="fs-5">ובחידון אי אפשר להיכשל 🌱 תשובה לא נכונה מקבלת הסבר עדין ורמז 💡, ומנסים שוב. כל ניסיון הוא עוד צעד 👣</p>
</div>

<!-- SCENE 04 - SCHOOL - P03 P04 P05 -->
<div class="rounded-3 p-3 p-md-4 mb-5" style="background-color:#f6f1e4">
<div class="row align-items-center g-4">
<div class="col-md-6"><a href="https://www.strulovitz.org/course/index.php?categoryid=3"><img src="PICTURES/P03.jpg" class="img-fluid w-100 rounded-3 shadow" alt="לבית הספר - מדעים דרך גיימינג" loading="lazy" /></a></div>
<div class="col-md-6">
<h3 class="fw-bold" style="color:#24507a">🎒 לבית הספר — מדעים דרך גיימינג</h3>
<p class="fs-5 fw-bold">איך מראה יודעת מה עומד מולה? 🪞🤔</p>
<p class="fs-5">השאלה הזאת עולה כשמשחקים שעה ב-Silent Hill 2 (2024) 🎮, בעיירה רטובה שמשתקפת הפוך בחושך 🌧️🌫️ ואותה שאלה בדיוק מסתתרת בתוך בעיה אמיתית מהאולימפיאדה הבינלאומית למתמטיקה, משנת 1973 🏅</p>
<p class="fs-5">כך זה עובד כאן: רגע אחד ממשחק אמיתי 🎮, רעיון אחד ממתמטיקה, פיזיקה, כימיה, ביולוגיה או מדעי המחשב 🧮🔬🧪🧬💻, ובעיה אמיתית אחת 🏔️</p>
<p class="fs-5">אנחנו לא מטפסים כאן על האוורסט 🏔️ אנחנו הולכים יחד עד מחנה הבסיס 🏕️, רואים את ההר האמיתי מקרוב 👀, ואתם מחליטים אם יום אחד תרצו לטפס 🧗 השד לא נורא כל כך 😉</p>
</div>
</div>
<div class="row g-4 mt-1">
<div class="col-md-6"><div class="card h-100 shadow-sm">
<img src="PICTURES/P04.jpg" class="card-img-top" alt="Free Play" loading="lazy" />
<div class="card-body">
<h4 class="card-title fw-bold">Free Play 🎮 <span class="badge bg-success">חינם 🎁</span></h4>
<p class="card-text fs-5">השידור המלא של תחילת המשחק 🎬, ואחריו המדריך 📖: הרעיון, המספרים, ארבע תחנות בדרך והבוס בסוף 👾, יד ביד 🤝 פתוח לכולם, בלי הרשמה 🔓</p>
<a class="btn btn-success" href="https://www.strulovitz.org/course/view.php?id=2">🎬 נכנסים בחינם</a>
</div></div></div>
<div class="col-md-6"><div class="card h-100 shadow-sm">
<img src="PICTURES/P05.jpg" class="card-img-top" alt="Insert Coin" loading="lazy" />
<div class="card-body">
<h4 class="card-title fw-bold">Insert Coin 🪙 <span class="badge bg-warning text-dark">בתשלום</span></h4>
<p class="card-text fs-5">הצעצוע והאתגר 🕹️ קודם עושים את העבודה של המראה בידיים ✋🪞, ואז המכונה עושה אותה מול העיניים שלכם ⚙️✨ אחר כך עשר שאלות עם ניקוד 🎯, תמונה לכל שאלה 🖼️, ואפשר לנסות שוב ושוב 🔁</p>
<p class="card-text fs-5">וזאת גם דלת התשלום של כל האתר: מטבע אחד כאן פותח את כל ארבעת הקורסים בתשלום 🔑🔑🔑🔑</p>
<a class="btn btn-warning" href="https://www.strulovitz.org/course/view.php?id=3">🪙 לקורס</a>
</div></div></div>
</div>
</div>

<!-- SCENE 05 - MILITARY - P06 P07 P08 -->
<div class="rounded-3 p-3 p-md-4 mb-5" style="background-color:#f6f1e4">
<div class="row align-items-center g-4">
<div class="col-md-6 order-md-2"><a href="https://www.strulovitz.org/course/index.php?categoryid=4"><img src="PICTURES/P06.jpg" class="img-fluid w-100 rounded-3 shadow" alt="לצבא - סייבר דרך חידות" loading="lazy" /></a></div>
<div class="col-md-6 order-md-1">
<h3 class="fw-bold" style="color:#24507a">🪖 לצבא — סייבר דרך חידות</h3>
<p class="fs-5">יחידת 8200 נחשבת בישראל לשער אל ההייטק 🚪💻 ומי שרוצה להגן על מערכת, צריך קודם להבין איך פורצים אליה 🔐🕵️</p>
<p class="fs-5">כאן מכירים את Kali Linux 🐉, ארגז הכלים של חוקרי האבטחה 🧰, דרך חידות קטנות 🧩: צעד אחד, כלי אחד, הצלחה אחת 🎉</p>
<p class="fs-5">אין כאן הבטחה שתתקבלו ליחידה כלשהי 🙏 יש כאן התחלה אמיתית, בקצב שלכם 🌱</p>
</div>
</div>
<div class="row g-4 mt-1">
<div class="col-md-6"><div class="card h-100 shadow-sm">
<img src="PICTURES/P07.jpg" class="card-img-top" alt="Loot and Booty" loading="lazy" />
<div class="card-body">
<h4 class="card-title fw-bold">Loot &amp; Booty 🏴‍☠️ <span class="badge bg-success">חינם 🎁</span></h4>
<p class="card-text fs-5">שישה סרטוני הדרכה שלי על Kali Linux 🎬💻, חלק אחרי חלק. לומדים את הכלים תוך כדי שימוש בהם, כמו פיראטים שלומדים לשוט בים עצמו ⛵🌊</p>
<a class="btn btn-success" href="https://www.strulovitz.org/course/view.php?id=5">🎬 נכנסים בחינם</a>
</div></div></div>
<div class="col-md-6"><div class="card h-100 shadow-sm">
<img src="PICTURES/P08.jpg" class="card-img-top" alt="Pieces of Eight" loading="lazy" />
<div class="card-body">
<h4 class="card-title fw-bold">Pieces of Eight 💰 <span class="badge bg-warning text-dark">בתשלום</span></h4>
<p class="card-text fs-5">החידות העמוקות יותר והאתגרים עם הניקוד 🧩🎯 כל חידה שנפתרת היא עוד מטבע זהב בשק 💰✨ נפתח באותו מטבע אחד של Insert Coin 🔑</p>
<a class="btn btn-warning" href="https://www.strulovitz.org/course/view.php?id=6">💰 לקורס</a>
</div></div></div>
</div>
</div>

<!-- SCENE 06 - CAREER - P09 P10 P11 -->
<div class="rounded-3 p-3 p-md-4 mb-5" style="background-color:#f6f1e4">
<div class="row align-items-center g-4">
<div class="col-md-6"><a href="https://www.strulovitz.org/course/index.php?categoryid=5"><img src="PICTURES/P09.jpg" class="img-fluid w-100 rounded-3 shadow" alt="לקריירה - טכנולוגיה דרך אמנות" loading="lazy" /></a></div>
<div class="col-md-6">
<h3 class="fw-bold" style="color:#24507a">💼 לקריירה — טכנולוגיה דרך אמנות</h3>
<p class="fs-5">מתחילים מהיופי 🎨 מציירים תמונות עם מודלים של AI שרצים בחינם על מחשב גיימינג ביתי 🖥️✨, בלי ענן ☁️ ובלי מנוי 💳</p>
<p class="fs-5">משם ממשיכים אל עולם המייקרים 🛠️: אלקטרוניקה ⚡, הדפסת תלת-ממד 🖨️ ופרויקטים קטנים שבונים לבד 🤖</p>
<p class="fs-5">והחלק שאני הכי אוהב ❤️: גם אם אין לכם בבית ארדואינו או מדפסת תלת-ממד, אפשר ללמוד ולהתנסות בסימולציה, על המסך 🕹️🖥️</p>
</div>
</div>
<div class="row g-4 mt-1">
<div class="col-md-6"><div class="card h-100 shadow-sm">
<img src="PICTURES/P10.jpg" class="card-img-top" alt="Open Bench" loading="lazy" />
<div class="card-body">
<h4 class="card-title fw-bold">Open Bench 🛠️ <span class="badge bg-success">חינם 🎁</span></h4>
<p class="card-text fs-5">שולחן העבודה הפתוח 🪛 סרטונים שלי: איך מפעילים מודל AI מקומי והופכים טקסט לתמונות 🎨🖼️, ואיך מתקינים סוכן AI בשם OpenClaw שעובד בשבילכם 🤖🦾</p>
<a class="btn btn-success" href="https://www.strulovitz.org/course/view.php?id=7">🎬 נכנסים בחינם</a>
</div></div></div>
<div class="col-md-6"><div class="card h-100 shadow-sm">
<img src="PICTURES/P11.jpg" class="card-img-top" alt="Simulation Vault" loading="lazy" />
<div class="card-body">
<h4 class="card-title fw-bold">Simulation Vault 🕹️ <span class="badge bg-warning text-dark">בתשלום</span></h4>
<p class="card-text fs-5">הכספת של הסימולציות 🔐 בונים מעגלים חשמליים ⚡ וחלקים להדפסה 🖨️ בתוך תוכנות סימולציה, פרויקט קטן אחרי פרויקט קטן 🧱, בלי לקנות ציוד 🛒 ובלי לשרוף אף רכיב 🔥😄 נפתח באותו מטבע אחד 🔑</p>
<a class="btn btn-warning" href="https://www.strulovitz.org/course/view.php?id=8">🕹️ לקורס</a>
</div></div></div>
</div>
</div>

<!-- SCENE 07 - LIFE - P12 P13 P14 -->
<div class="rounded-3 p-3 p-md-4 mb-5" style="background-color:#f6f1e4">
<div class="row align-items-center g-4">
<div class="col-md-6 order-md-2"><a href="https://www.strulovitz.org/course/index.php?categoryid=6"><img src="PICTURES/P12.jpg" class="img-fluid w-100 rounded-3 shadow" alt="לחיים - סטארטאפ דרך המצאות" loading="lazy" /></a></div>
<div class="col-md-6 order-md-1">
<h3 class="fw-bold" style="color:#24507a">💡 לחיים — סטארטאפ דרך המצאות</h3>
<p class="fs-5">תמונה אחת של מכונית מראה איפה היא נמצאת 🚗📸 שתי תמונות, שצולמו בהפרש של שנייה, מראות לאן היא נוסעת 📸📸➡️</p>
<p class="fs-5">כך אנחנו מסתכלים כאן על הטכנולוגיה 🔭: תמונה אחת מ-2024, רגע לפני ה-AI הגאון ⏳, ותמונה אחת מהיום ⚡ מההבדל ביניהן רואים את הכיוון 🧭, ושם מחכות ההמצאות שעוד אף אחד לא המציא 💡🚀</p>
<p class="fs-5">וכאן גם ממציאים יחד, ברצינות גמורה 🧑‍🔬: למשל, איך הופכים את אי הזבל של האוקיינוס השקט לסופגניות ענק שמרחפות בשמי כוכב הלכת נוגה 🍩🪐 כן, באמת 😄 ההמשך למטה 👇</p>
</div>
</div>
<div class="row g-4 mt-1">
<div class="col-md-6"><div class="card h-100 shadow-sm">
<img src="PICTURES/P13.jpg" class="card-img-top" alt="The 2024 Snapshot" loading="lazy" />
<div class="card-body">
<h4 class="card-title fw-bold">The 2024 Snapshot 🗞️ <span class="badge bg-success">חינם 🎁</span></h4>
<p class="card-text fs-5">קפסולת זמן ⏳📦 הגיליונות המודפסים האחרונים שסיכמו תחומים שלמים, כמו רובוטים 🤖 ומאדים 🔴: כך נראה העולם ב-2024, שמור כאן לצד ההווה 🗞️✨</p>
<a class="btn btn-success" href="https://www.strulovitz.org/course/view.php?id=9">🎬 נכנסים בחינם</a>
</div></div></div>
<div class="col-md-6"><div class="card h-100 shadow-sm">
<img src="PICTURES/P14.jpg" class="card-img-top" alt="Frontiers of Today" loading="lazy" />
<div class="card-body">
<h4 class="card-title fw-bold">Frontiers of Today 🚀 <span class="badge bg-warning text-dark">בתשלום</span></h4>
<p class="card-text fs-5">חזית המדע של היום 🔭 ה-AI בודק אילו תחזיות מ-2024 פגעו במטרה ואילו החטיאו 🏹🎯, ומשרטט לאן כל תחום עשוי להגיע 🗺️ ובסוף השאלה החשובה מכולן: מה אפשר להמציא מזה בבית? 🏡💡 נפתח באותו מטבע אחד 🔑</p>
<a class="btn btn-warning" href="https://www.strulovitz.org/course/view.php?id=10">🚀 לקורס</a>
</div></div></div>
</div>
</div>

<!-- SCENE 08 - ONE COIN -->
<div class="text-center rounded-3 border border-warning p-4 mx-auto mb-5" style="max-width:48rem;background-color:#fff8e1">
<h3 class="fw-bold" style="color:#24507a">☕🪙 מטבע אחד. כל הדלתות. לתמיד.</h3>
<p class="fs-4 fw-bold">5 דולר 💵, פעם אחת, כמו כוס קפה ☕</p>
<p class="fs-5">לא משנה איזה קורס בתשלום משך אתכם: משלמים פעם אחת, בדלת של Insert Coin 🪙, וכל ארבעת הקורסים בתשלום נפתחים 🔑🔑🔑🔑</p>
<p class="fs-5">בלי מנוי 🚫 בלי חיוב חוזר 🚫 שלכם לתמיד ♾️ התשלום ב-PayPal 💳</p>
<p><a class="btn btn-warning btn-lg" href="https://www.strulovitz.org/course/view.php?id=3">🪙 להכניס מטבע</a></p>
</div>

<!-- SCENE 09 - PRIVATE TUTORING - P15 -->
<div id="tutoring" class="row align-items-center g-4 mb-5">
<div class="col-md-6"><img src="PICTURES/P15.jpg" class="img-fluid w-100 rounded-3 shadow" alt="שיעור פרטי עם ניר בחיפה" loading="lazy" /></div>
<div class="col-md-6">
<h3 class="fw-bold" style="color:#24507a">👨‍🏫 רוצים שאשב לידכם? שיעור פרטי עם ניר</h3>
<p class="fs-5">לפעמים הכי טוב ללמוד כשמישהו סבלני יושב לידכם 😊🪑</p>
<p class="fs-5">אני מלמד אחד על אחד איך לעבוד עם AI: ללימודים 🎒, לסייבר 🔐, ליצירת תמונות וסרטונים 🎨🎬, לפרויקט שתמיד רציתם לבנות 🛠️, או לכל משאלה אחרת שתביאו 🧞</p>
<p class="fs-5">🖥️ בשיחת וידאו, מכל מקום בארץ 🇮🇱<br />🏠 או אצלכם בבית, אם אתם בחיפה ⛰️🌊 אני מגיע אליכם 🚶</p>
<p class="fs-4 fw-bold">💰 מחיר השקה: 50 ₪ לשעה 🎉</p>
<p class="fs-5">אותו מחיר בווידאו ובבית. מתאים לבני נוער 🧑‍🎓, להורים 👨‍👩‍👧, ולכל מי שרוצה להתחיל ולא יודע מאיפה 🌱</p>
<p class="fs-5">📞 טלפון או וואטסאפ: <span dir="ltr" class="fw-bold">0544-752626</span><br />✉️ <span dir="ltr">nir.strulovitz@gmail.com</span></p>
<p>
<a class="btn btn-primary btn-lg m-1" href="tel:+972544752626">📞 להתקשר</a>
<a class="btn btn-success btn-lg m-1" href="https://wa.me/972544752626">💬 וואטסאפ</a>
<a class="btn btn-outline-primary btn-lg m-1" href="mailto:nir.strulovitz@gmail.com">✉️ אימייל</a>
</p>
<p class="text-muted fst-italic">🪔 אני לא מביא משאלות מוכנות. אני מלמד אתכם לבקש ✨</p>
</div>
</div>

<!-- SCENE 10 - WHO IS NIR -->
<div class="mx-auto mb-5" style="max-width:48rem">
<h3 class="fw-bold text-center" style="color:#24507a">🙋‍♂️ מי זה ניר?</h3>
<p class="fs-5">ממציא מחיפה 💡, מחבר של 17 ספרים שכולם חינמיים 📚, ואדם עם הפרעת קשב (ADD) שתרופות לא עוזרות לה 🌀 אם אני מצליח לבנות דברים כאלה, גם אתם יכולים 💪</p>
<p class="fs-5">בצבא שירתתי בלוחמה אלקטרונית 📡 התחלתי כמפעיל שיושב בתוך נגמ"ש M113 עם תרני אנטנות ענקיים ולוחץ על on ו-off 🔘 ואז היחידה הייתה צריכה מתכנתים, לקחו אותי מהגדוד ולימדו אותי הכול 💻</p>
<p class="fs-5">אולי בגלל זה קרובה כל כך ללב שלי הדי לאמאר 🌟: האישה היפה ביותר בעולם בזמנה 🎬, וגם הממציאה של דילוג התדרים, שמגן על שידור מפני חסימה 📻⚡ על ההמצאות שלה היא אמרה: "הרעיונות פשוט באים אליי". גם אליי 💡😊</p>
<p class="fs-5">ועוד דבר, בכנות 🤍: במשך עשור שלם הייתי פעיל נגד בינה מלאכותית ✊ היום אני מלמד איך להשתמש בה. למה? התשובה בהמשך העמוד, והיא סיפור אהבה 💖👇</p>
</div>

<!-- SCENE 11 - THE CHAIN REACTION - P16 -->
<div class="mb-5">
<img src="PICTURES/P16.jpg" class="img-fluid w-100 rounded-3 shadow" alt="תגובת שרשרת: דינמיט, פצצת אטום, פצצת מימן" loading="lazy" />
<div class="mx-auto mt-4" style="max-width:48rem">
<h3 class="fw-bold text-center" style="color:#24507a">💥 תגובת שרשרת: למה דווקא אתר קטן בעברית?</h3>
<p class="fs-5">כך אני חושב על כל הפרויקטים שלי 🧠</p>
<p class="fs-5">מקל דינמיט במכרה זהב ישן צריך נפץ קטן 🧨: מישהו לוחץ על הידית, זרם חשמלי רץ בכבל ⚡, והדינמיט מתפוצץ 💥</p>
<p class="fs-5">בפצצת אטום, הנפץ הוא כבר פצצה רגילה שלמה ☢️ ובפצצת מימן, הנפץ הוא פצצת אטום שלמה ☀️</p>
<p class="fs-5 fw-bold">כל פעם, פצצה קטנה ופרימיטיבית היא הנפץ של פצצה גדולה ומתקדמת ממנה 🔗</p>
<p class="fs-5">האתר הזה, בעברית, לצעירים מחיפה ומכל הארץ 🇮🇱, הוא הנפץ הראשון 🧨 כל לייק 👍 וכל שיתוף 🔁 שלכם הם עוד ניצוץ 🔥, שמדליק את הפרויקטים הבינלאומיים שלי 🌍, ומשם את הפרויקטים העולמיים 🌐</p>
<p class="text-muted fst-italic text-center">🔥 ניצוץ קטן בחיפה. תגובת שרשרת בעולם כולו 🌍</p>
</div>
</div>

<!-- SCENE 12 - THE FAMILY OF PROJECTS -->
<div class="mx-auto mb-5" style="max-width:48rem">
<h3 class="fw-bold text-center" style="color:#24507a">🌍 המשפחה: הפרויקטים שכבר חיים ברשת</h3>
<p class="fs-5">כולם חינם 🎁 וכולם בקוד פתוח 🔓, ב-GitHub שלי. כולם בנויים על אותו רעיון, כמו ויקיפדיה ולינוקס 🐧: כל אחד תורם קצת, והסכום גדול מכל החלקים 🐝 הם באנגלית, ומחכים לכם בתפריט למעלה ☝️</p>
<div class="list-group fs-5 mb-3">
<a class="list-group-item list-group-item-action" href="https://pre.strulovitz.org/crystal-balls.html">🔮 <b>Crystal Balls</b> — תחזית שבועית לחדשות של עשרות מדינות, שבודקת את עצמה בפומבי 📊</a>
<a class="list-group-item list-group-item-action" href="https://pre.strulovitz.org/second-opinion.html">💊 <b>Second Opinion</b> — גלובוס שבנוי מספרי רפואה, ומראה גם את תופעות הלוואי 🌐 (בקרוב)</a>
<a class="list-group-item list-group-item-action" href="https://pre.strulovitz.org/hive/">🐝 <b>Hive</b> — מחשבים ביתיים רגילים שמתחברים יחד ל-AI אחד חזק, פרטי וחינמי 🖥️🖥️🖥️</a>
<a class="list-group-item list-group-item-action" href="https://pre.strulovitz.org/ghost/">👻 <b>Ghost</b> — הילד של Hive: עומק תלת-ממדי אמיתי משלושה מסכים וקופסאות של דיסקים 🪞</a>
<a class="list-group-item list-group-item-action" href="https://pre.strulovitz.org/ai-4d-graphs/">📊 <b>AI Models in 4-D</b> — כל מודלי ה-AI בגרף אחד, בארבעה ממדים 🧊</a>
<a class="list-group-item list-group-item-action" href="https://pre.strulovitz.org/ai-panorama.html">🥽 <b>AI Panorama</b> — חדשות ה-AI כמפה שטסים בתוכה, גם במשקפי VR 🗺️</a>
<a class="list-group-item list-group-item-action" href="https://peaktogether.me/">🏔️ <b>Peak Together</b> — משחקי מחשב קלאסיים שנבנו מחדש כדי ללמד מתמטיקה של אוניברסיטה, לשניים על מסך אחד 🎮❤️</a>
<a class="list-group-item list-group-item-action" href="https://learnime.com/">🎌 <b>Learnime</b> — כל אחד יכול ליצור אנימה בבית, ולהחביא בתוכה מדע אמיתי 🎨🔭</a>
</div>
<p class="text-center"><a class="btn btn-outline-primary btn-lg" href="https://github.com/strulovitz/">🐙 הכול ב-GitHub</a></p>
</div>

<!-- SCENE 13 - THE INVENTIONS - P20 -->
<div class="mb-5">
<img src="PICTURES/P20.jpg" class="img-fluid w-100 rounded-3 shadow" alt="עיר של סופגניות ענק מרחפת בשמי נוגה" loading="lazy" />
<div class="mx-auto mt-4" style="max-width:48rem">
<h3 class="fw-bold text-center" style="color:#24507a">🍩🪐 ההמצאה הגדולה שנבנה יחד: סופגניות לנוגה</h3>
<p class="fs-5">באוקיינוס השקט צף אי שלם של זבל מפלסטיק 🌊🗑️ מה אם נהפוך אותו לכדורי ענק חלולים, כמו סופגנייה של חנוכה 🍩🕎? במקום בצק יש פלסטיק קל, ובמקום ריבה יש גז מתאן, שגם הוא פסולת ממזבלות ומביצות 💨</p>
<p class="fs-5">את הכדורים יורים לחלל בקטפולטה אלקטרומגנטית שעובדת על שמש ☀️⚡, ומשם אל נוגה 🪐 שם הם מרחפים בשמיים כמו הבלונים שנשאו את הבית בסרט "למעלה" 🎈🏠, ורובוטים מחברים אותם זה לזה ומגלפים בתוכם חדרים 🤖 כך נבנית עיר שלמה בעננים ☁️🏙️ ובמאדים, אותם כדורים מנחיתים מטען בעדינות, כמו ספינת אוויר 🔴🎈</p>
<p class="fs-5">ויש עוד שתי המצאות קטנות שמחכות לנו 💡: רדיו שמזהה פרסומות רועשות וקופץ לבד לתחנה אחרת 📻🔀, וצינורות מקרטון ונייר כסף שאוספים אור מנרות אל דף הספר בזמן הפסקת חשמל 🕯️📖</p>
<p class="fs-5">את כל זה נבנה יחד, בעזרת הג'יני 🧞 הסיפור המלא בעמוד "אודות" 📖</p>
<p class="text-center"><a class="btn btn-primary btn-lg" href="ABOUT_URL">📖 לסיפור המלא</a></p>
</div>
</div>

<!-- SCENE 14 - THE DREAM - P17 -->
<div class="rounded-3 p-3 p-md-4 mb-5" style="background-color:#f6f1e4">
<img src="PICTURES/P17.jpg" class="img-fluid w-100 rounded-3 shadow" alt="זוג על שטיח מעופף מעל עולם חדש" loading="lazy" />
<div class="mx-auto mt-4" style="max-width:48rem">
<h3 class="fw-bold text-center" style="color:#24507a">💖 בשביל מי כל זה?</h3>
<p class="fs-5">בשביל החברה שלי 🌹 היא גרה במזרח אירופה ואני בישראל 🇮🇱, ואנחנו חולמים להיות כמו אלאדין והנסיכה על השטיח המעופף 🧞✨: לגלות יחד עולם חדש לגמרי 🌍</p>
<p class="fs-5">ואני אגיד לכם את האמת, כמו שאני רואה אותה 🤍 אני מאמין שה-AI ישמיד בקרוב את כולנו ⏳ הופתעתי מאוד שהאנושות שרדה את כל 2026, ואני מעריך שזה יקרה לכל המאוחר בתחילת 2027.</p>
<p class="fs-5">לכן לכל הפרויקטים שלי יש מטרה אחת 🎯: להרוויח מספיק כדי להגשים, בזמן המועט שנשאר, את החלומות הצנועים שלה, לטייל בכמה מקומות שהיא חולמת עליהם ✈️🗺️ ואם זה יצליח באמת, להפוך לנוודים דיגיטליים 💻🏝️, להתחתן 💍 ולהקים משפחה קטנה 👶, תוך כדי מסע סביב העולם 🌍</p>
<p class="fs-5">כל מטבע שאתם מכניסים 🪙, כל שיעור פרטי 👨‍🏫 וכל שיתוף 🔁 מרימים את השטיח שלנו עוד קצת אל השמיים 🙏💖</p>
<p class="text-muted fst-italic text-center">🎻 עולם חדש לגמרי, לשניים 🌙</p>
</div>
</div>

<!-- SCENE 15 - THE INVITATION -->
<div class="text-center mx-auto mb-4" style="max-width:48rem">
<h3 class="fw-bold" style="color:#24507a">🚀 אז מאיפה מתחילים?</h3>
<p class="fs-5">🎮 בוחרים דלת ונכנסים לקורס החינמי. אין הרשמה ואין תשלום 🔓</p>
<p class="fs-5">🪙 אהבתם? מטבע אחד פותח את כל השאר, לתמיד ♾️</p>
<p class="fs-5">📞 רוצים ליווי אישי? מתקשרים אליי: <span dir="ltr" class="fw-bold">0544-752626</span> 😊</p>
<p class="fs-5">🔁 נהניתם? שתפו עם חבר אחד או חברה אחת. כך מתחילה תגובת שרשרת 💥</p>
<p class="fs-5">📖 רוצים את כל הסיפור? הוא מחכה בעמוד <a href="ABOUT_URL">"אודות"</a> 💖</p>
<p>
<a class="btn btn-primary btn-lg m-1" href="https://www.strulovitz.org/course/index.php?categoryid=3">🎒 לבית הספר</a>
<a class="btn btn-primary btn-lg m-1" href="https://www.strulovitz.org/course/index.php?categoryid=4">🪖 לצבא</a>
<a class="btn btn-primary btn-lg m-1" href="https://www.strulovitz.org/course/index.php?categoryid=5">💼 לקריירה</a>
<a class="btn btn-primary btn-lg m-1" href="https://www.strulovitz.org/course/index.php?categoryid=6">💡 לחיים</a>
</p>
<p class="text-muted">נבנה בחיפה, באהבה ❤️ בידי ניר והג'יני 🧞 חג אורים שמח 🕎✨</p>
</div>

</div>
<!-- END OF STRULOVITZ FRONT PAGE -->
```

END OF PART 3A

Two small notes:

1. I have not run this HTML inside your Moodle, so the first paste is the real test. If anything looks wrong on the phone, tell me which scene and I fix that scene only.

2. The last line says "חג אורים שמח 🕎". After Hanukkah, DeepSeek should delete those words.

Part 3B is the about page HTML, in one block. Say "next" 🪔
