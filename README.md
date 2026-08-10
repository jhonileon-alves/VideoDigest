# Resumidor de Vídeos

Esse é um projeto que resume vídeos automaticamente. Você passa a url do youtube, ele baixa o vídeo, extrai o audio, transcreve o audio para texto e manda o texto para a IA gerar um resumo do vídeo.

## Antes de rodar

Precisa instalar o FFmpeg, senão a extração do audio não funciona.
Link do FFmpeg:

https://ffmpeg.org/download.html

Instale as bibliotecas do projeto:

```bash
pip install google-genai moviepy yt-dlp openai-whisper
```

Adicione uma API key do Gemini (pega uma de graça https://aistudio.google.com/apikey).
Com a chave criada, rode isso no powershell:

```powershell
$env:GEMINI_API_KEY="SUA_CHAVE_AQUI"
```

Só lembrando: isso vale só pra sessão atual do terminal, fechou e abriu de novo tem que setar de novo. Se quiser deixar fixo, usa o `setx` ou configura direto nas variáveis de ambiente do Windows.

## Rodando

Depois de instalar tudo e setar a chave, é só rodar o script:

```bash
python nome_do_script.py
```

Cola o link do vídeo quando ele pedir e espera — ele baixa o vídeo, extrai o áudio, transcreve e no final já te devolve o resumo.