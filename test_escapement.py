"""Tests for the escapement mechanism."""

import pytest
from escapement import Escapement, create_simple_escapement


def test_escapement_creation():
    """Test basic escapement creation."""
    e = Escapement("test", 8, 1.0)
    assert e.name == "test"
    assert e.escape_teeth == 8
    assert e.frequency == 1.0
    assert e.locked is True
    assert e.position == 0.0
    assert e.tooth_index == 0
    assert e.pallet_side == "left"


def test_escapement_invalid_teeth():
    """Test that escapement must have positive teeth count."""
    with pytest.raises(ValueError):
        Escapement("bad", 0, 1.0)
    with pytest.raises(ValueError):
        Escapement("negative", -5, 1.0)


def test_escapement_invalid_frequency():
    """Test that escapement must have positive frequency."""
    with pytest.raises(ValueError):
        Escapement("bad", 8, 0.0)
    with pytest.raises(ValueError):
        Escapement("negative", 8, -1.0)


def test_escapement_invalid_pallet_side():
    """Test that pallet side must be valid."""
    with pytest.raises(ValueError):
        Escapement("bad", 8, 1.0, pallet_side="up")


def test_escapement_tick_locked():
    """Test that locked escapement cannot tick."""
    e = Escapement("test", 8, 1.0)
    assert e.locked is True
    
    # Locked escapement should not advance
    result = e.tick(1.0)
    assert result is False
    assert e.tooth_index == 0
    assert e.position == 0.0


def test_escapement_unlock_tick():
    """Test that unlocked escapement can tick."""
    e = Escapement("test", 8, 1.0)
    e.unlock()
    
    # Unlocked escapement should advance one tooth
    result = e.tick(1.0)
    assert result is True
    assert e.tooth_index == 1
    assert e.position == 0.0  # Position resets to 0 within the tooth
    assert e.pallet_side == "right"
    assert e.locked is True  # Escapement locks after ticking


def test_escapement_multiple_ticks():
    """Test multiple consecutive ticks."""
    e = Escapement("test", 12, 1.0)
    e.unlock()
    
    # Tick 3 times - each tick advances one tooth and locks
    # Need to unlock before each tick
    for i in range(3):
        e.unlock()
        assert e.tick(1.0) is True
    
    assert e.tooth_index == 3
    assert e.position == 0.0
    assert e.pallet_side == "right"  # Started left, toggled 3 times


def test_escapement_wraparound():
    """Test that escapement wraps around the escape wheel."""
    e = Escapement("test", 8, 1.0)
    e.unlock()
    
    # Tick past the end (8 teeth, tick 12 times)
    for i in range(12):
        e.unlock()
        assert e.tick(1.0) is True
    
    # Should wrap around to tooth 4 (12 mod 8 = 4)
    assert e.tooth_index == 4
    assert e.position == 0.0


def test_escapement_tooth_position():
    """Test tooth position calculation."""
    e = Escapement("test", 8, 1.0)
    e.unlock()
    
    for i in range(5):
        e.unlock()
        e.tick(1.0)
    
    # Position should be fractional within the wheel (tooth 5 of 8)
    assert e.get_tooth_position() == 5.0 / 8.0  # 0.625


def test_escapement_str():
    """Test string representation."""
    e = Escapement("test", 8, 1.0)
    e.unlock()
    e.tick(1.0)
    
    s = str(e)
    assert "test" in s
    assert "locked" in s  # Escapement locks after ticking
    assert "pallet=right" in s
    assert "tooth=1/8" in s


def test_escapement_lock_unlock():
    """Test manual lock/unlock control."""
    e = Escapement("test", 8, 1.0)
    
    # Start locked
    assert e.locked is True
    
    # Unlock and tick
    e.unlock()
    assert e.tick(1.0) is True
    
    # Re-lock
    e.lock()
    assert e.locked is True
    assert e.tick(1.0) is False


def test_escapement_tooth_position_unlocked():
    """Test tooth position when unlocked but not ticked."""
    e = Escapement("test", 8, 1.0)
    e.unlock()
    
    # Should still be at tooth 0
    assert e.get_tooth_position() == 0.0 / 8.0


def test_escapement_oscillation_state():
    """Test oscillation state reporting."""
    e = Escapement("test", 8, 1.0)
    
    # Locked state
    e.lock()
    assert e.get_oscillation_state() == "locked"
    
    # Unlocked state
    e.unlock()
    state = e.get_oscillation_state()
    assert "unlocked" in state
    assert "pallet=left" in state


def test_create_simple_escapement():
    """Test escapement factory function."""
    e = create_simple_escapement("main", 8, 1.0)
    assert e.name == "main"
    assert e.escape_teeth == 8
    assert e.frequency == 1.0
    
    e2 = create_simple_escapement("fast", escape_teeth=6, frequency=2.0)
    assert e2.escape_teeth == 6
    assert e2.frequency == 2.0


def test_escapement_direction():
    """Test direction parameter."""
    e_forward = Escapement("forward", 8, 1.0, direction=1)
    e_backward = Escapement("backward", 8, 1.0, direction=-1)
    
    assert e_forward.direction == 1
    assert e_backward.direction == -1
