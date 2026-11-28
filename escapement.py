"""Escapement mechanism for the clockwork simulation."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Escapement:
    """
    Escapement mechanism that controls the gear train's motion.
    
    The escapement engages with an escape wheel, allowing it to advance
    one tooth at a time in controlled bursts. This converts the continuous
    motion of the power source into discrete ticks that drive the clock.
    
    A simple pendulum-style escapement:
    - Has two pallets that alternately engage the escape wheel teeth
    - Each full oscillation (left-to-right and back) advances one tooth
    - The escapement frequency determines the clock's timekeeping rate
    """
    
    name: str
    escape_teeth: int
    frequency: float  # ticks per second
    locked: bool = True  # Escapement is initially locked
    direction: int = 1  # 1 for forward, -1 for backward
    
    # Current state
    position: float = 0.0  # Position in [0, escape_teeth)
    tooth_index: int = 0   # Which tooth we're on
    pallet_side: str = "left"  # "left" or "right"
    
    def __post_init__(self):
        """Validate the escapement configuration."""
        if self.escape_teeth <= 0:
            raise ValueError("Escape wheel must have positive teeth count")
        if self.frequency <= 0:
            raise ValueError("Frequency must be positive")
        if self.pallet_side not in ("left", "right"):
            raise ValueError("Pallet side must be 'left' or 'right'")
    
    def tick(self, impulse: float) -> bool:
        """
        Attempt to advance the escapement by one tooth.
        
        An impulse from the gear train (e.g., mainspring tension) can
        release the escapement and advance it one tooth.
        
        Args:
            impulse: The driving force (positive value to advance)
            
        Returns:
            True if the escapement advanced, False if locked
        """
        if self.locked:
            return False
        
        # Advance the escape wheel by one tooth
        self.tooth_index += 1
        if self.tooth_index >= self.escape_teeth:
            self.tooth_index = 0  # Wrap around
        
        # Position is the fractional position within the current tooth
        self.position = 0.0
        
        # Toggle pallet side
        self.pallet_side = "right" if self.pallet_side == "left" else "left"
        
        # Re-lock the escapement after the tick
        self.locked = True
        
        return True
    
    def unlock(self) -> None:
        """Unlock the escapement, allowing it to advance."""
        self.locked = False
    
    def lock(self) -> None:
        """Lock the escapement, preventing advancement."""
        self.locked = True
    
    def get_tooth_position(self) -> float:
        """Get the current tooth position as a fraction of the escape wheel."""
        return self.tooth_index / self.escape_teeth
    
    def get_oscillation_state(self) -> str:
        """Describe the current oscillation state."""
        if self.locked:
            return "locked"
        return f"unlocked, pallet={self.pallet_side}, tooth={self.tooth_index}"
    
    def __str__(self) -> str:
        """String representation of the escapement."""
        state = "locked" if self.locked else "unlocked"
        return (f"{self.name}: {state}, pallet={self.pallet_side}, "
                f"tooth={self.tooth_index}/{self.escape_teeth}, "
                f"frequency={self.frequency}Hz")


def create_simple_escapement(name: str, escape_teeth: int = 8, 
                             frequency: float = 1.0) -> Escapement:
    """
    Create a simple escapement for simulation.
    
    Args:
        name: Descriptive name for the escapement
        escape_teeth: Number of teeth on the escape wheel (default 8)
        frequency: Oscillation frequency in ticks per second (default 1.0)
        
    Returns:
        Configured Escapement instance
        
    Example:
        >>> e = create_simple_escapement("main", 8, 1.0)
        >>> e.lock()
        >>> e.unlock()
        >>> e.tick(1.0)  # Advances one tooth
    """
    return Escapement(name=name, escape_teeth=escape_teeth, 
                      frequency=frequency)
