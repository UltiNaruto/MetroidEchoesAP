from BaseClasses import MultiWorld

from ... import (
    can_activate_light_portal,
    can_activate_safe_zone,
    can_use_annihilator_beam,
    can_use_dark_beam,
    can_use_light_beam,
    can_use_power_beam,
    has_dark_suit,
    has_light_suit,
    has_dark_suit,
    has_light_suit,
    has_missile_count,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class Dungeon_Center(MetroidPrime2Region):
    name = "Dungeon"
    desc = "Center"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dungeon (Undertransit Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has("Space Jump", player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dungeon (Portal Ledge)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has("Space Jump", player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dungeon (Under)",
            door=DoorCover.Opened,
            rule=lambda state, player: has_light_suit(state, player),
        ),
    ]


class Dungeon_PortalLedge(MetroidPrime2Region):
    name = "Dungeon"
    desc = "Portal Ledge"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dungeon (Center)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            # TODO Region name matching
            destination="P|Torvus Bog - Catacombs (Portal Alcove)",
            door=DoorCover.Opened,
            rule=lambda state, player: can_activate_light_portal(state, player),
        ),
    ]


class Dungeon_Under(MetroidPrime2Region):
    name = "Dungeon"
    desc = "Under"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dungeon (Center)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                has_light_suit(state, player),
                state.has("Space Jump", player),
            ]),
        ),
    ]

    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Pickup (Sky Temple Key 4)",
            can_access=lambda state, player: condition_and([
                # requires dark visor to be able to shoot the ing cache
                # and space jump boots to reach the item
                state.has_all([
                    "Dark Visor",
                    "Morph Ball",
                ], player),
                can_activate_safe_zone(state, player),
                has_light_suit(state, player),
                # used to shoot at the ing cache
                condition_or([
                    can_use_power_beam(state, player),
                    can_use_dark_beam(state, player),
                    can_use_light_beam(state, player),
                    can_use_annihilator_beam(state, player),
                    has_missile_count(state, player, 5),
                ]),
            ]),
        )


class Dungeon_UndertransitTwoSide(MetroidPrime2Region):
    name = "Dungeon"
    desc = "Undertransit Two Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertransit Two (Dungeon Side)",
            door=DoorCover.Any,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dungeon (Center)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]
