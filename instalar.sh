#!/bin/bash

echo "============================================"
echo "  Instalador - Transcritor de Vídeos"
echo "============================================"
echo ""

# Atualiza repositórios
echo "[1/5] Atualizando repositórios..."
sudo apt-get update -y -q

# Instala ffmpeg
echo "[2/5] Instalando ffmpeg..."
sudo apt-get install -y -q ffmpeg

# Instala pip se não tiver
echo "[3/5] Verificando pip..."
sudo apt-get install -y -q python3-pip

# Instala dependências Python
echo "[4/5] Instalando yt-dlp e whisper..."
pip3 install yt-dlp openai-whisper --break-system-packages -q

# Verifica instalação
echo "[5/5] Verificando instalação..."

if command -v ffmpeg &> /dev/null; then
    echo "  ✅ ffmpeg OK"
else
    echo "  ❌ ffmpeg não encontrado"
fi

python3 -c "import yt_dlp; print('  ✅ yt-dlp OK')" 2>/dev/null || echo "  ❌ yt-dlp não instalado"
python3 -c "import whisper; print('  ✅ whisper OK')" 2>/dev/null || echo "  ❌ whisper não instalado"

echo ""
echo "============================================"
echo "  Instalação concluída!"
echo "  Use: python3 transcrever.py <link>"
echo "  Ou:  python3 transcrever.py"
echo "============================================"
