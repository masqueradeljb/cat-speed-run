"""Terminal-based cat racing simulation."""

import os
import sys
import time
from dataclasses import dataclass, field

from .ascii_art import (
    BRONZE,
    MINI_CAT_FRAMES,
    SILVER,
    TROPHY,
    get_countdown,
    get_title_art,
)
from .breeds import CatBreed, SpeedTier


@dataclass
class Racer:
    """A cat participating in the race."""
    breed: CatBreed
    position: float = 0.0
    finished: bool = False
    finish_time: float | None = None
    lane: int = 0

    @property
    def speed_factor(self) -> float:
        """Convert mph to a race speed factor (normalized)."""
        # Normalize speed: fastest cat (30 mph) = 1.0, slowest (20 mph) = 0.67
        return self.breed.speed_mph / 30.0


@dataclass
class Race:
    """A race between multiple cats."""
    racers: list[Racer]
    track_length: int = 50
    frame: int = 0
    start_time: float = 0.0
    finished_order: list[Racer] = field(default_factory=list)

    def is_finished(self) -> bool:
        """Check if all racers have finished."""
        return all(r.finished for r in self.racers)

    def update(self, dt: float) -> None:
        """Update race state by time delta."""
        self.frame += 1

        for racer in self.racers:
            if not racer.finished:
                # Add some randomness for excitement (±10%)
                import random
                variance = random.uniform(0.9, 1.1)
                racer.position += racer.speed_factor * dt * 15 * variance

                if racer.position >= self.track_length:
                    racer.position = self.track_length
                    racer.finished = True
                    racer.finish_time = time.time() - self.start_time
                    self.finished_order.append(racer)


def clear_screen() -> None:
    """Clear the terminal screen."""
    os.system("cls" if os.name == "nt" else "clear")


def move_cursor_up(lines: int) -> None:
    """Move cursor up N lines."""
    sys.stdout.write(f"\033[{lines}A")


def render_race(race: Race) -> str:
    """Render the current race state as a string."""
    lines = []
    lines.append("")

    # Header with race progress
    elapsed = time.time() - race.start_time if race.start_time else 0
    finished_count = len(race.finished_order)
    lines.append(f"  ⏱️  Time: {elapsed:.1f}s  |  Finished: {finished_count}/{len(race.racers)}")
    lines.append("")

    # Race tracks
    for racer in race.racers:
        # Get cat character based on animation frame
        cat_frame = race.frame % len(MINI_CAT_FRAMES)
        cat_char = MINI_CAT_FRAMES[cat_frame]

        # Speed indicator based on tier
        if racer.breed.speed_tier == SpeedTier.LIGHTNING:
            indicator = "⚡"
        elif racer.breed.speed_tier == SpeedTier.FAST:
            indicator = "💨"
        else:
            indicator = "~"

        # Build the track
        pos = int(racer.position)
        pos = min(pos, race.track_length - 1)

        # Add medal if finished
        medal = ""
        if racer.finished:
            rank = race.finished_order.index(racer) + 1
            if rank == 1:
                medal = TROPHY
            elif rank == 2:
                medal = SILVER
            elif rank == 3:
                medal = BRONZE

        before = "·" * pos
        after = "·" * (race.track_length - pos - 1)

        # Format: Name [track with cat] Finish
        track = f"{before}{indicator}{cat_char}{after}"
        name = f"{racer.breed.name:<18}"
        finish = "🏁" if racer.finished else " "

        lines.append(f"  {name} |{track}|{finish} {medal}")

    lines.append("")
    return "\n".join(lines)


def render_final_results(race: Race) -> str:
    """Render the final race results."""
    lines = []
    lines.append("")
    lines.append("  ╔═══════════════════════════════════════════╗")
    lines.append("  ║            🏁 RACE RESULTS 🏁              ║")
    lines.append("  ╚═══════════════════════════════════════════╝")
    lines.append("")

    for i, racer in enumerate(race.finished_order):
        rank = i + 1
        medal = ""
        if rank == 1:
            medal = f"{TROPHY} "
        elif rank == 2:
            medal = f"{SILVER} "
        elif rank == 3:
            medal = f"{BRONZE} "
        else:
            medal = "   "

        time_str = f"{racer.finish_time:.2f}s" if racer.finish_time else "DNF"
        lines.append(
            f"  {rank:2}. {medal}{racer.breed.name:<18} "
            f"{racer.breed.speed_mph:>5.1f} mph  {time_str:>7}"
        )

    lines.append("")

    # Fun fact about the winner
    if race.finished_order:
        winner = race.finished_order[0]
        lines.append(f"  💡 Fun fact: {winner.breed.fun_fact}")

    lines.append("")
    return "\n".join(lines)


def run_race(breeds: list[CatBreed], animate: bool = True) -> Race:
    """
    Run a race between the given cat breeds.

    Args:
        breeds: List of cat breeds to race
        animate: Whether to show animation (False for instant results)

    Returns:
        The completed Race object
    """
    # Create racers and assign lanes
    racers = [Racer(breed=breed, lane=i) for i, breed in enumerate(breeds)]
    race = Race(racers=racers)

    if not animate:
        # Instant calculation based on speed
        for racer in sorted(racers, key=lambda r: -r.breed.speed_mph):
            racer.position = race.track_length
            racer.finished = True
            racer.finish_time = race.track_length / (racer.speed_factor * 15)
            race.finished_order.append(racer)
        return race

    # Animated race
    clear_screen()
    print(get_title_art())

    # Countdown
    for i in [3, 2, 1]:
        clear_screen()
        print(get_title_art())
        print(get_countdown(i))
        time.sleep(0.8)

    clear_screen()
    print(get_title_art())

    race.start_time = time.time()
    frame_delay = 0.05  # 20 FPS

    # Initial render
    output = render_race(race)
    print(output)
    line_count = output.count("\n") + 1

    while not race.is_finished():
        race.update(frame_delay)

        # Move cursor up and re-render
        move_cursor_up(line_count)
        output = render_race(race)
        print(output)

        time.sleep(frame_delay)

    # Show final results
    time.sleep(0.5)
    print(render_final_results(race))

    return race
