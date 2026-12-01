"""Duolingo English Test: our own practice in the style of each question type."""

from ._x import C, O, S, T, X

E = "det"

LESSONS = [
    # ------------------------------------------------------------------ READING
    X(E, "reading", 1, "medium", "DET Reading: real words and missing letters", "ডিইটি রিডিং: আসল শব্দ ও হারানো অক্ষর",
      "Spot real English words quickly and complete words in a paragraph.",
      "Read and Select: you see a list of real and made-up words and pick the real ones, against the clock. Fake words "
      "often look almost right ('beautifal', 'knowlege'). Don't guess wildly — wrong picks lower your score. Read and "
      "Complete / Fill in the Blanks: words in a text are missing letters; use the sentence to work out each word.",
      "Read and Select: আসল ও বানানো শব্দের তালিকা থেকে আসলগুলো বাছাই। নকল শব্দ প্রায় আসলের মতো দেখায় ('beautifal')। এলোমেলো বাছলে নম্বর কমে।",
      "প্রতিদিন পড়ার অভ্যাস থাকলে আসল শব্দ চোখে চেনা লাগে — এটিই সবচেয়ে ভালো প্রস্তুতি।",
      practice=[
          C("Which is a real English word?", "knowledge", "knowlege", "knowladge", qt="wr_spelling"),
          C("Which is a real English word?", "neighbour", "naybour", "neighbur", qt="wr_spelling"),
          T("Complete the word: 'The weather was very col_ yesterday.' (type the whole word)", "cold", qt="wr_spelling"),
          T("Complete the word: 'She reads a newsp____ every morning.' (type the whole word)", "newspaper", qt="wr_spelling"),
      ],
      test=[
          C("Which is NOT a real English word?", "beautifal", "beautiful", "plentiful", qt="wr_spelling"),
          C("Which is a real English word?", "environment", "enviroment", "envirnment", qt="wr_spelling"),
          T("Complete the word: 'We need to prot___ the forests.' (type the whole word)", "protect", qt="wr_spelling"),
          T("Complete the word: 'Doctors give adv___ to patients.' (type the whole word)", "advice", qt="wr_spelling"),
          C("Which is a real English word?", "grateful", "greatful", "gratefull", qt="wr_spelling"),
      ]),
    X(E, "reading", 2, "advanced", "DET Reading: Interactive Reading", "ডিইটি রিডিং: Interactive Reading",
      "Work through one passage: choose words, highlight answers, find the main idea and a title.",
      "Interactive Reading is a set of about six questions on one passage. You complete sentences by choosing words, "
      "choose the missing sentence, highlight the answer to a question in the text, pick the main idea, and choose the "
      "best title. Read the whole passage once quickly before you start answering.",
      "Interactive Reading: একটি লেখার ওপর প্রায় ছয়টি প্রশ্ন — শব্দ বাছাই, হারানো বাক্য, উত্তর হাইলাইট, মূল ভাব ও শিরোনাম।",
      "হাইলাইট প্রশ্নে শুধু উত্তরের শব্দগুলো চিহ্নিত করুন — পুরো বাক্য নয়।",
      passage=("Many people believe that goldfish can remember things for only a few seconds. In fact, experiments show that goldfish "
               "can remember information for months. In one study, fish learned to push a lever to get food at a certain time of day, "
               "and they continued to do so long after the training ended. This suggests that the old belief about goldfish memory is a myth."),
      passage_title="Goldfish memory",
      practice=[
          C("What is the main idea?", "Goldfish remember much longer than people think.", "Goldfish are easy to train.", "Fish need food every day.", qt="rd_gist"),
          C("Choose the best title.", "The Myth of the Forgetful Fish", "How to Feed Goldfish", "Fish of the World", qt="rd_gist"),
          T("Copy the words that answer: How long can goldfish remember information?", "for months", qt="rd_detail", accept=["months"]),
          C("Complete: 'Fish learned to push a lever to ____ food.'", "get", "give", "grow", qt="rd_vocab"),
      ],
      test=[
          C("What did the fish do after training ended?", "kept pushing the lever", "stopped eating", "forgot everything", qt="rd_detail"),
          C("A 'myth' is…", "a common belief that is false", "a scientific fact", "a type of fish", qt="rd_vocab"),
          C("What does the study suggest?", "the old belief is wrong", "goldfish forget in seconds", "training is cruel", qt="rd_infer"),
          C("Which sentence best follows the passage?", "Other fish may also be smarter than we think.", "Goldfish come from China.", "Levers are made of metal.", qt="rd_infer"),
          T("Copy the word that means 'tests done by scientists'.", "experiments", qt="rd_vocab"),
      ]),
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "medium", "DET Listening: Listen and Type", "ডিইটি লিসেনিং: Listen and Type",
      "Type exactly what you hear.",
      "You hear a short sentence and type it. You can usually play it up to three times. Small words and endings matter: "
      "'walked' vs 'walk', 'a' vs 'the'. Check capital letters at the start and the full stop at the end.",
      "একটি ছোট বাক্য শুনে টাইপ করতে হয়; সাধারণত তিনবার পর্যন্ত শোনা যায়। '-ed', '-s', 'a/the' খেয়াল করুন।",
      "প্রথমবার পুরোটা শুনুন, দ্বিতীয়বার লিখুন, তৃতীয়বার মিলিয়ে দেখুন।",
      practice=[
          T("Listen and type.", "She walked to school yesterday.", say="She walked to school yesterday.", qt="lis_dictation"),
          T("Listen and type.", "The shop closes at six.", say="The shop closes at six.", qt="lis_dictation", accept=["The shop closes at 6."]),
          T("Listen and type.", "My brother is studying engineering.", say="My brother is studying engineering.", qt="lis_dictation"),
          T("Listen and type.", "Could you open the window, please?", say="Could you open the window, please?", qt="lis_dictation"),
      ],
      test=[
          T("Listen and type.", "We have a test on Monday.", say="We have a test on Monday.", qt="lis_dictation"),
          T("Listen and type.", "The train was twenty minutes late.", say="The train was twenty minutes late.", qt="lis_dictation",
            accept=["The train was 20 minutes late."]),
          T("Listen and type.", "I usually drink tea in the morning.", say="I usually drink tea in the morning.", qt="lis_dictation"),
          T("Listen and type.", "They have lived here for ten years.", say="They have lived here for ten years.", qt="lis_dictation",
            accept=["They have lived here for 10 years."]),
          T("Listen and type.", "Please turn off the lights when you leave.", say="Please turn off the lights when you leave.", qt="lis_dictation"),
      ]),
    X(E, "listening", 2, "advanced", "DET Listening: Interactive Listening", "ডিইটি লিসেনিং: Interactive Listening",
      "Take part in a conversation by choosing replies, then summarise it.",
      "Interactive Listening puts you in a conversation, for example with a classmate or professor. After each thing they "
      "say, you choose the best reply. At the end, you write a short summary of the conversation. Notice the situation "
      "and the person's goal from the first line.",
      "Interactive Listening-এ আপনি কথোপকথনে অংশ নেন: প্রতিবার সেরা উত্তর বেছে নেন, শেষে সংক্ষেপে সারাংশ লেখেন।",
      "সারাংশে কে, কী চাইল, আর কী সিদ্ধান্ত হলো — এই তিনটি লিখুন।",
      practice=[
          C("Listen. Choose the best reply.", "I'd love to. What's the project about?", "It's raining.", "My name is Rafi.",
            say="Hi! I'm looking for someone to join my group project. Are you interested?", qt="lis_detail"),
          C("Listen. Choose the best reply.", "That sounds great. When do we start?", "I don't like computers.", "Yesterday.",
            say="It's about recycling on campus. We need to make a short video.", qt="lis_detail"),
          C("Listen. Choose the best reply.", "Wednesday works for me.", "I'm twenty.", "Yes, it's blue.",
            say="Can you meet on Wednesday afternoon to plan it?", qt="lis_detail"),
          O("Summarise the conversation above in 2–3 sentences (who, what, when).", min=20, qt="wr_free"),
      ],
      test=[
          C("Listen. Choose the best reply.", "Oh, I'm sorry. Can I help you find it?", "Congratulations!", "No, thanks.",
            say="I think I've lost my notebook with all my lecture notes.", qt="lis_detail"),
          C("Listen. Choose the best reply.", "Let's check the lost property office.", "I prefer tea.", "It's on Friday.",
            say="I had it in the library this morning.", qt="lis_detail"),
          C("Listen. Choose the best reply.", "Good idea — I'll come with you.", "It's very expensive.", "I don't know her.",
            say="Maybe I should ask at the front desk first.", qt="lis_detail"),
          O("Summarise this conversation in 2–3 sentences: a student lost a notebook in the library and a friend helped search.", min=20, qt="wr_free"),
          C("In Interactive Listening, at the end you…", "write a summary", "draw a picture", "read a passage aloud", qt="lis_detail"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "medium", "DET Writing: Write About the Photo", "ডিইটি রাইটিং: ছবি নিয়ে লেখা",
      "Describe a photo in clear, varied sentences in about one minute.",
      "You see a photo and write about it for one minute. Say who or what you see, where it is, what is happening, and "
      "add one guess ('They might be…'). Use the present continuous for actions and vary your vocabulary.",
      "একটি ছবি দেখে এক মিনিট লিখুন: কে বা কী, কোথায়, কী ঘটছে, আর একটি অনুমান ('They might be…')।",
      "চলমান কাজের জন্য present continuous: 'A girl is reading…'।",
      ["In this photo, two children are playing football in a park.", "It looks like a sunny afternoon.", "They might be brothers."],
      practice=[
          C("Which sentence describes an action now?", "A man is riding a bicycle.", "A man rides a bicycle yesterday.", "A man ride bicycle.", qt="gr_tense"),
          C("Which phrase is good for guessing?", "They might be…", "They are definitely…", "They was…", qt="wr_style"),
          T("Fix: 'There is three people in the photo.'", "There are three people in the photo.", qt="gr_be"),
          O("Write about this scene for one minute (30+ words): a family is having a picnic beside a river; a boy is flying a kite.", min=30, qt="wr_free"),
      ],
      test=[
          T("Fix: 'A woman are cooking in a kitchen.'", "A woman is cooking in a kitchen.", qt="gr_be"),
          C("Which is the best opening?", "In this photo, I can see a busy market.", "Photo.", "I don't know.", qt="wr_style"),
          O("Write about this scene (30+ words): students are working together around a table in a library.", min=30, qt="wr_free"),
          O("Write about this scene (30+ words): a farmer is carrying vegetables to a boat on a river.", min=30, qt="wr_free"),
          C("How long do you get for Write About the Photo?", "about one minute", "ten minutes", "thirty seconds", qt="wr_style"),
      ]),
    X(E, "writing", 2, "advanced", "DET Writing: Interactive Writing and the Writing Sample", "ডিইটি রাইটিং: Interactive Writing ও Writing Sample",
      "Answer a question in writing, then add a follow-up; write a short opinion piece.",
      "Interactive Writing: you answer a question in about five minutes, then get a follow-up question asking you to "
      "develop a new point in about three minutes. The Writing Sample at the end isn't scored by Duolingo, but universities "
      "can read it, so make it clear and correct. Aim for well-organised paragraphs with examples.",
      "Interactive Writing: প্রায় ৫ মিনিটে একটি প্রশ্নের উত্তর, তারপর ৩ মিনিটে আরেকটি প্রশ্ন। শেষের Writing Sample-এ নম্বর নেই, কিন্তু বিশ্ববিদ্যালয় পড়তে পারে।",
      "নতুন প্রশ্নে আগের কথা পুনরাবৃত্তি করবেন না — নতুন তথ্য যোগ করুন।",
      practice=[
          C("In the follow-up question, you should…", "add a new point", "repeat your first answer", "write one word", qt="wr_style"),
          C("Choose the best linker: 'I enjoy cooking. ____, it helps me relax.'", "Moreover", "However", "Instead", qt="wr_linking"),
          O("Interactive Writing (60+ words): Describe a teacher who influenced you and explain how.", min=60, qt="wr_free"),
          O("Follow-up (40+ words): What qualities make a good teacher today?", min=40, qt="wr_free"),
      ],
      test=[
          T("Fix: 'Technology make our life more easy.'", "Technology makes our life easier.", qt="wr_mechanics",
            accept=["Technology makes our lives easier."]),
          C("Is the Writing Sample scored by Duolingo?", "No, but universities can read it", "Yes, it's half the score", "Only for kids", qt="wr_style"),
          O("Interactive Writing (60+ words): Would you rather live in a big city or a small town? Explain.", min=60, qt="wr_free"),
          O("Follow-up (40+ words): How could small towns attract more young people?", min=40, qt="wr_free"),
          O("Writing Sample (80+ words): Describe a goal you have for the next five years and how you'll reach it.", min=80, qt="wr_free"),
      ]),
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "medium", "DET Speaking: Read Aloud and Listen, then Speak", "ডিইটি স্পিকিং: Read Aloud ও Listen, then Speak",
      "Read a sentence clearly and answer a spoken question for about a minute.",
      "Read Aloud: read a sentence on screen clearly. Listen and Speak / Listen, then Speak: hear a question and talk "
      "about it. You have a short time to plan; then speak until the time runs out, with an opinion, reasons and an example.",
      "Read Aloud: স্ক্রিনের বাক্য স্পষ্টভাবে পড়ুন। Listen, then Speak: প্রশ্ন শুনে মতামত, কারণ ও উদাহরণ দিয়ে সময় শেষ হওয়া পর্যন্ত বলুন।",
      "চুপ থাকলে নম্বর কমে — পরিকল্পনা ছোট রাখুন: মত → কারণ ১ → কারণ ২ → উদাহরণ।",
      practice=[
          S("Learning a language opens many doors in life."),
          S("The museum offers free entry on the first Sunday of each month."),
          O("Listen, then speak: What is your favourite way to spend a holiday? Why?", mode="speak", min=40, qt="spk_fluency"),
          O("Listen, then speak: Describe a food that is popular in your country.", mode="speak", min=40, qt="spk_fluency"),
      ],
      test=[
          S("Students should drink water regularly during long exams."),
          S("Public libraries are important for every community."),
          O("Describe the most useful thing you learned last year.", mode="speak", min=40, qt="spk_fluency"),
          O("Do you prefer to plan everything or be spontaneous? Explain.", mode="speak", min=40, qt="spk_fluency"),
          C("What is a good plan for a one-minute answer?", "opinion, two reasons, an example", "one word only", "repeat the question", qt="spk_fluency"),
      ]),
    X(E, "speaking", 2, "advanced", "DET Speaking: photos, Read then Speak and Interactive Speaking", "ডিইটি স্পিকিং: ছবি, Read then Speak ও Interactive Speaking",
      "Talk about a photo, a written prompt and a series of questions in a conversation.",
      "Speak About the Photo: describe a picture for up to about 90 seconds. Read then Speak: read a prompt with several "
      "points, then speak for up to three minutes, covering every point. Interactive Speaking (added in 2025) asks you a "
      "series of related questions, like a short interview. The Speaking Sample at the end is sent to universities.",
      "Speak About the Photo: ছবি বর্ণনা। Read then Speak: কয়েকটি পয়েন্ট পড়ে সবগুলো নিয়ে বলুন। Interactive Speaking (২০২৫-এ যোগ): ছোট সাক্ষাৎকারের মতো পরপর প্রশ্ন।",
      "Read then Speak-এ প্রতিটি পয়েন্ট ক্রমানুসারে বলুন, যাতে কিছু বাদ না যায়।",
      practice=[
          O("Speak about the photo: a crowded train station in the evening.", mode="speak", min=40, qt="spk_fluency"),
          O("Read then speak: Talk about a celebration in your family. Say what it is, who comes, what you do, and why it's special.",
            mode="speak", min=60, qt="spk_fluency"),
          S("In this photo, people are waiting on a busy platform."),
          C("Interactive Speaking is…", "a series of related questions", "reading a text aloud", "a writing task", qt="spk_fluency"),
      ],
      test=[
          O("Interactive Speaking 1: Tell me about your studies or job.", mode="speak", min=25, qt="spk_fluency"),
          O("Interactive Speaking 2: What is the most difficult part of it?", mode="speak", min=25, qt="spk_fluency"),
          O("Interactive Speaking 3: How do you deal with that difficulty?", mode="speak", min=25, qt="spk_fluency"),
          O("Speaking Sample: Describe a time you solved a problem.", mode="speak", min=60, qt="spk_fluency"),
          S("On the right, a family is buying snacks from a small stall."),
      ]),
]
