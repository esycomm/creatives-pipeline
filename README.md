# Creatives Pipeline

Image-to-video e asset ads automatizzati.

## Setup
```bash
cp config/.env.example config/.env
# Inserisci le API key in config/.env
pip3 install requests
```

## Uso

**Singolo file:**
```bash
HIGGSFIELD_API_KEY=xxx python3 scripts/higgsfield_img2video.py input/prodotto.jpg "product showcase" 5 high
```

**Batch (tutti i file in input/):**
```bash
HIGGSFIELD_API_KEY=xxx python3 scripts/batch_process.py
```

## Output
I video vengono salvati in `output/` con lo stesso nome dell'immagine + `_video.mp4`.
