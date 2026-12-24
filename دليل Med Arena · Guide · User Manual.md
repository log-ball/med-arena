# دليل Med Arena · Guide · User Manual

مكتبتك الطبية خريطةٌ تبنيها وتتبادلها · Your medical library as a map you build and share · Votre bibliothèque médicale en carte à construire et partager

العربية · English · Français

## العربية

### ما هو Med Arena؟

Med Arena تطبيق طبي تعليمي في ملف HTML واحد يعمل داخل المتصفح. بدل الملخصات الطويلة المتفرقة، تبني معرفتك **خرائط متداخلة**:

- **العقدة** فكرة واحدة (مرض، دواء، عضو، آلية...) لها عنوان ومتن ومصدر، وقد تحمل صورة أو صوتاً أو فيديو أو مجسماً ثلاثي الأبعاد.
- **الرابط** علاقة لها اسم، مثل «يسبب» و«يُعالَج بـ» و«يثبط».
- **الطيّ** خريطة داخل عقدة: القلب ← الأذينة اليمنى ← العقدة الجيبية ← تيار If.

فتفهم وتراجع وتختبر نفسك من المكان نفسه.

### مجاني ومفتوح المصدر

البرنامج مجاني ومفتوح المصدر: استعمله وانسخه لزملائك وافحص شيفرته وحسّنها. لا يطلب حساباً، ومكتبتك تُحفظ في متصفحك أنت.

### دعوة إلى الطلبة: شارك تَرْبَحْ

كل طالب يلخّص الدروس وحده يكرر جهد مئات غيره. ماذا لو تكفّل كل واحد بجزء؟

- أنت تبني درس القلب، وزميلك الكلى، وثالث علم الأدوية، ثم يستورد الجميع أعمال الجميع.
- تبادلوا **قواعد البيانات** (ملفات JSON) و**الملخصات** و**بطاقات Anki**.
- من يراجع عمل غيره يصحح الأخطاء ويتعلم أكثر، ومن يشرح لزملائه يثبت علمه.
- كوّنوا مجموعة لكل دفعة أو وحدة، ووزعوا المحاور، وحددوا موعداً لجمع الملفات.

**ميثاق المشاركة:** اذكر المصدر (الكتاب، الصفحة، التوصية، السنة). شارك ما كتبته بنفسك أو ما يُسمح بنشره، ولا تنسخ كتباً أو دروساً محمية دون إذن. لا تُدخل أبداً اسم مريض أو رقم ملفه أو صورته أو أي بيان يعرّف به. والمحتوى للدراسة، وليس مرجعاً لقرار علاجي.

### البدء في خمس دقائق

1. افتح ملف Med\_Arena\_v1.html في متصفح حديث، واختر اللغة من القائمة أعلى الشاشة.
2. اضغط **مثال القلب** لتستكشف خريطة جاهزة، و**افتح الطي** للنزول إلى الداخل.
3. اضغط **تحرير**، ثم **أضف عقدة**، واكتب العنوان والتصنيف والمتن والمصدر في اللوحة الجانبية.
4. اسحب من نقطة على حافة العقدة إلى عقدة أخرى، واختر نوع الرابط.
5. اضغط **تصدير JSON** لحفظ نسخة.

### دليل الاستعمال

**التنقل.** اسحب الخلفية للتحرك، وقرّب بالعجلة أو بإصبعين. زر ⛶ يعرض الخريطة كلها، والخريطة المصغرة تنقلك بنقرة. شريط المسار يعيدك إلى المستويات السابقة. **ابسط هنا** يعرض الطي داخل الخريطة نفسها.

**إنشاء المحتوى** (في وضع التحرير):

- نقرتان على فراغ تنشئان عقدة. والسحب من حافة عقدة إلى فراغ ينشئ عقدة مربوطة بها.
- أنواع العقد: نصية، صورة، صوت، فيديو، مجسم 3D (ملف GLB). حد الملف المرفوع 20MB، ويمكن وضع رابط https للوسائط، ومنه يوتيوب.
- **أنشئ كانفا جديداً** يصنع طياً داخل العقدة.
- **أضف من قالب** يبني هيكلاً جاهزاً لمرض أو دواء أو حالة سريرية أو إجراء.
- **خطي / كانفا** ثم الكتابة: سطر لكل عقدة بصيغة «العنوان: المتن»، ومسافتان في أول السطر تجعلانه داخل السابق، ثم **حوّل إلى عقد**.
- **رتّب تلقائياً** ينظم الخريطة، و**تراجع** يلغي آخر التغييرات.

**أنواع الروابط** ست عائلات: بنيوية، وظيفية، مرضية، سريرية، علاجية، وتسلسل ومقارنة. **تصفية الروابط** تُظهر العائلة التي تريدها فقط.

**الدراسة والمراجعة:**

- **اختبرني:** يخفي العناوين والعلاقات، وتكشفها بالضغط.
- **مراجعة اليوم:** بطاقات بتكرار متباعد من العقد والروابط. أظهر الجواب ثم اختر «تذكرت» أو «نسيت».
- **تتبّع الروابط:** تسير من العقدة المختارة رابطاً رابطاً.
- **أتقنتها:** علّم ما حفظته. و**تصفير التقدم** يبدأ من جديد دون حذف المحتوى.

**البحث والجودة:**

- **بحث** في العناوين والمتون، و**المداخل الكلية** للخرائط التي وسمتها مدخلاً.
- **تدقيق** يكشف العقد الفارغة والمعزولة والمكررة والحلقات.
- **راجعتها اليوم** تعلّم العقدة مراجَعة. وتتغير حالتها إن عُدّل نصها أو مضى عام.

### تبادل القواعد

**للتصدير** اضغط **تصدير JSON** ثم اختر:

- **لزميل (دون تقدمي)** للمشاركة.
- **نسخة احتياطية لي (مع تقدمي)** لنفسك.
- **صدّر هذا الكانفا** لمشاركة درس واحد وما بداخله.

**للاستيراد** اضغط **استيراد**، اختر الملف، ثم:

- **أضفها إلى مكتبتي** (تبقى أعمالك).
- **ضعها ككانفا ثانوي** في المكان المفتوح.
- **استبدل مكتبتي** (يمحو الحالية، فصدّر نسخة أولاً).

**تسمية مقترحة للملفات:** الوحدة-الدرس-الاسم-التاريخ.json، مثل cardio-HF-sara-2026-12.json.

### Anki

زر **تصدير Anki** يحوّل العقد والروابط إلى ملف نصي. في Anki للحاسوب: ملف ← استيراد، واختر الملف، فتظهر رزمة Med Arena. الوسائط المرفقة لا تنتقل مع البطاقات. ولتبادل رزم Anki المعدّلة صدّرها من Anki نفسه، فالتطبيق يستورد ملفات JSON فقط.

### الحفظ والخصوصية

العمل يُحفظ تلقائياً في المتصفح، ومسح بيانات المتصفح يحذفه، فصدّر نسخة أسبوعياً على الأقل. البيانات غير مشفّرة. ويلزم الاتصال بالإنترنت لعرض المجسمات ووسائط الروابط.

## English

### What is Med Arena?

Med Arena is a medical study app in a single HTML file that runs in your browser. Instead of scattered summaries, you build **nested maps**:

- A **node** is one idea (disease, drug, organ, mechanism) with a title, text and source, and optionally an image, audio, video or 3D model.
- A **link** is a named relation such as causes, is treated with, or inhibits.
- A **fold** is a map inside a node: heart → right atrium → sinus node → If current.

### Free and open source

Med Arena is free and open source: use it, pass it on, read the code and improve it. No account is needed and your library stays in your own browser.

### To students: share and gain

When everyone summarizes the same lectures alone, the same work is done hundreds of times. Split it instead: you map cardiology, a classmate nephrology, another pharmacology, and everyone imports everything. Exchange **databases** (JSON files), **summaries** and **Anki cards**. Reviewing each other’s work catches mistakes, and explaining fixes knowledge. Set up a group per class or module, assign topics and agree on a date to pool the files.

**Sharing rules:** cite your source (book, page, guideline, year). Share only your own writing or material you are allowed to share. Never enter a patient’s name, record number, photo or any identifying detail. The content is for study, not for treatment decisions.

### Five-minute start

1. Open Med\_Arena\_v1.html in a recent browser and pick your language at the top.
2. Click **Heart example**, then **Open fold** to go deeper.
3. Click **Edit**, then **Add node**; fill in title, category, text and source in the side panel.
4. Drag from a dot on a node’s edge to another node and choose the relation.
5. Click **Export JSON** to keep a copy.

### How to use it

**Moving around.** Drag the background, zoom with the wheel or two fingers, use ⛶ to see the whole map, or click the minimap. The path bar takes you back up. **Expand here** shows a fold inside the current map.

**Creating** (Edit mode):

- Double-click empty space for a new node; drag from a node into empty space for a linked one.
- Node types: text, image, audio, video, 3D model (GLB). Uploads are limited to 20 MB; https links, including YouTube, also work for media.
- **New canvas** creates a fold; **Add from template** builds a disease, drug, clinical case or procedure skeleton.
- In **Outline / canvas**, type one node per line as “Title: text”, indent two spaces to nest, then **Make nodes**.
- **Auto arrange** tidies the map; **Undo** reverts recent changes.

**Links** come in six families: structural, functional, pathological, clinical, therapeutic, and sequence and comparison. **Filter links** shows only the ones you want.

**Studying:**

- **Quiz me** hides titles and relations until you tap.
- **Daily review** gives spaced-repetition cards: show the answer, then Remembered or Forgot.
- **Guided path** walks link by link; **Mastered** marks what you know; **Reset progress** starts over without deleting content.

**Quality:** **Search** looks through titles and text, **Main entries** lists tagged maps, **Audit** finds empty, isolated or duplicate nodes and cycles, and **Reviewed today** marks a node as checked.

### Exchanging databases

**Export JSON** offers: a file for a colleague (without your progress), your own backup (with progress), or **Export this canvas** for a single lesson. **Import** lets you add the file to your library, place it as a sub-canvas where you are, or replace your library (export a backup first). Suggested file name: module-lesson-name-date.json.

### Anki, saving and privacy

**Export Anki** produces a text file; in Anki desktop choose File → Import to get the Med Arena deck. Attached media is not included. Share edited decks from Anki itself, since Med Arena imports JSON only.

Work is saved automatically in the browser, and clearing browser data erases it, so export at least weekly. Data is not encrypted. 3D models and linked media need an internet connection.

## Français

### Qu’est-ce que Med Arena ?

Med Arena est une application d’étude médicale contenue dans un seul fichier HTML, qui s’ouvre dans le navigateur. Au lieu de résumés éparpillés, vous construisez des **cartes imbriquées** :

- Un **nœud** est une idée (maladie, médicament, organe, mécanisme) avec un titre, un texte et une source, et éventuellement une image, un son, une vidéo ou un modèle 3D.
- Un **lien** est une relation nommée : provoque, se traite par, inhibe.
- Un **pli** est une carte à l’intérieur d’un nœud : cœur → oreillette droite → nœud sinusal → courant If.

### Gratuit et open source

Med Arena est gratuit et open source : utilisez-le, transmettez-le, lisez le code et améliorez-le. Aucun compte n’est requis et votre bibliothèque reste dans votre navigateur.

### Aux étudiants : partagez, vous y gagnez

Quand chacun résume seul les mêmes cours, le même travail est refait des centaines de fois. Répartissez-le : vous faites la cardiologie, un camarade la néphrologie, un autre la pharmacologie, puis chacun importe tout. Échangez vos **bases de données** (fichiers JSON), vos **résumés** et vos **cartes Anki**. Relire le travail des autres fait repérer les erreurs, et expliquer ancre les connaissances. Créez un groupe par promotion ou par module, distribuez les thèmes et fixez une date de mise en commun.

**Règles de partage :** citez la source (livre, page, recommandation, année). Ne partagez que vos propres écrits ou ce que vous avez le droit de diffuser. Ne saisissez jamais le nom, le numéro de dossier, la photo ou toute donnée identifiant un patient. Le contenu sert à étudier, pas à décider d’un traitement.

### Démarrer en cinq minutes

1. Ouvrez Med\_Arena\_v1.html dans un navigateur récent et choisissez la langue en haut.
2. Cliquez sur **Exemple cœur**, puis **Ouvrir le pli** pour descendre d’un niveau.
3. Cliquez sur **Éditer**, puis **Ajouter** ; remplissez titre, catégorie, texte et source dans le panneau latéral.
4. Glissez depuis un point au bord d’un nœud vers un autre et choisissez la relation.
5. Cliquez sur **Exporter JSON** pour garder une copie.

### Mode d’emploi

**Navigation.** Faites glisser le fond, zoomez à la molette ou à deux doigts, utilisez ⛶ pour voir toute la carte, ou cliquez sur la mini-carte. La barre de chemin permet de remonter. **Déplier ici** affiche un pli dans la carte courante.

**Création** (mode Éditer) :

- Un double-clic sur le vide crée un nœud ; glisser d’un nœud vers le vide crée un nœud déjà relié.
- Types : texte, image, audio, vidéo, modèle 3D (GLB). Fichiers importés limités à 20 Mo ; les liens https, dont YouTube, sont acceptés pour les médias.
- **Nouveau canevas** crée un pli ; **Ajouter un modèle** prépare une maladie, un médicament, un cas clinique ou un acte.
- Dans **Plan / canevas**, saisissez un nœud par ligne sous la forme « Titre : texte », deux espaces pour imbriquer, puis **Créer les nœuds**.
- **Organiser** range la carte ; **Annuler** revient en arrière.

**Liens** : six familles (structurels, fonctionnels, pathologiques, cliniques, thérapeutiques, séquence et comparaison). **Filtrer les liens** n’affiche que celles voulues.

**Réviser :**

- **Teste-moi** masque titres et relations jusqu’au clic.
- **Révision** propose des cartes à répétition espacée : voyez la réponse, puis Retenu ou Oublié.
- **Parcours** avance lien par lien ; **Maîtrisé** marque vos acquis ; **Réinitialiser** remet la progression à zéro sans effacer le contenu.

**Qualité :** **Chercher** explore titres et textes, **Entrées** liste les cartes marquées, **Audit** repère les nœuds vides, isolés, en double et les cycles, et **Révisé aujourd’hui** marque un nœud comme vérifié.

### Échanger les bases

**Exporter JSON** propose : un fichier pour un collègue (sans votre progression), votre sauvegarde (avec progression), ou **Exporter ce canevas** pour un seul cours. **Importer** permet d’ajouter le fichier à votre bibliothèque, de le placer en sous-canevas à l’endroit ouvert, ou de remplacer la bibliothèque (sauvegardez d’abord). Nom conseillé : module-cours-nom-date.json.

### Anki, sauvegarde et confidentialité

**Exporter Anki** produit un fichier texte ; dans Anki sur ordinateur, faites Fichier → Importer pour obtenir le paquet Med Arena. Les médias joints ne sont pas inclus. Partagez vos paquets modifiés depuis Anki, car Med Arena n’importe que du JSON.

Le travail est enregistré automatiquement dans le navigateur ; effacer les données du navigateur le supprime, exportez donc au moins chaque semaine. Les données ne sont pas chiffrées. Les modèles 3D et les médias en ligne nécessitent une connexion.
