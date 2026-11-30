from BaseClasses import MultiWorld, ItemClassification

from ... import (
    can_activate_light_portal,
    can_activate_safe_zone,
    can_use_boost_ball,
    can_use_dark_beam,
    can_use_screw_attack,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Items import MetroidPrime2Item
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or
    
    
class Crypt_BarrierPlatform(MetroidPrime2Region):
    name = "Crypt"
    desc = "Barrier Platform",
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertransit One (Crypt Side)",
            door=DoorCover.Any,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Lower)",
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
                state.has("Dark Torvus - Crypt | Barrier Off", player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Top)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has_all([
                    "Space Jump", 
                    "Dark Torvus - Crypt | Laser Repositioned"
                ], player),
            ]),
        ),
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Crypt Barrier Off",
            locked_item=MetroidPrime2Item(
                name="Dark Torvus - Crypt | Barrier Off",
                classification=ItemClassification.progression,
                code=None,
                player=player,
            ),
            can_access=lambda state, player: can_use_dark_beam(state, player),
        )


class Crypt_Bottom(MetroidPrime2Region):
    name = "Crypt"
    desc = "Bottom"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Portal Alcove)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Barrier Platform)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has_all(["Space Jump", "Dark Torvus - Crypt | Barrier Off"], player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Spinner Laser)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has("Space Jump"),
            ]),
        ),
    ]


class Crypt_PortalAlcove(MetroidPrime2Region):
    name = "Crypt"
    desc = "Portal Aclove"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Bottom)",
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
                can_use_screw_attack(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            # TODO Region name matching
            destination="P|Torvus Bog - Gathering Hall (Portal Alcove)",
            door=DoorCover.Opened,
            rule=lambda state, player: can_activate_light_portal(state, player),
        ),
    ]


class Crypt_SpinnerLaser(MetroidPrime2Region):
    name = "Crypt"
    desc = "Spinner Laser"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Barrier Platform)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                state.has("Dark Torvus - Crypt | Barrier Off", player),
            ]),
        ),
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Crypt Laser Repositioned",
            locked_item=MetroidPrime2Item(
                name="Dark Torvus - Crypt | Laser Repositioned",
                classification=ItemClassification.progression,
                code=None,
                player=player,
            ),
            can_access=lambda state, player: condition_and([
                condition_or([
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                can_use_boost_ball(state, player),
            ]),
        )


class Crypt_Top(MetroidPrime2Region):
    name = "Crypt"
    desc = "Top"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Spinner Laser)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 3,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt (Bottom)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 3,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Crypt Tunnel (Crypt Side)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 3,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
    ]
