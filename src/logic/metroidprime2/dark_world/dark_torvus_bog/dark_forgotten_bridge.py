from BaseClasses import MultiWorld, ItemClassification

from ... import (
    can_activate_light_portal,
    can_activate_safe_zone,
    can_lay_bomb,
    can_use_screw_attack,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Items import MetroidPrime2Item
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class DarkForgottenBridge_Portal(MetroidPrime2Region):
    name = "Dark Forgotten Bridge"
    desc = "Light Portal Ledge"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Bomb Slot)",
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
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Lower)",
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
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Upper Hall)",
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
                state.has_all(["Space Jump", "Torvus Bog - Forgotten Bridge | Spinner Activated"], player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="P|Torvus Bog - Forgotten Bridge (Dark Portal Ledge)",
            door=DoorCover.Opened,
            rule=lambda state, player: can_activate_light_portal(state, player),
        ),
    ]


class DarkForgottenBridge_Lower(MetroidPrime2Region):
    name = "Dark Forgotten Bridge"
    desc = "Lower"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Putrid Alcove Side)",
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
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Bomb Slot)",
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
    ]


class DarkForgottenBridge_BombSlot(MetroidPrime2Region):
    name = "Dark Forgotten Bridge"
    desc = "Bomb Slot"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Lower)",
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
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Brooding Ground Side)",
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
                    can_use_screw_attack(state, player),
                    state.has("Dark Torvus Bog - Dark Forgotten Bridge | Bomb Slot Activated", player),
                ]),
            ]),
        ),
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="FB Bomb Slot",
            locked_item=MetroidPrime2Item(
                name="Dark Torvus Bog - Dark Forgotten Bridge | Bomb Slot Activated",
                classification=ItemClassification.progression,
                code=None,
                player=player,
            ),
            #can_access=lambda state, player: chykka_combat_logic(state, player),
            can_access=lambda state, player: condition_and([
                can_lay_bomb(state, player),
            ]),
        )


class DarkForgottenBridge_UpperHall(MetroidPrime2Region):
    name = "Dark Forgotten Bridge"
    desc = "Upper Hall"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Lower)",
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
                state.has("Torvus Bog - Forgotten Bridge | Spinner Activated", player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Bomb Slot)",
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
                    state.has("Space Jump", player),
                    can_lay_bomb(state, player),
                ]),
                state.has("Torvus Bog - Forgotten Bridge | Spinner Activated", player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Falls",
            door=DoorCover.Any,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    condition_and([
                        can_activate_safe_zone(state, player),
                        condition_or([
                            state.count("Energy Tank", player) >= 2,
                            has_dark_suit(state, player),
                        ]),
                    ]),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Arena Tunnel (Forgotten Bridge Side)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    condition_and([
                        can_activate_safe_zone(state, player),
                        condition_or([
                            state.count("Energy Tank", player) >= 2,
                            has_dark_suit(state, player),
                        ]),
                    ]),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
    ]


class DarkForgottenBridge_PutridAlcoveSide(MetroidPrime2Region):
    name = "Dark Forgotten Bridge"
    desc = "Putrid Alcove Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Lower)",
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


class DarkForgottenBridge_BroodingGroundSide(MetroidPrime2Region):
    name = "Dark Forgotten Bridge"
    desc = "Brooding Ground Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Lower)",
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
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Bomb Slot)",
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
                    can_use_screw_attack(state, player),
                    state.has("Dark Torvus Bog - Dark Forgotten Bridge | Bomb Slot Activated", player),
                ]),
            ]),
        ),
    ]
