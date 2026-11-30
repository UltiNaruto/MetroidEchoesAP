from BaseClasses import MultiWorld, ItemClassification

from ... import (
    can_activate_light_portal,
    can_activate_safe_zone,
    can_lay_bomb,
    can_use_grapple_beam,
    can_use_light_beam,
    can_use_screw_attack,
    can_use_spider_ball,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Items import MetroidPrime2Item
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class Undertemple_Bottom(MetroidPrime2Region):
    name = "Undertemple"
    desc = "Bottom"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple (Portal Ledge)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_use_screw_attack(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple (Guardian Item)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_lay_bomb(state, player),
                can_use_spider_ball(state, player),
                state.has("Dark Torvus - Undertemple | Power Bomb Guardian Defeated", player),
            ]),
        ),
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Power Bomb Guardian",
            locked_item=MetroidPrime2Item(
                name="Dark Torvus - Undertemple | Power Bomb Guardian Defeated",
                classification=ItemClassification.progression,
                code=None,
                player=player,
            ),
            #can_access=lambda state, player: pb_guardian_combat_logic(state, player),
            can_access=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_lay_bomb(state, player),
                can_use_spider_ball(state, player),
            ]),
        )


class Undertemple_GuardianItem(MetroidPrime2Region):
    name = "Undertemple"
    desc = "Guardian Item"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple (Top)",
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
            name="Pickup (Power Bomb)",
            can_access=lambda state, player: state.has("Dark Torvus - Undertemple | Power Bomb Guardian Defeated", player),
        )


class Undertemple_PortalLedge(MetroidPrime2Region):
    name = "Undertemple"
    desc = "Portal Ledge"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple (Bottom)",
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
            destination="P|Torvus Bog - Main Hydrochamber (Portal Ledge)",
            door=DoorCover.Opened,
            rule=lambda state, player: can_activate_light_portal(state, player),
        ),
    ]


class Undertemple_Top(MetroidPrime2Region):
    name = "Undertemple"
    desc = "Top"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 2,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple (Guardian Item)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has("Dark Torvus - Undertemple | Power Bomb Guardian Defeated", player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertemple Access (Bottom)",
            door=DoorCover.PowerBomb,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 2,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]
