"""Focused P035.7 profiling fixtures; uses existing FFmpeg dependency."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
import wave
import struct

spec = importlib.util.spec_from_file_location('profile_audio', Path(__file__).resolve().parents[1]/'audio/profile_audio.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/'fixture.wav'

    def write(self, frames, channels=1):
        with wave.open(str(self.path), 'wb') as w:
            w.setparams((channels, 2, 8000, 0, 'NONE', 'not compressed'))
            w.writeframes(struct.pack('<'+'h'*len(frames), *frames))

    def test_level_duration_hash_and_repeatability(self):
        self.write([8192,-8192]*4000)
        original = self.path.read_bytes()
        a = p.profile(self.path)
        self.assertEqual(a, p.profile(self.path))
        self.assertEqual(a['native']['frames'], 8000)
        self.assertEqual(a['native']['seconds'], 1)
        self.assertAlmostEqual(a['native']['rms_dbfs'], -12.041, places=3)
        self.assertEqual(a['native']['sample_peak_dbfs'], a['native']['rms_dbfs'])
        self.assertEqual(a['sha256'], p.digest(self.path))
        self.assertEqual(self.path.read_bytes(), original)

    def test_silence(self):
        self.write([0]*8000)
        a = p.profile(self.path)
        self.assertTrue(a['native']['digitally_silent'])
        self.assertIsNone(a['native']['rms_dbfs'])
        self.assertIsNone(a['native']['sample_peak_dbfs'])

    def test_stereo_cancellation(self):
        self.write([8192,-8192]*8000, 2)
        a = p.profile(self.path)
        self.assertFalse(a['native']['digitally_silent'])
        self.assertTrue(a['mono']['digitally_silent'])
        self.assertEqual(a['channels'], 2)

    def test_spatial_estimate(self):
        self.assertAlmostEqual(p.estimated_spatial_rms(-45.7,-30,2),-84.731,places=3)
        self.assertIsNone(p.estimated_spatial_rms(None,0,1))
        for gain,distance in [(1,1),(-81,1),(0,0),(0,101),(float('nan'),1)]:
            with self.assertRaises(ValueError):
                p.estimated_spatial_rms(-20,gain,distance)

    def test_non_audio_rejected(self):
        self.path.write_text('not audio')
        with self.assertRaises(Exception):
            p.profile(self.path)

if __name__ == '__main__':
    unittest.main(verbosity=2)
