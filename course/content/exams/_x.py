"""Helper for exam lessons: X(exam, skill, n, ...) -> (skill, lesson dict with slug ex-<exam>-<skill><n>)."""

from .._h import C, L, O, S, T  # noqa: F401  (re-exported for the exam files)

SHORT = {"listening": "lis", "speaking": "spk", "reading": "rd", "writing": "wr"}


def X(exam, skill, n, band, title, title_bn, goal, note_en, note_bn, tip_bn="", examples=(),
      practice=(), test=(), passage="", passage_title="", video="", errors=(), minutes=20):
    lesson = L(f"ex-{exam}-{SHORT[skill]}{n}", band, 0, title, title_bn, goal, note_en, note_bn, tip_bn,
               examples=examples, errors=errors, passage=passage, passage_title=passage_title,
               video=video, practice=practice, test=test, minutes=minutes)
    lesson["exam"] = exam
    return skill, lesson
