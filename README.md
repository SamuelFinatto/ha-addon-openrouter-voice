# ha-addon-openrouter-voice

Home Assistant OS add-on that connects **Assist** (through the Wyoming protocol) to
**OpenRouter**'s audio endpoints: `/api/v1/audio/transcriptions` for speech-to-text
(STT) and `/api/v1/audio/speech` for text-to-speech (TTS). Under the hood it runs the
open source [`wyoming_openai`](https://github.com/roryeckel/wyoming_openai) proxy.

Your Assist can then use any voice model in the OpenRouter catalog (Whisper, Gemini
TTS, and others) as its STT/TTS engine, without running anything heavy locally.

> 🇧🇷 **Português:** veja [abaixo](#português).

## Automatic setup with Claude Code

Don't want to do it by hand? The
[**claude-ha-voice-setup**](https://github.com/SamuelFinatto/claude-ha-voice-setup) plugin
for [Claude Code](https://code.claude.com) builds the whole voice assistant. It installs and
configures this add-on, the Wyoming integration, the OpenRouter conversation agent and the
Assist pipeline. It can also set up a Raspberry Pi with a USB mic and speaker as a voice
satellite (Linux Voice Assistant or Wyoming Satellite). Claude runs the commands itself; you
only create the accounts and keys and talk to the assistant during the tests.

```
/plugin marketplace add SamuelFinatto/claude-ha-voice-setup
/plugin install ha-voice@ha-voice-setup
/ha-voice:setup
```

## Manual installation

1. In Home Assistant: **Settings → Add-ons → Add-on store**.
2. Click the three dots (⋮) in the top right corner → **Repositories**.
3. Paste this URL and add it:
   ```
   https://github.com/SamuelFinatto/ha-addon-openrouter-voice
   ```
4. The **OpenRouter Voice (Wyoming)** add-on appears in the store. Install it.
5. Open the add-on configuration, fill in your `openrouter_api_key` and adjust the other
   fields if you want. Start the add-on.
6. Follow [`openrouter_voice/DOCS.md`](openrouter_voice/DOCS.md) to connect the add-on to
   Assist through the Wyoming Protocol integration.

## Full documentation

See [`openrouter_voice/DOCS.md`](openrouter_voice/DOCS.md) for the options, how to find
the models available on OpenRouter, and notes about cost and security.

---

## Português

Add-on para Home Assistant OS que conecta o **Assist** (via protocolo Wyoming) aos
endpoints de áudio do **OpenRouter**: `/api/v1/audio/transcriptions` para
fala-para-texto (STT) e `/api/v1/audio/speech` para texto-para-fala (TTS). Por dentro,
usa o proxy open source [`wyoming_openai`](https://github.com/roryeckel/wyoming_openai).

Com ele, o seu Assist pode usar qualquer modelo de voz do catálogo do OpenRouter
(Whisper, Gemini TTS e outros) como motor de STT/TTS, sem rodar nada pesado localmente.

### Configuração automática com o Claude Code

Não quer fazer tudo à mão? O plugin
[**claude-ha-voice-setup**](https://github.com/SamuelFinatto/claude-ha-voice-setup) para o
[Claude Code](https://code.claude.com) monta o assistente de voz inteiro: instala e configura
este add-on, a integração Wyoming, o agente de conversa do OpenRouter e o pipeline do Assist.
Também prepara um Raspberry Pi com microfone e alto-falante USB como satélite de voz (Linux
Voice Assistant ou Wyoming Satellite). O Claude roda os comandos sozinho, e você só cria as
contas e as chaves e fala com o assistente nos testes.

```
/plugin marketplace add SamuelFinatto/claude-ha-voice-setup
/plugin install ha-voice@ha-voice-setup
/ha-voice:setup
```

### Instalação manual

1. No Home Assistant: **Configurações → Add-ons → Loja de add-ons**.
2. Clique nos três pontos (⋮) no canto superior direito → **Repositórios**.
3. Cole esta URL e adicione:
   ```
   https://github.com/SamuelFinatto/ha-addon-openrouter-voice
   ```
4. O add-on **OpenRouter Voice (Wyoming)** vai aparecer na loja. Instale-o.
5. Abra a configuração do add-on, preencha a sua `openrouter_api_key` e ajuste os demais
   campos se quiser. Inicie o add-on.
6. Siga o [`openrouter_voice/DOCS.md`](openrouter_voice/DOCS.md) para conectar o add-on
   ao Assist pela integração Wyoming Protocol.

### Documentação completa

Veja o [`openrouter_voice/DOCS.md`](openrouter_voice/DOCS.md) para a lista de opções,
como descobrir os modelos disponíveis no OpenRouter e os avisos sobre custo e segurança.

---

Community project, not affiliated with OpenRouter, Home Assistant or the author of
`wyoming_openai`. / Projeto comunitário, sem afiliação com OpenRouter, Home Assistant
ou o autor do `wyoming_openai`.
