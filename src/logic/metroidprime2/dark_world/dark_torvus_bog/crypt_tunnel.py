from BaseClasses import MultiWorld

from ... import (
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_or


class CryptTunnel(MetroidPrime2Region):
    name = "Crypt Tunnel"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Top)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 3,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Cage Crypt Side)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 3,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]
