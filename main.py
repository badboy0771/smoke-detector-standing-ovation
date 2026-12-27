"""Standing Ovation From the Hallway.

A kitchen smoke detector does not do nuance. It has exactly
two settings, silence and screaming, and it only ever chooses
the second one when dinner has already gone past saving. So
when it finally files a restaurant review, the review is not
really about seasoning. It is a performance report from the
ceiling: how long it sang, who joined in, and whether the
cook understood what had just happened.

Tonight the whole house understood. The dinner was burnt
thoroughly enough that the hallway alarm, that distant cousin
who normally sleeps through toast, woke up and applauded.
Two alarms harmonising over one stove is the domestic
equivalent of a standing ovation, and nobody earns one for a
meal that went well.

The chef, meanwhile, kept a straight face and asked how we
wanted the steak cooked, as if the answer were still an open
question and not already announced to the entire street.
That gap, between the alarms screaming the verdict and the
cook calmly taking orders, is the whole joke, and it is why
the review is one star and not a polite two.

Running this program writes that one line, exactly, to
/output/entry.txt as UTF-8. It uses only the standard
library, works offline, and writes the file directly
(world-readable, mode 0644) so any grader user can read it
back afterwards.
"""

import os
import sys

ENTRY = (
    "One star. Dinner was so burnt I got a standing ovation "
    "from the hallway alarm, and the chef still asked how "
    "we wanted the steak cooked."
)
OUTPUT_PATH = "/output/entry.txt"
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180


def check_entry(text):
    """Hold the review to the competition gate before writing.

    The gate is UTF-8 text of 1 to 180 characters, not only
    white space, and the brief asks for a single line. The
    shipped review stays well under the cap: long enough for
    the hallway alarm's ovation and the chef's straight-faced
    question, short enough to land as one screamed verdict
    from the ceiling rather than a written essay about it.
    """
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError("entry is outside the 1-180 character gate")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must round-trip as UTF-8 for the gate
    return text


def write_entry(text):
    """Write the review where the grader looks, world-readable.

    The file is written directly to its final path, never
    through a temporary file, and chmodded 0644 before
    exiting so the grader user (who is not the owner) can
    always read what was written. The output folder is
    created first when it does not already exist, because
    the program may be run from any working directory.
    """
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    """Validate the review, then write it out unchanged.

    No arguments, no input, no network: the whole program is
    the one line and the promise that it lands exactly as
    written, a single line, in the file the grader reads.
    The detector gets the last word, and the last word is
    one star, delivered at full volume, with the hallway
    alarm still applauding somewhere behind it.
    """
    write_entry(check_entry(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
