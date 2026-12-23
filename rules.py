"""The mode's lanes and numbers, apart so they can be tested without the game."""
# The 2v2 map's lanes, the first player's first, and the prefix of each side's regions.
LANES = (1, 2, 5, 6)
WEST_LANES = (1, 2)
# The waves' owners: their units and the mercenaries sent with them.
WAVE_OWNERS = (11, 12)

# How far past the guard area, in map units, the guards target units: into the corridor top, past
# the longest reach of a wave unit or mercenary (5.5), and short of the lane ends (z 72.5).
LEASH = 8.0

# The guard area's rows: from the gate's place (below the corridor top, where the floor rises) down
# toward the king, on the lanes' squares (their z edges end in .5).
GATE_ROW = 1.5
DEPTH = 11.0


def side_prefix(lane):
    """The prefix of the regions on a lane's side of the map: `L` for the west, `R` for the east."""
    return "L" if lane in WEST_LANES else "R"


def seat_lanes(seated, bot):
    """The lanes the mode plays from what the lobby asks for (lane to player or bot): None when a
    player sits outside the 2v2 lanes. Every lane nobody takes gets a bot, so both teams have two."""
    if any(lane not in LANES for lane in seated):
        return None
    lanes = dict(seated)
    for lane in LANES:
        lanes.setdefault(lane, bot())
    return lanes


def guard_area(corridor_top):
    """Where a side's players build: the corridor between its railings (the width of its top
    region), DEPTH rows down from the gate's place. `corridor_top` is a map region with `left`,
    `bottom` and `right`."""
    top = corridor_top.bottom - GATE_ROW
    return (corridor_top.left, top - DEPTH, corridor_top.right, top)
