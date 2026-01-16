from BaseClasses import MultiWorld

from ... import (
    has_dark_suit,
    has_light_suit,
    can_activate_safe_zone,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class BroodingGround_ForgottenBridgeSideLower(MetroidPrime2Region):
    name = "Brooding Ground"
    desc = "Forgotten Bridge Side Lower"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Brooding Ground Side)",
            door=DoorCover.SuperMissile,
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
            destination="Dark Torvus Bog - Brooding Ground (Venomous Pond Side Upper)",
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
    ]


class BroodingGround_ForgottenBridgeSideUpper(MetroidPrime2Region):
    name = "Brooding Ground"
    desc = "Forgotten Bridge Side Upper"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Brooding Ground (Venomous Pond Side Upper)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Brooding Ground (Forgotten Bridge Side Lower)",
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
    ]


class BroodingGround_VenomousPondSideLower(MetroidPrime2Region):
    name = "Brooding Ground"
    desc = "Venomous Pond Side Lower"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Venomous Pond (Brooding Ground Side)",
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
            destination="Dark Torvus Bog - Brooding Ground (Venomous Pond Side Upper)",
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
    ]


class BroodingGround_VenomousPondSideUpper(MetroidPrime2Region):
    name = "Brooding Ground"
    desc = "Venomous Pond Side Upper"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Brooding Ground (Forgotten Bridge Side Upper)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Brooding Ground (Venomous Pond Side Lower)",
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
    ]
