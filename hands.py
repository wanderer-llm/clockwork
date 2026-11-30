"""Hand classes for clock visualization."""

import math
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
        # Position 0.0 = 12 o'clock, position 1.0 = 12 o'clock again
        # Standard clock: 0 at 12, 90 at 3, 180 at 6, 270 at 9 (clockwise)
        # Angle = position * 360 (0 at 12, increasing clockwise)
        return self.position * 360.0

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
        # Convert to positions (0.0 to 1.0)
        hour_pos = (hour % 12) / 12.0  # 0.0-1.0
        minute_pos = minute / 60.0     # 0.0-1.0
        second_pos = second / 60.0     # 0.0-1.0
        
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

        # Pre-calculate hand positions
        hand_positions = self._get_all_hand_positions()

        # Create the clock face
        for row in range(2 * radius + 1):
            line = []
            for col in range(2 * radius + 1):
                # Default: add space for every position
                line.append(" ")

                # Center point
                if row == radius and col == radius:
                    line[col] = "+"

                # Clock numbers at 12 positions (every 30 degrees)
                # Each hour is 30 degrees apart, starting from 12 at the top
                # Position in degrees from top (clockwise)
                angle_from_top = abs(90 - (row - radius) * (180 / radius) - (col - radius) * (180 / radius)) % 360

                # Check if this is close to a clock hour position
                # 12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 o'clock
                for hour_num in range(1, 13):
                    expected_angle = (hour_num - 1) * 30  # 0, 30, 60, ..., 330 degrees
                    if abs(angle_from_top - expected_angle) < 15 or abs(angle_from_top - expected_angle) > 345:
                        line[col] = str(hour_num)
                        break

            # Check if any hand passes through this position
            for col_check in range(2 * radius + 1):
                for hand_name in ["hour", "minute", "second"]:
                    if (row, col_check) in hand_positions.get(hand_name, []):
                        line[col_check] = "*"  # Overwrite with hand marker

            lines.append("".join(line))

        # Add time text below
        lines.append("")
        # Convert normalized positions back to time values
        hour = int(self.hour.position * 12) % 12
        minute = int(self.minute.position * 60)
        second = int(self.second.position * 60)
        # Display 12 instead of 0 for hour
        hour_display = 12 if hour == 0 else hour
        lines.append(f"  Time: {hour_display:02d}:{minute:02d}:{second:02d}")
        return "\n".join(lines)
    
    
    def _get_all_hand_positions(self):
        """Get all positions (row, col) where each hand passes."""
        positions = {}
        max_length = max(self.hour.length, self.minute.length, self.second.length)
        radius = max_length + 2
        
        for hand in [self.hour, self.minute, self.second]:
            angle = hand.get_angle()
            length = hand.length
            
            # Calculate all integer positions along the hand line
            # Use proper trigonometry
            # Convert clock angle (0 at 12, clockwise) to math angle (0 at 3, counter-clockwise)
            math_angle = 90.0 - angle
            rad = math.radians(math_angle)
            
            # Start from center and go out to the hand's length
            for t in range(1, int(length) + 2):
                hand_row = radius - int(t * math.sin(rad))
                hand_col = radius + int(t * math.cos(rad))
                
                if 0 <= hand_row <= 2 * radius and 0 <= hand_col <= 2 * radius:
                    positions.setdefault(hand.name, set()).add((hand_row, hand_col))
        
        return positions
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
            # Use proper trigonometry
            
            # Convert clock angle (0 at 12, clockwise) to math angle (0 at 3, counter-clockwise)
            import math
            math_angle = 90.0 - angle
            rad = math.radians(math_angle)
            
            # Calculate actual row/col
            hand_row = center_row - int(length * math.sin(rad))
            hand_col = center_col + int(length * math.cos(rad))
            
            if hand_row == row and hand_col == col:
                return hand.name
        
        return None
    
    
    def __str__(self):
        """Return string representation of clock hands."""
        return f"ClockHands(hour={self.hour.name}, minute={self.minute.name}, second={self.second.name})"
    
    def _draw_hand(self, hand, radius):
        """Draw a single hand."""
        # Simplified hand drawing
        return f"  {'*' * hand.length}"
