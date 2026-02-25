#!/usr/bin/env python3
"""
Animal Sounds Adventure - A game for toddlers!
Press keys together with your little one to learn animal sounds.
"""

import time
import sys
import random

# ── ANSI Colors ──────────────────────────────────────────────────────────────
RESET  = "\033[0m"
BOLD   = "\033[1m"
RED    = "\033[91m"
GREEN  = "\033[92m"
YELLOW = "\033[93m"
BLUE   = "\033[94m"
PINK   = "\033[95m"
CYAN   = "\033[96m"
WHITE  = "\033[97m"
BG_BLUE   = "\033[44m"
BG_GREEN  = "\033[42m"
BG_YELLOW = "\033[43m"
BG_PINK   = "\033[45m"

def color(text, *codes):
    return "".join(codes) + text + RESET

def clear():
    print("\033[2J\033[H", end="")

def slow_print(text, delay=0.04):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def celebrate():
    frames = [
        color("  ★ AMAZING! ★  ", BOLD, YELLOW),
        color("  ✿ YAY! ✿      ", BOLD, PINK),
        color("  ♥ GREAT JOB! ♥", BOLD, GREEN),
        color("  ★ WOO HOO! ★  ", BOLD, CYAN),
    ]
    for _ in range(6):
        print("\r" + random.choice(frames), end="", flush=True)
        time.sleep(0.18)
    print()

def oops():
    slow_print(color("  Oops! Let's try again! 🙈", BOLD, RED), delay=0.03)
    time.sleep(0.6)

# ── Animals ───────────────────────────────────────────────────────────────────
ANIMALS = [
    {
        "name": "CAT",
        "color": PINK,
        "art": [
            r"   /\_____/\ ",
            r"  /  o   o  \ ",
            r" ( ==  ^  == )",
            r"  )         ( ",
            r" (           )",
            r"( (  )   (  ) )",
            r"(__(__)___(__))",
        ],
        "sound": "MEOW",
        "fact": "Cats love to purr and nap!",
        "choices": ["MEOW", "WOOF", "MOO"],
    },
    {
        "name": "DOG",
        "color": YELLOW,
        "art": [
            r"    / \__    ",
            r"   (    @\___",
            r"   /         O",
            r"  /   (_____/ ",
            r" /_____/   U  ",
        ],
        "sound": "WOOF",
        "fact": "Dogs wag their tails when happy!",
        "choices": ["QUACK", "WOOF", "ROAR"],
    },
    {
        "name": "COW",
        "color": WHITE,
        "art": [
            r"        (    )",
            r"       (      )",
            r"  /----' '----\ ",
            r" |  O       O  |",
            r" |      __     |",
            r"  \___/    \___|",
            r"   ||        || ",
        ],
        "sound": "MOO",
        "fact": "Cows give us yummy milk!",
        "choices": ["MOO", "NEIGH", "OINK"],
    },
    {
        "name": "DUCK",
        "color": YELLOW,
        "art": [
            r"     _",
            r" __( o)>",
            r"(______)",
            r" || || ",
        ],
        "sound": "QUACK",
        "fact": "Ducks love to swim in ponds!",
        "choices": ["MEOW", "QUACK", "BUZZ"],
    },
    {
        "name": "FROG",
        "color": GREEN,
        "art": [
            r"    @..@      ",
            r"  (----)      ",
            r" ( >__< )     ",
            r" ^^ ~~ ^^     ",
        ],
        "sound": "RIBBIT",
        "fact": "Frogs can jump really high!",
        "choices": ["RIBBIT", "WOOF", "MOO"],
    },
    {
        "name": "PIG",
        "color": PINK,
        "art": [
            r"  (``  )     ",
            r"  | oo |     ",
            r"  | () |     ",
            r"   \    \    ",
            r"    `----`   ",
        ],
        "sound": "OINK",
        "fact": "Pigs love to play in mud!",
        "choices": ["OINK", "MOO", "QUACK"],
    },
    {
        "name": "LION",
        "color": YELLOW,
        "art": [
            r" ~~( )~~   ",
            r"   |  |    ",
            r" (  ==  )  ",
            r"  | oo |   ",
            r"   \__/    ",
        ],
        "sound": "ROAR",
        "fact": "Lions are called the King of the Jungle!",
        "choices": ["ROAR", "MEOW", "OINK"],
    },
    {
        "name": "BEE",
        "color": YELLOW,
        "art": [
            "   / \\  ",
            "  (   ) ",
            " --(_)--",
            "  \\|//  ",
        ],
        "sound": "BUZZ",
        "fact": "Bees make yummy honey!",
        "choices": ["BUZZ", "QUACK", "RIBBIT"],
    },
]

# ── Screens ───────────────────────────────────────────────────────────────────

def title_screen():
    clear()
    print()
    print(color("  ╔══════════════════════════════════╗", BOLD, CYAN))
    print(color("  ║", BOLD, CYAN) +
          color("   🐾 ANIMAL SOUNDS ADVENTURE 🐾   ", BOLD, YELLOW) +
          color("║", BOLD, CYAN))
    print(color("  ║", BOLD, CYAN) +
          color("       A game just for YOU!        ", BOLD, PINK) +
          color("║", BOLD, CYAN))
    print(color("  ╚══════════════════════════════════╝", BOLD, CYAN))
    print()
    slow_print(color("  Hello, little explorer! 👋", BOLD, GREEN))
    slow_print(color("  Can you guess what sound each animal makes?", WHITE))
    print()
    slow_print(color("  👨‍👧 Parents: press the NUMBER KEY for your child!", CYAN), delay=0.02)
    print()
    input(color("  ▶  Press ENTER to start! ", BOLD, YELLOW))

def show_animal(animal):
    clear()
    print()
    # Animal name banner
    name_line = f"  ~~~ It's a {animal['name']}! ~~~"
    print(color(name_line, BOLD, animal["color"]))
    print()
    # ASCII art
    for line in animal["art"]:
        print(color("    " + line, BOLD, animal["color"]))
    print()

def ask_question(animal):
    choices = animal["choices"][:]
    random.shuffle(choices)
    correct_index = choices.index(animal["sound"]) + 1

    slow_print(color(f'  What sound does a {animal["name"]} make?', BOLD, WHITE))
    print()
    labels = [
        color("  1️⃣  ", BOLD),
        color("  2️⃣  ", BOLD),
        color("  3️⃣  ", BOLD),
    ]
    colors_for_choices = [
        color(choices[0], BOLD, BLUE),
        color(choices[1], BOLD, RED),
        color(choices[2], BOLD, GREEN),
    ]
    for i in range(3):
        print(f"  {i+1})  {colors_for_choices[i]}")
    print()

    while True:
        raw = input(color("  👆 Type 1, 2, or 3: ", BOLD, YELLOW)).strip()
        if raw in ("1", "2", "3"):
            chosen = int(raw)
            if chosen == correct_index:
                print()
                celebrate()
                slow_print(color(f'  Yes! A {animal["name"]} says "{animal["sound"]}"!', BOLD, GREEN))
                slow_print(color(f'  🌟 {animal["fact"]}', CYAN))
                return True
            else:
                print()
                oops()
                slow_print(color(f'  A {animal["name"]} does NOT say "{choices[chosen-1]}"!', RED))
                print()
                # show choices again
                for i in range(3):
                    print(f"  {i+1})  {colors_for_choices[i]}")
                print()
        else:
            slow_print(color("  Please press 1, 2, or 3!", RED), delay=0.02)

def score_screen(correct, total):
    clear()
    print()
    stars = "⭐" * correct + "  " * (total - correct)
    print(color("  ╔══════════════════════════════════╗", BOLD, YELLOW))
    print(color("  ║       🎉 GAME OVER! 🎉           ║", BOLD, YELLOW))
    print(color("  ╚══════════════════════════════════╝", BOLD, YELLOW))
    print()
    slow_print(color(f"  You got {correct} out of {total} right!", BOLD, WHITE))
    print(f"  {stars}")
    print()
    if correct == total:
        slow_print(color("  PERFECT SCORE! You're a superstar! 🌟🌟🌟", BOLD, YELLOW))
    elif correct >= total // 2:
        slow_print(color("  Great job! Keep practising! 🐾", BOLD, GREEN))
    else:
        slow_print(color("  Nice try! Play again and you'll get them all! 💪", BOLD, CYAN))
    print()

def play_again_prompt():
    answer = input(color("  Play again? (y / n): ", BOLD, PINK)).strip().lower()
    return answer.startswith("y")

# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    title_screen()

    while True:
        animals_this_round = random.sample(ANIMALS, k=min(5, len(ANIMALS)))
        correct = 0

        for i, animal in enumerate(animals_this_round, 1):
            clear()
            print(color(f"\n  Question {i} of {len(animals_this_round)}", BOLD, CYAN))
            show_animal(animal)
            time.sleep(0.5)
            got_it = ask_question(animal)
            if got_it:
                correct += 1
            print()
            input(color("  ▶  Press ENTER for the next animal! ", BOLD, YELLOW))

        score_screen(correct, len(animals_this_round))

        if not play_again_prompt():
            clear()
            print()
            slow_print(color("  Bye bye! Come back and play soon! 👋🐾", BOLD, PINK))
            print()
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        slow_print(color("\n  See you next time! 🐾", BOLD, PINK))
        sys.exit(0)
