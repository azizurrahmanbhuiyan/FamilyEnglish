"""TOEFL iBT (format from 21 January 2026): our own practice in the style of each task type."""

from ._x import C, O, S, T, X

E = "toefl"

LESSONS = [
    # ------------------------------------------------------------------ READING
    X(E, "reading", 1, "medium", "TOEFL Reading: Complete the Words and Read in Daily Life", "টোফেল রিডিং: Complete the Words ও Read in Daily Life",
      "Finish half-written words in a paragraph and understand notices, emails and posts.",
      "Complete the Words: a short academic paragraph has words with their second half missing ('Plan__ need wat__'). "
      "Use grammar and meaning to finish each one. Read in Daily Life: short real-world texts such as notices, emails, "
      "menus or social media posts, with questions about details and purpose. The Reading section is adaptive, so the "
      "second part gets easier or harder depending on how you do.",
      "Complete the Words: অনুচ্ছেদে শব্দের দ্বিতীয় অর্ধেক নেই — ব্যাকরণ ও অর্থ দিয়ে পূরণ করুন। Read in Daily Life: নোটিশ, ইমেইল, পোস্ট পড়ে প্রশ্নের উত্তর।",
      "বানান ঠিক না হলে উত্তর ভুল ধরা হয় — সাধারণ শব্দের বানান অভ্যাস করুন।",
      passage=("NOTICE — Science Building\nFrom Monday 3 March, the main entrance will be closed for repairs. Please use the side door "
               "next to the car park. The lifts will work as usual. The café on the ground floor will open one hour later, at 9 a.m., "
               "until the repairs are finished. We are sorry for any trouble."),
      passage_title="A notice",
      practice=[
          T("Complete the word: 'Plants ne__ sunlight to grow.' (type the whole word)", "need", qt="wr_spelling"),
          T("Complete the word: 'The river flo__ into the sea.' (type the whole word)", "flows", qt="wr_spelling", why="The river → flows।"),
          C("Where should people enter the building?", "by the side door", "by the main entrance", "through the café", qt="rd_detail"),
          C("What is the main purpose of the notice?", "to explain changes during repairs", "to advertise the café", "to close the lifts", qt="rd_gist"),
      ],
      test=[
          T("Complete the word: 'Scientists stu__ how animals behave.' (type the whole word)", "study", qt="wr_spelling"),
          T("Complete the word: 'The experiment was succ__.' (type the whole word)", "successful", qt="wr_spelling"),
          C("What time will the café open during the repairs?", "9 a.m.", "8 a.m.", "10 a.m.", qt="rd_detail"),
          C("Will the lifts be working?", "Yes, as usual.", "No, they are closed.", "Only in the afternoon.", qt="rd_detail"),
          C("In the notice, 'trouble' means…", "problems or difficulty", "noise", "danger", qt="rd_vocab"),
      ]),
    X(E, "reading", 2, "advanced", "TOEFL Reading: Read an Academic Passage", "টোফেল রিডিং: Read an Academic Passage",
      "Read a short academic text and answer main idea, detail, vocabulary and inference questions.",
      "Academic passages are shorter than in the old TOEFL. Questions ask about the main idea, facts, the meaning of a "
      "word in context, why the writer mentions something, and what you can infer. Read the first sentence of each "
      "paragraph first, then go back to find the exact lines for each question.",
      "আগের চেয়ে ছোট একাডেমিক লেখা। প্রশ্ন: মূল ভাব, তথ্য, প্রসঙ্গে শব্দের অর্থ, লেখক কেন কিছু উল্লেখ করেছেন, আর অনুমান।",
      "inference প্রশ্নে লেখার বাইরে যাবেন না — যা লেখা থেকে নিশ্চিতভাবে বোঝা যায়, সেটাই উত্তর।",
      passage=("Mangrove forests grow along tropical coasts, where their roots stand in salty water. These roots slow down waves "
               "and trap mud, so the coastline is protected from storms. Mangroves also store large amounts of carbon in their soil, "
               "which helps to limit climate change. For these reasons, several countries now pay coastal communities to protect "
               "and replant mangroves rather than cut them down for timber or fish farms."),
      passage_title="Mangroves",
      practice=[
          C("What is the passage mainly about?", "why mangroves are valuable", "how to build fish farms", "the history of timber", qt="rd_gist"),
          C("How do mangrove roots protect the coast?", "They slow waves and trap mud.", "They make the water less salty.", "They grow very tall.", qt="rd_detail"),
          C("The word 'trap' is closest in meaning to…", "catch and hold", "push away", "dry", qt="rd_vocab"),
          C("Why does the writer mention carbon?", "to give another benefit of mangroves", "to criticise fish farms", "to describe the roots", qt="rd_infer"),
      ],
      test=[
          C("What can be inferred about cutting mangroves?", "It was common before protection programmes.", "It is now illegal everywhere.", "It helps the coast.", qt="rd_infer"),
          C("Where do mangroves grow?", "along tropical coasts", "in cold mountains", "in deserts", qt="rd_detail"),
          C("The word 'limit' is closest in meaning to…", "reduce", "increase", "explain", qt="rd_vocab"),
          C("Who do some countries pay?", "coastal communities", "timber companies", "scientists only", qt="rd_detail"),
          C("Which is the best title?", "Coastal Forests That Protect Us", "How to Farm Fish", "Storms in History", qt="rd_gist"),
      ]),
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "medium", "TOEFL Listening: Choose a Response and Conversations", "টোফেল লিসেনিং: Choose a Response ও Conversation",
      "Hear one sentence and choose the best reply; follow a short conversation.",
      "Listen and Choose a Response: you hear one sentence (it is not shown on screen) and choose the most natural reply "
      "from four options. Think about the speaker's purpose: a request, an offer, a complaint? Listen to a Conversation: a "
      "short everyday exchange, often on a campus, with two or three questions.",
      "Listen and Choose a Response: একটি বাক্য শুনে (স্ক্রিনে লেখা থাকে না) সবচেয়ে স্বাভাবিক উত্তর বেছে নিন। বক্তার উদ্দেশ্য বুঝুন: অনুরোধ, প্রস্তাব না অভিযোগ?",
      "একই শব্দ থাকা উত্তর সাধারণত ফাঁদ — অর্থ মিলিয়ে দেখুন।",
      practice=[
          C("Listen. Choose the best response.", "Sure, I'll lend you mine.", "Yes, it's on Tuesday.", "I've never been there.",
            say="I forgot my calculator. Could I borrow yours?", qt="lis_detail", why="অনুরোধ → Sure।"),
          C("Listen. Choose the best response.", "Let's ask the librarian.", "It was really sunny.", "I'll have coffee, please.",
            say="I can't find the book we need anywhere.", qt="lis_detail"),
          C("Listen. Why is the student going to the office?", "to change a class", "to pay for lunch", "to meet a friend",
            say="Woman: Where are you going? Man: To the registration office. My chemistry class clashes with work, so I need to change it.", qt="lis_gist"),
          C("Listen. Choose the best response.", "Thanks, that's kind of you.", "No, I don't have one.", "At three o'clock.",
            say="Do you want me to save you a seat at the lecture?", qt="lis_detail"),
      ],
      test=[
          C("Listen. Choose the best response.", "Oh no — is there another way to get there?", "Yes, I like buses.", "It's my favourite colour.",
            say="The bus to campus isn't running today.", qt="lis_detail"),
          C("Listen. Choose the best response.", "Of course, what's the problem?", "I'm from Chattogram.", "It costs ten dollars.",
            say="Excuse me, do you have a minute to help me?", qt="lis_detail"),
          C("Listen. What does the woman suggest?", "studying together on Thursday", "skipping the exam", "asking for a new book",
            say="Man: I'm worried about the history exam. Woman: Why don't we study together on Thursday evening?", qt="lis_gist"),
          C("Listen. How does the man feel?", "relieved", "angry", "bored",
            say="Phew! The deadline has been moved to next week.", qt="lis_attitude"),
          C("In Listen and Choose a Response, the sentence is…", "only heard, not shown", "shown on screen", "read aloud twice", qt="lis_detail"),
      ]),
    X(E, "listening", 2, "advanced", "TOEFL Listening: announcements and academic talks", "টোফেল লিসেনিং: ঘোষণা ও একাডেমিক বক্তৃতা",
      "Understand campus announcements and short lectures.",
      "Listen to an Announcement: a short message from a teacher or the university about events, changes or rules. "
      "Listen to an Academic Talk: a short lecture on a topic such as biology, history or art, with questions about the "
      "main idea, details and why the speaker says something. Take quick notes: key nouns, numbers and examples.",
      "Announcement: শিক্ষক বা বিশ্ববিদ্যালয়ের ছোট ঘোষণা। Academic Talk: ছোট লেকচার। দ্রুত নোট নিন: মূল শব্দ, সংখ্যা, উদাহরণ।",
      "শিক্ষক 'This is important' বা 'Remember that' বললে সেটা প্রায়ই প্রশ্নে আসে।",
      passage=("Good morning, everyone. Before we begin, a quick announcement: the field trip to the botanical garden has moved from "
               "Friday to next Monday because of the weather forecast. Please meet at the main gate at eight thirty. Now, today's topic "
               "is how some plants survive in deserts. Cacti, for example, store water in their thick stems, and their spines are "
               "actually leaves that lose very little water. Remember that many desert plants also open their pores only at night, "
               "when it's cooler, so they lose less water."),
      passage_title="Announcement and lecture",
      practice=[
          C("Listen to the passage. When is the field trip now?", "next Monday", "this Friday", "tomorrow", qt="lis_detail"),
          C("Why was the trip moved?", "because of the weather", "because the garden is closed", "because of exams", qt="lis_detail"),
          C("Where do cacti store water?", "in their stems", "in their spines", "in their roots only", qt="lis_detail"),
          C("What is the lecture mainly about?", "how desert plants save water", "how to plan a field trip", "why cacti are popular", qt="lis_gist"),
      ],
      test=[
          C("What time should students meet?", "8:30", "8:00", "9:30", qt="lis_number"),
          C("According to the talk, cactus spines are…", "a kind of leaf", "a kind of root", "a flower", qt="lis_detail"),
          C("When do many desert plants open their pores?", "at night", "at noon", "in winter only", qt="lis_detail"),
          C("Why does the lecturer say 'Remember that…'?", "to show an important point", "to end the class", "to change the topic", qt="lis_attitude"),
          C("Why is opening pores at night useful?", "They lose less water when it's cooler.", "They get more sunlight.", "Insects sleep at night.", qt="lis_detail"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "medium", "TOEFL Writing: Build a Sentence", "টোফেল রাইটিং: Build a Sentence",
      "Put words and phrases in the right order to make a correct sentence or question.",
      "In Build a Sentence you see a short exchange and must order mixed-up words to complete the reply. Find the verb "
      "first, then the subject. In questions, the helping verb comes before the subject: 'Have you finished…?'. Watch "
      "word order in indirect questions: 'Do you know where the library is?' (not 'where is the library').",
      "এলোমেলো শব্দ সাজিয়ে সঠিক বাক্য বা প্রশ্ন বানাতে হয়। আগে ক্রিয়া খুঁজুন, তারপর কর্তা। প্রশ্নে সাহায্যকারী ক্রিয়া কর্তার আগে।",
      "Indirect question-এ সাধারণ বাক্যের ক্রম: 'Do you know where the library is?' — 'where is' নয়।",
      ["Have you finished the reading?", "Do you know where the library is?", "I was wondering if you could help me."],
      practice=[
          T("Order: finished / have / the / you / reading", "Have you finished the reading?", qt="wr_order", accept=["have you finished the reading"]),
          T("Order: where / do / know / you / the library / is", "Do you know where the library is?", qt="wr_order",
            accept=["do you know where the library is"]),
          T("Order: could / I / you / help / wondering / if / was / me", "I was wondering if you could help me.", qt="wr_order",
            accept=["i was wondering if you could help me"]),
          C("Which is correct?", "Can you tell me when the class starts?", "Can you tell me when does the class start?",
            "Can you tell me when starts the class?", qt="wr_order"),
      ],
      test=[
          T("Order: the / was / cancelled / meeting", "The meeting was cancelled.", qt="wr_order", accept=["the meeting was cancelled"]),
          T("Order: going / are / to / when / you / the lab", "When are you going to the lab?", qt="wr_order", accept=["when are you going to the lab"]),
          T("Order: you / did / the email / send", "Did you send the email?", qt="wr_order", accept=["did you send the email"]),
          C("Which is correct?", "I'm not sure what time it starts.", "I'm not sure what time does it start.", "I'm not sure what time starts it.", qt="wr_order"),
          T("Order: should / we / ask / the professor / maybe", "Maybe we should ask the professor.", qt="wr_order",
            accept=["maybe we should ask the professor"]),
      ]),
    X(E, "writing", 2, "advanced", "TOEFL Writing: email and academic discussion", "টোফেল রাইটিং: ইমেইল ও একাডেমিক আলোচনা",
      "Write a clear email for a real situation and add your view to a class discussion.",
      "Write an Email: a situation (for example, asking a professor for an extension) with points you must cover. Use a "
      "greeting, a clear purpose, polite requests and a closing. Write for an Academic Discussion: a professor asks a "
      "question and two students reply; you add your own opinion with a reason and an example, and you can respond to "
      "the other students' ideas. Aim for about 100 words.",
      "Write an Email: পরিস্থিতি অনুযায়ী ইমেইল — সম্বোধন, উদ্দেশ্য, ভদ্র অনুরোধ, সমাপ্তি। Academic Discussion: অধ্যাপকের প্রশ্নে নিজের মত, কারণ ও উদাহরণ দিয়ে প্রায় ১০০ শব্দ।",
      "'I want…' এর বদলে 'I was wondering if…' বা 'Would it be possible to…' লিখলে ভদ্র শোনায়।",
      ["Dear Professor Ahmed,", "Would it be possible to submit my report on Monday instead?", "I agree with Lina, but I would add that…"],
      practice=[
          C("Which is the most polite request?", "Would it be possible to meet on Thursday?", "Meet me Thursday.", "I want a meeting.", qt="wr_style"),
          C("Which is the best closing for an email to a professor?", "Best regards, Rafi Hasan", "Bye!!", "See ya", qt="wr_style"),
          T("Fix: 'Dear professor, i cant come to class tomorrow.'", "Dear Professor, I can't come to class tomorrow.", qt="wr_mechanics",
            accept=["Dear Professor, I cannot come to class tomorrow."]),
          O("Write an email (60+ words) to your professor: you were ill and missed a test. Explain, apologise, and ask about a make-up test.",
            min=60, qt="wr_free"),
      ],
      test=[
          C("In the Academic Discussion task, you should…", "give your own opinion with reasons", "copy a student's answer", "write only one sentence", qt="wr_style"),
          C("Choose the best linker: 'Lina thinks exams are useful. ____, I believe projects show more.'", "However", "Therefore", "For example", qt="wr_linking"),
          O("Academic Discussion (100+ words): Professor: 'Should universities require all students to take a public speaking course?' Student A: 'Yes, everyone needs to present.' Student B: 'No, it stresses shy students.' Add your view.",
            min=100, qt="wr_free"),
          O("Email (60+ words): write to the library. You returned a book but the system still shows it as late. Explain and ask them to check.",
            min=60, qt="wr_free"),
          T("Fix: 'I am writing for ask about the timetable.'", "I am writing to ask about the timetable.", qt="wr_mechanics"),
      ]),
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "medium", "TOEFL Speaking: Listen and Repeat", "টোফেল স্পিকিং: Listen and Repeat",
      "Repeat short sentences exactly, with natural rhythm.",
      "You hear a sentence of a few seconds, often from a campus guide or tour, and repeat it exactly. Sentences get "
      "longer as you go. Listen in chunks, copy the rhythm and stress, and keep small words (a, the, to, of) — they are "
      "part of the sentence.",
      "কয়েক সেকেন্ডের একটি বাক্য শুনে হুবহু বলতে হয়; বাক্য ক্রমে লম্বা হয়। টুকরো করে মনে রাখুন, ছন্দ ও জোর নকল করুন।",
      "a, the, to, of — এই ছোট শব্দ বাদ দিলে নম্বর কাটে।",
      practice=[
          S("Welcome to the student centre."),
          S("The library is on your left, next to the café."),
          S("Please show your card at the front desk."),
          S("Group study rooms can be booked online up to a week ahead."),
      ],
      test=[
          S("The bookshop opens at nine."),
          S("Lockers are available on the second floor."),
          S("Remember to return your keys before you leave."),
          S("The computer lab is open until ten on weekdays."),
          S("If you have any questions, please ask a member of staff."),
      ]),
    X(E, "speaking", 2, "advanced", "TOEFL Speaking: Take an Interview", "টোফেল স্পিকিং: Take an Interview",
      "Answer interview questions about your life and opinions clearly and quickly.",
      "An interviewer asks a series of questions, starting simple and becoming more opinion-based. There is no "
      "preparation time, so start right away. Answer directly, give one reason and one example, and finish before time "
      "runs out. It's fine to use phrases like 'That's an interesting question' to give yourself a second.",
      "সাক্ষাৎকারে প্রশ্ন সহজ থেকে মতামতের দিকে যায়; প্রস্তুতির সময় নেই। সরাসরি উত্তর, একটি কারণ, একটি উদাহরণ।",
      "চুপ থাকবেন না — 'That's an interesting question' বলে এক সেকেন্ড সময় নিন।",
      practice=[
          O("What do you usually do to relax after a busy day?", mode="speak", min=20, qt="spk_fluency"),
          O("Would you rather study alone or in a group? Why?", mode="speak", min=25, qt="spk_fluency"),
          S("That's an interesting question. I'd say it depends on the subject."),
          O("Some people think students should have part-time jobs. What do you think?", mode="speak", min=30, qt="spk_fluency"),
      ],
      test=[
          O("Tell me about a skill you'd like to learn and why.", mode="speak", min=25, qt="spk_fluency"),
          O("How has technology changed the way people in your country study?", mode="speak", min=30, qt="spk_fluency"),
          O("Should cities spend more money on parks or on roads? Explain.", mode="speak", min=30, qt="spk_fluency"),
          C("How much preparation time do you get in Take an Interview?", "none — answer right away", "one minute", "five minutes", qt="spk_fluency"),
          S("For example, in my city, many students now watch recorded lectures."),
      ]),
]
