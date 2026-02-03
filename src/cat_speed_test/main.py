"""Main entry point for Cat Breed Speed Race CLI."""

import argparse
import random

from .ascii_art import get_title_art
from .breeds import CAT_BREEDS, CatBreed, get_all_breeds, get_breed
from .race import run_race


def list_breeds() -> None:
    """List all available cat breeds with their speeds."""
    print(get_title_art())
    print("  📋 Available Cat Breeds (sorted by speed)")
    print("  " + "=" * 45)
    print()

    for i, breed in enumerate(get_all_breeds(), 1):
        tier_emoji = breed.speed_tier.value.split()[0]
        print(f"  {i:2}. {tier_emoji} {breed.name:<20} {breed.speed_mph:>5.1f} mph")

    print()
    print("  Speed Tiers:")
    print("    ⚡ Lightning (28-30 mph)  🏃 Fast (26-28 mph)")
    print("    🐱 Average (24-26 mph)    😺 Leisurely (20-24 mph)")
    print()


def show_breed_info(breed_id: str) -> None:
    """Show detailed info about a specific breed."""
    breed = get_breed(breed_id)
    if not breed:
        print(f"  ❌ Unknown breed: {breed_id}")
        print("  Use --list to see available breeds")
        return

    print()
    print(f"  🐱 {breed.name}")
    print("  " + "─" * 40)
    print(f"  Speed:       {breed.speed_mph} mph ({breed.speed_kph:.1f} kph)")
    print(f"  Tier:        {breed.speed_tier.value}")
    print(f"  Description: {breed.description}")
    print(f"  Fun fact:    {breed.fun_fact}")
    print()


def run_quick_race(breed_ids: list[str] | None = None, count: int = 4) -> None:
    """Run a race with specified or random breeds."""
    breeds: list[CatBreed] = []

    if breed_ids:
        for bid in breed_ids:
            breed = get_breed(bid)
            if breed:
                breeds.append(breed)
            else:
                print(f"  ⚠️  Unknown breed '{bid}', skipping...")
    else:
        # Random selection
        all_breeds = list(CAT_BREEDS.values())
        breeds = random.sample(all_breeds, min(count, len(all_breeds)))

    if len(breeds) < 2:
        print("  ❌ Need at least 2 cats to race!")
        return

    run_race(breeds)


def run_championship() -> None:
    """Run a championship with all breeds."""
    print(get_title_art())
    print("  🏆 ULTIMATE CAT CHAMPIONSHIP 🏆")
    print("  All breeds compete for glory!")
    print()
    input("  Press Enter to start...")

    breeds = list(CAT_BREEDS.values())
    run_race(breeds)


def interactive_mode() -> None:
    """Run interactive menu mode."""
    while True:
        print(get_title_art())
        print("  What would you like to do?")
        print()
        print("  1. 🏁 Quick Race (4 random cats)")
        print("  2. 🎯 Custom Race (pick your cats)")
        print("  3. 🏆 Championship (all breeds)")
        print("  4. 📋 List all breeds")
        print("  5. 🔍 Breed info")
        print("  6. 🚪 Exit")
        print()

        choice = input("  Enter choice (1-6): ").strip()

        if choice == "1":
            run_quick_race()
            input("\n  Press Enter to continue...")
        elif choice == "2":
            print()
            list_breeds()
            print("  Enter breed names/IDs separated by commas")
            print("  Example: egyptian_mau, bengal, persian, siamese")
            print()
            breeds_input = input("  Breeds: ").strip()
            if breeds_input:
                breed_ids = [b.strip().lower().replace(" ", "_") for b in breeds_input.split(",")]
                run_quick_race(breed_ids)
            input("\n  Press Enter to continue...")
        elif choice == "3":
            run_championship()
            input("\n  Press Enter to continue...")
        elif choice == "4":
            list_breeds()
            input("\n  Press Enter to continue...")
        elif choice == "5":
            print()
            breed_id = input("  Enter breed name/ID: ").strip().lower().replace(" ", "_")
            show_breed_info(breed_id)
            input("\n  Press Enter to continue...")
        elif choice == "6":
            print("\n  👋 Thanks for racing! Meow!\n")
            break
        else:
            print("\n  ❌ Invalid choice, try again...")


def main() -> None:
    """Run the main CLI application."""
    parser = argparse.ArgumentParser(
        description="🐱 Cat Breed Speed Race - Terminal Edition",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                     # Interactive mode
  %(prog)s --list              # List all breeds
  %(prog)s --race              # Quick race with random cats
  %(prog)s --race egyptian_mau bengal persian siamese
  %(prog)s --championship      # All breeds compete
  %(prog)s --info bengal       # Show breed details
        """,
    )

    parser.add_argument(
        "--list", "-l",
        action="store_true",
        help="List all available cat breeds",
    )
    parser.add_argument(
        "--race", "-r",
        nargs="*",
        metavar="BREED",
        help="Run a race (optionally specify breeds)",
    )
    parser.add_argument(
        "--championship", "-c",
        action="store_true",
        help="Run championship with all breeds",
    )
    parser.add_argument(
        "--info", "-i",
        metavar="BREED",
        help="Show detailed info about a breed",
    )
    parser.add_argument(
        "--count", "-n",
        type=int,
        default=4,
        help="Number of random cats for quick race (default: 4)",
    )

    args = parser.parse_args()

    # Handle specific commands
    if args.list:
        list_breeds()
    elif args.race is not None:
        if args.race:
            run_quick_race(args.race)
        else:
            run_quick_race(count=args.count)
    elif args.championship:
        run_championship()
    elif args.info:
        show_breed_info(args.info)
    else:
        # Default: interactive mode
        interactive_mode()


if __name__ == "__main__":
    main()
