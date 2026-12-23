"""Royal guard: a 2v2 mode on ProLeak's local server. The corridors have no gate, and nobody builds
in their lane: both players of a team build in their king's corridor, between the gate's place and
the king. The waves sprint down their lanes untouched and meet the guard in front of the king. A
wave counts as leaked only once it reaches the king's area.

The mode is its setup, which uses ProLeak's build areas and leak regions, and a handler that makes
the waves sprint. The client scope needs no code."""
from proleak import modes

from .rules import LANES, LEASH, WAVE_OWNERS, guard_area, seat_lanes, side_prefix

TOOLTIP = ("There is no gate, and you cannot build in your lane. You and your partner build together in front of "
           "your King, where every wave and mercenary must pass. Your fighters stay close to it.")


def seat(lobby):
    # Friends take the lanes of the slots they picked, and bots fill every lane left, so each team has two.
    seated = modes.seat_default(lobby)
    if isinstance(seated, modes.Refusal):
        return seated
    lanes = seat_lanes(seated, modes.bots.basic)
    return lanes if lanes is not None else modes.refuse("Royal guard is for up to 2 players and bots a team.")


@modes.mode("royal-guard", title="Royal guard", subtitle="Both players build in front of the King, with no gate.",
            tooltip=TOOLTIP, map="legiontd2_2v2", hue=45, seat=seat)
def setup(game):
    game.gates.enabled = False
    # A cleared lane's fighters stay by the king instead of warping to the catch area.
    game.movement.warps = lambda lane: False
    # Nobody builds on the lanes, so every wave passes them.
    game.notices.leaks = lambda lane: False
    for lane in LANES:
        side = side_prefix(lane)
        king = game.region(side + "King")
        # Both players of a side share the corridor below the gate's place. Their fighters wait at
        # its top edge and target no unit more than LEASH units away from it.
        game.lanes[lane].build_area(guard_area(game.region(side + "CorridorTop")), leash=LEASH)
        game.lanes[lane].leaks_at(king.name)


@modes.on("unit.spawned")
def rush(ev):
    # Every wave unit and mercenary sprints from its spawn, so the waves reach the guard sooner.
    if ev.owner in WAVE_OWNERS:
        ev.unit.sprint()
