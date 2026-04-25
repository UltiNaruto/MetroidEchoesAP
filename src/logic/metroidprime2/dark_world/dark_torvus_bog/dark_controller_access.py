from BaseClasses import MultiWorld

from ... import (
    can_use_light_beam,
    can_use_screw_attack,
    has_dark_suit,
    has_light_suit,
    can_activate_safe_zone,
    can_use_grapple_beam,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class DarkControllerAccess(MetroidPrime2Region):
    name = "Dark Controller Access"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Energy Controller",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_lay_bomb(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Temple",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]
