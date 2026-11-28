from pathlib import Path
from datetime import date
import argparse
import os
from typing import Literal
from dotenv import load_dotenv

from urllib import request

load_dotenv()

INPUT_PATH = Path("input.txt")

RES_PATH = Path("resources")

SRC_PATH = Path("src")


def build_path(
    year: int, day: int | None = None, dest: Literal["res", "src"] | None = None
) -> Path:
    path = Path(str(year))
    if day:
        path = path / f"day{day:02d}"
        match dest:
            case "res":
                path = path / RES_PATH
            case "src":
                path = path / SRC_PATH
    return path


def fetch_data(year: int, day: int, verbose: bool):
    path = build_path(year, day, "res")
    if not (path / INPUT_PATH).exists():
        url = f"https://adventofcode.com/{year}/day/{day}/input"
        req = request.Request(
            url,
            headers={
                "Cookie": f"session={os.environ["AOC_SESSION"]}",
                "User-Agent": "aoc-setup-script",
            },
        )
        with request.urlopen(req) as response:
            if verbose:
                print(f"Status: {response.status}, Headers: {response.headers}")
            text = response.read().decode("utf-8")
            (path / INPUT_PATH).write_text(text, encoding="utf-8")


def main(year: int, day: int, verbose: bool):

    p = Path(str(year))
    p.mkdir(parents=True, exist_ok=True)
    p = p / f"day{day:02d}"
    p.mkdir(parents=True, exist_ok=True)
    (p / RES_PATH).mkdir(parents=True, exist_ok=True)
    (p / SRC_PATH).mkdir(parents=True, exist_ok=True)
    fetch_data(year, day, verbose)


if __name__ == "__main__":
    parser = argparse.ArgumentParser("Set up AoC day")
    parser.add_argument("year", type=int, nargs="?")
    parser.add_argument("day", type=int, nargs="?")
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    today = date.today()
    year = args.year if args.year else today.year
    day = args.day if args.day else today.day
    if (
        (day > 24 and year < 2025)
        or (day > 12 and year >= 2025)
        or day < 1
        or year < 2015
    ):
        raise ValueError("Given or Current date is invalid.")
    main(year, day, args.verbose)
