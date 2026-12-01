"""LanguageCert ESOL (also used as a SELT for UK visas): our own practice in the style of each part."""

from ._x import C, O, S, T, X

E = "languagecert"

LESSONS = [
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "medium", "LanguageCert Listening: short exchanges", "ল্যাঙ্গুয়েজসার্ট লিসেনিং: ছোট আলাপ",
      "Choose the best response to short everyday statements and questions.",
      "Early parts of the Listening paper use short exchanges: you hear one line and choose the most suitable reply, or "
      "answer a question about a short dialogue. Think about the function: is the speaker apologising, inviting, asking for "
      "information or complaining?",
      "লিসেনিং-এর শুরুতে ছোট আলাপ: একটি লাইন শুনে সবচেয়ে উপযুক্ত উত্তর বাছাই। বক্তার উদ্দেশ্য বুঝুন: ক্ষমা চাওয়া, আমন্ত্রণ, তথ্য চাওয়া না অভিযোগ?",
      "উত্তরে একই শব্দ থাকলেই সঠিক নয় — উদ্দেশ্যের সাথে মিলিয়ে দেখুন।",
      practice=[
          C("Listen. Choose the best reply.", "Don't worry, it happens.", "Yes, please.", "It's on the left.",
            say="I'm so sorry I'm late.", qt="lis_detail"),
          C("Listen. Choose the best reply.", "I'd love to, thanks.", "No, it isn't.", "At the station.",
            say="Would you like to join us for dinner on Friday?", qt="lis_detail"),
          C("Listen. Choose the best reply.", "Let me get the manager for you.", "Enjoy your meal!", "Twelve o'clock.",
            say="Excuse me, this soup is cold.", qt="lis_attitude"),
          C("Listen. Choose the best reply.", "Platform four, in ten minutes.", "I don't like trains.", "Yes, I'm fine.",
            say="Could you tell me when the next train to Sylhet leaves?", qt="lis_detail"),
      ],
      test=[
          C("Listen. Choose the best reply.", "Congratulations! When do you start?", "Oh no, I'm sorry.", "Never mind.",
            say="I've just got a new job!", qt="lis_attitude"),
          C("Listen. Choose the best reply.", "Sure, go ahead.", "It's very nice.", "In two days.",
            say="Do you mind if I open the window?", qt="lis_detail"),
          C("Listen. Choose the best reply.", "That's a shame. Maybe next time.", "Great, see you there!", "Yes, it's mine.",
            say="I'm afraid I can't come to the party.", qt="lis_attitude"),
          C("Listen. What does the woman want?", "to change her appointment", "to buy a ticket", "to complain about food",
            say="Hello, I have an appointment on Tuesday, but could I move it to Thursday?", qt="lis_gist"),
          C("Listen. Choose the best reply.", "Of course. What's your name?", "It's raining.", "I went yesterday.",
            say="I'd like to book a table for two, please.", qt="lis_detail"),
      ]),
    X(E, "listening", 2, "advanced", "LanguageCert Listening: longer talks and notes", "ল্যাঙ্গুয়েজসার্ট লিসেনিং: লম্বা আলাপ ও নোট",
      "Complete notes and answer questions about a longer recording.",
      "Later parts use longer recordings — a talk, an interview or a discussion — with note completion and multiple choice. "
      "Read the notes first, predict the type of word, and write exactly what you hear with correct spelling.",
      "পরের অংশে লম্বা রেকর্ডিং — বক্তৃতা, সাক্ষাৎকার বা আলোচনা — নোট পূরণ ও বহুনির্বাচনী প্রশ্ন। আগে নোট পড়ে অনুমান করুন।",
      "সংখ্যা, তারিখ ও নামের বানান নিখুঁত লিখুন।",
      passage=("Welcome to the city volunteer programme. Volunteers help in three areas: the food bank, the public library, and the "
               "riverside clean-up. You only need to give four hours a month. Training takes place on the first Saturday of every "
               "month at the community centre on Lake Road. Before you start, you'll need to fill in a short form and bring one "
               "photo for your volunteer card. Many volunteers tell us the best part is meeting new people."),
      passage_title="City volunteer programme",
      practice=[
          C("How many areas can volunteers help in?", "three", "four", "two", qt="lis_number"),
          T("Volunteers give ____ hours a month. (number)", "4", qt="lis_number", accept=["four"]),
          T("Training is at the community centre on ____ Road.", "Lake", qt="lis_detail"),
          C("When is the training?", "the first Saturday of every month", "every Sunday", "the last Friday", qt="lis_detail"),
      ],
      test=[
          C("What must volunteers bring?", "one photo", "a uniform", "a letter", qt="lis_detail"),
          C("Which is NOT a volunteer area?", "the hospital", "the food bank", "the library", qt="lis_detail"),
          C("What do volunteers enjoy most?", "meeting new people", "the training", "the free food", qt="lis_attitude"),
          T("Before starting, you fill in a short ____.", "form", qt="lis_detail"),
          C("What is the talk mainly about?", "how to join a volunteer programme", "a new library", "river pollution", qt="lis_gist"),
      ]),
    # ------------------------------------------------------------------ READING
    X(E, "reading", 1, "medium", "LanguageCert Reading: gapped texts", "ল্যাঙ্গুয়েজসার্ট রিডিং: ফাঁকা লেখা",
      "Put missing sentences back into a text using reference words.",
      "One reading task removes sentences from a text and asks you to put them back. Look at the words just before and "
      "after each gap: pronouns (it, they, this), linkers (however, as a result) and repeated ideas show what fits.",
      "একটি কাজে লেখা থেকে বাক্য সরিয়ে রাখা হয়, আপনাকে ফিরিয়ে বসাতে হয়। ফাঁকের আগে-পরের শব্দ দেখুন: সর্বনাম, linker, পুনরাবৃত্ত ভাব।",
      "বসানোর পর পুরো অনুচ্ছেদ আবার পড়ুন — অর্থ ঠিক মিলছে কিনা।",
      passage=("Many people find it hard to sleep after using their phones at night. (1) ____ This light tells the brain that it is still "
               "daytime. As a result, it becomes harder to fall asleep. (2) ____ For example, they can switch on a night mode or put "
               "the phone away an hour before bed."),
      passage_title="Phones and sleep",
      practice=[
          C("Which sentence fits gap (1)?", "Screens give off a kind of blue light.", "Sleep is important for children.", "Phones are expensive.", qt="rd_infer",
            why="পরের বাক্যের 'This light' আগের বাক্যের light নির্দেশ করে।"),
          C("Which sentence fits gap (2)?", "Luckily, there are simple ways to reduce the problem.", "Many people love their phones.", "The brain is very small.", qt="rd_infer"),
          C("What does 'This light' refer to?", "the blue light from screens", "sunlight", "a lamp", qt="rd_infer"),
          C("What is the text mainly about?", "how phone use affects sleep", "how to buy a phone", "why daytime is long", qt="rd_gist"),
      ],
      test=[
          C("Why is it harder to fall asleep?", "The brain thinks it's daytime.", "Phones are noisy.", "People eat late.", qt="rd_detail"),
          C("Which tip is in the text?", "put the phone away an hour before bed", "sleep with the light on", "buy a new phone", qt="rd_detail"),
          C("'As a result' shows…", "a consequence", "a contrast", "an example", qt="wr_linking"),
          C("'For example' introduces…", "examples of solutions", "a new problem", "the conclusion", qt="wr_linking"),
          C("A good clue for gapped texts is…", "pronouns like 'this' and 'they'", "the length of sentences", "the title only", qt="rd_infer"),
      ]),
    X(E, "reading", 2, "advanced", "LanguageCert Reading: longer texts and opinions", "ল্যাঙ্গুয়েজসার্ট রিডিং: লম্বা লেখা ও মতামত",
      "Understand the writer's view and details in a longer text.",
      "Later reading parts use longer texts with questions about the writer's opinion, purpose and details, and matching "
      "questions across several short texts. Distinguish facts ('The scheme started in 2020') from opinions ('This was a "
      "brilliant idea').",
      "পরের অংশে লম্বা লেখা: লেখকের মতামত, উদ্দেশ্য ও তথ্য; কয়েকটি ছোট লেখার মধ্যে মেলানো। তথ্য আর মতামত আলাদা করুন।",
      "মতামতের শব্দ: 'brilliant', 'disappointing', 'I'd argue', 'surely'।",
      passage=("When our company introduced a four-day working week in 2023, many managers expected work to fall behind. Surprisingly, "
               "the opposite happened: staff took fewer sick days and finished projects faster. I'd argue that the extra day off gave "
               "people time to rest, so they worked with more focus. That said, the system doesn't suit every job — our customer "
               "service team still needs cover five days a week."),
      passage_title="A shorter week",
      practice=[
          C("What did managers expect?", "work would fall behind", "staff would be happier", "projects would be faster", qt="rd_detail"),
          C("What is the writer's view of the four-day week?", "mostly positive, with a limit", "completely negative", "no opinion", qt="rd_infer"),
          C("Which sentence is an opinion?", "I'd argue that the extra day off gave people time to rest.", "The system started in 2023.",
            "Staff took fewer sick days.", qt="rd_infer"),
          C("Which team still works five days?", "customer service", "managers", "sales", qt="rd_detail"),
      ],
      test=[
          C("When did the company start the system?", "2023", "2020", "2025", qt="rd_detail"),
          C("'Surprisingly' shows the result was…", "unexpected", "planned", "bad", qt="rd_vocab"),
          C("Why did staff work with more focus, according to the writer?", "They had time to rest.", "They were paid more.", "They had new computers.", qt="rd_detail"),
          C("'That said' introduces…", "a limitation", "an example", "a conclusion", qt="wr_linking"),
          C("What is the writer's purpose?", "to share a balanced experience", "to advertise jobs", "to complain about managers", qt="rd_gist"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "medium", "LanguageCert Writing: the formal email", "ল্যাঙ্গুয়েজসার্ট রাইটিং: আনুষ্ঠানিক ইমেইল",
      "Write a formal email that covers every point in the task.",
      "Part 1 is usually a transactional email or letter: to a company, an organisation or a school. Cover every point in "
      "the task, use a formal tone, and organise it: purpose, details, request, polite close.",
      "পার্ট ১ সাধারণত প্রতিষ্ঠানকে আনুষ্ঠানিক ইমেইল বা চিঠি। প্রতিটি পয়েন্ট লিখুন, আনুষ্ঠানিক সুর রাখুন: উদ্দেশ্য, বিস্তারিত, অনুরোধ, ভদ্র সমাপ্তি।",
      "contraction (I'm, don't) এড়িয়ে চলুন আনুষ্ঠানিক ইমেইলে।",
      ["I am writing to enquire about…", "I would appreciate it if you could…", "I look forward to hearing from you."],
      practice=[
          C("Which is most formal?", "I am writing to enquire about your courses.", "Hey, what courses do you have?", "Tell me about courses.", qt="wr_style"),
          T("Make it formal: 'I'm sorry I can't come.'", "I am sorry that I am unable to attend.", qt="wr_style",
            accept=["I regret that I am unable to attend.", "I am afraid I am unable to attend.", "I am sorry that I cannot attend."]),
          C("Best closing line:", "I look forward to hearing from you.", "Bye bye!", "That's all.", qt="wr_style"),
          O("Write a formal email (100+ words) to a language school: ask about evening classes, prices and whether there is a placement test.",
            min=100, qt="wr_free"),
      ],
      test=[
          T("Fix: 'I look forward to hear from you.'", "I look forward to hearing from you.", qt="wr_mechanics"),
          C("'Enquire' means…", "ask for information", "complain", "pay", qt="rd_vocab"),
          O("Write a formal email (100+ words) to an online shop: your order arrived late and one item was missing. Ask for a solution.",
            min=100, qt="wr_free"),
          O("Write a formal email (100+ words) to your manager asking for two days' leave and explaining why.", min=100, qt="wr_free"),
          C("A formal email should NOT contain…", "slang and emojis", "a greeting", "paragraphs", qt="wr_style"),
      ]),
    X(E, "writing", 2, "advanced", "LanguageCert Writing: essay, article or report", "ল্যাঙ্গুয়েজসার্ট রাইটিং: রচনা, প্রবন্ধ বা রিপোর্ট",
      "Write a longer discursive piece with a clear position.",
      "Part 2 asks for a longer text such as an essay, article or report on a general topic. State your position, develop "
      "two or three points with examples, consider another view, and conclude clearly. Word counts depend on the level.",
      "পার্ট ২-এ সাধারণ বিষয়ে রচনা, প্রবন্ধ বা রিপোর্ট। অবস্থান স্পষ্ট করুন, উদাহরণসহ ২–৩টি পয়েন্ট, অন্য মতও বিবেচনা করুন।",
      "স্তর অনুযায়ী শব্দসংখ্যা আলাদা — পরীক্ষার নির্দেশনা দেখে নিন।",
      practice=[
          C("Which sentence considers another view?", "Some people argue, however, that the cost is too high.", "I agree completely.", "Firstly, it's good.", qt="wr_linking"),
          C("Choose the linker: 'Cities offer more jobs; ____, living costs are higher.'", "on the other hand", "for example", "as a result", qt="wr_linking"),
          O("Write an introduction (60+ words): 'Should young people take a gap year before university?'", min=60, qt="wr_free"),
          O("Write a body paragraph (80+ words) with an example: 'Public transport should be free.'", min=80, qt="wr_free"),
      ],
      test=[
          T("Fix: 'Nowadays, many people is using online banking.'", "Nowadays, many people are using online banking.", qt="gr_be",
            accept=["Nowadays, many people use online banking."]),
          C("Best way to conclude:", "To sum up, the advantages clearly outweigh the disadvantages.", "Firstly, …", "For example, …", qt="wr_linking"),
          O("Write an essay (180+ words): 'Social media does more harm than good. Do you agree?'", min=180, qt="wr_free"),
          O("Write a short report (150+ words) on how your workplace or school could save energy, with recommendations.", min=150, qt="wr_free"),
          C("In a discursive essay you should…", "give a clear position and support it", "tell a story", "write only facts", qt="wr_style"),
      ]),
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "medium", "LanguageCert Speaking: interview and role-play", "ল্যাঙ্গুয়েজসার্ট স্পিকিং: সাক্ষাৎকার ও রোল-প্লে",
      "Answer personal questions and act out a real-life situation.",
      "The Speaking test is a recorded face-to-face talk with an examiner in four parts. It starts with questions about "
      "you, then short role-plays where the examiner plays someone like a shop assistant or colleague. Respond naturally "
      "and politely, and keep the conversation moving.",
      "স্পিকিং পরীক্ষা পরীক্ষকের সাথে রেকর্ড করা সরাসরি কথা, চার অংশে। শুরুতে নিজের সম্পর্কে প্রশ্ন, তারপর ছোট রোল-প্লে (দোকানদার বা সহকর্মী)।",
      "রোল-প্লেতে ভদ্র শব্দ ব্যবহার করুন: 'Could I…?', 'Would you mind…?'।",
      practice=[
          S("I work as an accountant at a bank in Dhaka."),
          S("Could I exchange this shirt for a larger size, please?"),
          O("Role-play: You're at a pharmacy. Ask for something for a cold and ask how often to take it, as the label says.", mode="speak", min=20, qt="spk_polite"),
          O("Answer: What do you enjoy most about where you live?", mode="speak", min=20, qt="spk_fluency"),
      ],
      test=[
          O("Answer: How do you usually spend your evenings?", mode="speak", min=20, qt="spk_fluency"),
          O("Role-play: You want to book a doctor's appointment. Give your name, say what the problem is, and ask for a time.", mode="speak", min=20, qt="spk_polite"),
          S("Would you mind repeating that, please?"),
          O("Role-play: A colleague asks you to work late, but you can't. Say no politely and offer another solution.", mode="speak", min=20, qt="spk_polite"),
          C("Is the LanguageCert speaking test recorded?", "Yes", "No", qt="spk_fluency"),
      ]),
    X(E, "speaking", 2, "advanced", "LanguageCert Speaking: long turn and discussion", "ল্যাঙ্গুয়েজসার্ট স্পিকিং: লম্বা বলা ও আলোচনা",
      "Speak at length about a topic and discuss your opinions.",
      "Later parts ask you to speak for a longer time about a topic — sometimes with a prompt card — and then discuss "
      "opinions with the examiner. Organise your talk: introduce, give two or three points with examples, and conclude.",
      "পরের অংশে একটি বিষয়ে লম্বা সময় বলা (কখনো কার্ড দেখে), তারপর পরীক্ষকের সাথে মতামত নিয়ে আলোচনা।",
      "শুরু: 'I'd like to talk about…', শেষ: 'So, overall, …'।",
      practice=[
          S("I'd like to talk about the importance of learning new skills at work."),
          S("So, overall, I believe the benefits are greater than the costs."),
          O("Long turn (1–2 minutes): Talk about a time you had to learn something quickly.", mode="speak", min=60, qt="spk_fluency"),
          O("Discussion: Should employers pay for staff training? Why?", mode="speak", min=40, qt="spk_fluency"),
      ],
      test=[
          O("Long turn: Describe a change in your town in recent years and how you feel about it.", mode="speak", min=60, qt="spk_fluency"),
          O("Discussion: Is it better to rent or to buy a home? Give reasons.", mode="speak", min=40, qt="spk_fluency"),
          O("Discussion: How will work change in the next ten years?", mode="speak", min=40, qt="spk_fluency"),
          S("That's an interesting point, but I see it slightly differently."),
          C("A good long turn should be…", "organised with an introduction, points and a conclusion", "one sentence", "a list of words", qt="spk_fluency"),
      ]),
]
