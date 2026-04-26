from BaseClasses import MultiWorld

from ... import (
    can_lay_bomb,
    can_use_dark_beam,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class PortalChamber_PoisonedBogSide(MetroidPrime2Region):
    name = "Portal Chamber"
    desc = "Poisoned Bog Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Venemous Pond Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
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
                can_lay_bomb(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Portal)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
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
                condition_or([
                    can_lay_bomb(state, player),
                    condition_and([
                        state.has("Space Jump", player),
                        state.has("Morph Ball", player),
                    ]),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Poisoned Bog (Portal Chamber Side)",
            door=DoorCover.Any,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]


class PortalChamber_Portal(MetroidPrime2Region):
    name = "Portal Chamber"
    desc = "Portal"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Poisoned Bog Side)",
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
            # TODO: match Torvus PR's region name
            destination="P|Torvus Bog - PortalChamber (Portal)",
            door=DoorCover.Opened,
            rule=lambda state, player: can_activate_light_portal(state, player),
        ),
    ]


class PortalChamber_VenemousPondSide(MetroidPrime2Region):
    name = "Portal Chamber"
    desc = "Venemous Pond Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Poisoned Bog Side)",
            door=DoorCover.Dark,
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
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Venomous Pond (Portal Chamber Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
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
                can_lay_bomb(state, player),
            ]),
        ),
    ]
