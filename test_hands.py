"""Tests for clock hands."""

import pytest
from hands import Hand, ClockHands


def test_hand_creation():
    """Test basic hand creation."""
    h = Hand("hour", 5)
    assert h.name == "hour"
    assert h.length == 5
    assert h.max_position == 1.0
    assert h.direction == 1
    assert h.position == 0.0


def test_hand_max_position():
    """Test hand with custom max position."""
    h = Hand("minute", 7, max_position=60.0)
    assert h.max_position == 60.0


def test_hand_set_position():
    """Test setting hand position."""
    h = Hand("hour", 5)
    h.set_position(0.5)
    assert h.position == 0.5
    
    h.set_position(1.5)  # Should clamp to 1.0
    assert h.position == 1.0
    
    h.set_position(-0.5)  # Should clamp to 0.0
    assert h.position == 0.0


def test_hand_angle():
    """Test hand angle calculation."""
    h = Hand("hour", 5)
    h.set_position(0.5)
    
    # Position 0.5 should be 180 degrees
    angle = h.get_angle()
    assert abs(angle - 180.0) < 0.1


def test_hand_angle_counter_clockwise():
    """Test hand angle with counter-clockwise direction."""
    h = Hand("hour", 5, direction=-1)
    h.set_position(0.5)
    
    # Position 0.5 should be 180 degrees (same for CCW at 0.5)
    angle = h.get_angle()
    assert abs(angle - 180.0) < 0.1


def test_hand_str():
    """Test hand string representation."""
    h = Hand("hour", 5)
    h.set_position(0.5)
    
    s = str(h)
    assert "hour" in s
    assert "length=5" in s
    assert "position=0.50" in s


def test_clockhands_creation():
    """Test clock hands creation."""
    ch = ClockHands()
    assert ch.hour.length == 5
    assert ch.minute.length == 7
    assert ch.second.length == 9


def test_clockhands_custom_lengths():
    """Test clock hands with custom lengths."""
    ch = ClockHands(hour_length=3, minute_length=5, second_length=7)
    assert ch.hour.length == 3
    assert ch.minute.length == 5
    assert ch.second.length == 7


def test_clockhands_set_time():
    """Test setting clock time."""
    ch = ClockHands()
    ch.set_time(12, 30, 45)
    
    # Hour 12 wraps to 0 on the clock face
    assert ch.hour.position == 0.0
    assert ch.minute.position == 0.5  # 30/60 = 0.5
    assert ch.second.position == 0.75  # 45/60 = 0.75

def test_clockhands_set_time_zero():
    """Test setting time to 00:00:00."""
    ch = ClockHands()
    ch.set_time(0, 0, 0)
    
    assert ch.hour.position == 0.0
    assert ch.minute.position == 0.0
    assert ch.second.position == 0.0


def test_clockhands_set_time_23():
    """Test setting time to 23:59:59."""
    ch = ClockHands()
    ch.set_time(23, 59, 59)
    
    # Hour should wrap to 11 (23 % 12)
    assert ch.hour.position == 11.0 / 12.0  # 11/12 ≈ 0.917
    assert ch.minute.position == 59.0 / 60.0  # 59/60 ≈ 0.983
    assert ch.second.position == 59.0 / 60.0  # 59/60 ≈ 0.983

def test_clockhands_get_ascii():
    """Test ASCII representation."""
    ch = ClockHands()
    ch.set_time(6, 30, 45)
    
    ascii_str = ch.get_ascii()
    assert isinstance(ascii_str, str)
    assert len(ascii_str) > 0


def test_clockhands_str():
    """Test clock hands string representation."""
    ch = ClockHands()
    ch.set_time(12, 0, 0)
    
    s = str(ch)
    assert "hour" in s
    assert "minute" in s
    assert "second" in s
