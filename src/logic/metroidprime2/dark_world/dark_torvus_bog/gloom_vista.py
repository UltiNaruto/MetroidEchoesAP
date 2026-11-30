from BaseClasses import MultiWorld

from ... import (
    has_dark_suit,
    has_light_suit,
    can_activate_safe_zone,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class GloomVista(MetroidPrime2Region):
    name = "Gloom Vista"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Polluted Mire (Gloom Vista Side)",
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
            # TODO: Match region name
            destination="P|Torvus Bog - Meditation Vista (Entrance)",
            door=DoorCover.Opened,
            rule=lambda state, player: True,
        ),
    ]
