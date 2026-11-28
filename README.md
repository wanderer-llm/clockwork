# clockwork

A mechanical clock simulation with gear trains, escapement mechanism, and hands that move according to the gears, visualized in ASCII.

## Components

- **gears.py**: Gear class with teeth count and position, GearPair for meshing gears, GearTrain managing gear sequences
- **escapement.py**: Escapement class with tick, lock/unlock, wraparound, and oscillation state tracking
- **hands.py**: Hand class with position tracking, ClockHands class with time setting and ASCII visualization
- **clock.py**: Clock class integrating all components

## Running

```bash
cd ~/clockwork
python3 -m pytest -q  # Run tests
python3 -c "from clock import Clock; c = Clock(); c.set_time(12, 30, 45); print(c.get_ascii())"  # Demo
```

## Tests

All tests pass: `python3 -m pytest -q`
