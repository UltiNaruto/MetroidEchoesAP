from BaseClasses import MultiWorld

from ... import (
    can_activate_safe_zone,
    can_use_light_beam,
    can_use_screw_attack,
    can_use_seeker_launcher,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class DarkTorvusTemple(MetroidPrime2Region):
    name = "Dark Torvus Temple"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Temple (Below)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Controller Access (Temple Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has("Dark Visor", player),
                state.has("Space Jump", player),
            ]),
        ),
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Chykka",
            locked_item=MetroidPrime2Item(
                name="Dark Torvus - Dark Torvus Temple | Chykka Defeated",
                classification=ItemClassification.progression,
                code=None,
                player=player,
            ),
            #can_access=lambda state, player: chykka_combat_logic(state, player),
            can_access=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 6,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_use_seeker_launcher(state, player),
            ]),
        )
        self.add_location(
            name="Pickup (Dark Visor)",
            can_access=lambda state, player: state.has("Dark Torvus - Dark Torvus Temple | Chykka Defeated", player),
        )


class DarkTorvusTemple_Below(MetroidPrime2Region):
    name = "Dark Torvus Temple"
    desc = "Below"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Cache B",
            door=DoorCover.Any,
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
            destination="Dark Torvus Bog - Dark Torvus Temple Access (Temple Side)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Temple",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                state.has("Dark Torvus Key 1", player),
                state.has("Dark Torvus Key 2", player),
                state.has("Dark Torvus Key 3", player),
            ]),
        ),
    ]
