"""Trinity GESE (speaking and listening) and ISE (reading and writing): our own practice."""

from ._x import C, O, S, T, X

E = "trinity"

LESSONS = [
    # ------------------------------------------------------------------ SPEAKING (GESE)
    X(E, "speaking", 1, "easy", "GESE Grades 1–6: conversation and your topic", "GESE গ্রেড ১–৬: কথোপকথন ও নিজের বিষয়",
      "Talk with the examiner about everyday subjects and a topic you prepare.",
      "GESE is a one-to-one conversation with an examiner. In the early grades, the examiner asks about you, your family, "
      "your home and what you can see. From Grade 4 you bring a topic you have prepared — for example 'My favourite "
      "sport' — and talk about it, then the examiner asks questions. Choose a topic you really like, so it's easy to talk about.",
      "GESE হলো পরীক্ষকের সাথে একা কথোপকথন। শুরুর গ্রেডে নিজের, পরিবার ও চারপাশ নিয়ে প্রশ্ন। গ্রেড ৪ থেকে নিজের পছন্দের একটি বিষয় তৈরি করে আনতে হয়, যেমন 'My favourite sport'।",
      "বিষয়টি মুখস্থ বলবেন না — কয়েকটি মূল শব্দ মনে রেখে স্বাভাবিকভাবে বলুন।",
      ["My topic is my grandmother's garden.", "She grows beans, gourds and flowers.", "I help her water the plants every evening."],
      practice=[
          S("Good morning. My name is Nadia and I'm ten years old."),
          S("My topic is cricket, because I play it every weekend with my cousins."),
          O("Talk about your topic for one minute: 'My favourite place'.", mode="speak", min=40, qt="spk_fluency"),
          O("Answer the examiner: What did you do yesterday evening?", mode="speak", min=15, qt="spk_fluency"),
      ],
      test=[
          O("Answer: Tell me about your family.", mode="speak", min=15, qt="spk_fluency"),
          O("Answer: What are you going to do next weekend?", mode="speak", min=15, qt="spk_fluency"),
          O("Talk about your topic for one minute: 'An animal I like'.", mode="speak", min=40, qt="spk_fluency"),
          S("Can you say that again, please?"),
          C("From which grade do you bring a prepared topic?", "Grade 4", "Grade 1", "Grade 10", qt="spk_fluency"),
      ]),
    X(E, "speaking", 2, "medium", "GESE Grades 7–12: interactive task and discussion", "GESE গ্রেড ৭–১২: interactive task ও আলোচনা",
      "Lead a conversation, ask questions and discuss ideas with the examiner.",
      "At higher grades, there is an interactive task: the examiner gives a short situation and you must lead the "
      "conversation by asking questions and making comments ('What happened next?', 'Have you thought about…?'). There is "
      "also a discussion of your topic and a conversation on wider subjects such as education, the environment or technology.",
      "উঁচু গ্রেডে interactive task: পরীক্ষক একটি পরিস্থিতি বলেন, আপনাকে প্রশ্ন করে ও মন্তব্য করে কথোপকথন এগিয়ে নিতে হয়।",
      "শুধু উত্তর দেবেন না — প্রশ্ন করুন, পরামর্শ দিন, অনুভূতি জানতে চান।",
      practice=[
          S("That sounds difficult. What did you do after that?"),
          S("Have you thought about asking your manager for help?"),
          O("Interactive task: The examiner says, 'My neighbour's tree is blocking light into my house.' Ask questions and give advice.",
            mode="speak", min=40, qt="spk_polite"),
          C("In the interactive task, who leads the conversation?", "the candidate", "the examiner only", "nobody", qt="spk_fluency"),
      ],
      test=[
          S("How did you feel when that happened?"),
          O("Interactive task: The examiner says, 'I want to start exercising but I'm always too tired after work.' Lead the conversation.",
            mode="speak", min=40, qt="spk_fluency"),
          O("Conversation: Is technology making education better or worse? Give reasons.", mode="speak", min=40, qt="spk_fluency"),
          O("Conversation: What can ordinary people do to protect the environment?", mode="speak", min=40, qt="spk_fluency"),
          S("If I were you, I'd talk to them first."),
      ]),
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "easy", "GESE Listening: understand and respond", "GESE লিসেনিং: বুঝে উত্তর দেওয়া",
      "Understand the examiner's questions and instructions, and react naturally.",
      "In GESE, listening is part of the conversation: you show you understand by answering appropriately. If you don't "
      "understand, ask: 'Sorry, could you repeat that?' — this is good communication, not a mistake. Listen for the question "
      "word and the tense the examiner uses, and answer in the same tense.",
      "GESE-তে শোনা কথোপকথনেরই অংশ: ঠিকভাবে উত্তর দিয়ে বোঝান যে বুঝেছেন। না বুঝলে 'Sorry, could you repeat that?' বলুন — এটা ভুল নয়।",
      "পরীক্ষক যে কালে প্রশ্ন করেন (অতীত, ভবিষ্যৎ), সেই কালেই উত্তর দিন।",
      practice=[
          C("Listen. Choose the best answer.", "I visited my uncle in Khulna.", "I'll visit my uncle.", "I visit my uncle every day.",
            say="What did you do during the holidays?", qt="lis_detail", why="did → অতীত।"),
          C("Listen. Choose the best answer.", "I'm going to study for my exams.", "I studied yesterday.", "Yes, I am.",
            say="What are you going to do this weekend?", qt="lis_detail"),
          C("Listen. What does the examiner want you to do?", "show where the window is", "open the window", "draw a window",
            say="Can you point to the window, please?", qt="lis_detail"),
          C("If you don't understand the examiner, you should…", "ask them to repeat", "stay silent", "answer anything", qt="lis_detail"),
      ],
      test=[
          C("Listen. Choose the best answer.", "Since I was six.", "Next year.", "Football.",
            say="How long have you been learning English?", qt="lis_detail"),
          C("Listen. Choose the best answer.", "Because it's quiet and full of trees.", "It's on Monday.", "Yes, two.",
            say="Why do you like your village?", qt="lis_detail"),
          C("Listen. Choose the best answer.", "I would travel around the world.", "I travelled to Cox's Bazar.", "I travel by bus.",
            say="What would you do if you won a big prize?", qt="lis_detail"),
          C("Listen. Choose the best response.", "Oh no! Are you feeling better now?", "Congratulations!", "That's great news.",
            say="I broke my arm last month.", qt="lis_attitude"),
          C("Listen. Choose the best answer.", "Usually at about ten.", "Yesterday at ten.", "Ten books.",
            say="What time do you usually go to bed?", qt="lis_detail"),
      ]),
    X(E, "listening", 2, "medium", "GESE Listening (Grades 10–12): the listening task", "GESE লিসেনিং (গ্রেড ১০–১২): listening task",
      "Listen to a short passage and answer questions about the gist and inference.",
      "At the advanced grades the examiner reads a short passage — a description, a situation or a short talk — and asks "
      "you about it: what it was about, how someone felt, or what might happen next. Focus on the overall situation and "
      "on clues to feelings and intentions.",
      "উঁচু গ্রেডে পরীক্ষক একটি ছোট লেখা পড়েন এবং এর বিষয়, কারও অনুভূতি বা পরে কী হতে পারে তা জিজ্ঞেস করেন।",
      "শব্দ নয়, পরিস্থিতি বুঝুন — কে, কোথায়, কেমন অনুভূতি।",
      passage=("Karim had practised his speech for weeks. On the morning of the competition, he stood behind the stage curtain, holding "
               "his notes so tightly that the paper started to tear. When his name was called, he took a deep breath, put the notes in "
               "his pocket, and walked out without them."),
      passage_title="The speech",
      practice=[
          C("How did Karim feel before the speech?", "very nervous", "bored", "angry", qt="lis_attitude"),
          C("What was the situation?", "a speech competition", "a school exam", "a football match", qt="lis_gist"),
          C("What did Karim decide to do?", "speak without his notes", "go home", "read from his notes", qt="lis_detail"),
          C("What might happen next?", "He gives his speech confidently.", "He tears up the stage.", "He forgets his name.", qt="lis_attitude"),
      ],
      test=[
          C("Why did the paper start to tear?", "He held it too tightly.", "It was wet.", "Someone pulled it.", qt="lis_detail"),
          C("How long had he practised?", "for weeks", "for an hour", "for a year", qt="lis_detail"),
          C("What does 'took a deep breath' suggest?", "He was calming himself.", "He was ill.", "He was singing.", qt="lis_attitude"),
          C("Where was Karim standing?", "behind the stage curtain", "in the audience", "outside the hall", qt="lis_detail"),
          C("What is the best title?", "Finding Courage", "Lost Notes", "A Sports Day", qt="lis_gist"),
      ]),
    # ------------------------------------------------------------------ READING (ISE)
    X(E, "reading", 1, "medium", "ISE Reading: long reading", "ISE রিডিং: লম্বা লেখা",
      "Read a text and find the main ideas, details and the writer's purpose.",
      "ISE Reading & Writing starts with a long text and tasks such as choosing the main idea of each paragraph, finding "
      "specific information, and completing notes. Read the questions first so you know what to look for.",
      "ISE Reading & Writing শুরু হয় একটি লম্বা লেখা দিয়ে — প্রতিটি অনুচ্ছেদের মূল ভাব, নির্দিষ্ট তথ্য খোঁজা ও নোট পূরণ।",
      "প্রথমে প্রশ্ন, তারপর লেখা — তাহলে কী খুঁজছেন জানবেন।",
      passage=("Floating schools in Bangladesh\n\nIn parts of northern Bangladesh, villages are cut off by water for several months each year. "
               "To help children keep learning, a local organisation turned boats into classrooms. Each boat picks up children from "
               "riverside homes, holds lessons on board, and then drops them home again. The boats have solar panels to power "
               "lights and laptops. The idea has since been copied in other countries that face flooding."),
      passage_title="Floating schools",
      practice=[
          C("What problem do the boats solve?", "children can't reach school during floods", "boats are too expensive", "there are no teachers", qt="rd_gist"),
          C("How are the boats powered?", "solar panels", "petrol only", "wind", qt="rd_detail"),
          C("What happens after lessons?", "children are taken home", "children stay overnight", "children swim home", qt="rd_detail"),
          C("What is the writer's purpose?", "to describe a creative solution", "to sell boats", "to criticise schools", qt="rd_gist"),
      ],
      test=[
          C("Where are the floating schools?", "northern Bangladesh", "southern India", "the capital city", qt="rd_detail"),
          C("How long are villages cut off?", "several months each year", "a few days", "all year", qt="rd_detail"),
          T("What equipment do the panels power? (two things, 'and')", "lights and laptops", qt="rd_detail"),
          C("What happened to the idea later?", "Other countries copied it.", "It was stopped.", "It became illegal.", qt="rd_detail"),
          C("'Cut off' means…", "impossible to reach", "very cheap", "well known", qt="rd_vocab"),
      ]),
    X(E, "reading", 2, "medium", "ISE Reading: reading into writing", "ISE রিডিং: পড়ে লেখা",
      "Read several short texts and pick out the information you need for a writing task.",
      "In the reading-into-writing task you read three or four short texts on one topic, then use information from them "
      "in your own writing. Practise selecting only the relevant facts and putting them in your own words.",
      "Reading into writing-এ একই বিষয়ে তিন-চারটি ছোট লেখা পড়ে সেখান থেকে তথ্য নিয়ে নিজের ভাষায় লিখতে হয়।",
      "লেখা থেকে হুবহু বাক্য কপি করবেন না — নিজের ভাষায় লিখুন।",
      passage=("Text 1 (a blog): Our town's new bike lanes opened in May. I now cycle to work in 15 minutes instead of 40 by car.\n\n"
               "Text 2 (a news report): Since the lanes opened, accidents involving cyclists have fallen by a third.\n\n"
               "Text 3 (a letter): Some shop owners say fewer parking spaces mean fewer customers driving into town."),
      passage_title="Three texts about bike lanes",
      practice=[
          C("Which text gives a disadvantage?", "Text 3", "Text 1", "Text 2", qt="rd_detail"),
          C("By how much have cyclist accidents fallen?", "by a third", "by half", "by 15%", qt="rd_detail"),
          C("Which fact supports 'bike lanes save time'?", "15 minutes instead of 40", "fewer parking spaces", "opened in May", qt="rd_infer"),
          T("Rewrite in your own words: 'accidents … have fallen by a third'.", "There are about 33% fewer accidents.", qt="wr_style",
            accept=["Accidents have dropped by about a third.", "There are a third fewer accidents.", "Accidents went down by a third."]),
      ],
      test=[
          C("When did the lanes open?", "in May", "in June", "last year", qt="rd_detail"),
          C("Who worries about the lanes?", "some shop owners", "cyclists", "the news reporter", qt="rd_detail"),
          C("Which text is personal experience?", "Text 1", "Text 2", "Text 3", qt="rd_infer"),
          O("Use the three texts: write 3 sentences giving one advantage, one statistic and one concern, in your own words.", min=30, qt="wr_free"),
          C("In reading-into-writing, you should…", "use the information in your own words", "copy whole sentences", "ignore the texts", qt="wr_style"),
      ]),
    # ------------------------------------------------------------------ WRITING (ISE)
    X(E, "writing", 1, "medium", "ISE Writing: emails and letters", "ISE রাইটিং: ইমেইল ও চিঠি",
      "Write a clear email or letter for a purpose and a reader.",
      "ISE writing tasks include emails and letters: to a friend, to a company or to a school. Decide who will read it, "
      "what you want to achieve, and the right tone. Use paragraphs: why you are writing, the details, and what you want next.",
      "ISE-তে ইমেইল ও চিঠি: বন্ধু, প্রতিষ্ঠান বা স্কুলকে। কে পড়বে, কী চান, কোন সুর — ঠিক করে অনুচ্ছেদে লিখুন।",
      "আনুষ্ঠানিক চিঠিতে নাম না জানলে 'Dear Sir or Madam' আর শেষে 'Yours faithfully'।",
      ["Dear Sir or Madam, I am writing to complain about…", "I would be grateful if you could…", "Yours faithfully,"],
      practice=[
          C("Formal letter, name unknown — which ending?", "Yours faithfully,", "Love,", "See you,", qt="wr_style"),
          T("Make it formal: 'Can you send me the info?'", "Could you please send me the information?", qt="wr_style",
            accept=["I would be grateful if you could send me the information.", "Could you send me the information, please?"]),
          C("Best first line for a complaint:", "I am writing to complain about the service I received.", "Hi! Bad service!", "Yesterday was fun.", qt="wr_style"),
          O("Write a formal email (80+ words) to a sports centre asking about classes for children: times, prices and what to bring.", min=80, qt="wr_free"),
      ],
      test=[
          T("Fix: 'I am writing for complain.'", "I am writing to complain.", qt="wr_mechanics"),
          C("In an informal email to a friend, which is best?", "Hi Rina, Guess what happened yesterday!", "Dear Madam,", "To whom it may concern,", qt="wr_style"),
          O("Write an informal email (80+ words) to a friend about a new hobby you've started.", min=80, qt="wr_free"),
          O("Write a formal letter (80+ words) to your town council suggesting more street lights in your area.", min=80, qt="wr_free"),
          C("'I would be grateful if you could…' is…", "a polite request", "a complaint", "a goodbye", qt="wr_style"),
      ]),
    X(E, "writing", 2, "medium", "ISE Writing: articles, reviews and reports", "ISE রাইটিং: প্রবন্ধ, রিভিউ ও রিপোর্ট",
      "Write an article, review or report with a clear structure.",
      "Extended writing in ISE can be an article (catchy title, engaging opening), a review (describe and recommend) or "
      "a report (headings, facts, recommendations). Plan before you write, and make each paragraph do one job.",
      "ISE-এর বড় লেখা হতে পারে প্রবন্ধ (আকর্ষণীয় শিরোনাম), রিভিউ (বর্ণনা ও সুপারিশ) বা রিপোর্ট (শিরোনাম, তথ্য, সুপারিশ)।",
      "লেখার আগে ৩ মিনিট পরিকল্পনা: প্রতিটি অনুচ্ছেদে কী থাকবে লিখে নিন।",
      practice=[
          C("Which is the best article title?", "Five Reasons to Love Your Local Library", "Library", "A text about a library", qt="wr_style"),
          C("Which text type uses headings?", "a report", "an article", "a story", qt="wr_style"),
          O("Write an engaging opening paragraph (50+ words) for an article: 'Why every family should eat dinner together'.", min=50, qt="wr_free"),
          O("Write a short review (80+ words) of a place to eat in your area.", min=80, qt="wr_free"),
      ],
      test=[
          C("A review usually ends with…", "a recommendation", "a question", "a list of headings", qt="wr_style"),
          T("Fix: 'This film is very interested.'", "This film is very interesting.", qt="wr_mechanics"),
          O("Write a report (100+ words) for your school on how students travel to school, with a recommendation.", min=100, qt="wr_free"),
          O("Write an article (100+ words): 'The best day of my year'.", min=100, qt="wr_free"),
          C("Before writing, you should…", "plan what each paragraph will say", "start immediately", "count the words first", qt="wr_style"),
      ]),
]
