"""ASCII art cats for terminal animation."""

# Running cat animation frames (2 frames for simple animation)
RUNNING_CAT_FRAMES = [
    [
        r"  /\_/\  ",
        r" ( o.o ) ",
        r"  > ^ <  ",
        r" /|   |\ ",
        r"(_|   |_)",
    ],
    [
        r"  /\_/\  ",
        r" ( o.o ) ",
        r"  > ^ <  ",
        r" \|   |/ ",
        r" (_| |_) ",
    ],
]

# Compact running cat (single line for race track)
RUNNING_CAT_COMPACT = [
    r"~=[,,_,,]:3",
    r"~=[,,_,,]:3",
]

# Mini cat for race lanes
MINI_CAT_FRAMES = [
    r"=^.^=",
    r"=^o^=",
]

# Cat at rest
RESTING_CAT = r"_(ᵔᴥᵔ)_"

# Winner celebration
WINNER_CAT = [
    r"   \(^o^)/   ",
    r"    =^.^=    ",
    r"   /|   |\   ",
    r"  🏆 WINNER! ",
]

# Dust cloud behind running cat
DUST_FRAMES = [".", "..", "...", "**", "*~*"]

# Speed indicators
SPEED_INDICATORS = {
    "lightning": "⚡",
    "fast": "💨",
    "normal": "~",
    "slow": ".",
}

# Trophy and medal emojis
TROPHY = "🏆"
SILVER = "🥈"
BRONZE = "🥉"


def get_race_cat(frame: int, speed_tier: str = "normal") -> str:
    """Get a racing cat character for a specific animation frame."""
    cat = MINI_CAT_FRAMES[frame % len(MINI_CAT_FRAMES)]
    indicator = SPEED_INDICATORS.get(speed_tier, "~")
    return f"{indicator}{cat}"


def get_finish_line(width: int = 3) -> str:
    """Get a checkered finish line pattern."""
    return "🏁" * width


def get_track_segment(length: int, position: int, cat_char: str) -> str:
    """
    Generate a race track segment showing the cat's position.

    Args:
        length: Total track length in characters
        position: Cat's current position (0 to length)
        cat_char: The cat character to display

    Returns:
        A string representing the track with the cat
    """
    position = min(position, length - len(cat_char))
    position = max(0, position)

    before = "·" * position
    after = "·" * (length - position - len(cat_char))

    return f"|{before}{cat_char}{after}|🏁"


def format_leaderboard_entry(rank: int, name: str, speed: float, finished: bool = False) -> str:
    """Format a single leaderboard entry."""
    medal = ""
    if finished:
        if rank == 1:
            medal = TROPHY
        elif rank == 2:
            medal = SILVER
        elif rank == 3:
            medal = BRONZE

    return f" {rank:2}. {medal} {name:<20} {speed:>5.1f} mph"


def get_title_art() -> str:
    """Get the title ASCII art for the race."""
    return r"""
   ╔═══════════════════════════════════════════╗
   ║     🐱  CAT BREED SPEED RACE  🏁          ║
   ║        Terminal Racing Edition             ║
   ╚═══════════════════════════════════════════╝
"""


def get_countdown(number: int) -> str:
    """Get countdown display."""
    if number == 3:
        return """
    ██████╗
    ╚════██╗
     █████╔╝
     ╚═══██╗
    ██████╔╝
    ╚═════╝   GET READY!
"""
    elif number == 2:
        return """
    ██████╗
    ╚════██╗
     █████╔╝
    ██╔═══╝
    ███████╗
    ╚══════╝  SET...
"""
    elif number == 1:
        return """
    ██╗
    ███║
    ╚██║
     ██║
     ██║
     ╚═╝   GO!!!
"""
    return ""
