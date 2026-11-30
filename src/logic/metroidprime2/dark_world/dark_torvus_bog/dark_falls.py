from BaseClasses import MultiWorld

from ... import (
    can_activate_safe_zone,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class DarkFalls(MetroidPrime2Region):
    name = "Dark Falls"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Upper Hall)",
            door=DoorCover.Any,
            rule=lambda state, player: condition_and([
                condition_or([
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Polluted Mire (Dark Falls Side)",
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
    ]
