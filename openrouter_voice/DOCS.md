# OpenRouter Voice (Wyoming)

Home Assistant OS add-on that provides STT (speech-to-text) and TTS (text-to-speech)
for Assist using the [OpenRouter](https://openrouter.ai) audio API, through the Wyoming
protocol. Under the hood it runs the open source
[`wyoming_openai`](https://github.com/roryeckel/wyoming_openai) proxy, which translates
Wyoming to the OpenAI-compatible `/audio/transcriptions` and `/audio/speech` APIs.

> 🇧🇷 **Português:** veja [abaixo](#português).

## Configuration options

| Option | Description | Default |
|---|---|---|
| `openrouter_api_key` | Your OpenRouter API key (https://openrouter.ai/keys). Required. | `""` |
| `stt_model` | Transcription (STT) model to use on OpenRouter. | `openai/whisper-large-v3` |
| `tts_model` | Speech synthesis (TTS) model to use on OpenRouter. | `google/gemini-3.8-flash-tts` |
| `tts_voices` | Voices available for TTS, separated by spaces. They must be valid voices for the chosen `tts_model` (each model has its own list; see `supported_voices` in the model discovery command below). | `Kore Puck Zephyr Charon Fenrir Leda` |
| `tts_speed` | Speed of the generated speech (1.0 = normal). | `1.0` |
| `languages` | Language(s) to prioritize for STT/TTS, separated by commas. | `pt` |
| `log_level` | Add-on log level (`DEBUG`, `INFO`, `WARNING`, `ERROR`). | `INFO` |

## Finding available models

List the transcription (STT) models OpenRouter offers:

```bash
curl "https://openrouter.ai/api/v1/models?output_modalities=transcription"
```

List the speech synthesis (TTS) models:

```bash
curl "https://openrouter.ai/api/v1/models?output_modalities=speech"
```

Copy the `id` of the model you want into `stt_model` or `tts_model` in the add-on
configuration.

For TTS, each model has its own list of valid voices: look at the `supported_voices`
field in the JSON for that model and copy the exact names into `tts_voices`. Using a
voice name from another model (e.g. OpenAI voices on a Google model) results in a 400
error from the provider.

## Connecting to Home Assistant

1. In HAOS, go to **Settings → Devices & services → Add integration**.
2. Search for **Wyoming Protocol**.
3. Enter the host (IP of the HAOS machine running the add-on) and port **10300**.
4. Then go to **Settings → Voice assistants**, edit (or create) an Assist pipeline and
   select this add-on as the **Speech-to-text** and **Text-to-speech** engine.

## Important notes

- The audio you send (your speech and the text to synthesize) leaves your local network
  and goes to **OpenRouter**'s servers and, behind them, to the provider of the chosen
  model (e.g. OpenAI, Google). Processing is not 100% local.
- Billing: OpenRouter charges per **second of audio** for STT and per **character** of
  synthesized text for TTS. Track your usage at https://openrouter.ai/activity.
- **Do not expose port 10300 to the internet.** The Wyoming protocol has no
  authentication of its own: anyone who can reach the port can use the add-on (and your
  API key) behind your back. Keep it reachable only on your local network.

---

## Português

Add-on para Home Assistant OS que oferece STT (fala-para-texto) e TTS (texto-para-fala)
para o Assist usando a API de áudio do [OpenRouter](https://openrouter.ai), pelo
protocolo Wyoming. Por dentro, usa o proxy open source
[`wyoming_openai`](https://github.com/roryeckel/wyoming_openai), que traduz Wyoming
para as APIs compatíveis com OpenAI `/audio/transcriptions` e `/audio/speech`.

### Opções de configuração

| Opção | Descrição | Padrão |
|---|---|---|
| `openrouter_api_key` | Sua chave de API do OpenRouter (https://openrouter.ai/keys). Obrigatória. | `""` |
| `stt_model` | Modelo de transcrição (STT) a usar no OpenRouter. | `openai/whisper-large-v3` |
| `tts_model` | Modelo de síntese de voz (TTS) a usar no OpenRouter. | `google/gemini-3.8-flash-tts` |
| `tts_voices` | Vozes disponíveis para o TTS, separadas por espaço. Precisam ser vozes válidas para o `tts_model` escolhido (cada modelo tem a sua própria lista; veja `supported_voices` no comando de descoberta de modelos abaixo). | `Kore Puck Zephyr Charon Fenrir Leda` |
| `tts_speed` | Velocidade da fala gerada (1.0 = normal). | `1.0` |
| `languages` | Idioma(s) priorizado(s) para STT/TTS, separados por vírgula. | `pt` |
| `log_level` | Nível de log do add-on (`DEBUG`, `INFO`, `WARNING`, `ERROR`). | `INFO` |

### Como descobrir os modelos disponíveis

Liste os modelos de transcrição (STT) que o OpenRouter oferece:

```bash
curl "https://openrouter.ai/api/v1/models?output_modalities=transcription"
```

Liste os modelos de síntese de voz (TTS):

```bash
curl "https://openrouter.ai/api/v1/models?output_modalities=speech"
```

Copie o `id` do modelo desejado para `stt_model` ou `tts_model` na configuração do add-on.

Para TTS, cada modelo tem a sua própria lista de vozes válidas: veja o campo
`supported_voices` no JSON desse modelo e copie os nomes exatos para `tts_voices`. Usar
um nome de voz de outro modelo (por exemplo, vozes da OpenAI num modelo do Google) resulta
em erro 400 do provedor.

### Conectando ao Home Assistant

1. No HAOS, vá em **Configurações → Dispositivos e serviços → Adicionar integração**.
2. Busque por **Wyoming Protocol**.
3. Informe o host (IP da máquina do HAOS onde o add-on está rodando) e a porta **10300**.
4. Depois, vá em **Configurações → Assistentes de voz**, edite (ou crie) um pipeline do
   Assist e selecione este add-on como motor de **Fala para texto** e **Texto para fala**.

### Avisos importantes

- Os áudios enviados (a sua fala e o texto a sintetizar) saem da sua rede local e vão
  para os servidores do **OpenRouter** e, por trás deles, para o provedor do modelo
  escolhido (por exemplo, OpenAI ou Google). Não é um processamento 100% local.
- Cobrança: o OpenRouter cobra por **segundo de áudio** processado no STT e por
  **caractere** de texto sintetizado no TTS. Acompanhe o seu uso em
  https://openrouter.ai/activity.
- **Não exponha a porta 10300 para a internet.** O protocolo Wyoming não tem autenticação
  própria: qualquer um com acesso à porta pode usar o add-on (e a sua chave de API) sem
  você saber. Mantenha a porta acessível apenas na sua rede local.
