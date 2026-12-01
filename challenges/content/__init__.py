"""The twelve 30-day challenges. All content is written for FamilyEnglish."""

from . import (adv_collocations, adv_grammar, adv_listening, adv_vocab, business, business_listening, idioms,
               int_collocations, int_listening, int_vocab, phrasal_verbs, tenses)

LEVELS = [("found", "Foundations", "ভিত্তি"), ("inter", "Intermediate", "মাঝারি"),
          ("adv", "Advanced", "উচ্চতর"), ("work", "English for work", "কাজের ইংরেজি")]

CHALLENGES = [m.CHALLENGE for m in (tenses, int_listening, int_vocab, int_collocations, phrasal_verbs, idioms,
                                     adv_listening, adv_vocab, adv_collocations, adv_grammar, business,
                                     business_listening)]
BY_SLUG = {c["slug"]: c for c in CHALLENGES}
