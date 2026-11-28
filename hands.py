"""Hand classes for clock visualization."""

from escapement import Escapement


class Hand:
    """A clock hand with length and position."""
    
    def __init__(self, name, length, max_position=1.0, direction=1):
        """
        Create a hand.
        
        Args:
            name: Hand identifier
            length: Number of ASCII characters for the hand
            max_position: Maximum position (typically 1.0)
            direction: 1 for clockwise, -1 for counter-clockwise
        """
        self.name = name
        self.length = length
        self.max_position = max_position
        self.direction = direction
        self.position = 0.0  # Current position (0.0 to 1.0)
    
    def set_position(self, position):
        """Set hand position."""
        self.position = max(0.0, min(self.max_position, position))

    def get_angle(self):
        """Get hand angle in degrees (0-360)."""
        angle = self.position * 360.0
        if self.direction < 0:
            angle = 360.0 - angle
        return angle
    
    def __str__(self):
        """Return string representation."""
        return f"Hand(name={self.name}, length={self.length}, position={self.position:.2f})"


class ClockHands:
    """Collection of clock hands that work together."""
    
    def __init__(self, hour_length=5, minute_length=7, second_length=9):
        """
        Create clock hands.
        
        Args:
            hour_length: Length of hour hand
            minute_length: Length of minute hand
            second_length: Length of second hand
        """
        self.hour = Hand("hour", hour_length, max_position=12.0, direction=1)
        self.minute = Hand("minute", minute_length, max_position=60.0, direction=1)
        self.second = Hand("second", second_length, max_position=60.0, direction=1)
    
    def set_time(self, hour, minute, second):
        """
        Set clock time.
        
        Args:
            hour: Hour (0-23)
            minute: Minute (0-59)
            second: Second (0-59)
        """
        # Convert to positions
        hour_pos = hour % 12  # 0-11
        minute_pos = minute  # 0-59
        second_pos = second  # 0-59
        
        # Update hand positions
        self.hour.set_position(hour_pos)
        self.minute.set_position(minute_pos)
        self.second.set_position(second_pos)
    
    def get_ascii(self):
        """
        Get ASCII representation of the clock face with hands.
        
        Returns:
            String with ASCII clock visualization
        """
        lines = []
        # Clock face dimensions
        radius = max(self.hour.length, self.minute.length, self.second.length) + 2
        
        # Create the clock face
        for row in range(radius * 2 + 1):
            line = ""
            for col in range(radius * 2 + 1):
                # Center point
                if row == radius and col == radius:
                    line += "+"
                # Clock numbers (simplified)
                elif row == 0 and col == radius:
                    line += "12"
                # Hands are drawn below
            lines.append(line)
        
        # Draw hands
        lines.append(" ")
        lines.append(self._draw_hand(self.hour, radius))
        lines.append(self._draw_hand(self.minute, radius))
        lines.append(self._draw_hand(self.second, radius))
        
        return "\n".join(lines)
    
    def _draw_hand(self, hand, radius):
        """Draw a single hand."""
        # Simplified hand drawing
        return f"  {'*' * hand.length}"
    
    def __str__(self):
        """Return string representation."""
        return f"ClockHands(hour={self.hour}, minute={self.minute}, second={self.second})"
