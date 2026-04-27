from BaseClasses import MultiWorld

from ... import (
    has_dark_suit,
    has_light_suit,
    can_activate_safe_zone,
    can_use_boost_ball,
)
from .....Enums import DoorCover
from .....Regions import MetroidPrime2Exit, MetroidPrime2Region
from .....Utils import condition_and, condition_or


class DarkArenaTunnel_ForgottenBridgeSide(MetroidPrime2Region):
    name = "Dark Arena Tunnel"
    desc = "Forgotten Bridge Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Forgotten Bridge (Upper Hall)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_and([
                condition_or([
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Arena Tunnel (Arena Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                condition_and([
                    can_activate_safe_zone(state, player),
                    condition_or([
                        state.count("Energy Tank", player) >= 2,
                        has_dark_suit(state, player),
                    ]),
                ]),
                has_light_suit(state, player),
                can_lay_bomb(state, player),
            ]),
        ),
    ]


class DarkArenaTunnel_ForgottenBridgeSide(MetroidPrime2Region):
    name = "Dark Arena Tunnel"
    desc = "Arena Side"
    exits_ = [
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Torvus Arena (Arena Tunnel Side)",
            door=DoorCover.Light,
            rule=lambda state, player: condition_and([
                condition_or([
                    state.count("Energy Tank", player) >= 2,
                    has_dark_suit(state, player),
                    has_light_suit(state, player),
                ]),
            ]),
        ),
        MetroidPrime2Exit(
            destination="Dark Torvus Bog - Dark Arena Tunnel (Forgotten Bridge Side)",
            door=DoorCover.Opened,
            rule=lambda state, player: condition_or([
                # consider the amount of energy tank to return to safety
                condition_and([
                    can_activate_safe_zone(state, player),
                    condition_or([
                        state.count("Energy Tank", player) >= 2,
                        has_dark_suit(state, player),
                    ]),
                ]),
                has_light_suit(state, player),
                can_use_boost_ball(state, player),
            ]),
        ),
    ]
