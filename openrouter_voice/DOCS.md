# OpenRouter Voice (Wyoming)

Add-on para Home Assistant OS que expõe STT (fala-para-texto) e TTS (texto-para-fala)
para o Assist usando a API de áudio do [OpenRouter](https://openrouter.ai), através do
protocolo Wyoming. Internamente usa o proxy open source
[`wyoming_openai`](https://github.com/roryeckel/wyoming_openai), que traduz Wyoming
para a API compatível com OpenAI de `/audio/transcriptions` e `/audio/speech`.

## Opções de configuração

| Opção | Descrição | Padrão |
|---|---|---|
| `openrouter_api_key` | Sua chave de API do OpenRouter (https://openrouter.ai/keys). Obrigatória. | `""` |
| `stt_model` | Modelo de transcrição (STT) a usar no OpenRouter. | `openai/whisper-large-v3` |
| `tts_model` | Modelo de síntese de voz (TTS) a usar no OpenRouter. | `google/gemini-3.8-flash-tts` |
| `tts_voices` | Lista de vozes disponíveis para o TTS, separadas por espaço. Precisam ser vozes válidas para o `tts_model` escolhido (cada modelo tem sua própria lista — veja `supported_voices` no comando de descoberta de modelos abaixo). | `Kore Puck Zephyr Charon Fenrir Leda` |
| `tts_speed` | Velocidade da fala gerada (1.0 = normal). | `1.0` |
| `languages` | Idioma(s) priorizado(s) para STT/TTS, separados por vírgula. | `pt` |
| `log_level` | Nível de log do add-on (`DEBUG`, `INFO`, `WARNING`, `ERROR`). | `INFO` |

## Como descobrir modelos disponíveis

Liste os modelos de transcrição (STT) que o OpenRouter oferece:

```bash
curl "https://openrouter.ai/api/v1/models?output_modalities=transcription"
```

Liste os modelos de síntese de voz (TTS):

```bash
curl "https://openrouter.ai/api/v1/models?output_modalities=speech"
```

Copie o `id` do modelo desejado para `stt_model` ou `tts_model` na configuração do add-on.

Para TTS, cada modelo tem sua própria lista de vozes válidas — olha o campo
`supported_voices` no JSON retornado para esse modelo e copie os nomes exatos para
`tts_voices`. Usar um nome de voz de outro modelo (ex. vozes da OpenAI num modelo
Google) resulta em erro 400 do provedor.

## Conectando ao Home Assistant

1. No HAOS, vá em **Configurações → Dispositivos e serviços → Adicionar integração**.
2. Busque por **Wyoming Protocol**.
3. Informe o host (IP do HAOS onde o add-on está rodando) e a porta **10300**.
4. Depois, vá em **Configurações → Assistentes de voz**, edite (ou crie) um pipeline Assist
   e selecione este add-on como motor de **Speech-to-text** e **Text-to-speech**.

## Avisos importantes

- Os áudios enviados (sua fala e o texto a sintetizar) saem da sua rede local e vão para
  os servidores do **OpenRouter** e, por trás deles, para o provedor do modelo escolhido
  (ex.: OpenAI). Não é um processamento 100% local.
- Cobrança: o OpenRouter cobra por **segundo de áudio** processado no STT e por
  **caractere** de texto sintetizado no TTS. Acompanhe seu uso em
  https://openrouter.ai/activity.
- **Não exponha a porta 10300 para a internet.** O protocolo Wyoming não tem autenticação
  própria — qualquer um com acesso à porta pode usar o add-on (e sua chave de API) pelas
  costas. Mantenha-a acessível apenas na sua rede local.
