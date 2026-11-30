from BaseClasses import MultiWorld, ItemClassification

from ... import (
    can_use_annihilator_beam,
    can_use_dark_beam,
    can_use_light_beam,
    can_use_power_beam,
    has_dark_suit,
    has_light_suit,
    can_activate_safe_zone,
    can_use_grapple_beam,
)
from .....Enums import DoorCover
from .....Items import MetroidPrime2Item
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class SacrificialChamber_ChamberTunnelPlatform(MetroidPrime2Region):
    name = "Sacrificial Chamber"
    desc = "Chamber Tunnel Platform"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Sacrificial Chamber (Guardian Fight)",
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


class SacrificialChamber_GuardianFight(MetroidPrime2Region):
    name = "Sacrificial Chamber"
    desc = "Guardian Fight"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Sacrificial Chamber (Main)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
                state.has("Dark Torvus - Sacrificial Chamber | Grapple Guardian Defeated", player),
            ]),
        ),
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Grapple Guardian",
            locked_item=MetroidPrime2Item(
                name="Dark Torvus - Sacrificial Chamber | Grapple Guardian Defeated",
                classification=ItemClassification.progression,
                code=None,
                player=player,
            ),
            #can_access=lambda state, player: chykka_combat_logic(state, player),
            can_access=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
                condition_or([
                    can_use_power_beam(state, player),
                    can_use_light_beam(state, player),
                    can_use_dark_beam(state, player),
                    can_use_annihilator_beam(state, player),
                ]),
            ]),
        )
        self.add_location(
            name="Pickup (Grapple Beam)",
            can_access=lambda state, player: state.has("Dark Torvus - Sacrificial Chamber | Grapple Guardian Defeated", player),
        )


class SacrificialChamber_Main(MetroidPrime2Region):
    name = "Sacrificial Chamber"
    desc = "Main"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Sacrificial Chamber (Chamber Tunnel Platform)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_and([
                # consider the amount of energy tank to return to safety
                condition_or([
                    condition_and([
                        can_activate_safe_zone(state, player),
                        condition_or([
                            state.count("Energy Tank", player) >= 1,
                            has_dark_suit(state, player),
                        ]),
                    ]),
                    has_light_suit(state, player),
                ]),
                can_use_grapple_beam(state, player),
                state.has("Dark Torvus - Sacrificial Chamber | Grapple Guardian Defeated")
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - UnderTransit One (Sacrificial Chamber Side)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                state.count("Energy Tank", player) >= 1,
                has_dark_suit(state, player),
                has_light_suit(state, player),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Undertransit Two (Chamber Side)",
            door=DoorCover.Dark,
            rule=lambda state, player: condition_and([
                condition_or([
                    # consider the amount of energy tank to return to safety
                    state.count("Energy Tank", player) >= 1,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
    ]
