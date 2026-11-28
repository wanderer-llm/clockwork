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
        max_length = max(self.hour.length, self.minute.length, self.second.length)
        radius = max_length + 2
        
        # Create the clock face
        for row in range(2 * radius + 1):
            line = ""
            for col in range(2 * radius + 1):
                # Center point
                if row == radius and col == radius:
                    line += "+"
                # Clock numbers (simplified - just at top)
                elif col == radius and row < radius:
                    hour_num = radius - row
                    line += str(hour_num) if hour_num <= 12 else ""
                # Check if hand passes through this position
                elif row < radius:
                    hand_pos = self._get_hand_position(row, col, radius)
                    if hand_pos is not None:
                        line += "*"
                    else:
                        line += " "
                else:
                    line += " "
            lines.append(line)
        
        # Add time text below
        lines.append("")
        lines.append(f"  Time: {self.hour.position:.0f}:{self.minute.position:.0f}:{self.second.position:.0f}")
        
        return "\n".join(lines)
    
    def _get_hand_position(self, row, col, radius):
        """Check if any hand passes through (row, col)."""
        center_row = radius
        center_col = radius
        
        for hand in [self.hour, self.minute, self.second]:
            angle = hand.get_angle()
            length = hand.length
            
            # Calculate position on the clock face
            # row increases downward, col increases rightward
            # 0 degrees is at 3 o'clock (right), increasing clockwise
            # row = center_row - length * sin(angle)
            # col = center_col + length * cos(angle)
            
            sin_val = (angle / 360.0) * 2 - 1  # Maps 0-360 to -1 to 1
            cos_val = 1 - 2 * abs(sin_val)      # Simplified cosine
            
            # Calculate actual row/col
            hand_row = center_row - int(length * sin_val)
            hand_col = center_col + int(length * cos_val)
            
            if hand_row == row and hand_col == col:
                return hand.name
        
        return None
    
    def _draw_hand(self, hand, radius):
        """Draw a single hand."""
        # Simplified hand drawing
        return f"  {'*' * hand.length}"
    
    def __str__(self):
        """Return string representation."""
        return f"ClockHands(hour={self.hour}, minute={self.minute}, second={self.second})"
