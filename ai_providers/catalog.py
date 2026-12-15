#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""各 AI 厂商默认模型与可选模型列表（与官方 API 文档对齐，供 GUI 与提供商共用）。"""

from __future__ import annotations

from typing import Dict, List

# service 键与 ai_analysis._SERVICE_LOADERS 一致
PROVIDER_MODELS: Dict[str, List[str]] = {
    # OpenAI：https://developers.openai.com/api/docs/models （2026-12）
    "openai": [
        "gpt-6.3-astra",
        "gpt-6.2-sol",
        "gpt-6.1-terra",
        "gpt-6-luna",
        "gpt-5.6-sol",
        "gpt-5.6-terra",
        "gpt-5.6-luna",
        "gpt-5.6",
        "gpt-5.4-mini",
        "gpt-5.4",
        "gpt-5.2",
        "gpt-5-mini",
        "gpt-4.1-mini",
        "gpt-4.1",
        "gpt-4o-mini",
        "gpt-4o",
    ],
    # Anthropic：https://platform.claude.com/docs/en/models/overview
    "anthropic": [
        "claude-opus-5-5",
        "claude-sonnet-5-5",
        "claude-haiku-5-5",
        "claude-fable-5-2",
        "claude-opus-5",
        "claude-sonnet-5",
    ],
    # Gemini：https://aistudio.google.com/docs/models （argon 已退役→carbon）
    "gemini": [
        "gemini-4-carbon",
        "gemini-4-neon",
        "gemini-4-hydrogen",
        "gemini-3.8-flash",
        "gemini-3.6-flash",
        "gemini-3.5-flash",
        "gemini-3.5-flash-lite",
        "gemini-3.1-pro-preview",
    ],
    # 豆包/火山方舟：https://ark.volcengine.com/.../docs/model-list （2026-12-14）
    "doubao": [
        "doubao-seed-evolving",
        "doubao-seed-2-1-pro-260915",
        "doubao-seed-2-1-lite-260915",
        "doubao-seed-2-1-turbo-260628",
        "doubao-seed-2-0-lite-260428",
        "doubao-seed-2-0-mini-260428",
    ],
    # deepseek-flash 官方路由到最新 V4.1-Flash-1214（API 名不变）
    "deepseek": [
        "deepseek-flash",
        "deepseek-v4-pro",
    ],
}

PROVIDER_DEFAULT_MODEL: Dict[str, str] = {
    "openai": "gpt-6.2-sol",
    "anthropic": "claude-opus-5-5",
    "gemini": "gemini-4-carbon",
    "doubao": "doubao-seed-evolving",
    "deepseek": "deepseek-flash",
}

# 润色下拉展示名（调用仍用左侧 API id）
DEEPSEEK_UI_LABELS: Dict[str, str] = {
    "deepseek-flash": "V4.1-Flash-1214",
    "deepseek-v4-pro": "V4-Pro",
}


def get_provider_models(service: str) -> List[str]:
    key = (service or "openai").lower()
    return list(PROVIDER_MODELS.get(key, PROVIDER_MODELS["openai"]))


def get_provider_default_model(service: str) -> str:
    key = (service or "openai").lower()
    return PROVIDER_DEFAULT_MODEL.get(key, PROVIDER_DEFAULT_MODEL["openai"])


def get_deepseek_ui_models() -> List[str]:
    return [DEEPSEEK_UI_LABELS[m] for m in PROVIDER_MODELS["deepseek"]]


def get_deepseek_ui_default() -> str:
    return DEEPSEEK_UI_LABELS[PROVIDER_DEFAULT_MODEL["deepseek"]]


# 旧 API 名 / UI 展示名 → 现行 API id
_DEEPSEEK_MODEL_ALIASES = {
    "deepseek-chat": "deepseek-flash",
    "deepseek-reasoner": "deepseek-flash",
    "deepseek-v4-flash": "deepseek-flash",
    "deepseek-v4-flash-vision-exp": "deepseek-flash",
    "deepseek-v4": "deepseek-v4-pro",
    **{label: api for api, label in DEEPSEEK_UI_LABELS.items()},
}


def normalize_deepseek_model(model: str | None) -> str:
    raw = (model or "").strip()
    if not raw:
        return get_provider_default_model("deepseek")
    return _DEEPSEEK_MODEL_ALIASES.get(raw, raw)
