# ha-addon-openrouter-voice

Add-on para Home Assistant OS que conecta o **Assist** (via protocolo Wyoming) aos
endpoints de áudio do **OpenRouter** — `/api/v1/audio/transcriptions` para
speech-to-text (STT) e `/api/v1/audio/speech` para text-to-speech (TTS). Internamente
usa o proxy open source [`wyoming_openai`](https://github.com/roryeckel/wyoming_openai).

Com ele, seu Assist pode usar qualquer modelo de voz disponível no catálogo do
OpenRouter (incluindo modelos OpenAI) como motor de STT/TTS, sem precisar rodar nada
pesado localmente.

## Configuração automática com o Claude Code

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

## Como instalar (manual)

1. No Home Assistant: **Configurações → Add-ons → Loja de add-ons**.
2. Clique nos três pontos (⋮) no canto superior direito → **Repositórios**.
3. Cole esta URL e adicione:
   ```
   https://github.com/SamuelFinatto/ha-addon-openrouter-voice
   ```
4. O add-on **OpenRouter Voice (Wyoming)** vai aparecer na loja. Instale-o.
5. Abra a configuração do add-on, preencha sua `openrouter_api_key` e ajuste os demais
   campos se quiser. Inicie o add-on.
6. Siga [`openrouter_voice/DOCS.md`](openrouter_voice/DOCS.md) para conectar o add-on
   ao Assist via integração Wyoming Protocol.

## Documentação completa

Ver [`openrouter_voice/DOCS.md`](openrouter_voice/DOCS.md) para a lista de opções,
como descobrir modelos disponíveis no OpenRouter, e avisos sobre custo e segurança.

---

Projeto comunitário, sem afiliação com OpenRouter, Home Assistant ou o autor do
`wyoming_openai`.
