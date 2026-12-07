import json
from pathlib import Path
import unittest
from zipfile import ZipFile


PRESET = Path(__file__).resolve().parents[1] / "presets" / "2025-santa-fe-uk-r5-pro.mzpreset"


class PitHousePresetTest(unittest.TestCase):
    def test_r5_pro_santa_fe_profile(self):
        with ZipFile(PRESET) as archive:
            self.assertIsNone(archive.testzip())
            self.assertCountEqual(archive.namelist(), ["metadata.json", "preset.json"])
            metadata = json.loads(archive.read("metadata.json"))
            preset = json.loads(archive.read("preset.json"))

        self.assertEqual(metadata["preset_version"], preset["version"])
        self.assertEqual(preset["deviceType"], "Motor")
        self.assertEqual(preset["devices"], ["R5 Pro"])
        self.assertEqual(preset["games"], {"24": {"cars": []}})
        self.assertFalse(preset["isOfficial"])

        expected = {
            "maximumSteeringAngle": 455,
            "maximumGameSteeringAngle": 455,
            "gameForceFeedbackStrength": 50,
            "maximumTorque": 65,
            "maximumSteeringSpeed": 70,
            "mechanicalDamper": 20,
            "mechanicalFriction": 8,
            "naturalInertiaV2": 140,
            "mechanicalSpringStrength": 0,
            "safeDrivingEnabled": True,
        }
        for name, value in expected.items():
            with self.subTest(setting=name):
                self.assertEqual(preset["deviceParams"][name], value)

    def test_lock_to_lock_is_two_and_a_half_turns(self):
        with ZipFile(PRESET) as archive:
            preset = json.loads(archive.read("preset.json"))
        params = preset["deviceParams"]
        per_side = params["maximumSteeringAngle"]
        self.assertEqual(per_side * 2, 910)
        self.assertAlmostEqual(per_side * 2 / 360, 2.53, places=2)
        self.assertEqual(params["maximumGameSteeringAngle"], per_side)

    def test_association_is_game_wide(self):
        with ZipFile(PRESET) as archive:
            preset = json.loads(archive.read("preset.json"))
        self.assertEqual(preset["games"], {"24": {"cars": []}})
        self.assertEqual(preset["carModels"], [])
