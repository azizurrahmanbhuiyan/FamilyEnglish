"""IELTS: our own practice in the style of each module (not real exam questions)."""

from ._x import C, O, S, T, X

E = "ielts"

LESSONS = [
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "medium", "IELTS Listening: forms, numbers and spelling", "IELTS লিসেনিং: ফর্ম, সংখ্যা ও বানান",
      "Fill in a form while you listen: names, numbers, dates and spelling.",
      "Part 1 is an everyday conversation, often someone booking or registering, and you complete a form. "
      "Read the gaps first and guess the type of answer (a number? a name? a day?). Names are often spelled out "
      "letter by letter. Watch for corrections: 'It's 25 — sorry, 35.' Write exactly what you hear and check the word limit, "
      "for example NO MORE THAN TWO WORDS AND/OR A NUMBER.",
      "পার্ট ১-এ সাধারণ কথোপকথন শুনে ফর্ম পূরণ করতে হয়। আগে খালি ঘরগুলো পড়ে নিন — কোথায় সংখ্যা, কোথায় নাম। "
      "বক্তা অনেক সময় সংশোধন করেন ('25 — sorry, 35'), শেষের তথ্যটাই লিখুন। শব্দসীমা মেনে চলুন।",
      "বানান ভুল হলে নম্বর কাটা যায়। double letter (double-s = ss) আর 'oh' মানে শূন্য — এগুলো অভ্যাস করুন।",
      ["My surname is Hossain: H-O-double-S-A-I-N.", "The course starts on the 14th of March.", "My phone number is oh-one-seven…"],
      practice=[
          T("Listen and type the surname.", "Rahman", say="My surname is Rahman. That's R-A-H-M-A-N.", qt="lis_dictation", why="R-A-H-M-A-N।"),
          T("Listen and type the number (digits).", "35", say="The room number is twenty-five. Oh, sorry, I mean thirty-five.", qt="lis_number", why="সংশোধনের পরের তথ্য: 35।"),
          C("Listen. When does the class start?", "Tuesday 9th", "Thursday 9th", "Tuesday 19th", say="The first class is on Tuesday the ninth.", qt="lis_detail", why="Tuesday the ninth।"),
          T("Listen and type the postcode.", "BS8 4JN", say="The postcode is B S 8, 4 J N.", qt="lis_dictation", accept=["bs84jn", "bs8 4jn"], why="অক্ষর ও সংখ্যা মিলিয়ে।"),
      ],
      test=[
          T("Listen and type the street name.", "Greenfield Road", say="I live at 12 Greenfield Road.", qt="lis_dictation", why="Greenfield Road।"),
          T("Listen and type the price (digits only).", "15", say="The membership costs fifteen pounds a month.", qt="lis_number", why="fifteen = 15।"),
          C("Listen. Which day does the speaker choose?", "Friday", "Monday", "Wednesday", say="Monday is full, so let's say Friday instead.", qt="lis_detail", why="Monday বাদ, Friday।"),
          T("Listen and type the email username.", "mina.kabir", say="My email is mina dot kabir at mail dot com.", qt="lis_dictation", accept=["minakabir"], why="dot = .।"),
          C("Listen. How long is the course?", "six weeks", "six months", "sixteen weeks", say="It's a short course — just six weeks.", qt="lis_number", why="six weeks।"),
      ]),
    X(E, "listening", 2, "advanced", "IELTS Listening: talks and lectures", "IELTS লিসেনিং: বক্তৃতা ও লেকচার",
      "Follow a talk, catch signpost words and answer main-idea questions.",
      "Parts 3 and 4 are about study: a discussion between students and a short lecture. Listen for signposts that tell "
      "you a new point is coming: 'firstly', 'another reason', 'on the other hand', 'to sum up'. The answers usually come "
      "in the same order as the questions. Speakers often paraphrase the question words, so listen for meaning, not the exact word.",
      "পার্ট ৩ ও ৪ পড়াশোনা নিয়ে: শিক্ষার্থীদের আলোচনা ও লেকচার। 'firstly', 'however', 'to sum up' — এই signpost শব্দে নতুন তথ্য আসে। "
      "প্রশ্নের শব্দ হুবহু শোনা যাবে না, সমার্থক শব্দে বলা হবে।",
      "শুনতে শুনতে পরের প্রশ্নে চোখ রাখুন — একটা উত্তর মিস হলে আটকে না থেকে এগিয়ে যান।",
      ["The main reason is cost.", "However, the second study found the opposite.", "To sum up, both methods work."],
      practice=[
          C("Listen. What is the talk mainly about?", "why bees matter to farming", "how to keep bees at home", "the history of honey",
            say="Today I'll explain why bees are so important to farmers: without them, many crops would not produce fruit.", qt="lis_gist", why="main idea: bees + farmers।"),
          C("Listen. Which word signals a contrast?", "however", "firstly", "for example", say="Bees are small. However, their effect on food is huge.", qt="lis_detail", why="however = বিপরীত।"),
          C("Listen. What does the speaker think?", "the second method is cheaper", "both methods cost the same", "the first method is cheaper",
            say="The first method works well, but it costs a lot. The second is far more affordable.", qt="lis_attitude", why="affordable = সস্তা।"),
          T("Listen and type the missing word: 'Plants need ____ to make seeds.'", "pollination", say="Plants need pollination to make seeds.", qt="lis_dictation", why="pollination।"),
      ],
      test=[
          C("Listen. What will the lecturer talk about next?", "the effects of pesticides", "the price of honey", "bee colours",
            say="Now that we've seen how bees pollinate, let's turn to the effects of pesticides.", qt="lis_gist", why="turn to = পরের বিষয়।"),
          C("Listen. What percentage is mentioned?", "75 percent", "57 percent", "70 percent", say="Around seventy-five percent of food crops depend partly on animal pollinators.", qt="lis_number", why="seventy-five।"),
          C("Listen. How does the student feel about the project?", "worried about the deadline", "bored", "sure it is finished",
            say="I like the topic, but honestly I'm not sure we'll finish by Friday.", qt="lis_attitude", why="not sure we'll finish = চিন্তিত।"),
          T("Listen and type the word: 'The data came from a ____.'", "survey", say="The data came from a survey of two hundred farmers.", qt="lis_dictation", why="survey।"),
          C("Listen. What is the conclusion?", "both ideas are useful", "only the first idea works", "more research is useless",
            say="To sum up, neither idea is perfect, but both are useful in different situations.", qt="lis_gist", why="to sum up → both are useful।"),
      ]),
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "medium", "IELTS Speaking Parts 1 and 2", "IELTS স্পিকিং পার্ট ১ ও ২",
      "Give full answers in Part 1 and talk for two minutes from a cue card.",
      "Part 1 (4–5 minutes): questions about you — home, work, studies, hobbies. Answer, then add a reason or example: "
      "'Yes, I do, because…'. Part 2: you get a cue card and one minute to make notes, then speak for up to two minutes. "
      "Use the card's points in order and keep going until the examiner stops you. Part 3 follows with deeper questions.",
      "পার্ট ১-এ নিজের সম্পর্কে প্রশ্ন — উত্তর দিয়ে একটি কারণ বা উদাহরণ যোগ করুন। পার্ট ২-এ কিউ কার্ড পেয়ে ১ মিনিট নোট নিয়ে প্রায় ২ মিনিট বলতে হয়। "
      "কার্ডের পয়েন্টগুলো ক্রমানুসারে বলুন।",
      "শুধু 'Yes' বা 'No' বলবেন না। থেমে গেলে 'Let me think…' বলে সময় নিন — চুপ থাকবেন না।",
      ["I live in a flat in Mirpur, which is quite busy but very convenient.", "I'd like to talk about a teacher who changed my life.",
       "What I remember most is how patient she was."],
      practice=[
          S("I'm currently studying business, and I really enjoy it because it's very practical."),
          S("I'd like to describe a journey I took to Sylhet with my family last winter."),
          C("Which is the best Part 1 answer to 'Do you like cooking?'", "Yes, I do, especially on Fridays when I make biryani for my family.",
            "Yes.", "Cooking is an activity.", qt="spk_fluency", why="উত্তর + উদাহরণ।"),
          O("Part 2: Describe a place you like to visit. Say where it is, when you go, what you do there, and why you like it.",
            mode="speak", min=60, qt="spk_fluency", why="চারটি পয়েন্টই বলুন, প্রায় ২ মিনিট।"),
      ],
      test=[
          O("Part 1: What do you usually do at the weekend?", mode="speak", min=20, qt="spk_fluency", why="উত্তর + কারণ।"),
          O("Part 1: Do you prefer reading books or watching films? Why?", mode="speak", min=20, qt="spk_fluency"),
          S("Let me think about that for a moment."),
          C("In Part 2, how long do you have to prepare?", "one minute", "five minutes", "no time", qt="spk_fluency", why="১ মিনিট নোট নেওয়ার সময়।"),
          O("Part 2: Describe a person who helped you. Say who they are, how you know them, what they did, and how you felt.",
            mode="speak", min=60, qt="spk_fluency"),
      ]),
    X(E, "speaking", 2, "advanced", "IELTS Speaking Part 3: discuss and give opinions", "IELTS স্পিকিং পার্ট ৩: আলোচনা ও মতামত",
      "Answer abstract questions with an opinion, a reason, an example and a comparison.",
      "Part 3 (4–5 minutes) asks bigger questions linked to the Part 2 topic: society, the future, advantages and disadvantages. "
      "Use a simple plan: opinion → reason → example → other side. Useful phrases: 'It depends on…', 'One reason is that…', "
      "'For instance…', 'On the other hand…'. Speculate about the future with 'I imagine…' and 'It's likely that…'.",
      "পার্ট ৩-এ সমাজ, ভবিষ্যৎ, সুবিধা-অসুবিধা নিয়ে বড় প্রশ্ন। পরিকল্পনা: মতামত → কারণ → উদাহরণ → অন্য দিক।",
      "'I think' বারবার না বলে 'In my view', 'I'd say', 'It seems to me' ব্যবহার করুন।",
      ["In my view, technology has made families closer, not further apart.", "One reason is that grandparents can video-call every day.",
       "On the other hand, some children spend too long on screens."],
      practice=[
          S("It depends on the situation, but generally I'd say yes."),
          S("For instance, in Bangladesh many people now pay with mobile banking."),
          O("Why do some people prefer to live in cities rather than villages?", mode="speak", min=40, qt="spk_fluency",
            why="মতামত, কারণ, উদাহরণ, অন্য দিক।"),
          C("Which phrase is best for speculating about the future?", "It's likely that…", "Yesterday I…", "I used to…", qt="spk_fluency"),
      ],
      test=[
          O("Do you think children should learn a second language at primary school? Why?", mode="speak", min=40, qt="spk_fluency"),
          O("What are the advantages and disadvantages of working from home?", mode="speak", min=40, qt="spk_fluency"),
          S("On the other hand, there are some clear disadvantages."),
          O("How might schools change in the next twenty years?", mode="speak", min=40, qt="spk_fluency"),
          C("Which answer gives a reason?", "I prefer trains because they're more comfortable.", "I prefer trains.", "Trains.", qt="spk_fluency"),
      ]),
    # ------------------------------------------------------------------ READING
    X(E, "reading", 1, "medium", "IELTS Reading: True, False, Not Given", "IELTS রিডিং: True, False, Not Given",
      "Decide if the text agrees, disagrees or says nothing about a statement.",
      "TRUE: the text says the same thing (often in other words). FALSE: the text says the opposite. NOT GIVEN: the text "
      "doesn't tell us. Don't use your own knowledge — only the text. Words like 'all', 'only', 'always' and 'never' in the "
      "statement are often the key to FALSE or NOT GIVEN.",
      "TRUE = লেখায় একই কথা। FALSE = লেখায় উল্টো কথা। NOT GIVEN = লেখায় নেই। নিজের জানা তথ্য ব্যবহার করবেন না।",
      "FALSE আর NOT GIVEN গুলিয়ে ফেলাই সবচেয়ে বড় ভুল। উল্টো কথা লেখা থাকলে FALSE; একেবারে না থাকলে NOT GIVEN।",
      passage=("Rooftop gardens are becoming popular in Dhaka. On top of apartment buildings, families grow vegetables such as "
               "tomatoes, chillies and spinach in pots and old containers. Researchers have found that a green roof can keep the "
               "flat below up to three degrees cooler in summer. Some building owners worry about water leaking through the roof, "
               "but a waterproof layer under the soil solves this problem. The city has started a small programme that gives "
               "advice to new rooftop gardeners, although it does not yet offer money."),
      passage_title="Gardens in the sky",
      practice=[
          C("Families grow vegetables on rooftops in Dhaka.", "TRUE", "FALSE", "NOT GIVEN", qt="rd_detail", why="প্রথম দুই বাক্যে আছে।"),
          C("A green roof makes the flat below warmer in summer.", "FALSE", "TRUE", "NOT GIVEN", qt="rd_detail", why="cooler — উল্টো।"),
          C("Rooftop gardens are cheaper than buying vegetables.", "NOT GIVEN", "TRUE", "FALSE", qt="rd_infer", why="দামের কথা নেই।"),
          C("The city programme gives money to new gardeners.", "FALSE", "TRUE", "NOT GIVEN", qt="rd_detail", why="does not yet offer money।"),
      ],
      test=[
          C("Old containers can be used as pots.", "TRUE", "FALSE", "NOT GIVEN", qt="rd_detail", why="pots and old containers।"),
          C("All building owners support rooftop gardens.", "FALSE", "TRUE", "NOT GIVEN", qt="rd_infer", why="some owners worry।"),
          C("A waterproof layer stops leaks.", "TRUE", "FALSE", "NOT GIVEN", qt="rd_detail", why="solves this problem।"),
          C("Rooftop gardens started in Dhaka before other cities.", "NOT GIVEN", "TRUE", "FALSE", qt="rd_infer", why="অন্য শহরের কথা নেই।"),
          C("In the text, 'programme' means…", "a plan of activities", "a TV show", "a computer app", qt="rd_vocab"),
      ]),
    X(E, "reading", 2, "advanced", "IELTS Reading: headings and summaries", "IELTS রিডিং: শিরোনাম ও সারাংশ",
      "Match headings to paragraphs and complete a summary with words from the text.",
      "Matching headings: read each paragraph's first and last sentence to find its main idea, then choose the heading that "
      "covers the whole paragraph, not just one detail. Summary completion: find the part of the text the summary covers, "
      "then copy the exact word(s), spelled correctly, within the word limit.",
      "শিরোনাম মেলাতে অনুচ্ছেদের প্রথম ও শেষ বাক্য পড়ুন — মূল ভাব খুঁজুন। সারাংশ পূরণে লেখা থেকে হুবহু শব্দ নিন, শব্দসীমা মেনে।",
      "একটি শব্দ মিলে গেলেই সেই শিরোনাম ঠিক নয় — পুরো অনুচ্ছেদের ভাব দেখুন।",
      passage=("A. For centuries, people in the Sundarbans have collected honey from wild bees. The work is seasonal and begins in April.\n\n"
               "B. Collecting honey is dangerous. Collectors walk deep into the forest, where tigers live, and they must climb to reach the hives.\n\n"
               "C. In recent years, some families have started keeping bees in wooden boxes near their villages. This gives them a safer income "
               "and protects the wild bee colonies.\n\n"
               "D. Scientists say that a healthy bee population also helps mangrove trees to grow, because bees carry pollen from flower to flower."),
      passage_title="Honey from the mangroves",
      practice=[
          C("Choose the best heading for paragraph B.", "The risks of the job", "A safer income", "When the season starts", qt="rd_gist", why="dangerous, tigers।"),
          C("Choose the best heading for paragraph C.", "A new, safer way", "The risks of the job", "Helping the forest", qt="rd_gist"),
          T("Complete: Honey collecting begins in ____ (one word).", "April", qt="rd_detail", why="begins in April।"),
          C("Choose the best heading for paragraph D.", "Bees and the forest's health", "An old tradition", "Dangerous animals", qt="rd_gist"),
      ],
      test=[
          C("Choose the best heading for paragraph A.", "An old tradition", "A new, safer way", "Bees and the forest's health", qt="rd_gist"),
          T("Complete: Some families now keep bees in wooden ____ (one word).", "boxes", qt="rd_detail"),
          T("Complete: Bees carry ____ between flowers (one word).", "pollen", qt="rd_detail"),
          C("Why is box beekeeping good for wild bees?", "It protects wild colonies.", "It makes more honey.", "It is cheaper.", qt="rd_infer"),
          C("'Seasonal' work happens…", "at certain times of the year", "every day", "only at night", qt="rd_vocab"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "medium", "IELTS Writing Task 1: describe a chart (and the General letter)", "IELTS রাইটিং টাস্ক ১: চার্ট বর্ণনা (ও General-এর চিঠি)",
      "Write an overview, then describe the main features and compare numbers.",
      "Academic Task 1: describe a chart, graph, table or process in at least 150 words, in about 20 minutes. Start by "
      "paraphrasing the question, then write an overview of the two or three biggest trends — this is the most important "
      "sentence. Then give details with numbers and comparisons. Don't give opinions or reasons. General Training Task 1 is "
      "a letter: cover all three bullet points and use the right tone (formal, semi-formal or informal).",
      "Academic টাস্ক ১: চার্ট বা গ্রাফ বর্ণনা, কমপক্ষে ১৫০ শব্দ। প্রশ্নটি নিজের ভাষায় লিখুন, তারপর overview (মূল প্রবণতা) — এটিই সবচেয়ে গুরুত্বপূর্ণ। "
      "মতামত দেবেন না। General Training-এ চিঠি: তিনটি বুলেট পয়েন্টই লিখুন।",
      "rise/increase, fall/drop, remain stable, peak — এই শব্দগুলো বারবার কাজে লাগে।",
      ["The chart shows how many people used buses and trains between 2015 and 2025.", "Overall, bus use fell while train use rose sharply.",
       "Train journeys peaked at 40 million in 2024."],
      practice=[
          C("Which sentence is an overview?", "Overall, internet use rose in every age group.", "In 2020, 45% of teenagers used the internet.",
            "I think the internet is useful.", qt="wr_style", why="overview = মূল প্রবণতা, সংখ্যা ছাড়া।"),
          T("Put the words in order: rose / sharply / of / the / number / students", "The number of students rose sharply",
            qt="wr_order", accept=["the number of students rose sharply."]),
          C("Which is NOT suitable in Task 1?", "In my opinion, this is bad.", "The figure doubled.", "By contrast, sales fell.", qt="wr_style", why="মতামত নয়।"),
          O("Write an overview (2 sentences) for a chart: rice prices rose from 40 to 60 taka per kg (2020–2025) while potato prices stayed at about 30 taka.",
            min=25, qt="wr_free"),
      ],
      test=[
          T("Fix the mistake: 'The sales was increased in 2020.'", "Sales increased in 2020.", qt="wr_mechanics",
            accept=["The sales increased in 2020.", "Sales rose in 2020."], why="increase নিজেই ক্রিয়া; was লাগে না।"),
          C("Which word means 'reached its highest point'?", "peaked", "dropped", "levelled off", qt="wr_style"),
          C("How many words should Task 1 have at least?", "150", "250", "100", qt="wr_style"),
          O("General Training: Write a short letter (80+ words) to your landlord. Say what is broken in your flat, how it affects you, and what you want them to do.",
            min=80, qt="wr_free", why="তিনটি পয়েন্ট + আনুষ্ঠানিক ভাষা।"),
          O("Academic: Describe this data in 4–5 sentences: Family visits to a museum — 2022: 2,000; 2023: 3,500; 2024: 3,400; 2025: 5,000.",
            min=50, qt="wr_free"),
      ]),
    X(E, "writing", 2, "advanced", "IELTS Writing Task 2: the opinion essay", "IELTS রাইটিং টাস্ক ২: মতামত রচনা",
      "Plan and write a clear four-paragraph essay of 250+ words.",
      "Task 2 is worth twice as much as Task 1, so give it 40 minutes. Read the question carefully: is it 'agree or "
      "disagree', 'discuss both views', 'advantages and disadvantages' or 'problem and solution'? Use four paragraphs: "
      "introduction (paraphrase + your position), two body paragraphs (one main idea each, with a reason and example), "
      "and a conclusion that repeats your view. Link ideas with 'Furthermore', 'However', 'As a result'.",
      "টাস্ক ২-এর নম্বর টাস্ক ১-এর দ্বিগুণ — ৪০ মিনিট দিন। চার অনুচ্ছেদ: ভূমিকা (প্রশ্ন নিজের ভাষায় + আপনার অবস্থান), "
      "দুটি মূল অনুচ্ছেদ (একটি করে ধারণা, কারণ ও উদাহরণ), উপসংহার।",
      "প্রশ্নের সব অংশের উত্তর না দিলে Task Response-এ নম্বর কমে। প্রশ্নটি দুবার পড়ুন।",
      ["Some people believe that homework should be banned in primary schools.", "I partly agree with this view.",
       "Furthermore, short daily practice helps children remember what they learn."],
      practice=[
          C("'Discuss both views and give your opinion' — what must you do?", "explain both sides and say what you think",
            "write only your opinion", "describe a chart", qt="wr_style"),
          C("Which is the best thesis statement?", "While online learning is flexible, I believe classroom learning is more effective for children.",
            "Online learning is a thing.", "There are many things to say.", qt="wr_style"),
          C("Choose the best linker: 'Exercise improves health. ____, it reduces stress.'", "Furthermore", "However", "Although", qt="wr_linking"),
          O("Write an introduction (2–3 sentences): 'Some people think everyone should learn to cook at school. Do you agree?'", min=35, qt="wr_free"),
      ],
      test=[
          C("How many words should Task 2 have at least?", "250", "150", "400", qt="wr_style"),
          C("Choose the best linker: 'Prices rose. ____, fewer people bought cars.'", "As a result", "For example", "Similarly", qt="wr_linking"),
          T("Fix the mistake: 'In other hand, cities are noisy.'", "On the other hand, cities are noisy.", qt="wr_mechanics", why="On the other hand।"),
          O("Write one body paragraph (80+ words): 'Children today spend too much time on phones. What problems does this cause, and what can parents do?'",
            min=80, qt="wr_free"),
          O("Write a full essay (250+ words): 'It is better for children to grow up in a village than in a city. To what extent do you agree?'",
            min=250, qt="wr_free", why="চার অনুচ্ছেদ, স্পষ্ট অবস্থান।"),
      ]),
]
