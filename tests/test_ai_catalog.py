#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI 厂商模型目录与默认模型一致性测试。"""
from __future__ import annotations

import unittest

from tests import _common  # noqa: F401

from ai_analysis import _SERVICE_LOADERS
from ai_providers.catalog import (
    PROVIDER_DEFAULT_MODEL,
    PROVIDER_MODELS,
    get_provider_default_model,
    get_provider_models,
)


class AICatalogTests(unittest.TestCase):
    def test_catalog_covers_all_registered_providers(self):
        self.assertEqual(set(PROVIDER_MODELS.keys()), set(_SERVICE_LOADERS.keys()))
        self.assertEqual(set(PROVIDER_DEFAULT_MODEL.keys()), set(_SERVICE_LOADERS.keys()))

    def test_default_model_in_options(self):
        for service in _SERVICE_LOADERS:
            with self.subTest(provider=service):
                default = get_provider_default_model(service)
                options = get_provider_models(service)
                self.assertIn(default, options)

    def test_unknown_service_falls_back_to_openai(self):
        self.assertEqual(get_provider_default_model("unknown"), "gpt-6.2-sol")
        self.assertTrue(len(get_provider_models("unknown")) > 0)

    def test_normalize_deepseek_model_aliases(self):
        from ai_providers.catalog import (
            get_deepseek_ui_default,
            normalize_deepseek_model,
        )

        self.assertEqual(normalize_deepseek_model("deepseek-chat"), "deepseek-flash")
        self.assertEqual(normalize_deepseek_model("deepseek-v4"), "deepseek-v4-pro")
        self.assertEqual(normalize_deepseek_model("deepseek-flash"), "deepseek-flash")
        self.assertEqual(normalize_deepseek_model("V4.1-Flash-1214"), "deepseek-flash")
        self.assertEqual(normalize_deepseek_model(""), "deepseek-flash")
        self.assertEqual(get_deepseek_ui_default(), "V4.1-Flash-1214")


if __name__ == "__main__":
    unittest.main()
