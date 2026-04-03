#!/usr/bin/env python3
import yt_dlp
import whisper
import sys
import os
import re

def extrair_plataforma(url):
    if "instagram.com" in url:
        return "instagram"
    elif "youtube.com" in url or "youtu.be" in url:
        return "youtube"
    else:
        return "outro"

def transcrever(url):
    print(f"\n🔗 URL: {url}")
    print(f"📡 Plataforma: {extrair_plataforma(url)}")
    print("⬇️  Baixando áudio...\n")

    opcoes = {
        'format': 'bestaudio/best',
        'outtmpl': '/tmp/audio_temp.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'wav',
            'preferredquality': '192',
        }],
        'quiet': False,
        'no_warnings': False,
    }

    try:
        with yt_dlp.YoutubeDL(opcoes) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"\n❌ Erro ao baixar: {e}")
        sys.exit(1)

    audio_path = "/tmp/audio_temp.wav"
    if not os.path.exists(audio_path):
        # tenta encontrar qualquer arquivo gerado
        for f in os.listdir("/tmp"):
            if f.startswith("audio_temp"):
                audio_path = f"/tmp/{f}"
                break

    print("\n🧠 Carregando modelo Whisper (base)...")
    print("   (primeira vez pode demorar um pouco para baixar o modelo)\n")

    modelo = whisper.load_model("base")

    print("✍️  Transcrevendo...\n")
    resultado = modelo.transcribe(audio_path, language="pt", verbose=False)

    texto = resultado["text"].strip()

    print("=" * 60)
    print("📝 TRANSCRIÇÃO:")
    print("=" * 60)
    print(texto)
    print("=" * 60)

    with open("transcricao.txt", "w", encoding="utf-8") as f:
        f.write(texto)

    print(f"\n✅ Transcrição salva em: transcricao.txt")

    # limpa arquivo temporário
    try:
        os.remove(audio_path)
    except:
        pass

if __name__ == "__main__":
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = input("Cole o link do vídeo (Instagram, YouTube, etc): ").strip()

    if not url:
        print("❌ Nenhuma URL fornecida.")
        sys.exit(1)

    transcrever(url)
