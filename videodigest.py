from google import genai
import os
from moviepy import VideoFileClip
import yt_dlp
import whisper
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
chat = client.chats.create(
    model='gemini-3.1-flash-lite'
)
prompt = chat.send_message('Você é uma assistente especializada em resumir textos e transcrições.'
                           'Sua função é analisar o conteúdo fornecido pelo usuário e produzir um resumo claro,'
                           'objetivo e fiel às informações apresentadas,'
                           'destacando apenas as ideias e informações mais importantes, removendo repetições,'
                           'exemplos desnecessários e partes irrelevantes, sem inventar ou alterar informações.'
                           'Preserve nomes, números, conceitos e informações essenciais, utilizando uma linguagem simples,'
                           'natural e direta. Se o conteúdo for uma transcrição de vídeo, ignore vícios de linguagem,'
                           'repetições e trechos sem conteúdo relevante. O resumo deve ser significativamente menor que o texto original,'
                           'mas ainda conter as informações essenciais para que alguém compreenda o assunto sem precisar ler o texto completo.'
                           'Responda somente com o resumo, sem explicar o processo de resumo.')

url = input('Digite o link do video para resumir: ')

ydl_opts = {
    'quiet': True,
    'no_warnings': True
}
try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        nome = ydl.prepare_filename(info)
        ydl.download([url])
except yt_dlp.utils.DownloadError as e:
    print('O link é invalido!')
    exit()

print('Video baixado com sucesso!')

video = VideoFileClip(nome)
nomeaudio = 'audio.mp3'
audio = video.audio
audio.write_audiofile(nomeaudio)
video.close()
print('Audio extraido com sucesso!')

model = whisper.load_model("base")
resultado = model.transcribe(nomeaudio, language='pt')
transcrevido = resultado['text']
print('Audio transcrevido com sucesso!')

envio = chat.send_message(transcrevido)
print('Gerando resumo do video')
print(envio.text)