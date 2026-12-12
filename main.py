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

Revision note (validator hardening; the line itself is unchanged).
Mutant testing found that the checks above described the line
more strictly than they enforced it. Unicode sentence punctuation
(an ideographic full stop, a fullwidth exclamation mark) and a
Unicode-dotted link slipped past the ASCII punctuation list and
the link pattern; invisible characters outside the C categories
(a braille blank, a combining grapheme joiner, a variation
selector) slipped past the invisible-character check; the rating
could be swapped to five or 999 stars, negated ("for not boiling
me", "instead of not sleeping"), or supplemented with a second
score ("5/5") or praise appended after the landing; the reviewed
person could flip to she/her; and a short prefix or a repeated
beat at the tail passed because nothing anchored the opening
verdict or the closing landing and markers were only required to
occur, not to occur once. The validator now closes those classes
rather than enumerating instances: the text is restricted to
plain ASCII letters, digits, single spaces, commas and the one
closing full stop, which removes the Unicode punctuation, link,
homoglyph, emoji and invisible-character bypasses at once; the
opening "He gets two stars for boiling me at 2am instead of
sleeping, " and the landing "then reheating me and calling it a
fresh start." are anchored, pinning the rating's value and
keeping anything from being prepended or appended; the two middle
beats must survive as contiguous phrases, so a negation or a
pronoun flip inside them fails; every marker and first-person
binding must occur exactly once; the catalogue keeps exactly
three commas; the only digit token is "2am", since the rating is
spelled out; a spelled-out second score ("ten out of ten") is
rejected; and pronoun counts and capitalisation are held to the
scene as written (one "He", one "his", no she/her, no shouting).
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
# Plain spoken-review text only: ASCII letters and digits, single
# spaces, commas and the closing full stop. Restricting the
# alphabet closes whole bypass classes at once -- Unicode sentence
# punctuation, Unicode-dotted links, homoglyphs, emoji, quotes and
# parentheses, and invisible characters outside the C categories
# (braille blank, combining joiner, variation selector) -- instead
# of enumerating each one as it is discovered.
ALLOWED_TEXT = re.compile(r"[A-Za-z0-9 ,.]+")
# The verdict and the landing are anchored, not merely present:
# the rating is two stars, stated as the sentence's verb, and the
# line ends on the fresh start. Anchoring also leaves nowhere for
# a prefix or an appended afterthought to hide.
OPENING = "He gets two stars for boiling me at 2am instead of sleeping, "
LANDING = "then reheating me and calling it a fresh start."
# The two middle beats as contiguous phrases. Whole-word markers
# alone let a negation or a pronoun flip sit inside a beat
# ("not in my broth", "her fork", "never went cold") while every
# marker still occurred in order.
SCENE_PHRASES = (
    "parking his fork in my broth like a bookmark",
    "scrolling until I went cold",
)
# A second score spelled out in words, which the star-rating check
# cannot see. The slash form ("5/5") is already excluded by the
# plain-text alphabet above.
SECOND_SCORE_PATTERN = re.compile(
    r"(?i)\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)"
    r"\s+out of\s+"
    r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\b"
    r"|\bthumbs?\s+(?:up|down)\b"
)
# Pronoun counts for the scene as written: one reviewed person
# (He/his), the noodle speaking (me twice, my once, I once), and
# the reheat called "it". A stray extra pronoun is a second
# character or a flipped referent entering the review.
PRONOUN_COUNTS = {"He": 1, "his": 1, "me": 2, "my": 1, "I": 1, "it": 1}


def check_line(line):
    """Validate the entry against the one-line gate, and stricter.

    The review must be a single line of between 1 and 198
    characters, separated only by single ASCII spaces, with no
    control, zero-width or other invisible characters, no links,
    exactly one star rating, every load-bearing marker present as
    a whole word in narrative order, the noodle speaking in the
    first person bound to its referents, and exactly one closing
    full stop with no other sentence punctuation. It must also be
    plain ASCII text, open on the two-star verdict and close on
    the fresh-start landing, keep the two middle beats as
    contiguous phrases, carry each marker and binding exactly
    once, and hold the catalogue to three commas with "2am" as
    its only digit token. Returns the line unchanged when it
    passes; raises ValueError with a plain explanation when it
    does not.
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
    if ALLOWED_TEXT.fullmatch(line) is None:
        raise ValueError(
            "entry must be plain ASCII letters, digits, spaces, "
            "commas and one closing full stop"
        )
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
    # Anchored verdict and landing: the rating's value is two
    # stars, the boiling is instead of sleeping, and the fresh
    # start is the last thing said. Without anchors a prefix, an
    # appended compliment or a second score could ride along
    # while every marker still occurred in order.
    if not line.startswith(OPENING):
        raise ValueError("entry must open on the two-star verdict")
    if not line.endswith(LANDING):
        raise ValueError("entry must land on the fresh start")
    # Four beats, three commas: the catalogue rhythm is the
    # sentence's structure, not decoration to add clauses to.
    if line.count(",") != 3:
        raise ValueError("entry must keep its three catalogue commas")
    # The rating is spelled out, so "2am" is the only digit token
    # the scene needs; any other number is a second score or a
    # detail that was never in the night.
    if re.findall(r"[0-9]+[A-Za-z]*", line) != ["2am"]:
        raise ValueError("entry's only digit token must be 2am")
    if SECOND_SCORE_PATTERN.search(line):
        raise ValueError("entry must not carry a second score")
    # One reviewed person, consistently he/his, and no shouting:
    # capitals belong to the opening "He" and the noodle's "I".
    if re.search(r"\b(?:she|her|hers)\b", line):
        raise ValueError("entry must keep the reviewed person he/his")
    for pronoun, expected in PRONOUN_COUNTS.items():
        if len(re.findall(r"\b%s\b" % pronoun, line)) != expected:
            raise ValueError(
                "entry must use %r exactly %d time(s)"
                % (pronoun, expected)
            )
    if any(
        word not in ("He", "I") and word != word.lower()
        for word in re.findall(r"[A-Za-z]+", line)
    ):
        raise ValueError("entry must not shout in capitals")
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
        matches = list(
            re.finditer(r"\b%s\b" % re.escape(marker), line)
        )
        if len(matches) != 1:
            raise ValueError(
                "entry must carry the noodle detail %r exactly once"
                % marker
            )
        match = matches[0]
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
        matches = list(re.finditer(binding, line))
        if len(matches) != 1:
            raise ValueError(
                "entry must speak as the noodle (%r exactly once)"
                % binding
            )
        match = matches[0]
        if match.start() <= position:
            raise ValueError(
                "first-person beat %r is out of order" % binding
            )
        position = match.start()
    # The middle beats contiguous and in order, so nothing --
    # negation, pronoun flip, inserted aside -- can sit inside a
    # beat while its markers still occur.
    position = -1
    for phrase in SCENE_PHRASES:
        matches = list(re.finditer(re.escape(phrase), line))
        if len(matches) != 1:
            raise ValueError(
                "entry must carry the scene beat %r exactly once"
                % phrase
            )
        if matches[0].start() <= position:
            raise ValueError(
                "scene beat %r is out of narrative order" % phrase
            )
        position = matches[0].start()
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
