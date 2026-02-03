# Cat Breed Speed Race 🐱🏁

A fun terminal-based racing game that compares running speeds of different cat breeds!

## Features

- **14 cat breeds** with researched speed data (20-30 mph range)
- **Animated ASCII racing** with real-time position updates
- **Interactive mode** with menus for easy exploration
- **CLI commands** for quick races from the command line
- **Fun facts** about each breed

## Installation

```bash
pip install -e .
```

## Usage

### Interactive Mode (default)
```bash
python -m cat_speed_test
```

### Quick Race
```bash
# Race 4 random cats
python -m cat_speed_test --race

# Race specific breeds
python -m cat_speed_test --race egyptian_mau bengal persian siamese

# Race 6 random cats
python -m cat_speed_test --race --count 6
```

### List All Breeds
```bash
python -m cat_speed_test --list
```

### Breed Info
```bash
python -m cat_speed_test --info bengal
```

### Championship (All Breeds)
```bash
python -m cat_speed_test --championship
```

## Cat Breeds Included

| Breed | Speed | Tier |
|-------|-------|------|
| Egyptian Mau | 30 mph | ⚡ Lightning |
| Abyssinian | 29 mph | ⚡ Lightning |
| Bengal | 28.5 mph | ⚡ Lightning |
| Savannah | 28 mph | ⚡ Lightning |
| Siamese | 27.5 mph | 🏃 Fast |
| Oriental Shorthair | 27 mph | 🏃 Fast |
| Manx | 26.5 mph | 🏃 Fast |
| Somali | 26 mph | 🏃 Fast |
| Domestic Shorthair | 25 mph | 🐱 Average |
| Maine Coon | 24 mph | 🐱 Average |
| Ragdoll | 23 mph | 😺 Leisurely |
| British Shorthair | 22 mph | 😺 Leisurely |
| Scottish Fold | 21 mph | 😺 Leisurely |
| Persian | 20 mph | 😺 Leisurely |

## Speed Notes

Domestic cats can sprint at speeds of 20-30 mph in short bursts. The **Egyptian Mau** is widely considered the fastest domestic cat breed. Larger, fluffier breeds like **Persians** and **British Shorthairs** tend to be more leisurely.

For comparison:
- 🐆 Cheetah: 70 mph (the animal kingdom's speed champion)
- 🐕 Greyhound: 45 mph
- 🐱 House cat: 20-30 mph
- 🏃 Usain Bolt: 27.8 mph (world's fastest human)

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linter
ruff check src/
```

## Status

This is an experimental/fun project for entertainment and learning purposes.
