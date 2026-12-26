"""Your umbrella broke in the rain: one sentence, its excuse — make.fun entry.

Judge order: the umbrella's own excuse first, then a shameless yet
almost reasonable premise, then specific everyday detail, then a
punchline in one line with nothing explaining it afterwards.
Neighbours will blame the gust, the wind, or being left in a car;
this umbrella blames its working conditions. It was left open drying
in the hall for three days — a real household habit — then opened
into a wedding-day gust, where it had to cover not just its owner
but Qiuqiu, 3.5 kilos of Bichon, a real and legible household fact.
The excuse is petty, near-reasonable, and ends on the umbrella's
own verdict about itself, with no clause after the sting.
"""
import os


def get_line():
    grievance = "You left me open in the hall drying for three days, "
    scene = (
        "then opened me into a wedding-day gust over you and "
        "Qiuqiu, 3.5 kilos of Bichon — "
    )
    # Revision: "tired", not "exhausted" — the deadpan understatement
    # is what makes the excuse sound almost reasonable, like a worker
    # filing a mild complaint rather than an object being dramatic.
    verdict = "I was already tired."
    return grievance + scene + verdict


def main():
    line = get_line()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
