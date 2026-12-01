"""Exam preparation: ten English tests, each split into Listening, Speaking, Reading and Writing modules.

Everything here is our own practice material written in the style of each test, not real exam
questions. Formats change, so every test page links learners to the official site to check.
Each test file returns LESSONS = [(skill, lesson_dict)], built with _x.X().
"""

from . import cambridge, det, ielts, languagecert, pte, schools, toefl, toeic, trinity, young

MODULES = ["listening", "speaking", "reading", "writing"]

# slug: name, Bangla name, emoji, who it's for, scores, official site, and each module's format (en, bn)
EXAMS = [
    {"slug": "ielts", "name": "IELTS", "name_bn": "আইইএলটিএস", "emoji": "🎓", "group": "study",
     "who": "University, work and visas (UK, Canada, Australia, New Zealand). The most common choice from Bangladesh.",
     "who_bn": "বিশ্ববিদ্যালয়, চাকরি ও ভিসা (যুক্তরাজ্য, কানাডা, অস্ট্রেলিয়া, নিউজিল্যান্ড)। বাংলাদেশ থেকে সবচেয়ে বেশি দেওয়া হয়।",
     "scores": "Bands 0–9 for each module and overall", "site": "ielts.org", "format": {
         "listening": ("4 parts, 40 questions, about 30 minutes. You hear each recording once.", "৪টি অংশ, ৪০টি প্রশ্ন, প্রায় ৩০ মিনিট। প্রতিটি রেকর্ডিং একবারই শোনা যায়।"),
         "reading": ("3 long texts, 40 questions, 60 minutes. Academic and General Training use different texts.", "৩টি লম্বা লেখা, ৪০টি প্রশ্ন, ৬০ মিনিট। Academic ও General Training-এর লেখা আলাদা।"),
         "writing": ("Task 1 (150 words: describe a chart, or write a letter in General) and Task 2 (250-word essay). 60 minutes.", "টাস্ক ১ (১৫০ শব্দ: চার্ট বর্ণনা, General-এ চিঠি) ও টাস্ক ২ (২৫০ শব্দের রচনা)। ৬০ মিনিট।"),
         "speaking": ("A face-to-face talk with an examiner, 11–14 minutes, in 3 parts.", "পরীক্ষকের সাথে সরাসরি কথা, ১১–১৪ মিনিট, ৩টি অংশে।")}},
    {"slug": "pte", "name": "PTE Academic", "name_bn": "পিটিই একাডেমিক", "emoji": "💻", "group": "study",
     "who": "University and visas (Australia, UK, New Zealand, Canada). Taken on a computer and marked mostly by AI; fast results.",
     "who_bn": "বিশ্ববিদ্যালয় ও ভিসা। কম্পিউটারে দেওয়া হয়, বেশিরভাগ AI দিয়ে নম্বর; দ্রুত ফল।",
     "scores": "10–90 overall and for each skill", "site": "pearsonpte.com", "format": {
         "speaking": ("Speaking & Writing come first: Read Aloud, Repeat Sentence, Describe Image, Re-tell Lecture, Answer Short Question, plus Respond to a Situation and Summarize Group Discussion (added August 2025).", "প্রথমে Speaking ও Writing: Read Aloud, Repeat Sentence, Describe Image, Re-tell Lecture, Answer Short Question, আর ২০২৫ সালের আগস্টে যোগ হওয়া Respond to a Situation ও Summarize Group Discussion।"),
         "writing": ("Summarize Written Text (one sentence) and Write Essay (200–300 words). Some listening tasks are also marked for writing.", "Summarize Written Text (এক বাক্যে) ও Write Essay (২০০–৩০০ শব্দ)। কিছু listening কাজেও লেখার নম্বর থাকে।"),
         "reading": ("Fill in the blanks, multiple choice, and Re-order Paragraphs.", "শূন্যস্থান পূরণ, বহুনির্বাচনী ও Re-order Paragraphs।"),
         "listening": ("Summarize Spoken Text, multiple choice, fill in the blanks, Highlight Correct Summary, Select Missing Word, Highlight Incorrect Words and Write from Dictation.", "Summarize Spoken Text, বহুনির্বাচনী, শূন্যস্থান, Highlight Correct Summary, Select Missing Word, Highlight Incorrect Words ও Write from Dictation।")}},
    {"slug": "toefl", "name": "TOEFL iBT", "name_bn": "টোফেল আইবিটি", "emoji": "🇺🇸", "group": "study",
     "who": "Mostly US and Canadian universities. Changed a lot on 21 January 2026: shorter, adaptive, scored 1–6.",
     "who_bn": "মূলত যুক্তরাষ্ট্র ও কানাডার বিশ্ববিদ্যালয়। ২১ জানুয়ারি ২০২৬ থেকে বড় পরিবর্তন: ছোট, অ্যাডাপ্টিভ, ১–৬ স্কেলে নম্বর।",
     "scores": "1–6 for each section and overall (from January 2026)", "site": "ets.org/toefl", "format": {
         "reading": ("Complete the Words, Read in Daily Life and Read an Academic Passage. Adaptive, about 30 minutes.", "Complete the Words, Read in Daily Life ও Read an Academic Passage। অ্যাডাপ্টিভ, প্রায় ৩০ মিনিট।"),
         "listening": ("Listen and Choose a Response, Listen to a Conversation, Listen to an Announcement, Listen to an Academic Talk. Adaptive, about 29 minutes.", "Listen and Choose a Response, Conversation, Announcement ও Academic Talk। অ্যাডাপ্টিভ, প্রায় ২৯ মিনিট।"),
         "writing": ("Build a Sentence, Write an Email, Write for an Academic Discussion. About 23 minutes.", "Build a Sentence, Write an Email ও Write for an Academic Discussion। প্রায় ২৩ মিনিট।"),
         "speaking": ("Listen and Repeat, and Take an Interview. About 8 minutes.", "Listen and Repeat ও Take an Interview। প্রায় ৮ মিনিট।")}},
    {"slug": "det", "name": "Duolingo English Test", "name_bn": "ডুওলিংগো ইংলিশ টেস্ট", "emoji": "🦉", "group": "study",
     "who": "Many universities, taken online at home in about an hour; low cost. Not accepted for every visa.",
     "who_bn": "অনেক বিশ্ববিদ্যালয়; বাসা থেকে অনলাইনে প্রায় এক ঘণ্টায়, খরচ কম। সব ভিসার জন্য গ্রহণযোগ্য নয়।",
     "scores": "10–160 overall, with subscores for each skill", "site": "englishtest.duolingo.com", "format": {
         "reading": ("Short adaptive tasks: Read and Select (real or fake words), Fill in the Blanks, Read and Complete, and Interactive Reading.", "ছোট অ্যাডাপ্টিভ কাজ: Read and Select (আসল না নকল শব্দ), Fill in the Blanks, Read and Complete ও Interactive Reading।"),
         "listening": ("Listen and Type, and Interactive Listening (choose replies in a conversation, then summarise it).", "Listen and Type ও Interactive Listening (কথোপকথনে উত্তর বেছে নেওয়া, পরে সারাংশ লেখা)।"),
         "writing": ("Write About the Photo, Interactive Writing, and a Writing Sample sent to universities.", "Write About the Photo, Interactive Writing, আর বিশ্ববিদ্যালয়ে পাঠানো Writing Sample।"),
         "speaking": ("Read Aloud, Listen and Speak, Speak About the Photo, Read then Speak, Interactive Speaking, and a Speaking Sample.", "Read Aloud, Listen and Speak, Speak About the Photo, Read then Speak, Interactive Speaking ও Speaking Sample।")}},
    {"slug": "cambridge", "name": "Cambridge C1 Advanced & C2 Proficiency", "name_bn": "কেমব্রিজ C1 ও C2", "emoji": "🏛️", "group": "study",
     "who": "High-level certificates for study and work, especially in the UK and Europe. They don't expire.",
     "who_bn": "পড়াশোনা ও চাকরির জন্য উঁচু স্তরের সার্টিফিকেট, বিশেষ করে যুক্তরাজ্য ও ইউরোপে। মেয়াদ শেষ হয় না।",
     "scores": "Cambridge English Scale (C1: 160–210, C2: 180–230) and a CEFR level", "site": "cambridgeenglish.org", "format": {
         "reading": ("Reading and Use of English: grammar and vocabulary gaps, word formation, key word transformations and long texts.", "Reading and Use of English: ব্যাকরণ ও শব্দের শূন্যস্থান, word formation, key word transformation ও লম্বা লেখা।"),
         "writing": ("Two pieces: a compulsory essay, then a choice such as a letter, report, review or proposal.", "দুটি লেখা: একটি বাধ্যতামূলক রচনা, তারপর পছন্দমতো চিঠি, রিপোর্ট, রিভিউ বা প্রস্তাব।"),
         "listening": ("Several parts with short extracts, a sentence completion talk, an interview and multiple matching.", "কয়েকটি অংশ: ছোট অংশ, বাক্য পূরণ, সাক্ষাৎকার ও multiple matching।"),
         "speaking": ("Two candidates with two examiners: interview, long turn with pictures, a shared task and discussion.", "দুই পরীক্ষার্থী, দুই পরীক্ষক: সাক্ষাৎকার, ছবি নিয়ে একা বলা, একসাথে কাজ ও আলোচনা।")}},
    {"slug": "toeic", "name": "TOEIC", "name_bn": "টোয়িক", "emoji": "💼", "group": "work",
     "who": "Work English: used by employers, airlines and hotels. Two tests: Listening & Reading, and Speaking & Writing.",
     "who_bn": "কাজের ইংরেজি: অফিস, এয়ারলাইন ও হোটেল ব্যবহার করে। দুটি পরীক্ষা: Listening & Reading এবং Speaking & Writing।",
     "scores": "Listening & Reading 10–990; Speaking and Writing 0–200 each", "site": "ets.org/toeic", "format": {
         "listening": ("Photographs, Question-Response, Conversations and Talks: 100 questions, about 45 minutes.", "ছবি, প্রশ্ন-উত্তর, কথোপকথন ও বক্তৃতা: ১০০টি প্রশ্ন, প্রায় ৪৫ মিনিট।"),
         "reading": ("Incomplete Sentences, Text Completion and Reading Comprehension: 100 questions, 75 minutes.", "অসম্পূর্ণ বাক্য, লেখা পূরণ ও পড়ে বোঝা: ১০০টি প্রশ্ন, ৭৫ মিনিট।"),
         "speaking": ("Read a text aloud, describe a picture, answer questions, propose a solution and give an opinion.", "জোরে পড়া, ছবি বর্ণনা, প্রশ্নের উত্তর, সমাধান প্রস্তাব ও মতামত দেওয়া।"),
         "writing": ("Write a sentence about a picture, reply to an email, and write an opinion essay.", "ছবি নিয়ে বাক্য, ইমেইলের উত্তর ও মতামত রচনা।")}},
    {"slug": "young", "name": "Cambridge Starters, Movers & Flyers", "name_bn": "কেমব্রিজ স্টার্টার্স, মুভার্স ও ফ্লায়ার্স", "emoji": "🧒", "group": "kids",
     "who": "Children about 7–12 years old. Friendly tests with pictures; every child gets a certificate with shields.",
     "who_bn": "প্রায় ৭–১২ বছরের শিশুরা। ছবিসহ বন্ধুসুলভ পরীক্ষা; প্রতিটি শিশু ঢাল (shield) দেওয়া সার্টিফিকেট পায়।",
     "scores": "Up to 5 shields for each part", "site": "cambridgeenglish.org", "format": {
         "listening": ("Look at pictures, listen and draw lines, colour, tick or write a name or number.", "ছবি দেখে শুনে দাগ টানা, রং করা, টিক দেওয়া বা নাম/সংখ্যা লেখা।"),
         "reading": ("Reading & Writing paper: look and read, choose words, complete a story.", "Reading & Writing পত্র: দেখে পড়া, শব্দ বাছাই, গল্প পূরণ।"),
         "writing": ("In the same paper: copy words, answer questions about a picture, and (Flyers) write a short story.", "একই পত্রে: শব্দ লেখা, ছবি নিয়ে প্রশ্নের উত্তর, আর (Flyers) ছোট গল্প লেখা।"),
         "speaking": ("A short friendly talk with one examiner using picture cards: 3–9 minutes.", "একজন পরীক্ষকের সাথে ছবির কার্ড দিয়ে ছোট আলাপ: ৩–৯ মিনিট।")}},
    {"slug": "schools", "name": "Cambridge A2 Key & B1 Preliminary (for Schools)", "name_bn": "কেমব্রিজ A2 Key ও B1 Preliminary", "emoji": "🎒", "group": "kids",
     "who": "Teenagers and adults at A2–B1. The 'for Schools' versions use topics for school-age learners.",
     "who_bn": "A2–B1 স্তরের কিশোর ও বড়রা। 'for Schools' সংস্করণে স্কুলের বয়সের বিষয়।",
     "scores": "Cambridge English Scale (Key 100–150, Preliminary 120–170)", "site": "cambridgeenglish.org", "format": {
         "reading": ("Short notices and messages, matching, longer texts and gap fills.", "ছোট নোটিশ ও বার্তা, মিলানো, লম্বা লেখা ও শূন্যস্থান।"),
         "writing": ("Key: a short message (25+ words) and a story from pictures. Preliminary: an email, then an article or story (about 100 words).", "Key: ছোট বার্তা (২৫+ শব্দ) ও ছবির গল্প। Preliminary: ইমেইল, তারপর প্রবন্ধ বা গল্প (প্রায় ১০০ শব্দ)।"),
         "listening": ("Short conversations with pictures, notes to complete and longer talks. You hear everything twice.", "ছবিসহ ছোট কথোপকথন, নোট পূরণ ও লম্বা আলাপ। সব কিছু দুবার শোনা যায়।"),
         "speaking": ("In pairs with two examiners: questions about you, a picture to describe and a discussion.", "জোড়ায়, দুই পরীক্ষকের সাথে: নিজের সম্পর্কে প্রশ্ন, ছবি বর্ণনা ও আলোচনা।")}},
    {"slug": "trinity", "name": "Trinity GESE & ISE", "name_bn": "ট্রিনিটি GESE ও ISE", "emoji": "🎤", "group": "kids",
     "who": "GESE is a speaking and listening exam in 12 grades for all ages. ISE adds reading and writing. Also used for UK visas (SELT).",
     "who_bn": "GESE সব বয়সের জন্য ১২টি গ্রেডের বলা ও শোনার পরীক্ষা। ISE-তে পড়া ও লেখাও আছে। যুক্তরাজ্যের ভিসায়ও (SELT) ব্যবহৃত।",
     "scores": "Pass, Merit or Distinction", "site": "trinitycollege.com", "format": {
         "speaking": ("GESE: a one-to-one conversation with an examiner. From Grade 4 you prepare a topic of your choice to talk about.", "GESE: পরীক্ষকের সাথে একা কথা। গ্রেড ৪ থেকে নিজের পছন্দের একটি বিষয় তৈরি করে আনতে হয়।"),
         "listening": ("Listening is tested inside the conversation; from Grade 10 there is also a listening task.", "শোনা যাচাই হয় কথোপকথনের ভেতরেই; গ্রেড ১০ থেকে আলাদা listening কাজও আছে।"),
         "reading": ("ISE Reading & Writing: long reading, reading into writing, and extended writing.", "ISE Reading & Writing: লম্বা পড়া, পড়ে লেখা ও বড় লেখা।"),
         "writing": ("ISE: write an email, article, review or report, using information you have read.", "ISE: পড়া তথ্য কাজে লাগিয়ে ইমেইল, প্রবন্ধ, রিভিউ বা রিপোর্ট লেখা।")}},
    {"slug": "languagecert", "name": "LanguageCert ESOL", "name_bn": "ল্যাঙ্গুয়েজসার্ট ESOL", "emoji": "🛂", "group": "work",
     "who": "Accepted for UK visas (as a SELT) and by many universities and employers. Levels A1 to C2.",
     "who_bn": "যুক্তরাজ্যের ভিসায় (SELT হিসেবে) ও অনেক বিশ্ববিদ্যালয়-প্রতিষ্ঠানে গ্রহণযোগ্য। A1 থেকে C2 পর্যন্ত স্তর।",
     "scores": "Pass or High Pass at the level you choose", "site": "languagecert.org", "format": {
         "listening": ("Several parts: short conversations, longer talks and note completion.", "কয়েকটি অংশ: ছোট কথোপকথন, লম্বা আলাপ ও নোট পূরণ।"),
         "reading": ("Several parts: short texts, gapped texts and longer texts with questions.", "কয়েকটি অংশ: ছোট লেখা, ফাঁকা লেখা ও প্রশ্নসহ লম্বা লেখা।"),
         "writing": ("Two tasks, such as a formal email and an essay, article or report.", "দুটি কাজ, যেমন আনুষ্ঠানিক ইমেইল ও রচনা, প্রবন্ধ বা রিপোর্ট।"),
         "speaking": ("A face-to-face talk with an examiner in four parts, recorded.", "পরীক্ষকের সাথে সরাসরি কথা, চার অংশে, রেকর্ড করা হয়।")}},
]
BY_SLUG = {e["slug"]: e for e in EXAMS}
GROUPS = [("study", "University & visas", "বিশ্ববিদ্যালয় ও ভিসা"), ("work", "Work & UK visas", "কাজ ও যুক্তরাজ্যের ভিসা"),
          ("kids", "Children & teenagers", "শিশু ও কিশোর")]

_FILES = [ielts, pte, toefl, det, cambridge, toeic, young, schools, trinity, languagecert]


def all_lessons():
    """[(skill, lesson)] for every test, with an order that keeps each test's modules together."""
    out = []
    for i, mod in enumerate(_FILES):
        for j, (skill, lesson) in enumerate(mod.LESSONS):
            lesson["order"] = 500 + i * 20 + j
            out.append((skill, lesson))
    return out
