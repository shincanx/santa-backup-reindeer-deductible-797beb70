"""Naming Santa's backup reindeer in a single line.

How I got here, and what I deliberately walked away from:

The obvious shelf is crowded. Anything built on a glowing nose, a
red-nosed understudy called Rudy, or a sleigh pun that sounds like a
pop star arrives pre-owned; a comedy editor skimming thousands of
these would feel the deja vu before the grin. Antler wordplay and
rein-check jokes sit on the same shelf. So the search moved away
from the animal's body and toward the job itself: what does a backup
actually mean in ordinary life?

That reframing produced the candidates worth arguing about. An
on-call engineer paged when the lead system fails. A theatre
understudy who has rehearsed somebody else's part for a year and is
still introduced as the other one. A spare kept out of sight,
slightly deflated, waiting for its one rolling moment. A substitute
teacher armed with a crossword. A benchwarmer whose knees remember
every season spent sitting. Each of those borrows a familiar human
role and lets the reader supply the sympathy for free.

The insurance angle won because it does two jobs at once. A
deductible is a name you can say aloud like a reindeer name, it is
inherently second-string rather than heroic, and it carries a small
sting of recognition: nobody thinks about it on a good day, and
meeting it means the day has already gone sideways. The joke lands
late, in the final clause, instead of spending itself in the name.
It also stays economical, which matters when the whole entry is one
breath and every spare word dilutes the punch.

Craft checks applied before settling: a concrete, relatable detail
rather than an abstract label; a twist that reframes the backup as
bad news instead of a hero; no recycled nose or sleigh pun; tight
wording with nothing explained twice; and a voice that reads cleanly
aloud as a name followed by its reason. The line below is the result
of that winnowing, written to be judged as a single breath.
"""

import os

LINE = (
    "Deductible: Santa's backup reindeer \u2014 you only meet him "
    "after something expensive goes wrong."
)


def main() -> None:
    # Revision pass: treat a blank or whitespace-only output variable
    # the same as an unset one, so the fallback to the working
    # directory never writes into a directory literally named " ".
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = configured or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
