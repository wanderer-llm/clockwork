"""Clock simulation integrating gears, escapement, and hands."""

import math
from gears import Gear, GearPair, GearTrain
from escapement import Escapement
from hands import ClockHands


class Clock:
    """A complete mechanical clock simulation."""
    
    def __init__(self):
        """Initialize clock with gear train, escapement, and hands."""
        # Create gear train with proper ratios for a mechanical clock
        # Escape wheel: 8 teeth (advances 1 tooth per second)
        # Center wheel: 48 teeth (ratio 6:1 with escape wheel)
        # Hour wheel: 60 teeth (ratio 1.25:1 with center wheel, total 7.5:1 from escape)
        # Minute wheel: 120 teeth (ratio 2:1 with hour wheel, total 15:1 from escape)
        # Second hand is driven directly from escape wheel
        
        # Build gear list first
        gears = []
        
        # Escape wheel - advances 1 tooth per tick
        escape_wheel = Gear("escape_wheel", 8, 0)
        gears.append(escape_wheel)
        
        # Center wheel (drives hour hand)
        center_wheel = Gear("center_wheel", 48, 1)
        gears.append(center_wheel)
        
        # Hour wheel (directly drives hour hand)
        hour_wheel = Gear("hour_wheel", 60, 2)
        gears.append(hour_wheel)
        
        # Minute wheel (drives minute hand)
        minute_wheel = Gear("minute_wheel", 120, 3)
        gears.append(minute_wheel)
        
        # Second wheel (directly driven from escape wheel)
        second_wheel = Gear("second_wheel", 8, 4)
        gears.append(second_wheel)
        
        # Create gear train
        self.gear_train = GearTrain(gears)
        
        # Create escapement
        self.escapement = Escapement(name="main", escape_teeth=8, frequency=1.0)
        
        # Create clock hands with appropriate lengths
        self.hands = ClockHands(
            hour_length=5,
            minute_length=7,
            second_length=9
        )
        
        # Current time state (for set_time)
        self._hour = 0
        self._minute = 0
        self._second = 0
        
        # Gear rotation state (in revolutions)
        self._escape_rotation = 0.0
        self._center_rotation = 0.0
        self._hour_rotation = 0.0
        self._minute_rotation = 0.0
        self._second_rotation = 0.0
    
    def set_time(self, hour, minute, second):
        """Set initial time."""
        self._hour = hour % 24
        self._minute = minute % 60
        self._second = second % 60
        
        # Calculate initial gear rotations based on time
        # Escape wheel: 8 teeth per second, so 1 revolution = 8 seconds
        # Escape rotation = total seconds / 8
        total_seconds = self._hour * 3600 + self._minute * 60 + self._second
        self._escape_rotation = total_seconds / 8.0
        
        # Center wheel: 48 teeth, ratio 6:1 with escape wheel
        self._center_rotation = self._escape_rotation * 6.0 / 48.0
        
        # Hour wheel: 60 teeth, ratio 1.25:1 with center wheel
        self._hour_rotation = self._center_rotation * 1.25
        
        # Minute wheel: 120 teeth, ratio 2:1 with hour wheel
        self._minute_rotation = self._hour_rotation * 2.0
        
        # Second wheel: 8 teeth, same as escape wheel
        self._second_rotation = self._escape_rotation
        
        # Update hands based on gear rotations
        self._update_hands_from_rotations()
        
        # Reset escapement to unlocked state
        self.escapement.unlock()
    
    def _update_hands_from_rotations(self):
        """Update hand positions based on gear rotations."""
        # Convert rotations to positions (0.0-1.0)
        # Hour hand: 1 revolution = 12 hours
        hour_pos = self._hour_rotation % 1.0
        self.hands.hour.set_position(hour_pos)
        
        # Minute hand: 1 revolution = 60 minutes
        minute_pos = self._minute_rotation % 1.0
        self.hands.minute.set_position(minute_pos)
        
        # Second hand: 1 revolution = 60 seconds
        second_pos = self._second_rotation % 1.0
        self.hands.second.set_position(second_pos)
    
    def tick(self):
        """Advance clock by one second using mechanical gear train."""
        # Unlock escapement to allow movement
        self.escapement.unlock()
        
        # Advance escape wheel by 1 tooth
        # 1 tooth = 1/8 of a revolution
        self._escape_rotation += 1.0 / 8.0
        
        # Propagate rotation through gear train
        # Center wheel: ratio 6:1 with escape wheel
        self._center_rotation += 6.0 / 48.0
        
        # Hour wheel: ratio 1.25:1 with center wheel
        self._hour_rotation += 1.25 / 60.0
        
        # Minute wheel: ratio 2:1 with hour wheel
        self._minute_rotation += 2.0 / 60.0
        
        # Second wheel: same as escape wheel (1:1)
        self._second_rotation += 1.0 / 8.0
        
        # Lock escapement to stop movement
        self.escapement.lock()
        
        # Update time state
        self._second += 1
        if self._second >= 60:
            self._second = 0
            self._minute += 1
            if self._minute >= 60:
                self._minute = 0
                self._hour += 1
                if self._hour >= 24:
                    self._hour = 0
        
        # Update hands based on new gear rotations
        self._update_hands_from_rotations()
    
    def get_ascii(self):
        """Get ASCII representation of the clock."""
        return self.hands.get_ascii()
    
    def __str__(self):
        """Return string representation."""
        return f"Clock(hour={self._hour}, minute={self._minute}, second={self._second})"
