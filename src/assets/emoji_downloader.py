"""
Emoji Downloader for the AAC Board.
Downloads high-quality, WhatsApp-style Twemoji icons from a public CDN.
Provides a modern, visually premium look for the communication board.
"""
import os
import urllib.request
import logging

logger = logging.getLogger("EmojiDownloader")

# Mapping of file names used in database to Twemoji unicode hex code points (lowercase)
EMOJI_MAPPING = {
    # Categories
    "cat_emociones.png": "1f60a",      # 😊
    "cat_alimentacion.png": "1f354",   # 🍔
    "cat_necesidades.png": "1f6bd",    # 🚽
    "cat_actividades.png": "1f3ae",    # 🎮
    "cat_familia.png": "1f46a",        # 👪
    "cat_dolor.png": "26a0",           # ⚠️ (Warning)
    "cat_rutinas.png": "23f0",         # ⏰

    # Items: Emociones
    "emo_feliz.png": "1f604",          # 😄
    "emo_triste.png": "1f622",         # 😢
    "emo_enojado.png": "1f621",        # 😡
    "emo_cansado.png": "1f634",        # 😴
    "emo_asustado.png": "1f628",       # 😨

    # Items: Alimentación
    "ali_agua.png": "1f964",           # 🥤 (Cup with straw)
    "ali_comida.png": "1f372",         # 🍲 (Bowl of food)
    "ali_fruta.png": "1f34e",          # 🍎
    "ali_leche.png": "1f95b",          # 🥛
    "ali_pan.png": "1f35e",            # 🍞

    # Items: Necesidades
    "nec_banio.png": "1f6bd",          # 🚽
    "nec_ayuda.png": "1f91d",          # 🤝 (Handshake)
    "nec_dormir.png": "1f6cc",         # 🛌 (Person in bed)
    "nec_vestirse.png": "1f455",       # 👕

    # Items: Actividades
    "act_jugar.png": "1f3ae",          # 🎮
    "act_leer.png": "1f4d6",           # 📖
    "act_musica.png": "1f3a7",         # 🎧
    "act_pasear.png": "1f6b6",         # 🚶

    # Items: Familia
    "fam_mama.png": "1f469",           # 👩
    "fam_papa.png": "1f468",           # 👨
    "fam_hermano.png": "1f466",         # 👦 (Boy)
    "fam_abuelos.png": "1f475",         # 👵 (Grandmother)

    # Items: Dolor
    "dol_cabeza.png": "1f915",         # 🤕
    "dol_estomago.png": "1f922",       # 🤢
    "dol_dientes.png": "1f9b7",        # 🦷
    "dol_herida.png": "1fa79",         # 🩹

    # Items: Rutinas
    "rut_dientes.png": "1fae5",        # 🪥 (Toothbrush)
    "rut_banio.png": "1f6c1",          # 🛁
    "rut_despertar.png": "1f305",      # 🌅 (Sunrise)
    "rut_acostarse.png": "1f303",      # 🌃 (Night)
}

CDN_URL_TEMPLATE = "https://cdnjs.cloudflare.com/ajax/libs/twemoji/14.0.2/72x72/{codepoint}.png"

def download_emojis(target_dir):
    """
    Downloads all mapped emojis to the target directory.
    Returns True if all downloads succeeded, False if any failed.
    """
    os.makedirs(target_dir, exist_ok=True)
    success = True
    
    logger.info(f"Downloading premium emoji assets into: {target_dir}")
    
    # Headers to mimic a browser request to avoid CDN request blocking
    opener = urllib.request.build_opener()
    opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')]
    urllib.request.install_opener(opener)

    for filename, codepoint in EMOJI_MAPPING.items():
        url = CDN_URL_TEMPLATE.format(codepoint=codepoint)
        dest_path = os.path.join(target_dir, filename)
        
        try:
            # Download file
            urllib.request.urlretrieve(url, dest_path)
            # Log progress quietly
            logger.debug(f"Downloaded: {filename} from {url}")
        except Exception as e:
            logger.error(f"Failed to download emoji {filename} ({codepoint}) from {url}: {e}")
            success = False
            
    return success
