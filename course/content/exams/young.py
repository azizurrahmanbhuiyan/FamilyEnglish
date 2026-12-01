"""Cambridge Starters, Movers and Flyers: friendly picture-style practice for children (our own)."""

from ._x import C, O, S, T, X

E = "young"

LESSONS = [
    # ------------------------------------------------------------------ LISTENING
    X(E, "listening", 1, "easy", "Starters Listening: names, numbers and colours", "স্টার্টার্স লিসেনিং: নাম, সংখ্যা ও রং",
      "Listen and find the right person, number or colour.",
      "In Starters and Movers listening, children look at a big picture and listen. They draw lines from names to people, "
      "write a name or a number, tick the right picture, or colour things. Names are spelled out. Everything is heard twice.",
      "স্টার্টার্স ও মুভার্সে শিশুরা বড় ছবি দেখে শোনে: নাম থেকে মানুষের দিকে দাগ টানে, নাম বা সংখ্যা লেখে, ঠিক ছবিতে টিক দেয়, রং করে। সব কিছু দুবার শোনা যায়।",
      "অভিভাবক: বাসায় রঙিন পেনসিল নিয়ে খেলুন — 'Colour the ball red!'",
      ["Colour the cat orange.", "The boy with the kite is Sam.", "There are seven books on the table."],
      practice=[
          C("Listen. What colour is the ball?", "red", "blue", "green", say="Colour the ball red.", qt="lis_detail"),
          C("Listen. How many apples?", "seven", "six", "eleven", say="There are seven apples in the bag.", qt="lis_number"),
          T("Listen and write the name.", "Anna", say="Her name is Anna. A-N-N-A.", qt="lis_dictation"),
          C("Listen. Where is the cat?", "under the chair", "on the table", "in the box", say="The cat is under the chair.", qt="gr_prep"),
      ],
      test=[
          C("Listen. What is the boy holding?", "a kite", "a ball", "a book", say="The boy is holding a kite.", qt="lis_detail"),
          T("Listen and write the name.", "Tom", say="This is Tom. T-O-M.", qt="lis_dictation"),
          C("Listen. What colour is the bird?", "yellow", "purple", "black", say="Colour the bird yellow.", qt="lis_detail"),
          C("Listen. How old is Lucy?", "eight", "nine", "five", say="Lucy is eight years old.", qt="lis_number"),
          C("Listen. Where is the dog?", "next to the door", "behind the tree", "on the bed", say="The dog is next to the door.", qt="gr_prep"),
      ]),
    X(E, "listening", 2, "easy", "Movers & Flyers Listening: short stories", "মুভার্স ও ফ্লায়ার্স লিসেনিং: ছোট গল্প",
      "Follow a short conversation and choose the right picture or detail.",
      "At Movers and Flyers, the conversations are longer: a child talks to a parent or teacher about a day out, a "
      "birthday or a holiday. Children choose pictures, match days to activities and write words. Listen for days, "
      "places and what people liked best.",
      "মুভার্স ও ফ্লায়ার্সে কথোপকথন একটু লম্বা: ছুটি, জন্মদিন বা বেড়ানো নিয়ে। দিন, জায়গা ও কী সবচেয়ে ভালো লেগেছে — খেয়াল করুন।",
      "অভিভাবক: সপ্তাহের দিনগুলো দিয়ে ছোট খেলা খেলুন — 'What did you do on Monday?'",
      passage=("Mum: Did you have a good week at the summer club, Rafi?\nRafi: Yes! On Monday we went swimming with our teacher. "
               "On Wednesday we made a robot out of boxes. That was my favourite day!\nMum: And on Friday?\n"
               "Rafi: We had a picnic in the park, but it rained, so we ate inside."),
      passage_title="Rafi's week",
      practice=[
          C("What did Rafi do on Monday?", "went swimming with a teacher", "made a robot", "had a picnic", qt="lis_detail"),
          C("What was his favourite day?", "Wednesday", "Monday", "Friday", qt="lis_detail"),
          C("What did they make?", "a robot", "a kite", "a cake", qt="lis_detail"),
          C("Why did they eat inside on Friday?", "It rained.", "It was cold.", "The park was closed.", qt="lis_detail"),
      ],
      test=[
          C("Where did they have the picnic?", "in the park", "at the beach", "at school", qt="lis_detail"),
          C("Who is Rafi talking to?", "his mum", "his teacher", "his friend", qt="lis_gist"),
          T("What did they make the robot out of? (one word)", "boxes", qt="lis_detail"),
          C("Listen. Where are they going on Saturday?", "to the zoo", "to the cinema", "to school",
            say="On Saturday we're going to the zoo to see the elephants!", qt="lis_detail"),
          C("Listen. What does the girl want for her birthday?", "a bike", "a phone", "a puppy",
            say="For my birthday I really want a new bike.", qt="lis_detail"),
      ]),
    # ------------------------------------------------------------------ READING
    X(E, "reading", 1, "easy", "Starters & Movers Reading: look and read", "স্টার্টার্স ও মুভার্স রিডিং: দেখো আর পড়ো",
      "Read short sentences and decide yes or no, or choose the right word.",
      "Children look at a picture and read sentences: 'There are two birds in the tree.' They write yes or no. They "
      "also match words to definitions ('You can read this.' → a book) and complete a short story with words from a box.",
      "শিশুরা ছবি দেখে বাক্য পড়ে 'yes' বা 'no' লেখে, শব্দের সাথে অর্থ মেলায় ('You can read this.' → a book), আর বাক্স থেকে শব্দ নিয়ে ছোট গল্প পূরণ করে।",
      "অভিভাবক: ঘরের জিনিস দেখিয়ে সত্য-মিথ্যা খেলুন — 'The clock is on the wall. Yes or no?'",
      passage="In the picture: a garden. Two children are playing football. A cat is sleeping under a tree. There are three flowers.",
      passage_title="Look at the garden",
      practice=[
          C("Two children are playing football.", "yes", "no", qt="rd_detail"),
          C("A dog is sleeping under the tree.", "no", "yes", qt="rd_detail"),
          C("There are three flowers.", "yes", "no", qt="rd_detail"),
          C("'You can read this.' What is it?", "a book", "a ball", "a chair", qt="rd_vocab"),
      ],
      test=[
          C("'You wear these on your feet.'", "shoes", "a hat", "gloves", qt="rd_vocab"),
          C("'This animal says moo.'", "a cow", "a duck", "a cat", qt="rd_vocab"),
          C("The cat is sleeping.", "yes", "no", qt="rd_detail"),
          C("'You eat breakfast in the…'", "morning", "night", "evening", qt="rd_vocab"),
          C("'This is in the sky at night.'", "the moon", "the sun", "a car", qt="rd_vocab"),
      ]),
    X(E, "reading", 2, "easy", "Flyers Reading: a short story", "ফ্লায়ার্স রিডিং: ছোট গল্প",
      "Read a story and answer questions about it.",
      "At Flyers, children read a longer story and choose the best answers, complete sentences with one or two words "
      "from the story, and choose a good title. Read the whole story once first, then find each answer.",
      "ফ্লায়ার্সে লম্বা গল্প পড়ে উত্তর বাছাই, গল্প থেকে এক-দুই শব্দে বাক্য পূরণ, আর ভালো শিরোনাম বাছাই করতে হয়।",
      "অভিভাবক: গল্প পড়ার পর জিজ্ঞেস করুন — 'Who? Where? What happened?'",
      passage=("Last Saturday, Mina and her grandfather went to the river to look for birds. Grandpa brought his old binoculars and a "
               "notebook. They saw a kingfisher with bright blue feathers sitting on a branch. Mina drew a picture of it in the notebook. "
               "On the way home, it started to rain, so they ran to a tea shop and drank hot tea until the rain stopped."),
      passage_title="The blue bird",
      practice=[
          C("Who went to the river with Mina?", "her grandfather", "her teacher", "her brother", qt="rd_detail"),
          C("What colour were the kingfisher's feathers?", "bright blue", "red", "brown", qt="rd_detail"),
          T("Mina drew a ____ of the bird. (one word)", "picture", qt="rd_detail"),
          C("Why did they go into the tea shop?", "It started to rain.", "They were hungry.", "They were tired.", qt="rd_detail"),
      ],
      test=[
          C("What did Grandpa bring?", "binoculars and a notebook", "a camera and a phone", "a ball", qt="rd_detail"),
          T("The kingfisher was sitting on a ____. (one word)", "branch", qt="rd_detail"),
          C("When did they go?", "last Saturday", "on Monday", "yesterday evening", qt="rd_detail"),
          C("What is the best title?", "Bird-watching with Grandpa", "A Rainy School Day", "Mina's New Shoes", qt="rd_gist"),
          C("What did they drink?", "hot tea", "cold juice", "milk", qt="rd_detail"),
      ]),
    # ------------------------------------------------------------------ WRITING
    X(E, "writing", 1, "easy", "Starters & Movers Writing: words and short answers", "স্টার্টার্স ও মুভার্স রাইটিং: শব্দ ও ছোট উত্তর",
      "Spell picture words correctly and answer questions about a picture.",
      "Children write words for pictures (with the letters mixed up or partly given) and answer questions about a picture "
      "with one word or a short phrase: 'What is the girl doing?' → 'reading'. Spelling must be correct.",
      "শিশুরা ছবির শব্দ লেখে (এলোমেলো অক্ষর সাজিয়ে) আর ছবি নিয়ে এক শব্দে বা ছোট বাক্যে উত্তর দেয়। বানান সঠিক হতে হবে।",
      "অভিভাবক: চুম্বক অক্ষর বা কাগজের অক্ষর দিয়ে শব্দ বানানোর খেলা খেলুন।",
      practice=[
          T("Unscramble: a-t-c (an animal)", "cat", qt="wr_spelling"),
          T("Unscramble: l-l-a-b (a toy)", "ball", qt="wr_spelling"),
          T("Unscramble: p-l-a-p-e (a fruit)", "apple", qt="wr_spelling"),
          T("Picture: a girl reading a book. What is the girl doing?", "reading", qt="wr_spelling", accept=["reading a book", "she is reading"]),
      ],
      test=[
          T("Unscramble: g-o-d (an animal)", "dog", qt="wr_spelling"),
          T("Unscramble: s-h-o-u-e (a building)", "house", qt="wr_spelling"),
          T("Unscramble: n-a-a-b-n-a (a fruit)", "banana", qt="wr_spelling"),
          T("Picture: a boy kicking a ball. What is the boy doing?", "playing football", qt="wr_spelling",
            accept=["kicking a ball", "he is playing football", "playing"]),
          T("Picture: three cars. How many cars are there? (word)", "three", qt="wr_spelling", accept=["3"]),
      ]),
    X(E, "writing", 2, "easy", "Flyers Writing: a picture story", "ফ্লায়ার্স রাইটিং: ছবির গল্প",
      "Write a short story (20+ words) from three pictures.",
      "At Flyers, children look at three pictures and write a short story of 20 words or more. A good story says who, "
      "where and what happened in each picture, using the past tense and words like 'first', 'then' and 'in the end'.",
      "ফ্লায়ার্সে তিনটি ছবি দেখে কমপক্ষে ২০ শব্দের গল্প। প্রতিটি ছবিতে কে, কোথায়, কী ঘটল — অতীত কালে, 'first', 'then', 'in the end' দিয়ে।",
      "অভিভাবক: ঘুমানোর আগে শিশুকে দিয়ে দিনের তিনটি ঘটনা 'First… Then… In the end…' বলিয়ে নিন।",
      ["First, Sara found a small puppy in the rain.", "Then she took it home and gave it some milk.", "In the end, the puppy fell asleep."],
      practice=[
          C("Which word starts a story?", "First", "Because", "But", qt="wr_linking"),
          T("Make it past: 'They play in the park.'", "They played in the park.", qt="gr_tense"),
          T("Make it past: 'She goes to the shop.'", "She went to the shop.", qt="gr_tense"),
          O("Write 20+ words: Picture 1 — a boy finds a kite in a tree. Picture 2 — his dad helps him. Picture 3 — they fly it together.",
            min=20, qt="wr_free"),
      ],
      test=[
          T("Make it past: 'We eat ice cream.'", "We ate ice cream.", qt="gr_tense"),
          C("Which word ends a story?", "In the end", "First", "Next morning", qt="wr_linking"),
          O("Write 20+ words: Picture 1 — a girl plants a seed. Picture 2 — she waters it every day. Picture 3 — a big flower grows.",
            min=20, qt="wr_free"),
          O("Write 20+ words: Picture 1 — a family goes to the beach. Picture 2 — they build a sandcastle. Picture 3 — a wave knocks it down and they laugh.",
            min=20, qt="wr_free"),
          T("Fix: 'Yesterday I go to school.'", "Yesterday I went to school.", qt="gr_tense"),
      ]),
    # ------------------------------------------------------------------ SPEAKING
    X(E, "speaking", 1, "easy", "Starters Speaking: point, name and answer", "স্টার্টার্স স্পিকিং: দেখাও, নাম বলো, উত্তর দাও",
      "Answer simple questions about a picture and about yourself.",
      "The examiner shows a picture and asks: 'Where's the ball?', 'What's this?', 'What colour is it?'. Then simple "
      "questions about the child: 'How old are you?', 'What's your favourite food?'. One-word answers are fine at Starters, "
      "but short sentences are even better.",
      "পরীক্ষক ছবি দেখিয়ে জিজ্ঞেস করেন: 'Where's the ball?', 'What colour is it?'। তারপর শিশুকে নিয়ে প্রশ্ন: 'How old are you?'। এক শব্দে উত্তর চলে, ছোট বাক্য আরও ভালো।",
      "অভিভাবক: শিশুকে উত্তর দিতে উৎসাহ দিন, ভুল ধরবেন না — আত্মবিশ্বাসই আসল।",
      practice=[
          S("I'm seven years old."),
          S("My favourite food is mango."),
          S("The ball is under the table."),
          O("Answer: What's your name, and what do you like doing?", mode="speak", min=6, qt="spk_fluency"),
      ],
      test=[
          S("It's a big red bus."),
          S("I've got one brother and one sister."),
          O("Answer: What's your favourite animal? Why?", mode="speak", min=5, qt="spk_fluency"),
          O("Answer: What colour is your school bag?", mode="speak", min=4, qt="spk_fluency"),
          S("The bird is in the tree."),
      ]),
    X(E, "speaking", 2, "easy", "Movers & Flyers Speaking: differences and a story", "মুভার্স ও ফ্লায়ার্স স্পিকিং: পার্থক্য ও গল্প",
      "Find differences between two pictures and tell a picture story.",
      "At Movers and Flyers, children find differences between two pictures ('In my picture the door is red, but in your "
      "picture it's blue'), tell a short story from a set of pictures, and answer questions about their life.",
      "মুভার্স ও ফ্লায়ার্সে দুটি ছবির পার্থক্য বলা ('In my picture… but in your picture…'), ছবির গল্প বলা, আর নিজের জীবন নিয়ে প্রশ্নের উত্তর।",
      "অভিভাবক: দুটি একই রকম জিনিস রেখে 'Spot the difference' খেলুন।",
      practice=[
          S("In my picture, the door is red, but in your picture it's blue."),
          S("Here there are two cats, but there there's only one."),
          O("Tell a story: a girl loses her hat in the wind, a dog finds it, and she gives the dog a biscuit.", mode="speak", min=20, qt="spk_fluency"),
          O("Answer: What did you do last weekend?", mode="speak", min=10, qt="spk_fluency"),
      ],
      test=[
          S("In my picture, the man is sitting, but in your picture he's standing."),
          O("Tell a story: a boy forgets his lunch, his friend shares sandwiches, and they laugh together.", mode="speak", min=20, qt="spk_fluency"),
          O("Answer: Where do you like to go on holiday?", mode="speak", min=10, qt="spk_fluency"),
          O("Answer: What do you want to be when you grow up?", mode="speak", min=10, qt="spk_fluency"),
          C("Which sentence shows a difference?", "My car is green, but your car is yellow.", "I like cars.", "This is a car.", qt="spk_fluency"),
      ]),
]
