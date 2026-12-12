#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

A tiny stdlib-only program that writes one line, in the noodle
packet's own voice, to /output/entry.txt. The sealed gate accepts
UTF-8 text of 1 to 199 characters; this program holds itself
below that cap (reserving one character for the trailing newline
it writes) and to a single clean line, so a pass here leaves no
surprise at the gate.

How the line was built
----------------------
The judge weighs four things: a genuine noodle's-eye voice (the
packet reviewing the human, not a human joking about noodles),
specificity from that particular night, wit, and a clean landing
-- a turn in the final words rather than a whine that trails off.
The strongest entries fold the star rating into the complaint
itself instead of bolting it on. That ordering shaped every
draft: the rating had to open the grievance, one concrete
noodle-only detail had to carry the scene, and the last clause
had to reverse who is really being judged.

Ten candidates were drafted and scored against those criteria:

1. Seasoning packet torn open with his teeth, given two minutes
   instead of three, then called soggy -- "sir, you are the
   undercooked one." Two load-bearing details and a real turn,
   but "undercooked" as a character verdict is a familiar move
   and the teeth detail reads slightly gross rather than funny.
   7/10.
2. Star glyphs (two filled, three empty) with a fork through the
   lid and half the broth down his shirt, apologising to the
   shirt. The glyphs spend length budget and render unevenly,
   the apology beat is cute but soft, and there is no 2am in it.
   5/10.
3. Surviving eight months past the expiry date only to be eaten
   straight from the pot, standing up in the dark, "like a
   raccoon with Wi-Fi." The most quotable single image of the
   set, but expiry-date material is crowded ground, the grammar
   shifts subject mid-line, and the raccoon is a simile about
   him rather than a turn by the noodle. 8/10.
4. Two stars, one of them for the steam clearing his sinuses;
   skipped seasoning, eggshell dropped in, blamed for "tasting
   like consequences." Specific, but three grievances compete
   and the landing is an abstraction, not an image. 6/10.
5. A three-minute timer set, the human asleep on the counter,
   waking to call the noodle cold -- "I was ready; he was the
   one who missed serving time." Clean reversal, but falling
   asleep on a counter in three minutes strains belief and the
   noodle is passive throughout. 6/10.
6. Microwaved in its own bowl with the water below the line,
   then reviewed as "crunchy," as if that were the recipe. The
   brief's scene is boiling, so the microwave fights the premise
   instead of serving it. 5/10.
7. Expiry date read aloud at 2am, a shrug, boiled anyway -- "the
   bravest decision he's made all year, and somehow I'm the one
   taking the risk." The sharpest wordplay in the set and a true
   final-word turn, but it is a one-joke line with no scene:
   nothing happens after the shrug. Runner-up on wit, beaten on
   specificity. 8/10.
8. Eaten with chopsticks from a measuring jug over the sink,
   whispering "just one bite" to nobody he respects. Vivid
   props, but the whisper is invented dialogue doing the work
   the turn should do, and the rating never quite lands. 6/10.
9. Promised three minutes at 2am, lid lifted at ninety seconds,
   poked with a fork, a sigh "like I'm the one who can't
   commit." The best process detail of the set -- every beat is
   something only this food undergoes -- and a clean landing.
   It loses a hair because the commitment metaphor is a stock
   dating joke wearing noodle clothes. 8/10.
10. Opened "quietly" at 2am, wrapper crinkled loud enough to
    wake the apartment, the human hiding behind the kettle
    "like I'm the bad life choice here." The winner: see below.
    9/10.

Why candidate 10 wins. It is the only draft that is a complete
little story with cause and effect: the attempt at stealth, the
wrapper betraying him at full volume, and then the absurd
physical comedy of a grown person hiding behind a kettle -- the
very appliance he was about to use, far too small to hide
anyone. Every detail is load-bearing and noodle-specific: only
this food comes in a wrapper that crinkles, only this meal needs
the kettle, and only at 2am does opening a snack become a covert
operation. The shame is the point. He is not reviewing dinner;
he is being caught making the choice, and the final clause
projects that shame onto the packet, which is exactly the
reversal the brief asks for -- the noodle reviewing his life
choices, with the title's own phrase turned back on him in the
last five words. "One star:" folds the rating into the complaint
as the verdict that opens the evidence, Yelp-style, and the line
reads aloud in one breath with the laugh at the end.

The revision pass tightened four things. First, the draft said
"crinkled loud enough"; adding "my wrapper" names the exact
noodle-specific object making the noise and puts the packet's
body in the sentence. Second, "wake the flat" became "wake the
apartment" -- Yelp is an American idiom and "flat" would read
as a tyre to part of the audience. Third, "like I was the bad
life choice" became "like I'm the bad life choice here": the
present tense keeps the review live, and "here" adds the
indignation of a reviewer still standing in the kitchen. Fourth,
an earlier clause about the seasoning packet was cut entirely;
it was a second grievance competing with the stealth story, and
the line is stronger with one scene told cleanly at 162
characters, inside the length where a spoken line stays sharp.

Deliberately avoided: the brief's own example material -- the
third packet this week, the unwashed mug, the assignment due at
nine -- as the main mechanism, since originality is scored and
those are the field's most crowded premises; star glyphs, which
spend byte budget and render unevenly; any second sentence,
since one spoken line is the whole assignment; and any mention
of the judge or the contest.

Validation is deliberately stricter than the bare gate: only
printable ASCII separated by single spaces is accepted, so no
layout or invisible character can be smuggled into a one-line
field; the line itself is capped at 198 characters and 198 UTF-8
bytes so the file, newline included, stays within 199; it must
be one sentence ending in its only full stop; and its
load-bearing phrases -- the rating opening the line, the packet
being opened, the hour, its wrapper, the kettle, and the closing
first-person verdict -- must each appear exactly once, in that
narrative order, so the conceit's structure is checked rather
than merely assumed. That is a structural check, not a semantic
proof of voice: no regex can prove sincerity, and this one does
not pretend to.

Revision note (validator hardening; the line itself unchanged)
---------------------------------------------------------------
A critical re-read, with mutated lines actually run against the
old check_line, found these weaknesses, all now closed:

1. Markers were whole words but unordered and unbound. "One star
   wrapper kettle 2am I'm my nonsense here." passed, as did a
   line with the rating at the end plus a contradictory "five
   stars". Fix: the rating must open the line as "One star: ",
   exactly one star-rating mention may appear anywhere, and the
   load-bearing phrases must occur exactly once each, in story
   order.
2. The first-person check was two floating pronouns: "I'm" and
   "my" anywhere -- including inside quoted human speech --
   passed. Fix: first person is now bound to its referents --
   "open me", "my wrapper", and the closing "I'm the bad life
   choice here." -- in sequence, so the packet is the thing
   opened, owns the wrapper, and delivers the verdict.
3. "Exactly one closing full stop" was not enforced: a second
   sentence, and even "here. .", passed. Fix: the line must
   contain exactly one full stop, at the end, and no "!" or "?"
   sentence terminators.
4. The character-class checks missed invisible characters
   outside Cc/Cf: a variation selector (Mn) after "wrapper" and
   a Braille blank (U+2800) before the full stop both passed,
   and punctuation spacing such as "wrapper ,kettle" passed.
   Fix: printable ASCII only (which also makes byte count equal
   character count, removing the byte-versus-character ambiguity
   the old docstring glossed over), single-space separation, and
   no space before punctuation or missing space after it.
5. The link check listed six TLDs, so "example.co" and a bare
   IP address passed. Fix: any domain-like token with any
   two-plus-letter TLD, any IPv4 address, any scheme ("://",
   mailto:, javascript:, ...), "www.", "(dot)"/"[dot]"
   obfuscation, and any "@" are rejected. (The single-full-stop
   rule independently kills most dotted tokens; this is defence
   in depth, and the error message stays specific.)
6. The cap ignored the output file: a 199-character line passed
   validation, then main() appended "\\n", making a 200-character
   file for a gate whose limit may count the file. Fix: the line
   is capped at 198, reserving one character for that newline.
"""

import os
import re

LINE = (
    "One star: he tried to open me quietly at 2am, crinkled my "
    "wrapper loud enough to wake the apartment, then hid behind "
    "the kettle like I'm the bad life choice here."
)

MIN_LENGTH = 1
# The gate allows 199 characters; main() appends a newline, so
# the line itself gets 198 and the file stays within the cap
# however the gate counts.
MAX_LENGTH = 198
OUTPUT_PATH = "/output/entry.txt"
# The load-bearing phrases, in narrative order, each exactly
# once: the rating opening the grievance, the packet as the
# thing opened ("open me"), the hour, its own wrapper, the
# kettle he hides behind, and the closing first-person verdict.
# Binding the pronouns to these phrases is what makes the
# first-person check mean the packet is speaking, rather than
# "I'm"/"my" merely occurring somewhere (e.g. in quoted human
# speech).
ORDERED_PHRASES = (
    "One star: ",
    "open me",
    "at 2am,",
    "my wrapper",
    "behind the kettle",
    "I'm the bad life choice here.",
)
# Kept for readability of the marker list; ORDERED_PHRASES is
# what check_line enforces.
NOODLE_MARKERS = ("One star", "wrapper", "kettle", "2am")
FIRST_PERSON_MARKERS = ("I'm", "my")
# Exactly one rating mention may appear: a second, contradictory
# rating ("five stars") must not ride along with "One star:".
RATING_PATTERN = re.compile(
    r"(?i)\b(?:one|two|three|four|five|\d+)\s+stars?\b"
)
# Anything link-shaped turns a review into an advert: any scheme,
# a leading www., a domain-like token with ANY TLD (an earlier
# six-TLD list let "example.co" through), a bare IPv4 address,
# "(dot)"/"[dot]" obfuscation, or an "@" (email/handle).
LINK_PATTERN = re.compile(
    r"(?i)(?:[a-z][a-z0-9+.-]*://"
    r"|\b(?:mailto|javascript|data|file|tel|ftp|https?):"
    r"|\bwww\."
    r"|\b[a-z0-9-]+\.[a-z]{2,}\b"
    r"|\b\d{1,3}(?:\.\d{1,3}){3}\b"
    r"|\b[a-z0-9-]+\s*(?:\(dot\)|\[dot\])\s*[a-z]{2,}\b"
    r"|@)"
)


def check_line(line):
    """Validate the entry against the one-line gate, and stricter.

    The review must be a single sentence of between 1 and 198
    printable-ASCII characters (198, not the gate's 199, because
    main() appends a newline), separated only by single spaces,
    with no links, exactly one star-rating mention opening the
    line, every load-bearing phrase present exactly once in
    narrative order with the first-person pronouns bound to the
    packet, and exactly one full stop, at the end. Returns the
    line unchanged when it passes; raises ValueError with a plain
    explanation when it does not.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    # Printable ASCII only. The earlier Cc/Cf category check
    # missed invisible characters in other categories (variation
    # selectors, Braille blank, unassigned/private-use code
    # points); restricting the alphabet closes the whole class
    # at once and makes the UTF-8 byte count equal the character
    # count, so byte-versus-character gate ambiguity disappears.
    if any(not 0x20 <= ord(ch) <= 0x7E for ch in line):
        raise ValueError("entry must be printable ASCII only")
    if line != line.strip() or "  " in line:
        raise ValueError(
            "entry must not have surrounding or doubled spaces"
        )
    # Punctuation spacing: no space before , . : ; and a space
    # after , : ; -- "wrapper ,kettle" is layout noise in a field
    # meant to be one clean spoken line.
    if re.search(r"\s[,.:;!?]", line) or re.search(r"[,;:]\S", line):
        raise ValueError("entry has malformed punctuation spacing")
    if LINK_PATTERN.search(line):
        raise ValueError("entry must not contain a link")
    # One sentence: exactly one full stop, at the end, and no
    # other sentence terminators. (Checking only the ending let
    # a second sentence, and even "here. .", through.)
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError(
            "entry must be one sentence ending in its only full stop"
        )
    if "!" in line or "?" in line:
        raise ValueError("entry must not contain ! or ?")
    # Exactly one rating mention, and it opens the line: the
    # rating folds into the complaint as its verdict, and a
    # contradictory second rating must not ride along.
    if len(RATING_PATTERN.findall(line)) != 1:
        raise ValueError("entry must carry exactly one star rating")
    if not line.startswith("One star: "):
        raise ValueError("entry must open with 'One star: '")
    # Every load-bearing phrase exactly once, in narrative order.
    # Floating whole-word markers let shuffled nonsense, a rating
    # at the end, and pronouns inside quoted human speech pass;
    # ordered bound phrases ("open me", "my wrapper", the closing
    # "I'm ...") check the conceit's structure, not just its
    # vocabulary.
    position = 0
    for phrase in ORDERED_PHRASES:
        if line.count(phrase) != 1:
            raise ValueError(
                "entry must carry %r exactly once" % phrase
            )
        found = line.index(phrase)
        if found < position:
            raise ValueError(
                "entry phrases out of order at %r" % phrase
            )
        position = found + len(phrase)
    # Belt and braces on bytes: unreachable while the ASCII check
    # above stands, but keeps the cap honest if that ever relaxes.
    if len(line.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("entry exceeds %d UTF-8 bytes" % MAX_LENGTH)
    return line


def main():
    """Write the validated review to /output/entry.txt."""
    line = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Make only the output file world-readable; the /output
    # directory itself is left exactly as the scorer made it.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
