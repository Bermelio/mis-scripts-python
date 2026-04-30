import yt_dlp

url = input("Pega la url ")

opciones = {
    'format': 'bestaudio/best',
    'outtmpl': 'descargas-audio/%(title)s.%(ext)s',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
    }],
}

with yt_dlp.YoutubeDL(opciones) as f:
    f.download([url])