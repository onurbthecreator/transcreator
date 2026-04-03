# 🎙️ Transcritor de Vídeos

Transcreve vídeos do **Instagram**, **YouTube** e outras plataformas usando yt-dlp + Whisper.

## 🚀 Como usar no Kali Linux

### 1. Clone o repositório
```bash
git clone https://github.com/SEU_USUARIO/transcritor.git
cd transcritor
```

### 2. Instale tudo automaticamente
```bash
chmod +x instalar.sh
./instalar.sh
```

### 3. Transcreva um vídeo
```bash
# Passando o link direto
python3 transcrever.py "https://www.instagram.com/reel/..."

# Ou deixar pedir o link
python3 transcrever.py
```

A transcrição será salva em `transcricao.txt` e também impressa no terminal.

## 📦 Dependências
- `ffmpeg` (instalado via apt)
- `yt-dlp` (baixa o áudio)
- `openai-whisper` (transcreve o áudio)

## 🧠 Modelos disponíveis
Edite o arquivo `transcrever.py` e troque `"base"` por:

| Modelo | Velocidade | Precisão |
|--------|-----------|----------|
| tiny   | Muito rápido | Menor |
| base   | Rápido | Boa ✅ |
| small  | Médio | Melhor |
| medium | Lento | Alta |
