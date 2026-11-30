from BaseClasses import MultiWorld

from ... import (
    can_lay_bomb,
    can_activate_safe_zone,
    can_use_grapple_beam,
    can_use_light_beam,
    can_use_screw_attack,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class UntertempleShaft_Bottom(MetroidPrime2Region):
    name = "Undertemple Shaft"
    desc = "Bottom"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Top)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has("Morph Ball", player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Access (Top)",
            door=DoorCover.PowerBomb,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                condition_and([
                    can_activate_safe_zone(state, player),
                    condition_or([
                        state.count("Energy Tank", player) >= 3,
                        has_dark_suit(state, player),
                    ]),
                ]),
                has_light_suit(state, player),
            ]),
        ),
    ]


class UntertempleShaft_CageChamberSide(MetroidPrime2Region):
    name = "Undertemple Shaft"
    desc = "Cage Chamber Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Cage Safe Zone)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                condition_or([
                    can_lay_bomb(state, player),
                    can_use_grapple_beam(state, player),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Cage Crypt Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_use_grapple_beam(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Sacrificial Chamber Tunnel",
            door=DoorCover.Light,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 3,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]


class UntertempleShaft_CageCryptSide(MetroidPrime2Region):
    name = "Undertemple Shaft"
    desc = "Cage Crypt Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Cage Chamber Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_use_grapple_beam(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Cage Crypt Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_use_grapple_beam(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt Tunnel",
            door=DoorCover.Light,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 3,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]


class UntertempleShaft_CageSafeZone(MetroidPrime2Region):
    name = "Undertemple Shaft"
    desc = "Cage Safe Zone"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Cage Chamber Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                condition_or([
                    can_lay_bomb(state, player),
                    can_use_grapple_beam(state, player),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Cage Crypt Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_use_grapple_beam(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]


class UntertempleShaft_Top(MetroidPrime2Region):
    name = "Undertemple Shaft"
    desc = "Top"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Cage Safe Zone)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]
