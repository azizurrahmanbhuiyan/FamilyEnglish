"""TOEIC: our own workplace practice in the style of each part."""

from ._x import C, O, S, T, X

E = "toeic"

LESSONS = [
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "medium", "TOEIC Listening: photographs and question–response", "টোয়িক লিসেনিং: ছবি ও প্রশ্ন-উত্তর",
      "Choose the statement that matches a photo and the best reply to a question.",
      "Part 1: you look at a photo and hear four statements; choose the one that best describes it. Beware of words that "
      "sound similar or objects that are in the photo but doing something else. Part 2: you hear a question and three "
      "replies — none are printed. Listen for the question word (who, when, where, why); indirect answers are common "
      "('I'll check the schedule').",
      "পার্ট ১: ছবি দেখে চারটি বাক্যের মধ্যে মিলটি বাছাই। পার্ট ২: প্রশ্ন ও তিনটি উত্তর শোনা যায়, লেখা থাকে না। প্রশ্নবাচক শব্দ (who, when, where) খেয়াল করুন।",
      "শুনতে একই রকম শব্দ (copy/coffee, meeting/eating) দিয়ে ফাঁদ থাকে।",
      practice=[
          C("Photo: a woman is typing at a computer in an office. Listen and choose.", "She's working at a desk.",
            "She's drinking coffee.", "She's leaving the office.", say="She's working at a desk.", qt="lis_detail"),
          C("Listen. Choose the best reply.", "In the conference room.", "At ten o'clock.", "Yes, I did.",
            say="Where is the meeting being held?", qt="lis_detail", why="Where → জায়গা।"),
          C("Listen. Choose the best reply.", "Ms Rahman, I think.", "Next Tuesday.", "Because it's late.",
            say="Who's leading the training session?", qt="lis_detail"),
          C("Listen. Choose the best reply.", "Let me check the schedule.", "It's blue.", "Thank you very much.",
            say="When does the next shipment arrive?", qt="lis_detail", why="পরোক্ষ উত্তরও সঠিক হতে পারে।"),
      ],
      test=[
          C("Listen. Choose the best reply.", "Because the printer was broken.", "On the second floor.", "Mr Ali did.",
            say="Why was the report late?", qt="lis_detail"),
          C("Listen. Choose the best reply.", "Sure, I'll send it now.", "It was very interesting.", "In the lobby.",
            say="Could you email me the price list?", qt="lis_detail"),
          C("Photo: two men are carrying boxes into a van. Listen and choose.", "Some boxes are being loaded.",
            "The van is being washed.", "The men are sitting down.", say="Some boxes are being loaded.", qt="lis_detail"),
          C("Listen. Choose the best reply.", "About three hours.", "At the airport.", "Yes, by train.",
            say="How long is the flight to Singapore?", qt="lis_detail"),
          C("Listen. Choose the best reply.", "I'd prefer the afternoon.", "No, it's mine.", "Twelve dollars.",
            say="Would you rather meet in the morning or the afternoon?", qt="lis_detail"),
      ]),
    X(E, "listening", 2, "medium", "TOEIC Listening: conversations and talks", "টোয়িক লিসেনিং: কথোপকথন ও বক্তৃতা",
      "Answer questions about workplace conversations, announcements and messages.",
      "Parts 3 and 4: conversations between colleagues or customers, and short talks such as announcements, voicemails "
      "and tours. Each has three questions printed, so read them before the audio starts and listen for the answers in "
      "order. Some questions include a chart or schedule to look at while you listen.",
      "পার্ট ৩ ও ৪: সহকর্মী বা গ্রাহকের কথোপকথন, ঘোষণা, ভয়েসমেইল। তিনটি প্রশ্ন লেখা থাকে — অডিও শুরুর আগে পড়ে নিন।",
      "প্রশ্নের ক্রমেই সাধারণত উত্তর আসে।",
      passage=("Hello, this is Karim from Delta Office Supplies, returning your call about the printer order. I'm sorry, but the model "
               "you chose is out of stock until the twentieth. We could send you a similar model, the P-300, tomorrow at the same "
               "price, or you can wait for the original. Please call me back on extension 214 to let me know which you prefer."),
      passage_title="A voicemail",
      practice=[
          C("Who is the speaker?", "a supplier", "a customer", "a printer engineer", qt="lis_gist"),
          C("What is the problem?", "The model is out of stock.", "The printer is broken.", "The price went up.", qt="lis_detail"),
          C("What does the speaker offer?", "a similar model tomorrow", "a discount", "a free repair", qt="lis_detail"),
          T("What extension number should the listener call? (digits)", "214", qt="lis_number"),
      ],
      test=[
          C("When will the original model be available?", "on the twentieth", "tomorrow", "next year", qt="lis_detail"),
          C("How much will the P-300 cost?", "the same price", "more", "less", qt="lis_detail"),
          C("What should the listener do?", "call back with a choice", "visit the shop", "send an email", qt="lis_detail"),
          C("Listen. What will the woman probably do next?", "book a meeting room", "go home", "buy lunch",
            say="Man: The clients arrive at two. Woman: Then I'd better book a meeting room right away.", qt="lis_gist"),
          C("Listen. Where are the speakers?", "at a hotel reception", "in a hospital", "at a bus stop",
            say="Good evening. I have a reservation under the name Hasan, for two nights.", qt="lis_gist"),
      ]),
    # ------------------------------------------------------------------ READING
    X(E, "reading", 1, "medium", "TOEIC Reading: incomplete sentences", "টোয়িক রিডিং: অসম্পূর্ণ বাক্য",
      "Choose the word that completes a business sentence correctly.",
      "Part 5 has short sentences with one gap and four choices. Many test word forms (decide, decision, decisive, "
      "decisively), verb tenses, prepositions and business vocabulary. Look at the words around the gap first — often "
      "you don't need to read the whole sentence.",
      "পার্ট ৫: একটি শূন্যস্থান ও চারটি বিকল্প। বেশিরভাগই শব্দের রূপ, কাল, preposition ও ব্যবসার শব্দ। ফাঁকের আশপাশের শব্দ দেখুন।",
      "ফাঁকের আগে 'the/a' থাকলে বিশেষ্য, 'very' থাকলে বিশেষণ, ক্রিয়ার পরে প্রায়ই ক্রিয়াবিশেষণ (-ly)।",
      practice=[
          C("The manager made a quick ____ about the budget.", "decision", "decide", "decisive", "decisively", qt="rd_vocab"),
          C("Please submit your report ____ Friday.", "by", "at", "in", "on time", qt="gr_prep"),
          C("Sales have increased ____ since the new website launched.", "steadily", "steady", "steadiness", "steadied", qt="rd_vocab"),
          C("The new employees ____ next Monday.", "will start", "started", "have started", "starting", qt="gr_tense"),
      ],
      test=[
          C("All visitors must ____ at the front desk.", "register", "registration", "registered", "registering", qt="rd_vocab"),
          C("The meeting was postponed ____ the director was ill.", "because", "although", "despite", "so", qt="gr_clause"),
          C("Our office is located ____ the bank and the post office.", "between", "among", "across", "through", qt="gr_prep"),
          C("Ms Chowdhury is ____ for the marketing team.", "responsible", "responsibility", "responsibly", "respond", qt="rd_vocab"),
          C("If the order ____ today, it will arrive on Thursday.", "ships", "shipped", "will ship", "shipping", qt="gr_condition"),
      ]),
    X(E, "reading", 2, "medium", "TOEIC Reading: emails, notices and double passages", "টোয়িক রিডিং: ইমেইল, নোটিশ ও দুটি লেখা একসাথে",
      "Read workplace texts quickly and connect information across two documents.",
      "Parts 6 and 7: emails, memos, ads, forms and chats. Some sets have two or three linked texts, and one question "
      "needs information from both (for example, an ad and an email about it). Skim for the purpose first, then scan "
      "for names, dates and numbers.",
      "পার্ট ৬ ও ৭: ইমেইল, মেমো, বিজ্ঞাপন, ফর্ম। কিছু প্রশ্নে দুটি লেখার তথ্য মিলাতে হয়। আগে উদ্দেশ্য বুঝুন, তারপর নাম, তারিখ, সংখ্যা খুঁজুন।",
      "সময় কম — প্রতিটি প্রশ্নে এক মিনিটের বেশি দেবেন না।",
      passage=("ADVERTISEMENT: Riverside Hotel — Meeting rooms for hire. Small room (10 people): $80 a day. Large room (40 people): $200 a day. "
               "Free coffee for bookings of two days or more.\n\n"
               "EMAIL — To: bookings@riversidehotel.com — From: Farida Islam. I'd like to book a room for our sales team of 25 people on "
               "May 12 and 13. Please let me know if a projector is available."),
      passage_title="An advertisement and an email",
      practice=[
          C("Which room will Ms Islam need?", "the large room", "the small room", "two small rooms", qt="rd_infer", why="২৫ জন → large।"),
          C("How much will she pay in total for the room?", "$400", "$200", "$160", qt="rd_infer", why="$200 × 2 দিন।"),
          C("Will her team get free coffee?", "Yes, because she booked two days.", "No.", "Only on May 12.", qt="rd_infer"),
          C("What does Ms Islam ask about?", "a projector", "parking", "lunch", qt="rd_detail"),
      ],
      test=[
          C("What is the purpose of the email?", "to book a meeting room", "to complain", "to cancel a booking", qt="rd_gist"),
          C("How many people fit in the small room?", "10", "25", "40", qt="rd_detail"),
          C("Who is the email sent to?", "the hotel's bookings team", "the sales team", "a projector company", qt="rd_detail"),
          C("'For hire' means…", "available to rent", "for sale", "looking for workers", qt="rd_vocab"),
          C("Which information needs BOTH texts?", "the total cost", "Ms Islam's name", "the hotel's name", qt="rd_infer"),
      ]),
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "medium", "TOEIC Speaking: read aloud and describe a picture", "টোয়িক স্পিকিং: জোরে পড়া ও ছবি বর্ণনা",
      "Read a workplace text clearly and describe a photo in detail.",
      "Read a Text Aloud: an announcement or ad, with 45 seconds to prepare and 45 to read. Pause at commas, stress "
      "important words and read lists with rising-then-falling tone. Describe a Picture: 45 seconds to talk about a photo "
      "— the place, the people, what they're doing and other details.",
      "Read a Text Aloud: ঘোষণা বা বিজ্ঞাপন, ৪৫ সেকেন্ড প্রস্তুতি ও ৪৫ সেকেন্ড পড়া। কমায় থামুন, গুরুত্বপূর্ণ শব্দে জোর দিন। Describe a Picture: জায়গা, মানুষ, কাজ ও অন্য বিস্তারিত।",
      "তালিকা পড়ার সময় শেষ শব্দে স্বর নামান: 'apples, oranges, and bananas'।",
      practice=[
          S("Welcome to Green Valley Supermarket. Today, fresh fruit, bread, and dairy products are twenty percent off."),
          S("Attention, passengers. The train to Chattogram will depart from platform three in ten minutes."),
          O("Describe a picture: an office where three people are looking at a chart on a screen.", mode="speak", min=35, qt="spk_fluency"),
          C("How long do you have to describe the picture?", "45 seconds", "5 minutes", "10 seconds", qt="spk_fluency"),
      ],
      test=[
          S("Thank you for calling City Bank. For account information, please press one."),
          S("Our new branch on Main Street opens on Monday, with longer hours, free parking, and friendly staff."),
          O("Describe a picture: a busy restaurant kitchen with chefs preparing food.", mode="speak", min=35, qt="spk_fluency"),
          O("Describe a picture: people waiting at an airport check-in desk.", mode="speak", min=35, qt="spk_fluency"),
          S("In this picture, a woman is handing a document to a colleague."),
      ]),
    X(E, "speaking", 2, "medium", "TOEIC Speaking: questions, solutions and opinions", "টোয়িক স্পিকিং: প্রশ্ন, সমাধান ও মতামত",
      "Answer short questions, use information to reply, propose a solution and give an opinion.",
      "Later tasks: answer three short questions on a topic (as in a phone survey), answer questions using a schedule or "
      "agenda, propose a solution to a problem left in a voicemail, and express an opinion with reasons (60 seconds). "
      "Be direct, polite and organised.",
      "পরের কাজগুলো: তিনটি ছোট প্রশ্নের উত্তর, সময়সূচি দেখে উত্তর, ভয়েসমেইলের সমস্যার সমাধান প্রস্তাব, আর কারণসহ মতামত (৬০ সেকেন্ড)।",
      "সমাধান প্রস্তাবে: সমস্যা নিজের ভাষায় → সমাধান → কেন কাজ করবে।",
      practice=[
          O("Phone survey: How often do you shop online, and what do you usually buy?", mode="speak", min=20, qt="spk_fluency"),
          O("Propose a solution: A customer left a message saying their order arrived damaged. Respond with a solution.", mode="speak", min=40, qt="spk_polite"),
          S("I'm sorry to hear about the problem. We'll send you a replacement today."),
          O("Express an opinion (60 seconds): Is it better to work for a large company or a small one?", mode="speak", min=50, qt="spk_fluency"),
      ],
      test=[
          O("Phone survey: What do you do to stay healthy during the work week?", mode="speak", min=20, qt="spk_fluency"),
          O("Schedule: The training starts at 9:00 with a welcome talk, then a workshop at 10:30 and lunch at 12:30. A caller asks: 'What happens after the welcome talk?'",
            mode="speak", min=15, qt="spk_fluency"),
          O("Propose a solution: A colleague says the team keeps missing deadlines. Suggest what to do.", mode="speak", min=40, qt="spk_fluency"),
          O("Express an opinion: Should employees be allowed to work from home two days a week?", mode="speak", min=50, qt="spk_fluency"),
          C("When proposing a solution, start by…", "restating the problem briefly", "saying goodbye", "asking for money", qt="spk_fluency"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "medium", "TOEIC Writing: sentences from pictures and emails", "টোয়িক রাইটিং: ছবির বাক্য ও ইমেইল",
      "Write one correct sentence using two given words, and reply to a business email.",
      "Write a Sentence Based on a Picture: you get two words (for example 'box / under') and must write one grammatical "
      "sentence about the photo using both. Respond to a Written Request: read an email and reply in about 10 minutes, "
      "doing exactly what it asks (for example, ask two questions and make one request).",
      "ছবি দেখে দুটি দেওয়া শব্দ ব্যবহার করে একটি সঠিক বাক্য। Respond to a Written Request: ইমেইল পড়ে প্রায় ১০ মিনিটে উত্তর — যা চাওয়া হয়েছে ঠিক তা-ই করুন।",
      "ইমেইলে প্রতিটি নির্দেশ (দুটি প্রশ্ন, একটি অনুরোধ) আলাদা বাক্যে লিখুন, যাতে কোনোটি বাদ না যায়।",
      ["The box is under the table.", "Two workers are carrying a ladder."],
      practice=[
          T("Write one sentence using 'woman / computer' (photo: a woman typing).", "A woman is using a computer.", qt="wr_order",
            accept=["The woman is using a computer.", "A woman is typing on a computer.", "The woman is typing on a computer."]),
          T("Write one sentence using 'because / rain' (photo: people with umbrellas).", "People are carrying umbrellas because of the rain.",
            qt="wr_order", accept=["They are holding umbrellas because of the rain.", "People have umbrellas because of the rain."]),
          C("Which email opening is most suitable?", "Dear Mr Khan, Thank you for your email.", "Yo Khan!", "Hey dude,", qt="wr_style"),
          O("Reply (60+ words): A client writes asking about your company's delivery times. Answer, ask TWO questions about their order, and offer a discount for large orders.",
            min=60, qt="wr_free"),
      ],
      test=[
          T("Write one sentence using 'man / ladder' (photo: a man on a ladder).", "A man is standing on a ladder.", qt="wr_order",
            accept=["The man is standing on a ladder.", "A man is climbing a ladder.", "The man is climbing a ladder."]),
          T("Fix: 'Please find attach the invoice.'", "Please find attached the invoice.", qt="wr_mechanics",
            accept=["Please find the invoice attached."]),
          O("Reply (60+ words): Your manager asks you to organise a team lunch. Suggest a place, give a time, and ask ONE question.", min=60, qt="wr_free"),
          C("Which closing is best for a business email?", "Kind regards,", "Love,", "Cheers mate,", qt="wr_style"),
          T("Write one sentence using 'meeting / after' (photo: people leaving a meeting room).", "People are leaving after the meeting.",
            qt="wr_order", accept=["They are leaving the room after the meeting.", "The people are leaving after the meeting."]),
      ]),
    X(E, "writing", 2, "medium", "TOEIC Writing: the opinion essay", "টোয়িক রাইটিং: মতামত রচনা",
      "Write a 300-word opinion essay about a workplace or everyday issue in 30 minutes.",
      "Write an Opinion Essay: you have 30 minutes and should write at least 300 words. State your opinion clearly, give "
      "reasons with workplace examples, and organise paragraphs with linkers. Topics are practical: training, technology "
      "at work, teamwork, choosing a job.",
      "৩০ মিনিটে কমপক্ষে ৩০০ শব্দের মতামত রচনা। স্পষ্ট মতামত, কাজের উদাহরণসহ কারণ, linker দিয়ে সাজানো অনুচ্ছেদ।",
      "প্রতিটি অনুচ্ছেদে একটি কারণ + একটি বাস্তব উদাহরণ।",
      practice=[
          C("Which is the clearest opinion statement?", "I believe that teamwork is more important than individual skill.",
            "Teamwork is a word.", "Some people say things.", qt="wr_style"),
          C("Choose the linker: 'Training costs money. ____, it saves money later.'", "However", "Therefore", "For example", qt="wr_linking"),
          O("Write an introduction (50+ words): 'Do you agree that companies should pay for employees to learn new skills?'", min=50, qt="wr_free"),
          O("Write one body paragraph (70+ words) with a workplace example.", min=70, qt="wr_free"),
      ],
      test=[
          C("How many words should the TOEIC opinion essay have?", "at least 300", "about 100", "exactly 150", qt="wr_style"),
          T("Fix: 'In my opinion, the technology help workers.'", "In my opinion, technology helps workers.", qt="wr_mechanics"),
          C("Best concluding sentence:", "For these reasons, I strongly believe that flexible hours benefit everyone.", "Firstly, …", "The end.", qt="wr_style"),
          O("Write a full essay (300+ words): 'Is it better to stay in one job for a long time or to change jobs every few years?'", min=300, qt="wr_free"),
          C("Choose the linker: 'Many staff were ill. ____, the project was delayed.'", "As a result", "In contrast", "Although", qt="wr_linking"),
      ]),
]
