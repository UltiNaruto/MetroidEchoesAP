from BaseClasses import MultiWorld

from ... import (
    can_activate_safe_zone,
    can_use_screw_attack,
    can_use_boost_ball,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class DarkTorvusArena_ArenaTunnelSide(MetroidPrime2Region):
    name = "Dark Torvus Arena"
    desc = "Arena Tunnel Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Arena Tunnel (Arena Side)",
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
            destination="Dark Torvus Bog - Dark Torvus Arena (Half Pipe)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Arena (Item)",
            door=DoorCover.Light,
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
    ]


class DarkTorvusArena_HalfPipe(MetroidPrime2Region):
    name = "Dark Torvus Arena"
    desc = "Half Pipe"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Arena (Arena Tunnel Side)",
            door=DoorCover.Light,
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
                can_use_boost_ball(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Arena (Item)",
            door=DoorCover.Light,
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
                can_use_boost_ball(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Arena (Arena)",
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
    ]


class DarkTorvusArena_Item(MetroidPrime2Region):
    name = "Dark Torvus Arena"
    desc = "Item"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Arena (Half Pipe)",
            door=DoorCover.Opened,
            rule=lambda state, player: True,
        ),
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Pickup (Dark Torvus Key 3)",
            can_access=lambda state, player: condition_or([
                can_use_screw_attack(state, player),
                can_use_boost_ball(state, player),
            ]),
        )


class DarkTorvusArena_HalfPipe(MetroidPrime2Region):
    name = "Dark Torvus Arena"
    desc = "Arena"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Arena (Half Pipe)",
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
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Boost Guardian",
            locked_item=MetroidPrime2Item(
                name="Dark Torvus - Dark Torvus Arena | Boost Guardian Defeated",
                classification=ItemClassification.progression,
                code=None,
                player=player,
            ),
            #can_access=lambda state, player: chykka_combat_logic(state, player),
            can_access=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 14,
                    condition_and([
                        has_dark_suit(state, player),
                        condition_or([
                            state.count("Energy Tank", player) >= 6,
                            condition_and([
                                can_lay_power_bomb(state, player),
                            state.count("Energy Tank", player) >= 3,
                            ]),
                        ]),
                    ]),
                    condition_and([
                        state.count("Energy Tank", player) >= 6,
                        can_lay_power_bomb(state, player),
                    ]),
                    has_light_suit(state, player),
                ]),
            ]),
        )
        self.add_location(
            name="Pickup (Boost Ball)",
            can_access=lambda state, player: state.has("Dark Torvus - Dark Torvus Arena | Boost Guardian Defeated", player),
        )
