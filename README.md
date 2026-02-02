# Multi-Purpose Discord Bot Solution

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Discord.py](https://img.shields.io/badge/discord.py-2.3+-blue.svg)](https://github.com/Rapptz/discord.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Una solución integral y profesional para la gestión y entretenimiento en servidores de Discord. Este bot destaca por su arquitectura modular, alta estabilidad y soporte nativo para comandos híbridos.

##  Características Destacadas

### 🛡️ Administración y Moderación
Herramientas potentes para mantener la seguridad del servidor:
*   **Gestión de Mensajes:** Purga masiva con filtros opcionales por usuario.
*   **Control de Acceso:** Sistemas de Expulsión (Kick) y Baneo (Ban) con notificaciones automáticas por DM.
*   **Seguridad del Canal:** Bloqueo/Desbloqueo instantáneo y configuración de modo lento (*Slowmode*).

###  Interacción Social y Reacciones
Mejora la retención de usuarios con interacciones visuales:
*   **Sistema de Reacciones:** Integración con APIs externas para mostrar GIFs dinámicos (Abrazos, Caricias, Besos, etc.).
*   **Embeds Dinámicos:** Mensajes estéticamente agradables con colores aleatorios y multimedia.

### Entretenimiento e Utilidad
*   **Juegos Clásicos:** Piedra, papel o tijera, lanzamiento de dados personalizables y bola 8 mágica.
*   **Utilidad Maestro:** Información detallada de usuarios, servidores y estado del bot en tiempo real.

## Stack Tecnológico

*   **Lenguaje:** Python 3.8+
*   **Librería Core:** `discord.py` (v2.3+)
*   **Networking:** `aiohttp` para peticiones asíncronas.
*   **Configuración:** `python-dotenv` para gestión de secretos.
*   **Arquitectura:** Orientada a Objetos (OOP) con diseño basado en **Cogs**.

##  Instalación y Despliegue

### 1. Clonar y Preparar Entorno
```bash
git clone https://github.com/tu-usuario/proyecto-bot
cd proyecto-bot
pip install -r requirements.txt
```

### 2. Configuración de Variables
Crea un archivo `.env` en la raíz del proyecto:
```env
DISCORD_TOKEN=your_token_here
BOT_PREFIX=!
OWNER_ID=your_discord_id
```

### 3. Ejecución
```bash
python main.py
```

## 📂 Estructura del Código

```text
├── cogs/               # Módulos independientes de funcionalidades
│   ├── fun.py          # Lógica de entretenimiento
│   ├── general.py      # Comandos de utilidad
│   ├── moderation.py   # Herramientas administrativas
│   └── social.py       # Interacciones y APIs de GIFs
├── utils/              # Clases auxiliares y decoradores de seguridad
├── bot.py              # Clase principal y configuración de intents
└── main.py             # Punto de entrada y gestión de procesos
```

## Escalabilidad
El bot está diseñado bajo el principio de **Responsabilidad Única**. Añadir nuevas funciones es tan sencillo como crear un nuevo archivo en la carpeta `cogs/`, el cual será cargado automáticamente al iniciar el sistema.

