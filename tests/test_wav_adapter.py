#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Static checks for the optional compat/wav external adapter."""
from __future__ import annotations

import unittest
from pathlib import Path

from core.pipeline.registry import build_plan, load_registry

ROOT = Path(__file__).resolve().parents[1]
WAV = ROOT / 'compat' / 'wav'


class WavAdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reg = load_registry()

    def test_adapter_files_present(self):
        self.assertTrue((WAV / 'relocate_wav.py').is_file())
        self.assertTrue((WAV / 'README.md').is_file())
        self.assertTrue((WAV / 'NOTICE.md').is_file())
        for forbidden in ('cardwav.bin', 'adapter.bin', 'cardwav.json', 'patched-eg.bi'):
            self.assertFalse((WAV / forbidden).exists(), f'unexpected checked-in artifact: {forbidden}')

    def test_registry_and_plan(self):
        wav = self.reg['compat_adapters']['wav']
        self.assertEqual(wav['upstream_license'], 'GPL-3.0-only')
        self.assertFalse(wav['default_enabled'])
        plan = build_plan(profile='full', with_wav=True)
        self.assertTrue(plan['compat_wav_enabled'])
        plain = build_plan(profile='full')
        self.assertFalse(plain['compat_wav_enabled'])

    def test_adapter_contract(self):
        src = (WAV / 'relocate_wav.py').read_text(encoding='utf-8')
        for needle in ('apply_wav', 'pack_grown', 'read_grown', 'stamp_grown_build_id',
                       '0x4032E130', 'mark2_discovery_label', '0x44F6C000'):
            self.assertIn(needle, src)
        self.assertIn('TEXT_HEAD_VA', src)

    def test_requires_external_checkout(self):
        src = (WAV / 'relocate_wav.py').read_text(encoding='utf-8')
        self.assertIn('--with-wav', (ROOT / 'build.py').read_text(encoding='utf-8'))
        self.assertNotIn('z8cardwav', src.replace('from z8cardwav', ''))


if __name__ == '__main__':
    unittest.main()
