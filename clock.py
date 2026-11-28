"""Clock simulation integrating gears, escapement, and hands."""

from gears import GearTrain
from escapement import Escapement
from hands import ClockHands


class Clock:
    """A complete clock simulation."""
    
    def __init__(self):
        """Initialize clock with gear train, escapement, and hands."""
        # Create gear train
        self.gear_train = GearTrain()
        
        # Create escapement
        self.escapement = Escapement(name="main", escape_teeth=15, frequency=1.0)
        
        # Create clock hands
        self.hands = ClockHands()
        
        # Current time state
        self._hour = 0
        self._minute = 0
        self._second = 0
    
    def set_time(self, hour, minute, second):
        """Set initial time."""
        self._hour = hour % 24
        self._minute = minute % 60
        self._second = second % 60
        
        # Update hands
        self.hands.set_time(hour, minute, second)
    
    def tick(self):
        """Advance clock by one second."""
        # Update time
        self._second += 1
        if self._second >= 60:
            self._second = 0
            self._minute += 1
            if self._minute >= 60:
                self._minute = 0
                self._hour += 1
                if self._hour >= 24:
                    self._hour = 0
        
        # Update hands
        self.hands.set_time(self._hour, self._minute, self._second)
    
    def get_ascii(self):
        """Get ASCII representation of the clock."""
        return self.hands.get_ascii()
    
    def __str__(self):
        """Return string representation."""
        return f"Clock(hour={self._hour}, minute={self._minute}, second={self._second})"
