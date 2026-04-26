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


class PutridAlcove_PoisonedBogSide(MetroidPrime2Region):
    name = "Putrid Alcove"
    desc = "Poisoned Bog Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Putrid Alcove (Dark Forgotten Bridge Side)",
            door=DoorCover.Opened,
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
            destination="Dark Torvus Bog - Venomous Pond (High Safe Zone)",
            door=DoorCover.PowerBomb,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
    ]


class PutridAlcove_DarkForgottenBridgeSide(MetroidPrime2Region):
    name = "Putrid Alcove"
    desc = "Dark Forgotten Bridge Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Putrid Alcove (Poisoned Bog Side)",
            door=DoorCover.Opened,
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
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Putrid Alcove Side)",
            door=DoorCover.PowerBomb,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
    ]
