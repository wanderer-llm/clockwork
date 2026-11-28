"""Tests for clock simulation."""

import pytest
from clock import Clock


def test_clock_creation():
    """Test basic clock creation."""
    c = Clock()
    assert c._hour == 0
    assert c._minute == 0
    assert c._second == 0
    
    assert c.gear_train is not None
    assert c.escapement is not None
    assert c.hands is not None


def test_clock_set_time():
    """Test setting clock time."""
    c = Clock()
    c.set_time(12, 30, 45)
    
    assert c._hour == 12
    assert c._minute == 30
    assert c._second == 45


def test_clock_set_time_zero():
    """Test setting time to 00:00:00."""
    c = Clock()
    c.set_time(0, 0, 0)
    
    assert c._hour == 0
    assert c._minute == 0
    assert c._second == 0


def test_clock_set_time_23():
    """Test setting time to 23:59:59."""
    c = Clock()
    c.set_time(23, 59, 59)
    
    assert c._hour == 23
    assert c._minute == 59
    assert c._second == 59


def test_clock_tick():
    """Test clock ticking."""
    c = Clock()
    c.set_time(12, 0, 0)
    
    c.tick()
    assert c._hour == 12
    assert c._minute == 0
    assert c._second == 1


def test_clock_tick_minute_overflow():
    """Test clock ticking past minute boundary."""
    c = Clock()
    c.set_time(12, 59, 59)
    
    c.tick()
    assert c._hour == 13
    assert c._minute == 0
    assert c._second == 0


def test_clock_tick_hour_overflow():
    """Test clock ticking past hour boundary."""
    c = Clock()
    c.set_time(23, 59, 59)
    
    c.tick()
    assert c._hour == 0
    assert c._minute == 0
    assert c._second == 0


def test_clock_tick_day_overflow():
    """Test clock ticking past day boundary."""
    c = Clock()
    c.set_time(23, 59, 59)
    
    c.tick()
    assert c._hour == 0
    assert c._minute == 0
    assert c._second == 0


def test_clock_get_ascii():
    """Test ASCII representation."""
    c = Clock()
    c.set_time(6, 30, 45)
    
    ascii_str = c.get_ascii()
    assert isinstance(ascii_str, str)
    assert len(ascii_str) > 0


def test_clock_str():
    """Test clock string representation."""
    c = Clock()
    c.set_time(12, 30, 45)
    
    s = str(c)
    assert "hour=12" in s
    assert "minute=30" in s
    assert "second=45" in s


def test_clock_multiple_ticks():
    """Test multiple clock ticks."""
    c = Clock()
    c.set_time(12, 0, 0)
    
    for i in range(60):
        c.tick()
        assert c._second == (i + 1) % 60


def test_clock_multiple_ticks_overflow():
    """Test clock ticking through minute overflow."""
    c = Clock()
    c.set_time(12, 59, 59)
    
    # Tick once - should go to 13:00:00
    c.tick()
    assert c._hour == 13
    assert c._minute == 0
    assert c._second == 0
    
    # Tick again - should go to 13:00:01
    c.tick()
    assert c._second == 1
