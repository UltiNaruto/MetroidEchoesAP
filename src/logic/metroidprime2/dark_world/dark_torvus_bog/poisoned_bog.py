from BaseClasses import MultiWorld

from ... import (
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


class PoisonedBog_Center(MetroidPrime2Region):
    name = "Venomous Pond"
    desc = "Center"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Poisoned Bog (Cache A Side)",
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
                state.has("Space Jump", player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Poisoned Bog (Ing Cache)",
            door=DoorCover.Opened,
            rule=lambda state, player: has_light_suit(state, player),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Poisoned Bog (Portal Chamber Side)",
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
            destination="Dark Torvus Bog - Poisoned Bog (Putrid Alcove Side)",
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
    ]


class PoisonedBog_CacheASide(MetroidPrime2Region):
    name = "Poisoned Bog"
    desc = "Cache A Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Cache A",
            door=DoorCover.Seeker,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Center)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]


class PoisonedBog_IngCache(MetroidPrime2Region):
    name = "Poisoned Bog"
    desc = "Ing Cache"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Center)",
            door=DoorCover.Opened,
            rule=lambda state, player: has_light_suit(state, player),
        ),
    ]

    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Pickup (Sky Temple Key 3)",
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


class PoisonedBog_PortalChamberSide(MetroidPrime2Region):
    name = "Poisoned Bog"
    desc = "Portal Chamber Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Center)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Poisoned Bog Side)",
            door=DoorCover.Any,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]


class PoisonedBog_PutridAlcoveSide(MetroidPrime2Region):
    name = "Poisoned Bog"
    desc = "Putrid Alcove Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Portal Chamber (Center)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Putrid Alcove (Poisoned Bog Side)",
            door=DoorCover.PowerBomb,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]
