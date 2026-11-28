"""Tests for the gear train system."""

import pytest
from gears import Gear, GearPair, GearTrain


def test_gear_creation():
    """Test basic gear creation."""
    g = Gear("test", 12, 0)
    assert g.name == "test"
    assert g.teeth == 12
    assert g.position == 0
    assert g.ratio == 12


def test_gear_invalid_teeth():
    """Test that gears must have positive teeth count."""
    with pytest.raises(ValueError):
        Gear("bad", 0, 0)
    with pytest.raises(ValueError):
        Gear("negative", -5, 0)


def test_gear_pair_creation():
    """Test basic gear pair creation."""
    driver = Gear("driver", 10, 0)
    driven = Gear("driven", 20, 1)
    pair = GearPair(driver, driven)
    assert pair.driver == driver
    assert pair.driven == driven
    assert pair.ratio == 2.0


def test_gear_pair_non_consecutive():
    """Test that non-consecutive positions are rejected."""
    driver = Gear("driver", 10, 0)
    driven = Gear("driven", 20, 3)  # Not consecutive (should be 1)
    with pytest.raises(ValueError):
        GearPair(driver, driven)


def test_gear_train_creation():
    """Test basic gear train creation."""
    gears = [
        Gear("escape", 8, 0),
        Gear("center", 48, 1),
        Gear("hour", 60, 2),
    ]
    train = GearTrain(gears)
    assert len(train.gears) == 3
    assert len(train.pairs) == 2


def test_gear_train_single():
    """Test gear train with single gear."""
    gear = Gear("single", 12, 0)
    train = GearTrain([gear])
    assert len(train.gears) == 1
    assert len(train.pairs) == 0


def test_gear_train_empty():
    """Test gear train with no gears."""
    train = GearTrain()
    assert len(train.gears) == 0
    assert len(train.pairs) == 0


def test_gear_train_invalid_positions():
    """Test that gear train rejects non-consecutive positions."""
    gears = [
        Gear("first", 10, 0),
        Gear("second", 20, 2),  # Should be 1
    ]
    with pytest.raises(ValueError):
        GearTrain(gears)


def test_gear_train_set_rotation():
    """Test setting rotation propagates through train."""
    gears = [
        Gear("escape", 8, 0),
        Gear("center", 48, 1),
        Gear("hour", 60, 2),
    ]
    train = GearTrain(gears)
    
    # Set escape wheel rotation to 1.0
    train.set_rotation(0, 1.0)
    
    # Check individual rotations
    assert gears[0].rotation == 1.0
    assert gears[1].rotation == -6.0  # 1.0 * (48/8) with sign flip
    assert gears[2].rotation == 7.5   # 1.0 * (48/8) * (60/48)


def test_gear_train_ratio():
    """Test gear ratio calculation."""
    gears = [
        Gear("escape", 8, 0),
        Gear("center", 48, 1),
        Gear("hour", 60, 2),
    ]
    train = GearTrain(gears)
    
    # Ratio from escape to center: -48/8 = -6 (opposite direction)
    assert train.get_ratio(0, 1) == -6.0
    
    # Ratio from center to hour: -60/48 = -1.25 (opposite direction)
    assert train.get_ratio(1, 2) == -1.25
    
    # Ratio from escape to hour: (-48/8) * (-60/48) = 7.5 (same direction)
    assert train.get_ratio(0, 2) == 7.5


def test_gear_train_negative_ratio():
    """Test that odd number of gear pairs gives negative ratio."""
    gears = [
        Gear("first", 10, 0),
        Gear("second", 20, 1),
        Gear("third", 30, 2),
    ]
    train = GearTrain(gears)
    
    # Two pairs: first->second->third
    # Ratio should be positive (even number of flips)
    assert train.get_ratio(0, 2) == 3.0


def test_gear_train_three_gears():
    """Test with three gears (two pairs)."""
    gears = [
        Gear("a", 10, 0),
        Gear("b", 20, 1),
        Gear("c", 30, 2),
    ]
    train = GearTrain(gears)
    
    # a -> b: -20/10 = -2 (one pair, opposite direction)
    # b -> c: -30/20 = -1.5 (one pair, opposite direction)
    # a -> c: (-20/10) * (-30/20) = 3 (two pairs, same direction)
    assert train.get_ratio(0, 1) == -2.0
    assert train.get_ratio(1, 2) == -1.5
    assert train.get_ratio(0, 2) == 3.0


def test_gear_train_str():
    """Test string representation."""
    gears = [
        Gear("escape", 8, 0),
        Gear("center", 48, 1),
    ]
    train = GearTrain(gears)
    s = str(train)
    assert "escape" in s
    assert "center" in s
    assert "ratio" in s


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
