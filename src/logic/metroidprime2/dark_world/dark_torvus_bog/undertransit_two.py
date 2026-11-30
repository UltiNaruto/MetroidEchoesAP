from BaseClasses import MultiWorld

from ... import (
    can_activate_safe_zone,
    can_lay_bomb,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class UndertransitTwo_DungeonSide(MetroidPrime2Region):
    name = "Undertransit Two"
    desc = "Dungeon Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dungeon (Undertransit Two Side)",
            door=DoorCover.Any,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertransit Two (Sacrificial Chamber Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_lay_bomb(state, player),
            ]),
        ),
    ]


class UndertransitTwo_SacrificialChamberSide(MetroidPrime2Region):
    name = "Undertransit Two"
    desc = "Sacrificial Chamber Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Sacrificial Chamber (Main)",
            door=DoorCover.Dark,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                condition_and([
                    can_activate_safe_zone(state, player),
                    condition_or([
                        state.count("Energy Tank", player) >= 1,
                        has_dark_suit(state, player),
                    ]),
                ]),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertransit Two (Dungeon Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_lay_bomb(state, player),
            ]),
        ),
    ]
