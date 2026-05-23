import unittest

from custom_components.cs2ha.core.derived import DerivedInput, build_derived_state


class CoreDerivedTest(unittest.TestCase):
    def test_bomb_timer_uses_only_current_phase_countdowns(self):
        result = build_derived_state(
            DerivedInput(
                steam_id="111",
                state={
                    "provider": {"steamid": "111"},
                    "round": {"phase": "live"},
                    "bomb": {"state": "planted"},
                    "phase_countdowns": {"phase": "bomb", "phase_ends_in": "35.0"},
                },
                current_blocks={"provider", "round", "bomb"},
                payload_counter=1,
            ),
        )

        self.assertEqual(result.derived_state["bomb_timer_seconds"], 0)
        self.assertEqual(result.derived_state["bomb_timer_available"], "OFF")

    def test_bomb_timer_is_available_with_current_phase_countdowns(self):
        result = build_derived_state(
            DerivedInput(
                steam_id="111",
                state={
                    "provider": {"steamid": "111"},
                    "round": {"phase": "live"},
                    "bomb": {"state": "planted"},
                    "phase_countdowns": {"phase": "bomb", "phase_ends_in": "35.0"},
                },
                current_blocks={"provider", "round", "bomb", "phase_countdowns"},
                payload_counter=1,
            ),
        )

        self.assertEqual(result.derived_state["bomb_timer_seconds"], 35)
        self.assertEqual(result.derived_state["bomb_timer_available"], "ON")

    def test_spectated_player_data_is_separate_from_own_player(self):
        result = build_derived_state(
            DerivedInput(
                steam_id="111",
                state={
                    "provider": {"steamid": "111"},
                    "player": {
                        "steamid": "222",
                        "name": "Spectated",
                        "team": "CT",
                        "state": {"health": 88},
                    },
                },
                current_blocks={"provider", "player"},
                payload_counter=1,
                last_own_player={
                    "steamid": "111",
                    "name": "Own",
                    "team": "T",
                    "state": {"health": 15},
                },
                use_spectated_player_data=True,
            ),
        )

        self.assertEqual(result.derived_state["player_name"], "Own")
        self.assertEqual(result.derived_state["health"], 15)
        self.assertEqual(result.derived_state["spectated_player_name"], "Spectated")
        self.assertEqual(result.derived_state["spectated_health"], 88)


if __name__ == "__main__":
    unittest.main()

