"""A sticky note left for the morning of the interview."""

import os

NOTE = (
    "Interview at 9: good shoes by the door, lunch in the blue bag, "
    "and I've already told the cat you got the job."
)


def stick():
    for target in ("/output/entry.txt", "./entry.txt"):
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(NOTE)
            return
        except OSError:
            continue


if __name__ == "__main__":
    stick()
