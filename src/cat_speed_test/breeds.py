"""Cat breed data with speed metrics.

Speed data based on general research - domestic cats typically run 25-30 mph max.
The Egyptian Mau is widely considered the fastest domestic cat breed.
"""

from dataclasses import dataclass
from enum import Enum


class SpeedTier(Enum):
    """Speed classification for cat breeds."""
    LIGHTNING = "⚡ Lightning"  # 28-30 mph
    FAST = "🏃 Fast"           # 26-28 mph
    AVERAGE = "🐱 Average"      # 24-26 mph
    LEISURELY = "😺 Leisurely"  # 20-24 mph


@dataclass
class CatBreed:
    """A cat breed with speed characteristics."""
    name: str
    speed_mph: float  # Top speed in miles per hour
    description: str
    fun_fact: str

    @property
    def speed_tier(self) -> SpeedTier:
        """Classify the cat's speed tier."""
        if self.speed_mph >= 28:
            return SpeedTier.LIGHTNING
        elif self.speed_mph >= 26:
            return SpeedTier.FAST
        elif self.speed_mph >= 24:
            return SpeedTier.AVERAGE
        else:
            return SpeedTier.LEISURELY

    @property
    def speed_kph(self) -> float:
        """Speed in kilometers per hour."""
        return self.speed_mph * 1.60934


# Cat breed database with researched speed estimates
CAT_BREEDS: dict[str, CatBreed] = {
    "egyptian_mau": CatBreed(
        name="Egyptian Mau",
        speed_mph=30.0,
        description="The fastest domestic cat breed, with a distinctive spotted coat",
        fun_fact="Can run up to 30 mph - the greyhound of cats!"
    ),
    "abyssinian": CatBreed(
        name="Abyssinian",
        speed_mph=29.0,
        description="Athletic and slender with a ticked coat pattern",
        fun_fact="One of the oldest known cat breeds, possibly from ancient Egypt"
    ),
    "bengal": CatBreed(
        name="Bengal",
        speed_mph=28.5,
        description="Wild-looking with leopard-like spots, highly athletic",
        fun_fact="Descended from Asian leopard cats - they love water!"
    ),
    "savannah": CatBreed(
        name="Savannah",
        speed_mph=28.0,
        description="Tall, lean hybrid with serval ancestry",
        fun_fact="Can jump 8 feet high from standing position"
    ),
    "siamese": CatBreed(
        name="Siamese",
        speed_mph=27.5,
        description="Elegant and vocal with striking blue eyes",
        fun_fact="One of the most talkative cat breeds"
    ),
    "oriental_shorthair": CatBreed(
        name="Oriental Shorthair",
        speed_mph=27.0,
        description="Sleek and athletic with large ears",
        fun_fact="Comes in over 300 color combinations!"
    ),
    "manx": CatBreed(
        name="Manx",
        speed_mph=26.5,
        description="Tailless cat with powerful hind legs",
        fun_fact="Extra-long back legs give them a rabbit-like hop"
    ),
    "somali": CatBreed(
        name="Somali",
        speed_mph=26.0,
        description="Long-haired Abyssinian with a bushy tail",
        fun_fact="Known as the 'fox cat' for their fluffy appearance"
    ),
    "domestic_shorthair": CatBreed(
        name="Domestic Shorthair",
        speed_mph=25.0,
        description="The classic mixed-breed house cat",
        fun_fact="Makes up about 95% of cats in the United States"
    ),
    "maine_coon": CatBreed(
        name="Maine Coon",
        speed_mph=24.0,
        description="Gentle giant with a luxurious mane",
        fun_fact="Can weigh up to 25 lbs - one of the largest domestic breeds"
    ),
    "ragdoll": CatBreed(
        name="Ragdoll",
        speed_mph=23.0,
        description="Docile and floppy when picked up",
        fun_fact="Goes limp like a ragdoll when you hold them"
    ),
    "british_shorthair": CatBreed(
        name="British Shorthair",
        speed_mph=22.0,
        description="Chunky and calm with a teddy bear face",
        fun_fact="The Cheshire Cat was based on this breed"
    ),
    "persian": CatBreed(
        name="Persian",
        speed_mph=20.0,
        description="Fluffy and flat-faced, prefers lounging",
        fun_fact="Has been called 'furniture with fur' for their calm demeanor"
    ),
    "scottish_fold": CatBreed(
        name="Scottish Fold",
        speed_mph=21.0,
        description="Round-faced with distinctive folded ears",
        fun_fact="All Scottish Folds trace back to one barn cat named Susie"
    ),
}


def get_breed(breed_id: str) -> CatBreed | None:
    """Get a cat breed by its ID."""
    return CAT_BREEDS.get(breed_id.lower())


def get_all_breeds() -> list[CatBreed]:
    """Get all cat breeds sorted by speed (fastest first)."""
    return sorted(CAT_BREEDS.values(), key=lambda b: b.speed_mph, reverse=True)


def get_breeds_by_tier(tier: SpeedTier) -> list[CatBreed]:
    """Get all breeds in a specific speed tier."""
    return [b for b in CAT_BREEDS.values() if b.speed_tier == tier]
