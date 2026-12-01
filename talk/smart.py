"""Listening replies for Talk when the AI is off, over its daily limit, or the AI call fails.

It never just reads the next line. It looks at what the learner actually said:
- what kind of message it is (greeting, question back to the tutor, "I don't know", Bangla, one word, goodbye …);
- which topic it is about (family, food, school, work, sport, travel …), even if that is not today's topic;
- a phrase to echo back ("I like cricket" → "Cricket — nice!").
Then it builds a short reply: a reaction to the learner's words + one follow-up question about the
learner's own topic (never one already asked in this talk). Role-plays react first, then move the
scene on with the next line, so the learner still reaches the goal. All wording is our own.
"""

import random
import re

BANGLA = re.compile(r"[ঀ-৿]")
WORD = re.compile(r"[a-z']+")

# topic: (keywords, reactions — {w} is the learner's word, follow-up questions, tutor's own short answer)
TOPICS = {
    "family": ({"mother", "mum", "mom", "ammu", "father", "dad", "abbu", "brother", "sister", "son", "daughter", "wife",
                "husband", "family", "children", "kids", "baby", "grandmother", "grandfather", "grandma", "grandpa", "parents",
                "cousin", "uncle", "aunt", "nephew", "niece"},
               ["Your {w} sounds lovely.", "It's nice to hear about your {w}.", "Family is so important."],
               ["What do you like doing together as a family?", "Who are you closest to in your family? Why?",
                "What does your {w} do every day?", "What's a happy memory you have with your family?"],
               "I come from a big, noisy family, and I love it."),
    "food": ({"food", "eat", "eating", "rice", "biryani", "khichuri", "fish", "chicken", "beef", "mutton", "curry", "dal",
              "bread", "tea", "coffee", "mango", "fruit", "vegetables", "pizza", "burger", "cake", "sweets", "breakfast", "lunch",
              "dinner", "cook", "cooking", "hungry", "delicious", "tasty", "spicy", "restaurant", "pitha", "noodles", "egg", "milk"},
             ["Mmm, {w} sounds delicious!", "Oh, I love {w} too.", "{W} — good choice!"],
             ["Who cooks at home in your family?", "What's the best thing you've ever eaten?", "Do you like spicy food?",
              "Can you tell me how to make your favourite dish?", "What do you usually have for breakfast?"],
             "I love a simple plate of rice, dal and fried fish."),
    "school": ({"school", "class", "teacher", "exam", "test", "homework", "study", "studying", "subject", "maths", "math",
                "science", "english", "bangla", "history", "university", "college", "student", "lesson", "marks", "result"},
               ["{W} can be busy, but it's important.", "Ah, {w}! Tell me more.", "Good for you — learning is great."],
               ["What's your favourite subject, and why?", "Who is your favourite teacher?", "How do you prepare for exams?",
                "What do you find difficult at school?", "What do you do after school?"],
               "My favourite subject was always English, of course!"),
    "work": ({"work", "job", "office", "boss", "colleague", "bank", "company", "business", "shop", "salary", "meeting",
              "manager", "customer", "career", "working", "duty", "factory"},
             ["Work can keep us very busy.", "That sounds like an interesting job.", "{W} — I see."],
             ["What do you enjoy most about your work?", "What does a normal working day look like for you?",
              "How do you get to work?", "What would you like to do in the future?"],
             "I teach English, and I love meeting new learners like you."),
    "sport": ({"cricket", "football", "badminton", "sport", "sports", "play", "playing", "match", "team", "game", "win", "won",
               "run", "running", "swim", "swimming", "gym", "exercise", "walk", "walking", "cycling", "bike", "tennis"},
              ["{W}! That's fun.", "I love watching {w}.", "Staying active is great."],
              ["Who is your favourite player?", "Do you prefer playing or watching?", "How often do you play?",
               "Did your team win the last match?"],
              "I'm a big cricket fan, but I'm terrible at playing it!"),
    "weather": ({"weather", "rain", "raining", "rainy", "hot", "cold", "winter", "summer", "monsoon", "sunny", "cloudy",
                 "storm", "fog", "foggy", "wind", "season"},
                ["Oh, the {w}!", "Yes, the weather really changes our day.", "{W} — I know what you mean."],
                ["What's your favourite season, and why?", "What do you like to do on a rainy day?",
                 "How do you stay cool when it's very hot?"],
                "I love the first rain of the monsoon — the smell is wonderful."),
    "travel": ({"travel", "trip", "holiday", "visit", "visited", "went", "village", "beach", "sea", "hill", "hills",
                "sylhet", "chattogram", "cox's", "coxs", "bazar", "dhaka", "abroad", "country", "train", "bus", "plane",
                "flight", "tour", "hotel", "travelling", "traveling", "travelled", "trips", "holidays", "gardens"},
               ["{W} — how exciting!", "I'd love to go there.", "That sounds like a great trip."],
               ["What did you like most there?", "Who did you go with?", "Where would you like to go next?",
                "How did you travel there?"],
               "My dream trip is to see the tea gardens in Sylhet again."),
    "media": ({"film", "films", "movie", "movies", "cartoon", "cartoons", "tv", "drama", "series", "youtube", "song", "songs",
               "music", "sing", "singing", "singer", "dance", "book", "books", "read", "reading", "story", "stories", "draw",
               "drawing", "paint", "painting"},
              ["Nice — great choice!", "Oh, I like that too.", "That's a great way to relax."],
              ["What's your favourite one?", "Can you tell me what it's about?", "Who do you enjoy it with?",
               "How often do you do that?"],
              "I like reading short stories before bed."),
    "animals": ({"cat", "cats", "dog", "dogs", "bird", "birds", "pet", "pets", "cow", "goat", "fish", "animal", "animals",
                 "zoo", "tiger", "elephant", "rabbit", "parrot"},
                ["Aw, {w}s are lovely!", "I like {w}s too.", "Animals make us happy."],
                ["Do you have a pet? What's its name?", "What's your favourite animal, and why?",
                 "Have you been to the zoo?"],
                "I'd love to have a cat one day."),
    "tech": ({"phone", "mobile", "computer", "laptop", "internet", "app", "game", "games", "online", "facebook", "video",
              "videos", "coding", "ai"},
             ["{W} — very useful!", "Technology is everywhere now.", "Ah, {w}!"],
             ["How many hours a day do you use your {w}?", "What's your favourite app?", "Do you think we use phones too much?"],
             "I use my phone a lot, but I try to stop before bed."),
    "festival": ({"eid", "puja", "pohela", "boishakh", "christmas", "festival", "wedding", "birthday", "party", "celebrate",
                  "celebration", "holiday", "gift", "gifts"},
                 ["{W} is such a happy time!", "I love {w}.", "Celebrations are the best."],
                 ["How do you celebrate it?", "What special food do you eat then?", "What was your best {w} ever?"],
                 "My favourite part of any celebration is the food!"),
    "feelings": ({"happy", "sad", "tired", "bored", "angry", "worried", "nervous", "excited", "sick", "ill", "fever",
                  "headache", "lonely", "scared", "afraid", "stressed", "busy"},
                 ["I'm glad you told me.", "Thank you for sharing how you feel.", "I understand."],
                 ["What usually helps you feel better?", "What made you feel that way?", "What's something that makes you smile?"],
                 "When I feel tired, a cup of tea and a short walk help me."),
    "home": ({"home", "house", "flat", "room", "garden", "kitchen", "neighbour", "neighbours", "area", "live", "living"},
             ["Home is the best place.", "Your {w} sounds nice.", "Ah, your {w}."],
             ["What's your favourite place in your home?", "What is your area like?", "What would you change about your home?"],
             "I live in a small flat with lots of plants."),
    "friends": ({"friend", "friends", "best", "classmate", "classmates", "together"},
                ["Friends are so important.", "It's great to have good friends.", "Nice!"],
                ["What do you and your friends like to do?", "How did you meet your best friend?", "What makes a good friend?"],
                "My best friend and I have known each other since school."),
    "future": ({"want", "dream", "future", "plan", "plans", "become", "hope", "will", "tomorrow", "next", "goal"},
               ["That's a great goal.", "I hope it happens for you!", "Sounds like a good plan."],
               ["What will you need to do to get there?", "Why is that important to you?", "When would you like to do it?"],
               "My goal is to help every family speak English with confidence."),
}

GREET = re.compile(r"^(hi|hello|hey|good (morning|afternoon|evening)|assalamu|salam|salaam)\b")
BYE = re.compile(r"\b(bye|goodbye|good night|see you|i have to go|i must go|that's all)\b")
DONT_KNOW = re.compile(r"\b(i don'?t know|not sure|no idea|don'?t understand|didn'?t understand|what do you mean|pardon|sorry\?|repeat)\b")
THANKS = re.compile(r"\b(thank you|thanks|thank u)\b")
ASK_BACK = re.compile(r"\b(what about you|and you|how about you|do you|are you|have you|what do you|what's your|what is your|where do you|did you)\b")
HOW_ARE = re.compile(r"\bhow are you\b")
YES_NO = re.compile(r"^(yes|yeah|yep|no|nope|not really|of course|sure|ok|okay)[.!]?$")
WANT = re.compile(r"\b(?:i want to (?:be|become)|i'd like to (?:be|become)|i want|i'd like|i would like|i need|can i have|could i have|i'll have|i will have|i'll take|"
                  r"give me|i'm looking for|i am looking for|i like|i love|i enjoy|i prefer|my favou?rite (?:[a-z]+ )?is|i play|i went to)\s+"
                  r"(?:to\s+)?(?:a |an |the |some |my )?([a-z' -]{2,40}?)(?=$|[,.!?]| please| because| and| but| with| every| today| yesterday| last| this| next| on | in | at )")

EASY = {"family": "Who do you live with?", "food": "Do you like rice or bread more?", "school": "Do you like school?",
        "work": "Do you like your job?", "sport": "Do you like cricket?", "weather": "Is it hot or cold today?",
        "travel": "Do you like to travel?", "media": "Do you like films?", "animals": "Do you like cats or dogs?",
        "tech": "Do you have a phone?", "festival": "Do you like Eid?", "feelings": "Are you happy today?",
        "home": "Is your home big or small?", "friends": "Do you have a best friend?", "future": "What do you want to be?"}


def _words(text):
    return WORD.findall((text or "").lower())


SAD = {"sad", "tired", "sick", "ill", "fever", "headache", "lonely", "scared", "afraid", "worried", "stressed", "angry", "bored"}


def topic_of(text, default=None):
    """(topic key, the learner's word that matched) — the topic with the most keyword hits.
    How the learner feels comes first: if they say they are tired or sad, we respond to that."""
    ws = _words(text)
    feel = [w for w in ws if w in SAD]
    if feel:
        return "feelings", feel[0]
    best, hits, word = default, 0, ""
    for key, (kw, *_) in TOPICS.items():
        found = [w for w in ws if w in kw]
        if key == "future" and len(found) == 1 and found[0] == "will":
            found = []
        if len(found) > hits:
            best, hits, word = key, len(found), found[0]
    return best, word


def wanted(text):
    text = text or ""
    m = WANT.search(text.lower())
    if not m:
        return ""
    thing = text[m.start(1):m.end(1)].strip(" -")
    return thing if 2 <= len(thing) <= 40 and thing.lower() not in ("it", "that", "this", "you") else ""


def _asked(messages):
    return " ".join(m["content"] for m in messages if m.get("role") == "assistant")


def _pick(rng, options, asked, **fmt):
    fresh = [o for o in options if o.split("{")[0][:25] not in asked]
    o = rng.choice(fresh or options)
    w = fmt.get("w", "") or "that"
    return o.replace("{w}", w).replace("{W}", w[:1].upper() + w[1:])


def _scene_reaction(text, rng):
    t = text.lower()
    thing = wanted(text)
    nums = re.findall(r"\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\b", t)
    if thing and re.search(r"\b(want|like|have|take|need|give me|looking for)\b", t):
        return rng.choice([f"{thing[:1].upper() + thing[1:]}, sure.", f"OK, {thing}.", f"Right — {thing}. No problem."])
    if nums:
        return rng.choice([f"{nums[0]} — got it.", f"OK, {nums[0]}."])
    if THANKS.search(t):
        return "You're welcome!"
    if DONT_KNOW.search(t):
        return "No problem, let me say it more simply."
    if YES_NO.match(t.strip()):
        return rng.choice(["Great.", "OK.", "Alright."])
    return rng.choice(["I see.", "OK.", "Right.", "Sure."])


def reply(session, text, next_line=None, daily_openers=()):
    """A short reply that responds to `text`.

    session: TalkSession (uses kind, persona, messages, pk)
    next_line: for role-plays/articles, the next scripted line to move the conversation on (may be None)
    daily_openers: extra topic questions for daily talks
    Returns (reply, done).
    """
    rng = random.Random(f"{session.pk}-{len(session.messages)}")
    t = (text or "").strip()
    low = t.lower()
    asked = _asked(session.messages)

    if BYE.search(low):
        return "It was lovely talking with you! Tap 'Finish' to see your report.", True

    if BANGLA.search(t) and not _words(t):
        return ("No problem — try to say it in English, even just a few words. For example: "
                "'I like …', 'I went to …' or 'My favourite … is …'."), False

    if session.kind in ("roleplay", "custom"):
        react = _scene_reaction(t, rng)
        if next_line:
            generic = react in ("I see.", "OK.", "Right.", "Sure.", "Great.", "Alright.")
            if generic and re.match(r"(sure|ok|okay|right|great|of course|certainly|thank|perfect|no problem|alright|lovely|good|fine|yes)\b",
                                    next_line.lower()):
                return next_line, False
            return f"{react} {next_line}", False
        return f"{react} Thank you — that's the end of this role-play. Tap 'Finish' to see your report.", True

    topic, word = topic_of(t)
    who_topic = topic_of(asked[-200:])[0]
    react = ""
    if GREET.match(low):
        react = "Hello! Nice to hear from you."
    elif HOW_ARE.search(low):
        react = "I'm very well, thank you for asking!"
    elif THANKS.search(low):
        react = "You're welcome!"

    if DONT_KNOW.search(low):
        easy = EASY.get(topic or who_topic or "", "What do you like doing at the weekend?")
        return f"That's okay! Let me ask in an easier way. {easy}", False

    if ASK_BACK.search(low) and not react:
        mine = TOPICS[topic or who_topic][3] if (topic or who_topic) in TOPICS else "I enjoy talking with you!"
        react = mine

    n = len(_words(t))
    if n <= 3 and not react and session.kind == "article" and next_line:
        return f"OK! {next_line}", False
    if n <= 3 and not react:
        if YES_NO.match(low):
            react = rng.choice(["Oh, really? Why?", "Interesting! Can you tell me why?"])
            return f"{react} Try a full sentence, like 'Yes, because …'.", False
        thing = t.strip(" .!?")
        return (f"{thing[:1].upper() + thing[1:]} — nice! Can you tell me a bit more? "
                f"Try a full sentence, like 'I like … because …'."), False

    thing = wanted(t)
    if not react and topic == "feelings":
        react = (f"Oh, I'm sorry you feel {word}." if word in SAD else f"{word[:1].upper() + word[1:]} — that's great to hear!")
    if not react:
        if thing:
            cap = thing[:1].upper() + thing[1:]
            react = rng.choice([f"{cap} — how lovely!", f"Oh, {thing}! That's nice.", f"{cap} — great!"])
        elif topic:
            react = _pick(rng, TOPICS[topic][1], asked, w=word)
        else:
            react = rng.choice(["That's interesting!", "I see — thank you for telling me.", "Nice!"])

    if session.kind == "article" and next_line:
        return f"{react} {next_line}", False
    if topic:
        q = _pick(rng, TOPICS[topic][2], asked, w=word)
    else:
        fresh = [q for q in daily_openers if q[:25] not in asked]
        q = fresh[0] if fresh else (next_line or "Can you tell me more about that?")
    return f"{react} {q}", False
