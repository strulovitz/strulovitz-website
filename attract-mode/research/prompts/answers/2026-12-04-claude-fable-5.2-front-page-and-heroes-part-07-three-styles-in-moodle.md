Yes, this is possible, and with very simple technology: the three versions become ordinary Moodle Pages, and a small row of three buttons lets the visitor move between them. It needs no JavaScript, no CSS, no PHP and no theme change.

Three limits you should know first:

1. The choice is not remembered between visits. Every visit starts with her style. Inside a visit, the front page and the about page of the same style link to each other, so the visitor stays in the style they chose.
2. The category and course cards that Moodle draws by itself show only her style, because Moodle has one picture field per course.
3. There will be three copies of each page. So the text must always be edited in the two template files in Git and regenerated, never by hand inside Moodle.

I have not tested this in your Moodle, and step 5 (hiding the Pages from the front page list) is from my memory of Moodle, so DeepSeek should check it on the first Page.

INSTRUCTIONS FOR DEEPSEEK — THE THREE STYLES IN MOODLE

STEP 1 — THE PICTURES. Put the 75 pictures in three folders with a stable public address, one folder per style, named impressionist, heroes and anime. Inside each folder the files are P01.jpg to P25.jpg. Plain static files served by Caddy and kept in Git are the simplest. Choose the path yourself; it must not be a root-level .html address.

STEP 2 — THE TWO TEMPLATES. Save the block of Part 3A as front-template.html and the block of Part 3B as about-template.html, in Git. Make three small edits:
- In both templates, add a line with the marker SWITCHER_HERE in two places: right after the first scene (scene 01 in the front page, scene A01 in the about page), and right before the last closing div.
- In the about template, in the last button (the one with 🏠), replace the address https://www.strulovitz.org/ with the marker FRONT_URL.
- The front template already has the marker ABOUT_URL.

STEP 3 — THE SWITCHER. This is the block that replaces SWITCHER_HERE:

```html
<div class="text-center rounded-3 border p-3 mx-auto mb-4" style="max-width:48rem;background-color:#f6f1e4">
<p class="fs-5 fw-bold mb-2">🖼️ אותו אתר, שלושה סגנונות ציור. באיזה סגנון תרצו לראות אותו?</p>
<p class="mb-0">
<a class="btn CLASS_IMPRESSIONIST m-1" href="URL_IMPRESSIONIST">🎨 אימפרסיוניזם</a>
<a class="btn CLASS_HEROES m-1" href="URL_HEROES">🦸 גיבורי-על</a>
<a class="btn CLASS_ANIME m-1" href="URL_ANIME">🌸 אנימה</a>
</p>
</div>
```

STEP 4 — THE SCRIPT. Write one small script, kept in Git, with one setting at the top: DEFAULT_STYLE (the style Nir's girlfriend chooses). For each of the three styles it produces two files, a front page and an about page, by these replacements, in this order:
- SWITCHER_HERE becomes the switcher block.
- PICTURES/ becomes the address of that style's pictures folder.
- #24507a and #f6f1e4 become that style's two colors, as listed in Part 3A, rule 6.
- CLASS_ of the current style becomes btn-primary; the other two become btn-outline-primary.
- In a front page, the three URL_ markers become the three front page addresses. In an about page, they become the three about page addresses.
- ABOUT_URL becomes the about page address of the same style, and FRONT_URL becomes the front page address of the same style.
- The front page address of the DEFAULT_STYLE is always https://www.strulovitz.org/ itself.

STEP 5 — THE SIX PAGES. On the site home, create six Page activities, a front Page and an about Page for each style, first with one line of placeholder text. For each Page:
- Give it a Hebrew name: the site name or "אודות", plus the style name.
- In its appearance settings, turn off the description and the last modified date.
- Set its availability to "available but not shown on course page", so the six Pages do not appear as a list on the front page. If that option is missing, turn on "Allow stealth activities" in the advanced features of the site administration.
- Write down the address of each Page; the script needs all six.

STEP 6 — FILL EVERYTHING. Run the script with the six addresses and paste the six results into the six Pages. Then paste the front page of the DEFAULT_STYLE into the Text and media area on the site home as well. Put the 12 category and course pictures of the DEFAULT_STYLE into Moodle's own picture fields.

STEP 7 — TEST AS A GUEST. In a private browser window, not logged in, on a computer and on a phone: open the site home, press each of the three style buttons, open the about page from each style, and press the buttons there too. Every Page must open without a login screen, and the six Pages must not be listed on the front page.

STEP 8 — CHANGING THE DEFAULT LATER. Change DEFAULT_STYLE in the script, run it again, and repeat step 6. Nothing else changes.

DO NOT: edit the Hebrew text inside Moodle, add JavaScript, add CSS, or rank the three styles. The buttons carry only the names.

One more thing, Nir: until she chooses, DeepSeek can set DEFAULT_STYLE to the style you pick, and she can see all three live on the real site and choose from there. Then the three separate preview pages we planned are not needed.
