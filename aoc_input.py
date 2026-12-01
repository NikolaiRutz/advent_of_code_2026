from pathlib import Path
from urllib.request import Request, urlopen


def aoc_input(year: int, day: int) -> str:
    """Fetch your Advent of Code input for a specific year and day."""
    if year < 2015 or not 1 <= day <= 25:
        raise ValueError("Invalid Advent of Code year or day")

    session = (Path.home() / ".config/aoc/session").read_text().strip()

    request = Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={
            "Cookie": f"session={session}",
            "User-Agent": "Personal Advent of Code Python helper",
        },
    )

    with urlopen(request, timeout=15) as response:
        return response.read().decode("utf-8")
