#!/usr/bin/env python3
"""Lê as opções do add-on e inicia o wyoming_openai apontando para o OpenRouter."""
import json
import os
import sys

with open("/data/options.json", encoding="utf-8") as f:
    opts = json.load(f)

key = str(opts.get("openrouter_api_key", "")).strip()
if not key:
    print("ERRO: preencha 'openrouter_api_key' na configuração do add-on.", file=sys.stderr)
    sys.exit(1)

base_url = "https://openrouter.ai/api/v1"

os.environ.update({
    "WYOMING_URI": "tcp://0.0.0.0:10300",
    "WYOMING_LOG_LEVEL": str(opts.get("log_level", "INFO")),
    "WYOMING_LANGUAGES": str(opts.get("languages", "pt")),
    "STT_OPENAI_URL": base_url,
    "STT_OPENAI_KEY": key,
    "STT_MODELS": str(opts["stt_model"]),
    "STT_BACKEND": "OPENAI",
    "TTS_OPENAI_URL": base_url,
    "TTS_OPENAI_KEY": key,
    "TTS_MODELS": str(opts["tts_model"]),
    "TTS_BACKEND": "OPENAI",
    "TTS_VOICES": str(opts["tts_voices"]),
    "TTS_SPEED": str(opts["tts_speed"]),
    # A API de audio/speech do OpenRouter só aceita mp3 ou pcm (nao wav, que e o
    # padrao do wyoming_openai). pcm tambem evita ter que parsear cabecalho wav.
    "TTS_EXTRA_BODY": '{"response_format": "pcm"}',
})

print("Iniciando wyoming_openai -> OpenRouter (chave não é exibida nos logs)", flush=True)
os.execvp("python", ["python", "-m", "wyoming_openai"])
