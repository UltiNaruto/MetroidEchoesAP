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


class UndertransitOne_CryptSide(MetroidPrime2Region):
    name = "Undertransit One"
    desc = "Crypt Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Barrier Platform)",
            door=DoorCover.Any,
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
            destination="Dark Torvus Bog - Undertransit One (Sacrificial Chamber Side)",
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


class UndertransitOne_SacrificialChamberSide(MetroidPrime2Region):
    name = "Undertransit One"
    desc = "Sacrificial Chamber Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Sacrificial Chamber (Main)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertransit One (Crypt Side)",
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
