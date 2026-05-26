# Sistema Inteligente de Comunicación Funcional (Tablero de Comunicación CAA)

Este es un **Tablero de Comunicación Aumentativa y Alternativa (CAA)** interactivo y accesible, diseñado en Python utilizando el framework **Kivy**. Su propósito fundamental es asistir a personas con dificultades en el lenguaje oral (afasia, parálisis cerebral, TEA, etc.) a comunicarse de forma autónoma mediante categorías visuales, frases descriptivas y síntesis de voz.

---

## 🌟 Características de Diseño y Accesibilidad

* **Interfaz Táctil Adaptada**: Botones con áreas de contacto generosas y espaciados amplios para evitar pulsaciones erróneas causadas por dificultades motoras.
* **Codificación de Colores Terapéuticos**: Cada categoría cuenta con una paleta de colores pastel suave y alto contraste de texto para facilitar el reconocimiento visual rápido y minimizar la fatiga cognitiva.
* **Persistencia Inteligente de la Barra de Frase**: Una barra superior persistente que muestra la oración activa en tipografía grande. Cambiar de categoría no borra la frase actual, permitiendo formular conceptos de forma progresiva.
* **Síntesis de Voz Asíncrona (TTS)**: El sistema reproduce la voz al tocar las tarjetas utilizando la API nativa de Windows (SAPI) sin congelar la interfaz gráfica ni retrasar las animaciones de transición.
* **Ordenamiento Dinámico por Frecuencia de Uso**: El orden de los pictogramas dentro de cada sección se reorganiza automáticamente colocando al inicio los elementos más pulsados por el usuario.
* **Gráficos Emojis Estilo WhatsApp**: El sistema descarga e inicializa un set premium de emojis de vector en alta calidad. Cuenta con un motor de respaldo que dibuja pictogramas geométricos locales en caso de que el equipo no posea acceso a Internet en su primer inicio.

---

## 📁 Estructura del Proyecto

El código fuente está organizado en módulos con separación limpia de responsabilidades (Arquitectura Limpia):

```text
├── README.md               # Este archivo de instrucciones
├── requirements.txt        # Dependencias de Python (Kivy, Pillow)
└── src/
    ├── main.py             # Punto de entrada y orquestador del ciclo de vida del App
    ├── config/
    │   └── settings.py     # Configuración visual, paleta de colores, rutas y fuentes
    ├── database/
    │   └── db_manager.py   # Gestión de base de datos SQLite y logs de frecuencia de uso
    ├── assets/
    │   ├── icon_generator.py # Generador geométrico de pictogramas locales (offline fallback)
    │   └── emoji_downloader.py # Descargador de Twemoji en alta resolución (online asset setup)
    ├── widgets/
    │   ├── tile_button.py  # Botón táctil adaptado (pictograma + texto + animación táctil)
    │   ├── phrase_bar.py   # Barra superior de frases y controles (Repetir / Borrar)
    │   └── speech_manager.py # Motor de síntesis de voz con subprocesos de Windows SAPI
    └── screens/
        ├── base_screen.py  # Plantilla base y dibujado de fondo
        ├── main_screen.py  # Panel principal del tablero con las 7 categorías principales
        └── category_screen.py # Sub-tableros de pictogramas por categoría
```

---

## 🚀 Instalación y Ejecución Simplificada (Para usuarios no programadores)

Si no tienes experiencia en programación o terminales, puedes iniciar y configurar el tablero de la siguiente manera:

1. **Requisito único**: Asegúrate de tener instalado **Python 3.10 o superior** en Windows.
   * *Si no lo tienes, al iniciar la aplicación por primera vez se te abrirá automáticamente la página oficial de descargas de Python para instalarlo.*
2. **Crear acceso directo en el escritorio**: Haz doble clic en el archivo [Crear_Acceso_Directo.bat](file:///c:/Users/alqui/Desktop/Tablero%20Interactivo/Crear_Acceso_Directo.bat). Esto creará un icono llamado **"Tablero Interactivo"** directamente en tu Escritorio de Windows.
3. **Iniciar el programa**: Haz doble clic sobre el acceso directo **"Tablero Interactivo"** de tu Escritorio (o sobre [Iniciar_Tablero.bat](file:///c:/Users/alqui/Desktop/Tablero%20Interactivo/Iniciar_Tablero.bat) en esta carpeta).
   * *En el primer inicio, se instalarán de forma automática las dependencias requeridas (esto puede tomar 1 o 2 minutos). En los arranques posteriores la aplicación se iniciará de forma instantánea sin mostrar ventanas negras de consola.*

---

## 💻 Instalación y Ejecución para Desarrolladores

### Requisitos Previos

* **Python 3.10 o superior** (probado con éxito en Python 3.13)
* Un sistema de sonido funcional y bocinas (para escuchar la síntesis de voz).

### Pasos para la Instalación Manual

1. Abre tu terminal o PowerShell y posiciónate en el directorio raíz del proyecto:
   ```bash
   cd "c:\Users\alqui\Desktop\Tablero Interactivo"
   ```

2. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```

*(Nota: En sistemas Windows, la instalación de Kivy agregará automáticamente la dependencia de `pywin32` requerida para la reproducción de voz nativa).*

---

## 🎮 Cómo Ejecutar y Utilizar la Aplicación (Desarrollador)

### Ejecución

Inicia la aplicación ejecutando la raíz del módulo principal:
```bash
python src/main.py
```

### Instrucciones de Uso

1. **Tablero Principal**: Verás las 7 categorías principales (*Emociones, Alimentación, Necesidades, Actividades, Familia, Dolor, Rutinas*) diseñadas en tarjetas grandes y diferenciadas por color.
2. **Navegación**: Pulsa sobre cualquier categoría. La pantalla realizará una transición de deslizamiento hacia la derecha mostrando el sub-menú de pictogramas.
3. **Selección y Voz**: Pulsa un pictograma (por ejemplo, *Agua*). Al hacerlo:
   * La tarjeta cambiará temporalmente su color de borde para dar confirmación visual.
   * La frase *"Quiero agua"* aparecerá en la **Barra de Frases** superior.
   * El sistema emitirá el audio *"Quiero agua"* de inmediato a través de los parlantes.
   * La base de datos SQLite incrementará el contador de uso del elemento en segundo plano.
4. **Repetir Voz**: Si deseas que la frase activa se vuelva a escuchar, presiona el botón azul **"Repetir"** en la barra superior.
5. **Limpieza**: Presiona el botón rojo **"Borrar"** en la barra superior cuando quieras construir o iniciar una nueva frase.
6. **Volver**: Presiona el botón gris **"Menú Principal"** arriba a la izquierda para regresar a la pantalla de categorías generales sin perder la frase actual de la barra.
