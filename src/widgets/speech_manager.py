"""
Speech Manager for the AAC Board.
Provides Text-to-Speech (TTS) capabilities.
Utilizes Windows SAPI (native speech) via pywin32, running asynchronously to prevent UI freeze,
with a silent fallback logging system for unsupported platforms.
"""
import logging

logger = logging.getLogger("SpeechManager")

class SpeechManager:
    _instance = None

    @classmethod
    def get_instance(cls):
        """Singleton access for the speech manager."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def __init__(self):
        if hasattr(self, "_initialized"):
            return
        self._initialized = True
        
        self.engine = None
        self.use_sapi = False

        # Attempt to initialize Windows SAPI Speech API
        try:
            import win32com.client
            # Initialize SAPI SpVoice
            self.engine = win32com.client.Dispatch("SAPI.SpVoice")
            self.use_sapi = True
            logger.info("SpeechManager: Native Windows SAPI voice engine initialized.")
        except ImportError:
            logger.warning("SpeechManager: pywin32/win32com not available. TTS will fall back to logging.")
        except Exception as e:
            logger.warning(f"SpeechManager: SAPI initialization failed ({e}). TTS will fall back to logging.")

    def speak(self, text):
        """Speaks the text asynchronously if SAPI is available; otherwise logs it."""
        if not text:
            return

        logger.info(f"[TTS Out]: {text}")
        
        if self.use_sapi and self.engine:
            try:
                # 1 = SVSFlagsAsync: speaks asynchronously to avoid blocking the main Kivy UI thread.
                self.engine.Speak(text, 1)
            except Exception as e:
                logger.error(f"SpeechManager: SAPI speak error: {e}")
        else:
            # Fallback - Visual/console feedback
            print(f"[VOCALIZACION]: \"{text}\" (TTS no disponible)")
