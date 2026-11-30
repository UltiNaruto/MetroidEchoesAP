from BaseClasses import MultiWorld

from ... import (
    can_activate_light_portal,
    can_lay_bomb,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class UndertempleAccess_Bottom(MetroidPrime2Region):
    name = "Undertemple Access"
    desc = "Bottom"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple (Top)",
            door=DoorCover.PowerBomb,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 3,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Access (Portal Alcove)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                condition_or([
                    state.has("Space Jump", player),
                    # DBJ unmorph trick; DBJ not quite enough to get up
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Access (Top)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                condition_or([
                    state.has("Space Jump", player),
                    can_lay_bomb(state, player),
                ]),
            ]),
        ),
    ]


class UndertempleAccess_PortalAlcove(MetroidPrime2Region):
    name = "Undertemple Access"
    desc = "Portal Alcove"
    exits_ = [
        MetroidPrime2Exit(
            destination="P|Torvus Bog - Hydrodynamo Shaft (Portal Alcove)",
            door=DoorCover.Opened,
            rule=lambda state, player: can_activate_light_portal(state, player),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Access (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Pickup (Dark Torvus Key 2)",
            can_access=lambda state, player: True,
        )


class UndertempleAccess_Top(MetroidPrime2Region):
    name = "Undertemple Access"
    desc = "Top"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Access (Portal Alcove)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                condition_or([
                    state.has("Space Jump", player),
                    # DBJ unmorph trick; DBJ not quite enough to get up
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Access (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 2,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Shaft (Bottom)",
            door=DoorCover.PowerBomb,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]
