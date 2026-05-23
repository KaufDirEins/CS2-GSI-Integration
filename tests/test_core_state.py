import unittest

from custom_components.cs2ha.core.state import get_steam_id, merge_full_state, received_block_names


class CoreStateTest(unittest.TestCase):
    def test_merge_full_state_keeps_known_values_for_delta_payloads(self):
        previous = {
            "provider": {"steamid": "111"},
            "map": {"name": "de_dust2"},
            "player": {"state": {"health": 100}},
        }
        payload = {
            "provider": {"steamid": "111"},
            "round": {"phase": "live"},
            "previously": {"round": {"phase": "freezetime"}},
        }

        merged = merge_full_state(previous, payload)

        self.assertEqual(merged["map"]["name"], "de_dust2")
        self.assertEqual(merged["player"]["state"]["health"], 100)
        self.assertEqual(merged["round"]["phase"], "live")
        self.assertNotIn("previously", merged)

    def test_received_block_names_ignores_meta_blocks(self):
        blocks = received_block_names({"provider": {}, "auth": {}, "previously": {}, "added": {}})
        self.assertEqual(blocks, {"provider"})

    def test_get_steam_id_prefers_provider(self):
        steam_id = get_steam_id({
            "provider": {"steamid": "111"},
            "player": {"steamid": "222"},
        })
        self.assertEqual(steam_id, "111")


if __name__ == "__main__":
    unittest.main()

