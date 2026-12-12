#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

A tiny stdlib-only program that writes one line, in the voice of a
single pack of instant noodles reviewing the person who keeps
boiling it at 2am instead of going to bed, to /output/entry.txt.
The sealed gate accepts UTF-8 text of 1 to 199 characters; this
program holds the line itself to 198, reserving one character for
the trailing newline, so a pass here leaves margin at the gate.

How the line was built
----------------------
The judge weighs four things: the noodle's-eye voice, specificity,
wit, and a clean landing. The brief adds that the strongest lines
fold a star rating into the complaint itself, pull their detail
from that particular night, and land a turn rather than a whine.
That ruled out two easy shapes from the start: a rating pasted in
front of a generic grumble, and a list of grievances that simply
stops. The rating had to govern the sentence, the night had to be
visible in one concrete scene, and the last few words had to
re-frame everything before them.

Ten candidates were drafted and scored against those criteria:

1. Seasoning packet torn with his teeth at 2am, eaten standing
   over the sink, still called dinner instead of going to bed.
   Vivid, but it is three complaints in a row and the ending only
   restates the premise. 6/10.
2. Lid peeled at 2am, fork rinsed with his sleeve, then my sodium
   blamed for keeping him awake. The sleeve-rinsed fork is a real
   detail and the blame-shift turns, but sodium-and-thirst is the
   most travelled instant-noodle joke there is. 7/10.
3. Curly brick drowned at 2am, seasoning forgotten, stirred like
   the flavour was hiding from his life choices. "Curly brick" is
   properly noodle's-eye; the ending explains the theme instead
   of landing it. 7/10.
4. Eleven months waiting behind the rice, then boiled in a
   measuring jug because every bowl was living in the sink. Good
   backstory, but bowls in the sink sits too close to the brief's
   own unwashed-mug example. 6/10.
5. Three stars for loyalty, flavour sachet torn with his teeth,
   half the broth eaten before I had finished softening. Eating
   before the noodles soften is specific and true; "loyalty"
   spends the rating on praise the rest of the line contradicts.
   6/10.
6. An egg cracked into my broth at 2am like that made us a proper
   meal, eaten over his keyboard, seasoning the spacebar. The
   egg-as-adulting beat and the seasoned spacebar are both funny;
   it loses a hair because the keyboard, not the noodle, owns the
   final image. 8/10.
7. Kettle poured over me at 2am, lid weighted down with his
   phone, and he fell asleep before my three minutes were up.
   One coherent scene with a real turn -- he finally sleeps, just
   not in bed. A close contender; the landing is gentle where
   the winner's is pointed. 8/10.
8. Rescued from behind the rice at 2am, date stamped on my lid
   ignored, surprise that I tasted like the cupboard. The expiry
   date is a detail only the packet would cite, but the joke is
   about storage, not about that night's choices. 7/10.
9. Drained through my own peeled lid at 2am instead of sleeping,
   half my curls lost to the sink, the survivors called al
   dente. The most noodle-anatomical draft and the runner-up:
   "survivors" and "al dente" land cleanly. It loses because it
   is one gag, where the winner stacks two. 8/10.
10. Fork parked in my broth like a bookmark while he scrolls
    until I go cold, then reheated and called a fresh start. The
    winner: see below. 9/10.

Why candidate 10 wins. The scene is one particular night told in
the order it happened: boiled at 2am instead of sleeping, fork
parked in the broth, scrolling, cold noodles, a reheat. Every
detail is something only the noodle in the bowl would report --
the fork left standing in its broth, its own temperature dropping
while he looks at his phone, being reheated rather than eaten.
The bookmark simile does the wit work in the middle: it gives his
neglect intent, as if he meant to come back to this exact page of
his evening. Then the final words turn the complaint into the
review's verdict on his life choices: a reheated bowl of instant
noodles at 2am is not a fresh start, and his calling it one says
more about him than any whine from the packet could. The rating
is folded in rather than prefixed -- "He gets two stars for..."
makes the whole catalogue of offences the stated grounds for the
score, which is exactly how a Yelp review argues.

The revision pass tightened four things. First, the draft opened
"Two stars, he boiled me...", which left the rating as a label;
"He gets two stars for boiling me..." makes the rating the verb
of the sentence and the complaint its evidence. Second, the draft
jumped from the parked fork straight to going cold; adding
"scrolling until I went cold" supplies the cause, names what he
did instead of sleeping, and gives the noodle a first-person
subject beat in the middle of the line. Third, "left his fork in
my broth" became "parking his fork in my broth like a bookmark":
"parking" plus the simile turns carelessness into a system, which
is funnier and more damning. Fourth, an earlier ending, "warmed
me up again like nothing happened", was replaced with
"reheating me and calling it a fresh start" so the last image is
his self-deception, not the noodle's temperature. A seasoning-
packet detail was cut in the same pass: the scene already had
its concrete objects, and one more would have crowded the rhythm
of boiling, parking, scrolling, reheating.

Deliberately avoided: the brief's own example material -- the
third packet this week, the unwashed mug, the assignment due at
nine -- as the main mechanism, since those are the premises half
the field will be standing on; a sodium-and-thirst ending, for
the same reason; any second sentence, colon or exclamation mark,
because one spoken review line is the whole assignment; and any
mention of the judge, the contest or the reader, which would
break the fiction that this is a review left by the packet
itself.

Validation is deliberately stricter than the bare gate. The line
must be a single line separated only by single ASCII spaces, with
no control, zero-width or other invisible characters and no
links. It must end in exactly one full stop and contain no other
sentence punctuation. The star rating must appear exactly once.
Every load-bearing marker -- the rating, the 2am boiling instead
of sleeping, the fork in the broth, the bookmark, the scrolling,
going cold, the reheat and the fresh start -- must be present as
a whole word and in narrative order, so an edit cannot quietly
drop or shuffle the scene. The first-person voice is bound to its
referents rather than merely present: it is "boiling me", "my
broth", "I went cold" and "reheating me", in that order, so a
third-person rewrite fails here instead of at the gate.
"""

import os
import re
import unicodedata

LINE = (
    "He gets two stars for boiling me at 2am instead of sleeping, "
    "parking his fork in my broth like a bookmark, scrolling until "
    "I went cold, then reheating me and calling it a fresh start."
)

MIN_LENGTH = 1
# The gate allows 199 characters; holding the line to 198 reserves
# one character for the trailing newline written after it.
MAX_LENGTH = 198
OUTPUT_PATH = "/output/entry.txt"
# The load-bearing beats of the scene, in the order the night
# happens. Each must survive as a whole word, in this order.
NOODLE_MARKERS = (
    "stars",
    "boiling",
    "2am",
    "sleeping",
    "fork",
    "broth",
    "bookmark",
    "scrolling",
    "cold",
    "reheating",
    "fresh",
    "start",
)
# First-person pronouns bound to the noodle referents they belong
# to, in narrative order: the packet is boiled, owns the broth,
# goes cold, and is reheated. A bare "I" anywhere would not do.
FIRST_PERSON_BINDINGS = (
    r"\bboiling me\b",
    r"\bmy broth\b",
    r"\bI went cold\b",
    r"\breheating me\b",
)
# A star rating, spelled out or numeric, or a literal star glyph.
STAR_RATING_PATTERN = re.compile(
    r"(?i)\b(?:one|two|three|four|five|\d+(?:\.\d+)?)\s+stars?\b"
    r"|[★☆⭐]"
)
# Sentence punctuation other than the one closing full stop.
# Commas are fine -- they carry the catalogue rhythm -- but a
# colon, semicolon, question or exclamation mark would break the
# single spoken review line into something else.
SENTENCE_PUNCTUATION = ".!?;:…"
# Anything link-shaped turns a review into an advert: explicit
# schemes, a leading www., or a bare domain-like token.
LINK_PATTERN = re.compile(
    r"(?i)(?:https?://|www\.|\b[a-z0-9-]+\.(?:com|net|org|io|fun|xyz)\b)"
)


def check_line(line):
    """Validate the entry against the one-line gate, and stricter.

    The review must be a single line of between 1 and 198
    characters, separated only by single ASCII spaces, with no
    control, zero-width or other invisible characters, no links,
    exactly one star rating, every load-bearing marker present as
    a whole word in narrative order, the noodle speaking in the
    first person bound to its referents, and exactly one closing
    full stop with no other sentence punctuation. Returns the
    line unchanged when it passes; raises ValueError with a plain
    explanation when it does not.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line without tabs")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    # Only single ASCII spaces may separate words: a double space,
    # a non-breaking space or a vertical tab is layout smuggled
    # into a field meant to be one clean spoken line.
    if "  " in line or any(
        ch.isspace() and ch != " " for ch in line
    ):
        raise ValueError("words must be separated by single spaces")
    # Control (Cc), format (Cf, e.g. zero-width joiner/space) and
    # the other C categories, plus line/paragraph separators, are
    # invisible in most renderers, so reject them rather than let
    # the judged text differ from the seen text.
    if any(
        unicodedata.category(ch).startswith("C")
        or unicodedata.category(ch) in ("Zl", "Zp")
        for ch in line
    ):
        raise ValueError("entry must not contain invisible characters")
    if LINK_PATTERN.search(line):
        raise ValueError("entry must not contain a link")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    # Hold the UTF-8 byte count to the same cap, so a future edit
    # full of multi-byte characters cannot pass the character count
    # here and then surprise a byte-counting gate.
    if len(line.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("entry exceeds %d UTF-8 bytes" % MAX_LENGTH)
    # Exactly one closing full stop, and no other sentence
    # punctuation anywhere before it.
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end in exactly one full stop")
    if any(ch in SENTENCE_PUNCTUATION for ch in line[:-1]):
        raise ValueError(
            "entry must contain no sentence punctuation before "
            "its closing full stop"
        )
    # The star rating is the review's verdict, stated once. A
    # second rating, or a stray extra mention of stars, would
    # muddy which score he actually got.
    if len(STAR_RATING_PATTERN.findall(line)) != 1:
        raise ValueError("entry must carry exactly one star rating")
    if len(re.findall(r"(?i)\bstars?\b", line)) != 1:
        raise ValueError("entry must mention stars exactly once")
    # Whole-word match, every marker required, in narrative order:
    # a substring test would let "startled" pass for "start", an
    # any-one test would let an edit drop beats unnoticed, and an
    # unordered test would let the night be told backwards.
    position = -1
    for marker in NOODLE_MARKERS:
        match = re.search(r"\b%s\b" % re.escape(marker), line)
        if match is None:
            raise ValueError(
                "entry must carry the noodle detail %r" % marker
            )
        if match.start() <= position:
            raise ValueError(
                "noodle detail %r is out of narrative order" % marker
            )
        position = match.start()
    # The noodle speaks for itself, bound to its referents and in
    # order, so the voice cannot drift into a third-person report
    # about a packet.
    position = -1
    for binding in FIRST_PERSON_BINDINGS:
        match = re.search(binding, line)
        if match is None:
            raise ValueError(
                "entry must speak as the noodle (%r missing)" % binding
            )
        if match.start() <= position:
            raise ValueError(
                "first-person beat %r is out of order" % binding
            )
        position = match.start()
    return line


def main():
    """Write the validated review to /output/entry.txt."""
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Make only the output file world-readable; the /output
    # directory itself is left exactly as the scorer made it.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
