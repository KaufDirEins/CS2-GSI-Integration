import unittest

from custom_components.cs2ha.core.gsi_config import build_game_state_config
from custom_components.cs2ha.core.official import OFFICIAL_DATA_BLOCKS
from custom_components.cs2ha.core.token import generate_gsi_token, validate_gsi_token


class CoreTokenConfigTest(unittest.TestCase):
    def test_token_generation_and_validation(self):
        token = generate_gsi_token()

        self.assertGreater(len(token), 20)
        self.assertTrue(validate_gsi_token({"auth": {"token": token}}, token))
        self.assertFalse(validate_gsi_token({"auth": {"token": "wrong"}}, token))
        self.assertTrue(validate_gsi_token({}, ""))

    def test_cfg_generation_with_and_without_token(self):
        with_token = build_game_state_config("http://ha.local/api/webhook/abc", "secret")
        without_token = build_game_state_config("http://ha.local/api/webhook/abc", "")

        self.assertIn('"token" "secret"', with_token)
        self.assertNotIn('"auth"', without_token)
        for block in OFFICIAL_DATA_BLOCKS:
            self.assertIn(f'"{block}" "1"', with_token)


if __name__ == "__main__":
    unittest.main()

