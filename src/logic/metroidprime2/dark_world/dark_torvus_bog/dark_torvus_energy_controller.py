from BaseClasses import MultiWorld, ItemClassification

from ... import (
    can_lay_bomb,
    can_transfer_energy,
    has_dark_suit,
    has_light_suit,
)
from .....Enums import DoorCover
from .....Items import MetroidPrime2Item
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class DarkTorvusEnergyController(MetroidPrime2Region):
    name = "Dark Torvus Energy Controller"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Controller Access",
            door=DoorCover.Any,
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
    ]


    def __init__(self, region_name: str, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)

        self.add_location(
            name="Energy Collected",
            locked_item=MetroidPrime2Item(
                name="Dark Torvus Bog - Dark Torvus Energy Controller | Energy Collected",
                classification=ItemClassification.progression,
                code=None,
                player=player,
            ),
            can_access=lambda state, player: can_transfer_energy(state, player),
        )
