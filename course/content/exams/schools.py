"""Cambridge A2 Key and B1 Preliminary (for Schools): our own practice in the style of each paper."""

from ._x import C, O, S, T, X

E = "schools"

LESSONS = [
    # ------------------------------------------------------------------ READING
    X(E, "reading", 1, "easy", "Key Reading: notices and messages", "Key রিডিং: নোটিশ ও বার্তা",
      "Understand short signs, notes and text messages.",
      "The first part of A2 Key Reading shows short real-life texts: signs, labels, notes and phone messages. For each one "
      "you choose what it means. Think about who wrote it and why: a warning? an invitation? a change of plan?",
      "A2 Key রিডিং-এর প্রথম অংশে ছোট বাস্তব লেখা: সাইন, নোট, মোবাইল বার্তা। প্রতিটির অর্থ বাছাই করুন — কে লিখেছে, কেন?",
      "লেখার উদ্দেশ্য বুঝুন: সতর্কতা, আমন্ত্রণ, না পরিকল্পনা বদল?",
      practice=[
          C("Sign: 'Library — please return books by 5 pm.' What does it mean?", "Bring books back before 5.", "The library opens at 5.", "You can buy books here.", qt="rd_detail"),
          C("Message: 'Sam — football is cancelled today, it's too wet. See you Thursday! Coach' Why did the coach write?",
            "to say there is no football today", "to invite Sam to a match", "to ask about Thursday", qt="rd_gist"),
          C("Sign: 'Swimming pool closed for cleaning until Monday.' When can you swim?", "from Monday", "today", "on Sunday", qt="rd_detail"),
          C("Note: 'Mum — I've taken the bus to Nana's. Back at 7. Rina' Where is Rina?", "at her grandmother's", "on the school bus", "at home", qt="rd_infer"),
      ],
      test=[
          C("Sign: 'No phones in the exam room.'", "You must not use a phone in the exam room.", "Phones are sold here.", "Call before the exam.", qt="rd_detail"),
          C("Message: 'Can you bring my blue jumper tomorrow? I left it at yours. Thanks! Ana' What does Ana want?", "her jumper back", "a new jumper", "to visit tomorrow", qt="rd_gist"),
          C("Sign: 'School trip: meet at the gate 8.15. Bring lunch.' What must students bring?", "their lunch", "money", "a jumper", qt="rd_detail"),
          C("Note: 'The art club is now on Wednesdays, not Tuesdays.' What has changed?", "the day of the club", "the room", "the teacher", qt="rd_detail"),
          C("Sign: 'Please queue here for tickets.'", "Wait in a line to buy tickets.", "Tickets are free.", "Tickets are sold out.", qt="rd_detail"),
      ]),
    X(E, "reading", 2, "medium", "Preliminary Reading: longer texts", "Preliminary রিডিং: লম্বা লেখা",
      "Read an article and answer questions about details and the writer's opinion.",
      "B1 Preliminary has longer texts, such as a magazine article or a blog, with multiple choice questions about details, "
      "the writer's purpose and opinion. Some questions are about the whole text. Read the questions first, then read "
      "the text and find where each answer is.",
      "B1 Preliminary-তে ম্যাগাজিন বা ব্লগের মতো লম্বা লেখা; প্রশ্ন বিস্তারিত তথ্য, লেখকের উদ্দেশ্য ও মতামত নিয়ে। আগে প্রশ্ন পড়ুন।",
      "লেখকের মতামত বোঝার শব্দ: 'I think', 'surprisingly', 'unfortunately'।",
      passage=("When I joined the school photography club, I didn't even have a camera — just my mum's old phone. I was worried the other "
               "students would laugh, but our teacher, Ms Das, said a good photo is about looking carefully, not about expensive "
               "equipment. Every week she gives us a challenge, like 'shadows' or 'something red'. Last month, my photo of my little "
               "brother's red boots won a prize at the town show. Now I see interesting pictures everywhere I go."),
      passage_title="Why I love photography club",
      practice=[
          C("How did the writer feel when they first joined?", "worried", "bored", "angry", qt="rd_infer"),
          C("What does Ms Das think matters most in photography?", "looking carefully", "an expensive camera", "winning prizes", qt="rd_detail"),
          C("What did the prize-winning photo show?", "red boots", "shadows", "a phone", qt="rd_detail"),
          C("What is the writer's purpose?", "to explain why they enjoy the club", "to sell cameras", "to complain about the teacher", qt="rd_gist"),
      ],
      test=[
          C("What did the writer use for photos at first?", "an old phone", "a new camera", "a borrowed camera", qt="rd_detail"),
          C("How often is there a challenge?", "every week", "every month", "once a year", qt="rd_detail"),
          C("Where did the photo win a prize?", "at the town show", "at school", "online", qt="rd_detail"),
          C("How has the club changed the writer?", "They notice interesting pictures everywhere.", "They want to be a teacher.", "They stopped using phones.", qt="rd_infer"),
          C("'Equipment' means…", "the things you need for an activity", "a kind of prize", "a lesson", qt="rd_vocab"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "easy", "Key Writing: a short message", "Key রাইটিং: ছোট বার্তা",
      "Write a 25+ word note or email that answers three points.",
      "In A2 Key you write a short email or note (25 words or more) to a friend. There are three points to include, for "
      "example: say where you are going, ask a question, and suggest a time. Missing a point loses marks, so tick them off.",
      "A2 Key-তে বন্ধুকে ২৫ বা তার বেশি শব্দের ইমেইল বা নোট। তিনটি পয়েন্ট থাকে — প্রতিটি লিখেছেন কিনা মিলিয়ে নিন।",
      "শুরু 'Hi …,', শেষ 'See you soon,' — বন্ধুর কাছে সহজ ভাষা।",
      ["Hi Tom, Do you want to come to the park on Saturday?", "Let's meet at 10 at the gate.", "See you soon, Mina"],
      practice=[
          C("Which is a good start for an email to a friend?", "Hi Sara,", "Dear Sir or Madam,", "To whom it may concern,", qt="wr_style"),
          T("Fix: 'I want invite you to my party.'", "I want to invite you to my party.", qt="wr_mechanics"),
          C("Which sentence suggests a time?", "Let's meet at four o'clock.", "I like parties.", "My house is big.", qt="wr_style"),
          O("Write 25+ words to your friend: invite them to watch a film, say which film, and say when.", min=25, qt="wr_free"),
      ],
      test=[
          T("Fix: 'Can you come at my house?'", "Can you come to my house?", qt="gr_prep"),
          C("How many words should the Key message have at least?", "25", "100", "250", qt="wr_style"),
          O("Write 25+ words to your cousin: thank them for a present, say what you like about it, and ask about their holiday.", min=25, qt="wr_free"),
          O("Write 25+ words to a classmate: you can't come to school tomorrow. Say why, and ask them to send you the homework.", min=25, qt="wr_free"),
          C("Which is a friendly ending?", "See you soon,", "Yours faithfully,", "Regards, the Manager", qt="wr_style"),
      ]),
    X(E, "writing", 2, "medium", "Preliminary Writing: an email and an article or story", "Preliminary রাইটিং: ইমেইল এবং প্রবন্ধ বা গল্প",
      "Reply to an email using the notes, then write about 100 words.",
      "In B1 Preliminary, Part 1 is an email reply of about 100 words, using four notes written on the email you receive. "
      "Part 2 is a choice: an article for a school magazine or a story that starts with a given sentence. Organise ideas "
      "in paragraphs and use some linking words and different tenses.",
      "B1 Preliminary পার্ট ১: পাওয়া ইমেইলের চারটি নোট ব্যবহার করে প্রায় ১০০ শব্দের উত্তর। পার্ট ২: স্কুল ম্যাগাজিনের প্রবন্ধ, অথবা দেওয়া বাক্য দিয়ে শুরু হওয়া গল্প।",
      "চারটি নোটের প্রতিটির জন্য অন্তত একটি বাক্য লিখুন।",
      practice=[
          C("In Part 1, how many notes must you use?", "four", "one", "two", qt="wr_style"),
          C("Choose the linker: 'It was raining, ____ we stayed inside.'", "so", "but", "because", qt="wr_linking"),
          O("Article (80+ words) for your school magazine: 'My perfect weekend'. What would you do, and who with?", min=80, qt="wr_free"),
          O("Story (80+ words) starting: 'When I opened the door, I couldn't believe my eyes.'", min=80, qt="wr_free"),
      ],
      test=[
          T("Fix: 'I am agree with you.'", "I agree with you.", qt="gr_be"),
          C("Which sentence uses a good linker?", "Although it was late, we kept talking.", "It was late we kept talking.", "Late. Talking.", qt="wr_linking"),
          O("Email (90+ words): Your English friend writes: 'We're visiting Bangladesh in December! What's the weather like? (1) What should we eat? (2) Where should we go? (3) Can we meet? (4)' Reply using all four notes.",
            min=90, qt="wr_free"),
          O("Article (80+ words): 'A person I admire'. Who are they and why?", min=80, qt="wr_free"),
          C("About how many words for each Preliminary writing task?", "about 100", "about 25", "about 300", qt="wr_style"),
      ]),
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "easy", "Key Listening: short conversations", "Key লিসেনিং: ছোট কথোপকথন",
      "Choose the right picture or detail from short everyday conversations.",
      "A2 Key Listening has five parts. In the first, you hear short conversations and choose the right picture (what "
      "time? which bag? where?). You hear everything twice, so use the first time to choose and the second to check.",
      "A2 Key লিসেনিং-এ পাঁচটি অংশ। প্রথমে ছোট কথোপকথন শুনে ঠিক ছবি বাছাই। সব কিছু দুবার শোনা যায় — প্রথমবার বাছাই, দ্বিতীয়বার যাচাই।",
      "উত্তর বদলানোর শব্দ খেয়াল করুন: 'No, wait…', 'Actually…'।",
      practice=[
          C("Listen. What time does the film start?", "7.30", "7.00", "8.30", say="The film starts at half past seven.", qt="lis_number"),
          C("Listen. Which bag is the girl's?", "the green one with stars", "the red one", "the black one",
            say="Is this yours? No, mine's green, with little stars on it.", qt="lis_detail"),
          C("Listen. How will they go to the museum?", "by bus", "by car", "on foot",
            say="Let's walk. Actually, it's too far — let's take the bus.", qt="lis_detail"),
          C("Listen. What did the boy buy?", "a pen", "a book", "a ruler", say="I wanted a book, but they only had pens, so I bought one.", qt="lis_detail"),
      ],
      test=[
          C("Listen. What is the weather like today?", "windy", "sunny", "snowy", say="It isn't raining today, but it's really windy.", qt="lis_detail"),
          C("Listen. When is the party?", "Saturday", "Friday", "Sunday", say="The party was on Friday, but it's moved to Saturday.", qt="lis_detail"),
          C("Listen. How much is the ticket?", "£4", "£14", "£40", say="A student ticket is four pounds.", qt="lis_number"),
          C("Listen. Where are they meeting?", "outside the café", "inside the station", "at school", say="Meet me outside the café, not inside.", qt="lis_detail"),
          C("How many times do you hear each recording in Key?", "twice", "once", "three times", qt="lis_detail"),
      ]),
    X(E, "listening", 2, "medium", "Preliminary Listening: notes and longer talks", "Preliminary লিসেনিং: নোট ও লম্বা আলাপ",
      "Complete notes from a talk and understand a longer interview.",
      "B1 Preliminary Listening includes a talk where you fill in notes (a word or number in each gap) and a longer "
      "interview with multiple choice questions. Read the notes first to predict the kind of word you need.",
      "B1 Preliminary-তে একটি আলাপ শুনে নোট পূরণ (প্রতিটি ফাঁকে একটি শব্দ বা সংখ্যা) আর লম্বা সাক্ষাৎকারে বহুনির্বাচনী প্রশ্ন।",
      "নোটের ফাঁকের আগে-পরের শব্দ দেখে অনুমান করুন — দিন, দাম, না জিনিসের নাম?",
      passage=("Hi everyone. This is information about the science camp in July. The camp lasts five days, from Monday the fourteenth. "
               "Every morning we'll do experiments in the lab, and in the afternoons we'll visit places like the planetarium. "
               "Please bring a notebook and comfortable shoes. The cost is sixty pounds, which includes lunch. To sign up, "
               "talk to Mr Okafor in room twelve before the end of June."),
      passage_title="Science camp",
      practice=[
          T("The camp lasts ____ days. (number)", "5", qt="lis_number", accept=["five"]),
          T("It starts on Monday the ____. (number)", "14", qt="lis_number", accept=["fourteenth", "14th"]),
          T("Bring a notebook and comfortable ____.", "shoes", qt="lis_detail"),
          T("The cost is £____ and includes lunch. (number)", "60", qt="lis_number", accept=["sixty"]),
      ],
      test=[
          C("What do students do in the mornings?", "experiments in the lab", "visit the planetarium", "play sports", qt="lis_detail"),
          C("Who should students talk to?", "Mr Okafor", "the head teacher", "the lab assistant", qt="lis_detail"),
          T("Mr Okafor is in room ____. (number)", "12", qt="lis_number", accept=["twelve"]),
          C("When must students sign up?", "before the end of June", "in July", "on the first day", qt="lis_detail"),
          C("What is the talk mainly about?", "information about a science camp", "a school trip abroad", "a new lab", qt="lis_gist"),
      ]),
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "easy", "Key Speaking: questions about you", "Key স্পিকিং: নিজের সম্পর্কে প্রশ্ন",
      "Answer and ask simple questions about everyday life.",
      "In A2 Key Speaking you take the test with a partner. Part 1: the examiner asks about your name, school, family and "
      "free time; give a short answer and one extra detail. Part 2: you and your partner talk about pictures, saying what "
      "you like and don't like, and why.",
      "A2 Key স্পিকিং জোড়ায় হয়। পার্ট ১: নাম, স্কুল, পরিবার, অবসর নিয়ে প্রশ্ন — ছোট উত্তর আর একটি বাড়তি তথ্য। পার্ট ২: ছবি নিয়ে সঙ্গীর সাথে কী ভালো লাগে, কেন।",
      "শুধু 'Yes' নয় — 'Yes, I love it because…' বলুন।",
      practice=[
          S("I live in Dhaka with my parents and my little sister."),
          S("In my free time, I like playing badminton with my friends."),
          O("Answer: What is your favourite subject at school? Why?", mode="speak", min=12, qt="spk_fluency"),
          S("Do you like going to the cinema?"),
      ],
      test=[
          O("Answer: Tell me about your best friend.", mode="speak", min=15, qt="spk_fluency"),
          O("Answer: What do you usually do at the weekend?", mode="speak", min=15, qt="spk_fluency"),
          S("I don't really like swimming, but I love cycling."),
          O("Pictures: playing a sport, reading, cooking. Which do you like best? Why?", mode="speak", min=15, qt="spk_fluency"),
          S("What about you? Which one do you like?"),
      ]),
    X(E, "speaking", 2, "medium", "Preliminary Speaking: describe a photo and discuss", "Preliminary স্পিকিং: ছবি বর্ণনা ও আলোচনা",
      "Describe a photo for a minute and discuss ideas with a partner.",
      "In B1 Preliminary Speaking you describe a photo for about a minute (people, place, actions, feelings), then work "
      "with your partner to discuss options in a situation and decide together, then talk about related questions.",
      "B1 Preliminary-তে প্রায় এক মিনিট ছবি বর্ণনা (মানুষ, জায়গা, কাজ, অনুভূতি), তারপর সঙ্গীর সাথে বিকল্প নিয়ে আলোচনা করে সিদ্ধান্ত।",
      "নাম না জানলে বোঝান: 'a thing you use to…'।",
      practice=[
          S("In this photo, I can see a family having dinner at home."),
          S("They look happy, maybe because it's a special day."),
          O("Describe a photo: students working in a school garden.", mode="speak", min=30, qt="spk_fluency"),
          S("I think the museum would be the best choice, because everyone can learn something."),
      ],
      test=[
          O("Describe a photo: people shopping at a busy market.", mode="speak", min=30, qt="spk_fluency"),
          O("Discuss: Your class is planning an end-of-year trip: zoo, museum, or beach. Which is best and why?", mode="speak", min=30, qt="spk_fluency"),
          S("That's a good idea, but it might be too expensive."),
          O("Answer: Do you prefer spending free time indoors or outdoors? Why?", mode="speak", min=20, qt="spk_fluency"),
          C("Don't know a word? You can say…", "It's a thing you use to cut paper.", "I don't know.", "Nothing.", qt="spk_fluency"),
      ]),
]
