"""Cambridge C1 Advanced and C2 Proficiency: our own practice in the style of each paper."""

from ._x import C, O, S, T, X

E = "cambridge"

LESSONS = [
    # ------------------------------------------------------------------ READING (Reading and Use of English)
    X(E, "reading", 1, "advanced", "Cambridge Use of English: word formation and transformations", "কেমব্রিজ Use of English: word formation ও transformation",
      "Change word forms to fit a gap, and rewrite sentences with a key word.",
      "Word formation: change the word in capitals so it fits the gap (ACCEPT → unacceptable). Check part of speech, "
      "negative prefixes and plurals. Key word transformation: rewrite a sentence using a given word, without changing it, "
      "in three to six words — these test phrasal verbs, passives, reported speech and fixed expressions.",
      "Word formation: বড় হাতের শব্দটির রূপ বদলে শূন্যস্থানে বসান (ACCEPT → unacceptable)। Key word transformation: দেওয়া শব্দটি না বদলে ৩–৬ শব্দে বাক্য নতুন করে লিখুন।",
      "নেতিবাচক উপসর্গ (un-, in-, im-, dis-, ir-) আর বহুবচন — এখানেই বেশিরভাগ নম্বর হারায়।",
      ["It is unacceptable to arrive late.", "The decision was taken by the committee.", "She succeeded in passing the exam."],
      practice=[
          T("Word formation: 'The noise was completely ____.' (BEAR)", "unbearable", qt="rd_vocab"),
          T("Word formation: 'There has been a sharp ____ in prices.' (RISE) — careful!", "rise", qt="rd_vocab", why="rise নিজেই বিশেষ্য।"),
          T("Transform with SUCCEEDED (3–6 words): 'She managed to pass the exam.' → 'She ____ the exam.'", "succeeded in passing",
            qt="gr_clause"),
          T("Word formation: 'His ____ to help surprised everyone.' (WILLING)", "willingness", qt="rd_vocab"),
      ],
      test=[
          T("Word formation: 'The results were ____ (not reliable).' (RELY)", "unreliable", qt="rd_vocab"),
          T("Transform with LOOKING (3–6 words): 'I'm excited about the trip.' → 'I'm really ____ the trip.'", "looking forward to",
            qt="gr_clause"),
          T("Word formation: 'Her ____ was obvious from her smile.' (HAPPY)", "happiness", qt="rd_vocab"),
          T("Transform with WAS (3–6 words): 'They cancelled the match.' → 'The match ____.'", "was cancelled", qt="gr_passive",
            accept=["was canceled"]),
          T("Word formation: 'It's ____ to drive without a licence.' (LEGAL)", "illegal", qt="rd_vocab"),
      ]),
    X(E, "reading", 2, "advanced", "Cambridge Reading: gapped text and multiple matching", "কেমব্রিজ রিডিং: gapped text ও multiple matching",
      "Put missing paragraphs back in a text and match ideas to different writers.",
      "Gapped text: paragraphs have been removed and you put them back. Look for links on both sides of each gap — "
      "pronouns, time words, repeated ideas. Multiple matching: several short texts (for example, four reviewers) and "
      "questions like 'Which writer…?'. Underline the key idea in each question and search for the same idea in other words.",
      "Gapped text: বাদ দেওয়া অনুচ্ছেদ ফিরিয়ে বসান — ফাঁকের দুই পাশের সংযোগ দেখুন। Multiple matching: কোন লেখক কী বলেছেন, তা মেলান।",
      "শব্দ নয়, ভাব মেলান — প্রশ্নের শব্দ লেখায় অন্যভাবে থাকবে।",
      passage=("A — Nadia: I expected the book to be heavy going, but the writing is so clear that I finished it in two days.\n\n"
               "B — Omar: The research is impressive, yet the author never really explains why any of it matters to ordinary readers.\n\n"
               "C — Priya: I disagreed with almost every conclusion, but I've recommended it to friends because it made me think.\n\n"
               "D — Leo: Beautifully designed, with photographs on every page; I only wish it were half the price."),
      passage_title="Four readers review a science book",
      practice=[
          C("Which reader was surprised by how easy the book was to read?", "A", "B", "C", "D", qt="rd_infer"),
          C("Which reader thinks the book is too expensive?", "D", "A", "B", "C", qt="rd_detail"),
          C("Which reader recommends the book despite disagreeing with it?", "C", "B", "A", "D", qt="rd_infer"),
          C("Which reader says the book lacks relevance for the public?", "B", "C", "A", "D", qt="rd_infer"),
      ],
      test=[
          C("'Heavy going' means…", "difficult to read", "very heavy", "exciting", qt="rd_vocab"),
          C("Which reader comments on the book's appearance?", "D", "B", "A", "C", qt="rd_detail"),
          C("Which reader's opinion is entirely positive about the writing style?", "A", "B", "C", "D", qt="rd_infer"),
          C("In a gapped text, the best clue is…", "links to the sentences before and after the gap", "the longest paragraph", "the first word only", qt="rd_infer"),
          C("Omar's attitude is…", "mixed", "fully positive", "angry", qt="rd_infer"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "advanced", "Cambridge Writing: the essay (Part 1)", "কেমব্রিজ রাইটিং: রচনা (পার্ট ১)",
      "Write a formal essay that discusses two points from the notes and gives your view.",
      "Part 1 is compulsory: an essay (C1: 220–260 words) based on class notes with three points; you discuss two of them, "
      "say which is more important and give reasons. Use a formal style, a clear introduction, one paragraph per point "
      "and a conclusion that answers the question. Show range: 'Not only… but also…', 'It could be argued that…'.",
      "পার্ট ১ বাধ্যতামূলক: ক্লাস নোটের তিনটি পয়েন্টের দুটি নিয়ে রচনা (C1: ২২০–২৬০ শব্দ), কোনটি বেশি গুরুত্বপূর্ণ তা কারণসহ বলুন।",
      "আনুষ্ঠানিক রীতি: contraction (don't, it's) এড়িয়ে চলুন।",
      ["It could be argued that public transport is the most effective solution.", "Not only does it reduce traffic, but it also lowers pollution.",
       "On balance, I believe that education has the greatest impact."],
      practice=[
          C("Which sentence is most formal?", "It could be argued that the benefits are limited.", "Well, the benefits aren't great.", "Benefits? Not many!", qt="wr_style"),
          T("Make it formal: 'It's a really big problem.'", "It is a serious problem.", qt="wr_style",
            accept=["It is a significant problem.", "It is a major problem.", "It is a very serious problem."]),
          T("Complete the inversion: 'Not only ____ cheaper, but it is also faster.' (the train is)", "is the train", qt="gr_clause"),
          O("Write an introduction (50+ words): 'Which is more effective in reducing city traffic: better public transport or higher parking charges?'", min=50, qt="wr_free"),
      ],
      test=[
          C("How many of the three points must you discuss?", "two", "one", "all three", qt="wr_style"),
          C("Which is the best concluding phrase?", "On balance, …", "Firstly, …", "For instance, …", qt="wr_linking"),
          T("Fix: 'Peoples should to recycle more.'", "People should recycle more.", qt="wr_mechanics"),
          O("Write one body paragraph (80+ words) arguing that green spaces improve city life.", min=80, qt="wr_free"),
          O("Write a full essay (220+ words): 'Which two factors most help young people find good jobs: work experience, university degrees or personal contacts?'",
            min=220, qt="wr_free"),
      ]),
    X(E, "writing", 2, "advanced", "Cambridge Writing: report, review, proposal and letter (Part 2)", "কেমব্রিজ রাইটিং: রিপোর্ট, রিভিউ, প্রস্তাব ও চিঠি (পার্ট ২)",
      "Choose a task type and use its layout and tone correctly.",
      "In Part 2 you choose one task: a report or proposal (headings, neutral or formal, recommendations), a review "
      "(engaging, with a recommendation at the end) or a letter or email (tone depends on the reader). Match the "
      "layout to the type and write for the named reader.",
      "পার্ট ২-এ একটি বেছে নিন: রিপোর্ট বা প্রস্তাব (শিরোনামসহ, সুপারিশ), রিভিউ (আকর্ষণীয়, শেষে সুপারিশ), চিঠি বা ইমেইল (পাঠক অনুযায়ী ভাষা)।",
      "রিপোর্টে শিরোনাম দিন: Introduction, Findings, Recommendations।",
      ["Introduction: The aim of this report is to evaluate the college canteen.", "I would strongly recommend this film to anyone who…",
       "I am writing to propose a new reading club."],
      practice=[
          C("Which task uses headings?", "a report", "a review", "an informal email", qt="wr_style"),
          C("How does a review usually end?", "with a recommendation", "with a question", "with headings", qt="wr_style"),
          C("Best opening for a proposal:", "The purpose of this proposal is to suggest…", "Hi guys!", "Once upon a time…", qt="wr_style"),
          O("Write the 'Recommendations' section of a report (50+ words) on improving your school library.", min=50, qt="wr_free"),
      ],
      test=[
          C("A review should be…", "engaging, with a clear opinion", "a list of facts only", "written as a letter", qt="wr_style"),
          T("Make it suitable for a report: 'Loads of students hate the canteen food.'", "Many students are dissatisfied with the canteen food.",
            qt="wr_style", accept=["A large number of students are dissatisfied with the canteen food.", "Many students dislike the canteen food."]),
          O("Write a short review (100+ words) of a book, film or app you know well, ending with a recommendation.", min=100, qt="wr_free"),
          O("Write a proposal introduction and one section (100+ words): a community garden for your area.", min=100, qt="wr_free"),
          C("In a letter to a manager, the tone should be…", "formal and polite", "very casual", "angry", qt="wr_style"),
      ]),
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "advanced", "Cambridge Listening: sentence completion", "কেমব্রিজ লিসেনিং: sentence completion",
      "Complete sentences with the exact words you hear in a talk.",
      "You read sentences about a talk and fill each gap with a word or short phrase you hear. The words you write are "
      "the words in the recording, but the sentences on the page use different words around them. Spelling must be correct.",
      "বক্তৃতা শুনে বাক্যের শূন্যস্থানে ঠিক যে শব্দ শুনেছেন তা লিখুন; পৃষ্ঠার বাক্যটি অন্য শব্দে লেখা থাকে। বানান সঠিক হতে হবে।",
      "আগে বাক্যগুলো পড়ে নিন — কোথায় বিশেষ্য, কোথায় সংখ্যা লাগবে, অনুমান করুন।",
      passage=("I've been a wildlife photographer for twelve years, but my career actually began in a laboratory. I studied chemistry, "
               "and it was a summer job counting birds on an island that changed everything. What surprised me most was how patient you "
               "need to be: once I waited nine hours for an otter to appear. People think the camera matters most, but honestly, "
               "a good pair of boots is more important. My advice to beginners? Start in your own garden or local park."),
      passage_title="A wildlife photographer's talk",
      practice=[
          T("She has been a wildlife photographer for ____ years. (number)", "12", qt="lis_number", accept=["twelve"]),
          T("She originally studied ____.", "chemistry", qt="lis_detail"),
          T("A summer job counting ____ changed her career.", "birds", qt="lis_detail"),
          T("She once waited nine hours for an ____.", "otter", qt="lis_detail"),
      ],
      test=[
          T("She says that a good pair of ____ matters more than the camera.", "boots", qt="lis_detail"),
          C("What surprised her most about the job?", "the patience needed", "the cost of cameras", "the travel", qt="lis_detail"),
          C("Where does she suggest beginners start?", "in their garden or local park", "on an island", "in a laboratory", qt="lis_detail"),
          C("Her attitude to expensive cameras is…", "they matter less than people think", "they are essential", "she has never used one", qt="lis_attitude"),
          C("Where did her career begin?", "in a laboratory", "in a park", "at a newspaper", qt="lis_detail"),
      ]),
    X(E, "listening", 2, "advanced", "Cambridge Listening: short extracts and attitude", "কেমব্রিজ লিসেনিং: ছোট অংশ ও মনোভাব",
      "Understand opinion, attitude and agreement in short conversations.",
      "Many questions ask how a speaker feels, what they agree on, or why they mention something. Listen for tone and for "
      "words that change meaning: 'I suppose…', 'To be fair…', 'Not that I mind, but…'. The right answer often paraphrases "
      "the speaker's view; options that repeat the exact words are often traps.",
      "অনেক প্রশ্ন বক্তার অনুভূতি, সম্মতি বা উদ্দেশ্য নিয়ে। 'I suppose', 'To be fair' — এমন শব্দে অর্থ বদলায়। হুবহু শব্দ থাকা উত্তর প্রায়ই ফাঁদ।",
      "দুজন কথা বললে শেষে কে কী মেনে নিল, তা খেয়াল করুন।",
      practice=[
          C("Listen. How does the man feel about the new office?", "He has mixed feelings.", "He loves it.", "He is angry.",
            say="Man: The new office is bright, I'll give it that. But it takes me an hour longer to get there.", qt="lis_attitude"),
          C("Listen. What do they agree on?", "The film was too long.", "The acting was poor.", "The music was excellent.",
            say="Woman: The acting was superb. Man: Was it? Well, at least we agree it could have been an hour shorter.", qt="lis_attitude"),
          C("Listen. Why does the woman mention her grandmother?", "to explain where she learned to cook", "to complain", "to change the subject",
            say="I learned most of what I know about cooking from my grandmother — she never used a recipe.", qt="lis_gist"),
          C("Listen. What is the speaker's attitude?", "reluctantly accepting", "very enthusiastic", "completely against",
            say="I suppose we'll have to cancel the trip. Not ideal, but there's no other option.", qt="lis_attitude"),
      ],
      test=[
          C("Listen. How does the woman feel?", "relieved", "disappointed", "confused",
            say="Thank goodness the results came back fine. I'd been worrying all week.", qt="lis_attitude"),
          C("Listen. What does the man suggest?", "postponing the decision", "accepting the offer now", "refusing immediately",
            say="I wouldn't rush into it. Why not sleep on it and decide tomorrow?", qt="lis_gist"),
          C("Listen. What is the speaker's view of social media?", "useful but overused", "completely harmful", "entirely positive",
            say="To be fair, it keeps me in touch with family abroad. I just wish people didn't spend every spare minute on it.", qt="lis_attitude"),
          C("Listen. Do they agree?", "No, they disagree.", "Yes, completely.", "They don't say.",
            say="Man: That's the best restaurant in town. Woman: Really? I found it overpriced and noisy.", qt="lis_attitude"),
          C("'Sleep on it' means…", "think about it overnight", "go to bed early", "forget it", qt="lis_detail"),
      ]),
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "advanced", "Cambridge Speaking: the long turn", "কেমব্রিজ স্পিকিং: long turn",
      "Compare two pictures for about a minute and answer the question about them.",
      "In Part 2 you get three pictures, choose two and compare them for about one minute while answering two questions "
      "printed above them. Don't just describe — compare and speculate: 'Whereas in this picture…', 'They might be feeling…', "
      "'It seems as though…'. Then you give a short reply about your partner's pictures.",
      "পার্ট ২-এ তিনটি ছবির দুটি বেছে প্রায় এক মিনিট তুলনা করুন এবং ওপরের প্রশ্নের উত্তর দিন। শুধু বর্ণনা নয় — তুলনা ও অনুমান।",
      "'Whereas', 'while', 'both … but' দিয়ে তুলনা করুন।",
      practice=[
          S("Whereas the people in this picture seem relaxed, the others look quite stressed."),
          S("It seems as though they've been working on this for hours."),
          O("Compare two situations: people learning in a classroom and people learning online at home. Why might they choose each way, and how might they feel?",
            mode="speak", min=60, qt="spk_fluency"),
          C("In the long turn, you should mainly…", "compare and speculate", "describe every detail", "tell a story", qt="spk_fluency"),
      ],
      test=[
          O("Compare: a family cooking together at home, and friends eating at a busy restaurant. Why might people choose each, and what might they enjoy?",
            mode="speak", min=60, qt="spk_fluency"),
          S("They might be celebrating something special."),
          O("Compare: someone running alone in a park, and a team playing football. What are the benefits of each kind of exercise?",
            mode="speak", min=60, qt="spk_fluency"),
          C("Which phrase speculates?", "They might be feeling nervous.", "They are wearing blue.", "There are two people.", qt="spk_fluency"),
          S("Both pictures show people working together, but in very different settings."),
      ]),
    X(E, "speaking", 2, "advanced", "Cambridge Speaking: collaborative task and discussion", "কেমব্রিজ স্পিকিং: যৌথ কাজ ও আলোচনা",
      "Discuss options with a partner, reach a decision and answer follow-up questions.",
      "In Part 3 you and your partner discuss a question with several prompts for about two minutes, then make a decision. "
      "Take turns, invite your partner's view ('What do you think?'), agree and disagree politely and move towards a "
      "decision. Part 4 is a discussion with the examiner on related, more abstract questions.",
      "পার্ট ৩-এ সঙ্গীর সাথে কয়েকটি বিকল্প নিয়ে আলোচনা করে সিদ্ধান্তে আসুন। পালা করে বলুন, সঙ্গীর মত জানতে চান, ভদ্রভাবে একমত বা দ্বিমত করুন।",
      "নিজে একা বেশি বলবেন না — আলোচনার দক্ষতাতেও নম্বর আছে।",
      practice=[
          S("That's a good point, but have you considered the cost?"),
          S("What do you think about this option?"),
          S("Shall we go for the library, then?"),
          O("Discuss: how could a town encourage more people to use bicycles? Consider safe lanes, bike sharing, and school programmes. Which would work best?",
            mode="speak", min=60, qt="spk_fluency"),
      ],
      test=[
          S("I see what you mean, although I'm not entirely convinced."),
          O("Part 4: Do you think people today have less free time than in the past? Why?", mode="speak", min=40, qt="spk_fluency"),
          O("Part 4: Should governments pay for public sports facilities? Explain.", mode="speak", min=40, qt="spk_fluency"),
          C("Which is a polite way to disagree?", "I see your point, but I think…", "You're wrong.", "No.", qt="spk_polite"),
          C("At the end of Part 3, you should…", "reach a decision together", "stop speaking", "describe a picture", qt="spk_fluency"),
      ]),
]
