

import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt
from bracketdrawer import BracketDrawer
import random
import io
from PIL import Image as PILImage  # для просмотра (локально)


def step_two(n):
    if n <= 2:
        return 2
    nim = 2
    while nim < n:
        nim *= 2
    return nim


# x-количество команд
# name-название турнира
# teams-названия команд
def OLIMP(name, x, teams: list[str], preview=False):
    gost = '====='
    x = x
    teams = teams.copy()  # чтобы не менять список, пришедший с сайта

    for i in range(step_two(x) - x):
        teams.append(gost)

    bd = BracketDrawer(tournament_size=step_two(x))
    half = len(teams) // 2

    left_teams = teams[:half]
    right_teams = teams[half:]
    # случайное перемешивание участвующих команд
    random.shuffle(left_teams)
    random.shuffle(right_teams)

    left_df = pd.DataFrame({"Team": left_teams})
    right_df = pd.DataFrame({"Team": right_teams})

    left = bd.get_tournament_seeds(left_df, append="Левые команды")
    right = bd.get_tournament_seeds(right_df, append="Правые команды")

    fig = bd.draw_bracket(
        left, right,
        title=name,
        subtitle_left="левая часть",
        subtitle_right="правая часть",
        social_handle="",
        website="",
        integrate_sides=False
    )


    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=600, bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)

    img_bytes = buf.getvalue()


    if preview:
        img = PILImage.open(io.BytesIO(img_bytes))
        img.show()

    return img_bytes


def roundrobin(name, x, teams: list[str], preview=False):
    gost = '====='
    # расписание
    assert x == len(teams)

    work = teams.copy()

    if len(work) % 2 == 1:
        work.append(gost)

    n = len(work)
    rounds = n - 1
    half = n // 2

    schedule = []

    for r in range(rounds):
        round_matches = []

        for i in range(half):
            a = work[i]
            b = work[n - 1 - i]

            if r % 2 == 1:
                a, b = b, a

            #пропускаем =====-матчи
            if a == gost or b == gost:
                continue

            round_matches.append((a, b))

        schedule.append(round_matches)

        work = [work[0]] + [work[-1]] + work[1:-1]

    # часть 2: рисую картинку
    lines = 1
    for matches in schedule:
        lines += 1 + max(1, len(matches))

    # размер картинки
    fig_h = max(4, lines * 0.35)
    fig = plt.figure(figsize=(12, fig_h))
    plt.axis("off")

    y = 1.0
    step = 1.0 / (lines + 2)

    # заголовок
    plt.text(0.02, y, name, fontsize=16, weight="bold", va="top")
    y -= step * 1.5

    # туры + матчи
    for r, matches in enumerate(schedule, start=1):
        plt.text(0.02, y, f"Тур {r}", fontsize=13, weight="bold", va="top")
        y -= step

        for a, b in matches:
            plt.text(0.04, y, f"{a}  vs  {b}", fontsize=11, va="top")
            y -= step

        y -= step * 0.3


    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=600, bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)

    img_bytes = buf.getvalue()


    if preview:
        img = PILImage.open(io.BytesIO(img_bytes))
        img.show()

    return img_bytes
