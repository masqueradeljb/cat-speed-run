"""Tests for cat breeds module."""

from cat_speed_test.breeds import (
    CAT_BREEDS,
    SpeedTier,
    get_all_breeds,
    get_breed,
    get_breeds_by_tier,
)


def test_get_breed_exists():
    """Test getting an existing breed."""
    breed = get_breed("bengal")
    assert breed is not None
    assert breed.name == "Bengal"
    assert breed.speed_mph == 28.5


def test_get_breed_not_exists():
    """Test getting a non-existent breed."""
    breed = get_breed("unicorn_cat")
    assert breed is None


def test_get_all_breeds_sorted():
    """Test that breeds are sorted by speed."""
    breeds = get_all_breeds()
    assert len(breeds) == len(CAT_BREEDS)
    # Should be sorted fastest first
    for i in range(len(breeds) - 1):
        assert breeds[i].speed_mph >= breeds[i + 1].speed_mph


def test_egyptian_mau_is_fastest():
    """Egyptian Mau should be the fastest breed."""
    breeds = get_all_breeds()
    assert breeds[0].name == "Egyptian Mau"
    assert breeds[0].speed_mph == 30.0


def test_speed_tier_classification():
    """Test speed tier classification."""
    # Lightning tier (28-30 mph)
    egyptian_mau = get_breed("egyptian_mau")
    assert egyptian_mau.speed_tier == SpeedTier.LIGHTNING

    # Fast tier (26-28 mph)
    siamese = get_breed("siamese")
    assert siamese.speed_tier == SpeedTier.FAST

    # Average tier (24-26 mph)
    domestic = get_breed("domestic_shorthair")
    assert domestic.speed_tier == SpeedTier.AVERAGE

    # Leisurely tier (20-24 mph)
    persian = get_breed("persian")
    assert persian.speed_tier == SpeedTier.LEISURELY


def test_speed_kph_conversion():
    """Test mph to kph conversion."""
    breed = get_breed("egyptian_mau")
    assert breed.speed_mph == 30.0
    assert abs(breed.speed_kph - 48.28) < 0.1  # 30 * 1.60934


def test_get_breeds_by_tier():
    """Test filtering breeds by tier."""
    lightning_cats = get_breeds_by_tier(SpeedTier.LIGHTNING)
    assert len(lightning_cats) >= 1
    for cat in lightning_cats:
        assert cat.speed_mph >= 28


def test_all_breeds_have_required_fields():
    """Test that all breeds have non-empty required fields."""
    for breed_id, breed in CAT_BREEDS.items():
        assert breed.name, f"{breed_id} missing name"
        assert breed.speed_mph > 0, f"{breed_id} has invalid speed"
        assert breed.description, f"{breed_id} missing description"
        assert breed.fun_fact, f"{breed_id} missing fun fact"
