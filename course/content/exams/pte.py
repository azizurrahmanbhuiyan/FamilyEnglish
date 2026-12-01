"""PTE Academic: our own practice in the style of each task type."""

from ._x import C, O, S, T, X

E = "pte"

LESSONS = [
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "medium", "PTE Speaking: Read Aloud and Repeat Sentence", "পিটিই স্পিকিং: Read Aloud ও Repeat Sentence",
      "Read a short text smoothly and repeat a sentence exactly.",
      "Read Aloud: you see a text (up to about 60 words) and have a short time to prepare, then read it aloud. Smooth "
      "rhythm and clear sounds matter more than speed. Don't stop to correct yourself — keep going. Repeat Sentence: you "
      "hear a sentence once and say it back word for word. Hold the meaning in chunks ('The library / will close early / on Friday').",
      "Read Aloud-এ লেখা দেখে জোরে পড়তে হয় — থামবেন না, ভুল হলে ঠিক করতে ফিরে যাবেন না। Repeat Sentence-এ একবার শুনে হুবহু বলতে হয়; "
      "বাক্যটি টুকরো টুকরো করে মনে রাখুন।",
      "মাইক্রোফোন ৩ সেকেন্ডের বেশি চুপ থাকলে বন্ধ হয়ে যায় — দেরি না করে শুরু করুন।",
      ["The library will close early on Friday.", "Students should submit their essays online.", "Climate data is collected every hour."],
      practice=[
          S("The library will close early on Friday because of a staff meeting."),
          S("Most of the research was carried out in small coastal villages."),
          S("Please remember to bring your student card to every exam."),
          C("In Read Aloud, what should you do if you make a mistake?", "keep reading without stopping", "start again from the beginning",
            "stop and wait", qt="spk_fluency", why="থামবেন না।"),
      ],
      test=[
          S("The assignment must be submitted before the end of the week."),
          S("Renewable energy is becoming cheaper in many parts of the world."),
          S("Several students asked for more time to finish the project."),
          C("In Repeat Sentence, you hear the sentence…", "once", "twice", "three times", qt="spk_fluency"),
          S("Fresh water is one of the most valuable resources on Earth."),
      ]),
    X(E, "speaking", 2, "advanced", "PTE Speaking: Describe Image, Re-tell Lecture and the new tasks", "পিটিই স্পিকিং: Describe Image, Re-tell Lecture ও নতুন কাজ",
      "Describe a graph or picture, retell a talk, respond to a situation and summarise a discussion.",
      "Describe Image: about 40 seconds on a chart, map or picture. Say what it shows, the biggest feature, two details and "
      "a conclusion. Re-tell Lecture: take notes on the key words, then retell in about 40 seconds. Since August 2025 there "
      "are two more tasks: Respond to a Situation (read or hear a situation and reply naturally, as you would in real life) "
      "and Summarize Group Discussion (hear three people discuss, then summarise everyone's views).",
      "Describe Image: প্রায় ৪০ সেকেন্ড — কী দেখাচ্ছে, সবচেয়ে বড় তথ্য, দুটি বিস্তারিত, উপসংহার। Re-tell Lecture: মূল শব্দ নোট করে বলুন। "
      "নতুন দুটি কাজ: Respond to a Situation (বাস্তবের মতো উত্তর) ও Summarize Group Discussion (তিনজনের মত সংক্ষেপে)।",
      "একটি সহজ কাঠামো মুখস্থ রাখুন: 'This chart shows… The highest… In contrast… Overall…'.",
      ["This bar chart shows the number of visitors to three parks.", "The highest figure was in June, at about 8,000.",
       "Overall, visits rose in summer and fell in winter."],
      practice=[
          S("This bar chart shows how many people used public transport in four cities."),
          O("Describe Image: a line graph shows mobile phone use in Bangladesh rising from 20% in 2010 to 95% in 2025. Speak for about 40 seconds.",
            mode="speak", min=40, qt="spk_fluency"),
          O("Respond to a Situation: Your classmate missed today's lecture and asks you what happened. Reply as you would in real life.",
            mode="speak", min=30, qt="spk_polite"),
          C("Which sentence is the best start for Re-tell Lecture?", "The lecture was about how cities can reduce heat.",
            "I didn't understand.", "Lecture.", qt="spk_fluency"),
      ],
      test=[
          O("Re-tell Lecture: A lecturer explains that rooftop gardens keep buildings cooler, give families fresh vegetables, and need a waterproof layer to stop leaks. Retell the lecture in about 40 seconds.",
            mode="speak", min=35, qt="spk_fluency"),
          S("Overall, the figures show a steady increase over the period."),
          O("Summarize Group Discussion: Three students talk about school uniforms. Amir likes them because they save money. Lina thinks they stop children expressing themselves. Sara suggests uniforms with some free choice. Summarise all three views.",
            mode="speak", min=45, qt="spk_fluency"),
          O("Respond to a Situation: Your neighbour's music is too loud late at night. Speak to them politely.", mode="speak", min=25, qt="spk_polite"),
          C("Since August 2025, PTE Academic has…", "two new speaking question types", "no speaking section", "a paper-based test", qt="spk_fluency"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "medium", "PTE Writing: Summarize Written Text", "পিটিই রাইটিং: Summarize Written Text",
      "Summarise a passage in one sentence of 5–75 words.",
      "You read a passage of up to about 300 words and write ONE sentence (5–75 words) in 10 minutes. Find the main idea "
      "and two supporting points, then join them with linkers: 'Although…, …, and…'. Use correct grammar and end with "
      "exactly one full stop.",
      "প্রায় ৩০০ শব্দের লেখা পড়ে ১০ মিনিটে একটি মাত্র বাক্যে (৫–৭৫ শব্দ) সারাংশ। মূল ভাব + দুটি সহায়ক তথ্য, linker দিয়ে জোড়া লাগান।",
      "দুটি full stop দিলে দুই বাক্য হয়ে যায় — নম্বর শূন্য হতে পারে। একটি বাক্যই লিখুন।",
      passage=("Many cities are planting trees along streets to reduce heat. Trees give shade and release water vapour, which can lower "
               "the temperature of a street by several degrees. They also absorb some air pollution and make streets more pleasant for "
               "walking. However, trees need space, water and care, and choosing the wrong species can damage pavements and pipes. "
               "Planners therefore work with scientists to choose trees that suit local conditions."),
      passage_title="Cooling cities with trees",
      practice=[
          C("Which is the best one-sentence summary?",
            "Street trees cool cities and reduce pollution, but they need careful planning so that the right species are chosen.",
            "Trees are green.", "Cities are hot. Trees help. Planners work with scientists.", qt="wr_style",
            why="একটি বাক্য, মূল ভাব + শর্ত।"),
          C("How many sentences must you write?", "one", "two", "as many as you like", qt="wr_style"),
          T("Join: 'Trees cool streets. They need water.' Use 'although'.", "Although trees cool streets, they need water.",
            qt="wr_linking", accept=["Trees cool streets, although they need water."]),
          O("Write your own one-sentence summary of the passage (20–50 words).", min=20, qt="wr_free"),
      ],
      test=[
          C("What is the word range for Summarize Written Text?", "5–75 words", "200–300 words", "50–70 words", qt="wr_style"),
          C("Which linker shows contrast?", "while", "and", "because", qt="wr_linking"),
          T("Fix: 'trees cool the city they need care.' Make one correct sentence with 'but'.", "Trees cool the city, but they need care.",
            qt="wr_mechanics", accept=["Trees cool the city but they need care."]),
          O("Summarise in ONE sentence: 'Online classes let students learn from anywhere and save travel time. However, many students find it hard to stay focused at home, and those with slow internet can miss parts of lessons.'",
            min=15, qt="wr_free"),
          C("Your summary should mainly include…", "the main idea and key supporting points", "small examples only", "your opinion", qt="wr_style"),
      ]),
    X(E, "writing", 2, "advanced", "PTE Writing: Write Essay", "পিটিই রাইটিং: Write Essay",
      "Write a 200–300 word argumentative essay in 20 minutes.",
      "You get a prompt and 20 minutes to write 200–300 words. Stay inside the word range — too short or too long loses "
      "marks. Use four short paragraphs: introduction with your position, two body paragraphs, conclusion. Vary your "
      "vocabulary and sentence types, and check spelling (the test uses one spelling system consistently).",
      "২০ মিনিটে ২০০–৩০০ শব্দের রচনা। শব্দসীমার বাইরে গেলে নম্বর কাটে। চার অনুচ্ছেদ: ভূমিকা, দুটি মূল অনুচ্ছেদ, উপসংহার।",
      "British বা American — একটি বানান রীতি মেনে চলুন (colour/color মিশাবেন না)।",
      ["There is no doubt that technology has changed how we learn.", "Firstly, online resources are available at any time.",
       "In conclusion, the benefits outweigh the drawbacks."],
      practice=[
          C("What is the word range for Write Essay?", "200–300", "100–150", "350–400", qt="wr_style"),
          C("Choose the best topic sentence for a body paragraph.", "Firstly, public transport reduces traffic in busy cities.",
            "Buses.", "I like trains very much and I took one yesterday.", qt="wr_style"),
          T("Correct the spelling mix: 'The colour of the center is grey.' (British)", "The colour of the centre is grey.", qt="wr_spelling"),
          O("Write an introduction (2–3 sentences): 'Should university education be free for everyone?'", min=35, qt="wr_free"),
      ],
      test=[
          C("Which conclusion phrase is best?", "In conclusion, …", "Firstly, …", "For example, …", qt="wr_linking"),
          C("Choose the best linker: 'Cars are convenient; ____, they pollute the air.'", "however", "therefore", "for instance", qt="wr_linking"),
          T("Fix: 'Peoples has different opinion.'", "People have different opinions.", qt="wr_mechanics"),
          O("Write a body paragraph (70+ words): 'Advertising aimed at children should be banned. Discuss.'", min=70, qt="wr_free"),
          O("Write a full essay (200–300 words): 'Some people say that working from home is better than working in an office. Do you agree?'",
            min=200, qt="wr_free"),
      ]),
    # ------------------------------------------------------------------ READING
    X(E, "reading", 1, "medium", "PTE Reading: fill in the blanks", "পিটিই রিডিং: শূন্যস্থান পূরণ",
      "Choose words that fit the grammar and the meaning of a text.",
      "In Reading & Writing: Fill in the Blanks you choose from drop-down lists; in Reading: Fill in the Blanks you drag "
      "words from a box. For each gap check two things: grammar (noun? verb? which form?) and collocation (which word "
      "naturally goes with the words around it — 'make a decision', 'heavy rain').",
      "প্রতিটি শূন্যস্থানে দুটি জিনিস দেখুন: ব্যাকরণ (বিশেষ্য না ক্রিয়া, কোন রূপ) আর collocation (কোন শব্দ স্বাভাবিকভাবে পাশে বসে)।",
      "heavy rain, strong tea, make a decision, do research — এমন জোড়াগুলো তালিকা করে মুখস্থ করুন।",
      ["The team made a decision quickly.", "Heavy rain caused flooding in the north.", "Researchers carried out an experiment."],
      practice=[
          C("The scientists ____ an experiment to test the idea.", "carried out", "made up", "took off", qt="gr_tense", why="carry out an experiment।"),
          C("There was ____ rain last night, so the roads flooded.", "heavy", "strong", "big", qt="rd_vocab", why="heavy rain।"),
          C("The number of students ____ increased every year.", "has", "have", "are", qt="gr_tense", why="the number … has।"),
          C("We need to ____ a decision by Friday.", "make", "do", "take up", qt="rd_vocab"),
      ],
      test=[
          C("The results were ____ than expected.", "better", "best", "good", qt="gr_compare"),
          C("She is responsible ____ the library.", "for", "of", "to", qt="gr_prep"),
          C("The new law will come into ____ next year.", "effect", "affect", "effort", qt="rd_vocab"),
          C("Many species are ____ of extinction.", "in danger", "on danger", "at danger", qt="gr_prep"),
          C("He gave a clear ____ of the problem.", "explanation", "explain", "explained", qt="rd_vocab"),
      ]),
    X(E, "reading", 2, "advanced", "PTE Reading: multiple choice and Re-order Paragraphs", "পিটিই রিডিং: বহুনির্বাচনী ও Re-order Paragraphs",
      "Answer single and multiple answer questions and put sentences in a logical order.",
      "Multiple choice, multiple answers loses a point for each wrong choice, so only pick answers you are sure of. "
      "Re-order Paragraphs: find the opening sentence (it introduces the topic and doesn't start with 'This', 'However' "
      "or 'He'), then follow pronouns, linkers and time words to build pairs that belong together.",
      "Multiple answers-এ ভুল উত্তরে নম্বর কাটে — নিশ্চিত হলে তবেই বেছে নিন। Re-order-এ প্রথম বাক্য খুঁজুন: এটি বিষয় পরিচয় দেয়, 'This' বা 'However' দিয়ে শুরু হয় না।",
      "'This', 'these', 'however', 'then' — এই শব্দগুলো বলে দেয় আগের বাক্য কী ছিল।",
      passage=("(A) This decision made the company famous across the country. "
               "(B) In 2010, a small tea company in Sylhet decided to pay its workers fairly and to grow tea without chemicals. "
               "(C) Today, its tea is sold in more than twenty countries. "
               "(D) However, the first few years were difficult, because organic tea was more expensive to produce."),
      passage_title="Re-order these sentences",
      practice=[
          C("Which sentence comes first?", "B", "A", "C", "D", qt="rd_infer", why="B বিষয় পরিচয় দেয়; সাল ও কোম্পানির নাম আছে।"),
          C("Which sentence comes straight after B?", "D", "A", "C", qt="rd_infer", why="However … the first few years।"),
          C("Which sentence is last?", "C", "A", "D", qt="rd_infer", why="Today — শেষের সময়।"),
          T("Type the full order (letters, no spaces).", "BDAC", qt="rd_infer", accept=["b d a c", "b-d-a-c"]),
      ],
      test=[
          C("In 'multiple answers' questions, a wrong choice…", "loses a point", "has no effect", "doubles your score", qt="rd_detail"),
          C("A first sentence usually does NOT start with…", "However", "In 2010", "Many people", qt="rd_infer"),
          C("Why was organic tea difficult at first?", "It cost more to produce.", "Nobody liked it.", "It grew slowly in Sylhet.", qt="rd_detail"),
          C("In the text, 'fairly' means…", "in a just way", "quite", "quickly", qt="rd_vocab"),
          C("What is the main idea?", "A company grew by doing things fairly and naturally.", "Tea is grown in many countries.",
            "Chemicals help tea grow.", qt="rd_gist"),
      ]),
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "medium", "PTE Listening: Write from Dictation and Select Missing Word", "পিটিই লিসেনিং: Write from Dictation ও Select Missing Word",
      "Type a sentence you hear and predict the missing last word.",
      "Write from Dictation is one of the most valuable tasks: you hear a short sentence once and type it exactly. Every "
      "correct word scores, so spelling and small words like 'the', 'a', and '-s' endings matter. Select Missing Word: a "
      "recording stops with a beep instead of the last word; choose what would come next from the meaning.",
      "Write from Dictation খুব গুরুত্বপূর্ণ: একবার শুনে বাক্যটি হুবহু লিখতে হয়। প্রতিটি সঠিক শব্দে নম্বর — বানান আর 'the', '-s' খেয়াল করুন।",
      "শুনতে শুনতে প্রতিটি শব্দের প্রথম অক্ষর লিখে নিন, পরে পুরো বাক্য লিখুন।",
      ["The seminar has been moved to room twelve.", "All essays must include a reference list."],
      practice=[
          T("Listen and type the sentence.", "The seminar has been moved to room twelve.", say="The seminar has been moved to room twelve.",
            qt="lis_dictation", accept=["The seminar has been moved to room 12."]),
          T("Listen and type the sentence.", "All essays must include a reference list.", say="All essays must include a reference list.", qt="lis_dictation"),
          C("Listen. Choose the missing last word.", "umbrella", "breakfast", "computer",
            say="The forecast says heavy rain all afternoon, so don't forget your…", qt="lis_gist", why="rain → umbrella।"),
          T("Listen and type the sentence.", "Students can borrow up to five books.", say="Students can borrow up to five books.",
            qt="lis_dictation", accept=["Students can borrow up to 5 books."]),
      ],
      test=[
          T("Listen and type the sentence.", "The results will be published next month.", say="The results will be published next month.", qt="lis_dictation"),
          T("Listen and type the sentence.", "Most experiments were repeated three times.", say="Most experiments were repeated three times.",
            qt="lis_dictation", accept=["Most experiments were repeated 3 times."]),
          C("Listen. Choose the missing last word.", "late", "early", "happy",
            say="The bus broke down on the way, so we arrived an hour…", qt="lis_gist"),
          T("Listen and type the sentence.", "Please switch off your phones during the lecture.", say="Please switch off your phones during the lecture.", qt="lis_dictation"),
          C("In Write from Dictation, you hear the sentence…", "once", "twice", "as often as you want", qt="lis_detail"),
      ]),
    X(E, "listening", 2, "advanced", "PTE Listening: summaries and wrong words", "পিটিই লিসেনিং: সারাংশ ও ভুল শব্দ",
      "Summarise a spoken text, choose the best summary and find incorrect words.",
      "Summarize Spoken Text: write 50–70 words about a lecture, covering the main point and key details. Highlight "
      "Correct Summary: choose the paragraph that matches the whole recording. Highlight Incorrect Words: follow the "
      "transcript with your eyes and click words that are different from what the speaker says — only click when you're sure.",
      "Summarize Spoken Text: লেকচার শুনে ৫০–৭০ শব্দে সারাংশ। Highlight Incorrect Words: লেখা দেখে শুনুন, যেখানে শব্দ আলাদা, সেখানে ক্লিক করুন।",
      "ভুল ক্লিকে নম্বর কাটে — নিশ্চিত না হলে ক্লিক করবেন না।",
      passage=("Why do our cities flood more often today? There are three main reasons. First, we have covered the ground with "
               "concrete and roads, so rainwater can no longer soak into the soil. Second, many old canals and ponds have been filled "
               "in to build houses, so the water has nowhere to go. Third, heavy storms are becoming more common. The good news is that "
               "cities can respond: they can protect ponds, build drains that are cleaned regularly, and plant more trees and grass."),
      passage_title="Lecture: why cities flood",
      practice=[
          C("Listen. Which summary is best?", "Sleep helps the brain store what we learned during the day.",
            "Students should study at night.", "Dreams are always about school.",
            say="Research shows that during sleep the brain sorts and stores new information, so a good night's sleep after studying helps memory.",
            qt="lis_gist"),
          C("Listen. The transcript says 'The museum opens at nine on weekdays.' Which word is different?", "ten", "museum", "weekdays",
            say="The museum opens at ten on weekdays.", qt="lis_detail", why="nine নয়, ten।"),
          O("Listen to the lecture above and summarise it in 50–70 words.", min=50, qt="wr_free"),
          C("How many words should Summarize Spoken Text be?", "50–70", "5–75", "200–300", qt="lis_detail"),
      ],
      test=[
          C("Listen. What is the speaker's main point?", "Small daily exercise is better than rare long workouts.",
            "Gyms are expensive.", "Running is dangerous.",
            say="You don't need hours at the gym. Twenty minutes of walking every day does more for your health than one long workout a week.",
            qt="lis_gist"),
          C("Listen. The transcript says 'over two hundred species'. What did the speaker say?", "over three hundred species", "over two hundred species", "under two hundred species",
            say="The forest is home to over three hundred species of birds.", qt="lis_detail"),
          T("Listen and type the sentence.", "Water levels have risen steadily since 1990.", say="Water levels have risen steadily since nineteen ninety.", qt="lis_dictation"),
          O("Summarise in 50–70 words: a talk about the benefits of learning a second language (memory, jobs, travel).", min=50, qt="wr_free"),
          C("In Highlight Incorrect Words, you should click…", "only words you're sure are different", "every word", "no words", qt="lis_detail"),
      ]),
]
