import unittest

from custom_components.cs2ha.core.events import detect_events


class CoreEventsTest(unittest.TestCase):
    def test_detects_bomb_planted_and_low_ammo(self):
        events = detect_events(
            previous_state={
                "round": {"phase": "live"},
                "bomb": {"state": "inactive"},
            },
            state={
                "round": {"phase": "live"},
                "bomb": {"state": "planted"},
            },
            previous_derived_state={
                "health": 100,
                "low_ammo": "OFF",
                "active_weapon_ammo_clip": 10,
            },
            derived_state={
                "health": 100,
                "low_ammo": "ON",
                "active_weapon_ammo_clip": 3,
                "active_weapon_display": "AK-47",
            },
        )

        event_types = {event["type"] for event in events}
        self.assertIn("bomb_planted", event_types)
        self.assertIn("ammo_low", event_types)


if __name__ == "__main__":
    unittest.main()

