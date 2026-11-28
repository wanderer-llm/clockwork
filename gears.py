"""
Gear classes for mechanical clock simulation.

Gears mesh together to transmit rotation. The gear ratio is determined by
the number of teeth on each gear.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Gear:
    """A gear with a certain number of teeth and position in the train."""
    
    name: str  # e.g., "escape_wheel", "main_wheel"
    teeth: int  # number of teeth on the gear
    position: int  # position in the gear train (0 = first gear)
    
    def __post_init__(self):
        if self.teeth <= 0:
            raise ValueError(f"Gear {self.name} must have positive teeth count")
    
    @property
    def ratio(self) -> float:
        """The gear's ratio relative to a unit gear."""
        return self.teeth
    
    def __str__(self) -> str:
        return f"{self.name}({self.teeth}t)"


@dataclass
class GearPair:
    """A pair of meshing gears."""
    
    driver: Gear  # the gear providing rotation
    driven: Gear  # the gear receiving rotation
    
    def __post_init__(self):
        if self.driver is None or self.driven is None:
            raise ValueError("Both driver and driven gears must be specified")
        if self.driver.position + 1 != self.driven.position:
            raise ValueError(f"Gears must be consecutive in position: {self.driver.position} vs {self.driven.position}")
    
    @property
    def ratio(self) -> float:
        """The gear ratio of this pair (driven/drive)."""
        return self.driven.teeth / self.driver.teeth
    
    def __str__(self) -> str:
        return f"{self.driver} -> {self.driven} (ratio: {self.ratio:.3f})"


class GearTrain:
    """A train of meshing gears that transmit rotation."""
    
    def __init__(self, gears: Optional[List[Gear]] = None):
        """
        Create a gear train from a list of gears.
        
        Args:
            gears: List of Gear objects in order (position 0, 1, 2, ...)
        """
        self.gears: List[Gear] = gears or []
        self.pairs: List[GearPair] = []
        self._validate()
    
    def _validate(self) -> None:
        """Validate the gear train structure."""
        if not self.gears:
            return
        
        # Check positions are consecutive
        for i, gear in enumerate(self.gears):
            if gear.position != i:
                raise ValueError(f"Gear {gear.name} should have position {i}, got {gear.position}")
        
        # Create gear pairs
        for i in range(len(self.gears) - 1):
            self.pairs.append(GearPair(self.gears[i], self.gears[i + 1]))
    
    def set_rotation(self, gear_index: int, rotation: float) -> None:
        """
        Set the rotation of a gear and propagate it through the train.
        
        Args:
            gear_index: Index of the gear to set (0-based)
            rotation: Rotation value in arbitrary units
        """
        if gear_index < 0 or gear_index >= len(self.gears):
            raise IndexError(f"Gear index {gear_index} out of range [0, {len(self.gears) - 1}]")
        
        # Set the gear's rotation
        self.gears[gear_index].rotation = rotation
        
        # Propagate rotation to all other gears
        self._propagate_rotation(gear_index, rotation)
    
    def _propagate_rotation(self, source_index: int, source_rotation: float) -> None:
        """Propagate rotation from one gear through the train."""
        if not self.gears:
            return
        
        # Find the source gear
        source = self.gears[source_index]
        
        # Calculate cumulative ratio from source to each gear
        for i, gear in enumerate(self.gears):
            if i == source_index:
                continue
            
            # Calculate the ratio from source to this gear
            ratio = self._calculate_ratio(source, gear)
            gear.rotation = source_rotation * ratio
    
    def _calculate_ratio(self, gear1: Gear, gear2: Gear) -> float:
        """
        Calculate the gear ratio between two gears in the train.
        
        Returns the ratio of gear2's rotation to gear1's rotation.
        """
        if gear1.position == gear2.position:
            return 1.0
        
        # Find the path between the two gears
        if gear1.position < gear2.position:
            start, end = gear1.position, gear2.position
        else:
            start, end = gear2.position, gear1.position
        
        # Calculate cumulative ratio along the path
        cumulative_ratio = 1.0
        for i in range(start, end):
            driver = self.gears[i]
            driven = self.gears[i + 1]
            cumulative_ratio *= driven.teeth / driver.teeth
        
        # Determine sign based on number of gear pairs
        num_pairs = end - start
        if num_pairs % 2 == 0:
            return cumulative_ratio
        else:
            return -cumulative_ratio
    
    def get_ratio(self, gear1_index: int, gear2_index: int) -> float:
        """
        Get the gear ratio between two gears.
        
        Returns the ratio of gear2's rotation to gear1's rotation.
        """
        if gear1_index < 0 or gear1_index >= len(self.gears):
            raise IndexError(f"Gear index {gear1_index} out of range")
        if gear2_index < 0 or gear2_index >= len(self.gears):
            raise IndexError(f"Gear index {gear2_index} out of range")
        
        return self._calculate_ratio(self.gears[gear1_index], self.gears[gear2_index])
    
    def __str__(self) -> str:
        lines = ["Gear Train:", "=" * 40]
        for pair in self.pairs:
            lines.append(f"  {pair}")
        return "\n".join(lines)


if __name__ == "__main__":
    # Example usage
    gear1 = Gear("escape_wheel", 8, 0)
    gear2 = Gear("center_wheel", 48, 1)
    gear3 = Gear("hour_hand_wheel", 60, 2)
    
    train = GearTrain([gear1, gear2, gear3])
    print(train)
    
    # Set rotation on escape wheel
    train.set_rotation(0, 1.0)
    print(f"\nEscape wheel rotation: {gear1.rotation}")
    print(f"Center wheel rotation: {gear2.rotation}")
    print(f"Hour hand wheel rotation: {gear3.rotation}")
    
    # Check ratio
    print(f"\nRatio (escape to hour): {train.get_ratio(0, 2):.3f}")
