# 🤖 J.A.R.V.I.S. - Your Personal AI Assistant

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![macOS](https://img.shields.io/badge/macOS-supported-lightgrey.svg)](https://www.apple.com/macos/)

> Create your own J.A.R.V.I.S. assistant like Iron Man with Python! 🚀

![J.A.R.V.I.S. Demo](https://img.shields.io/badge/Demo-Video-red.svg)

---

## ✨ Features

- 🎤 **Clap Activation** - Detects double claps to activate the system
- 🗣️ **AI Voice** - Real-time text-to-speech using edge-tts
- 🌤️ **Weather Updates** - Real-time weather information
- 🎵 **Auto Music** - Opens YouTube with background music
- 📋 **Task Management** - Personalized task list
- 🎨 **Iron Man UI** - Beautiful animated interface
- 🔄 **Smart Text** - No message repetition after activation

---

## 📸 Demo

![J.A.R.V.I.S. Interface](https://via.placeholder.com/800x400/0a0a0a/00ff00?text=J.A.R.V.I.S.+Interface+Demo)

*Watch the full demo on [Instagram](https://instagram.com/your_username)*

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- macOS (optimized for macOS with `afplay`)
- Microphone for clap detection
- Internet connection for weather and YouTube

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your_username/jarvis.git
cd jarvis

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install system dependencies (macOS)
brew install portaudio

# 4. Install Python packages
pip install numpy pyaudio edge-tts aiohttp
```

### Run the System

```bash
source venv/bin/activate
python main.py
```

**How to use:**
1. Wait for "Escuchando palmadas... (dos palmadas = activar)"
2. Make **two loud claps**
3. J.A.R.V.I.S. will activate and greet you
4. Enjoy your personal assistant!

---

## ⚙️ Configuration

### Personalize Your Assistant

Edit `main.py` to customize:

```python
# Your name
USER_NAME = "YourName"

# Your city (for weather)
CITY = "Lima"

# YouTube URL for background music
YOUTUBE_URL = "https://youtu.be/your_video"

# Voice options
VOICE = "es-MX-JorgeNeural"  # Spanish (Mexico)
# VOICE = "es-ES-AlvaroNeural"  # Spanish (Spain)
# VOICE = "en-GB-RyanNeural"  # English (British - J.A.R.V.I.S. style)

# Voice speed
VOICE_RATE = "+30%"

# Clap sensitivity (lower = more sensitive)
CLAP_THRESHOLD = 550
```

### Available Voices

**Spanish:**
- `es-MX-JorgeNeural` - Mexican Spanish (male)
- `es-MX-DaliaNeural` - Mexican Spanish (female)
- `es-ES-AlvaroNeural` - Spanish (Spain) - formal
- `es-ES-JordiNeural` - Spanish (Spain) - deeper

**English (J.A.R.V.I.S. style):**
- `en-GB-RyanNeural` - British English (male)
- `en-GB-ThomasNeural` - British English (deeper)

### Customize Tasks

Edit `tasks.txt`:

```
Review pull requests
Team call at 3:00 PM
Send weekly report
✓ Update documentation (completed)
```

Lines starting with `✓` are marked as completed.

---

## 📁 Project Structure

```
jarvis/
├── main.py              # Main system code
├── ui/
│   └── index.html       # Iron Man-style UI
├── tasks.txt            # Your task list
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── venv/               # Virtual environment
```

---

## 🔧 Troubleshooting

### "No module named 'edge_tts'"
```bash
pip install edge-tts
```

### "No module named 'pyaudio'"
```bash
brew install portaudio
pip install pyaudio
```

### Claps not detected
1. Increase microphone volume
2. Lower `CLAP_THRESHOLD` (e.g., from 550 to 450)
3. Make louder claps closer to microphone
4. Check microphone permissions in System Preferences

### Voice not playing
1. Test `afplay`: `afplay /System/Library/Sounds/Ping.aiff`
2. Increase system volume
3. Verify voice is valid (try `es-MX-JorgeNeural`)

---

## 🎯 How It Works

1. **Audio Detection** - Uses PyAudio to detect claps in real-time
2. **State Machine** - Manages different system states (idle, greeting, youtube, tasks)
3. **Text-to-Speech** - edge-tts converts text to natural voice
4. **Weather API** - Fetches real-time weather from Open-Meteo
5. **Web Integration** - Opens YouTube automatically
6. **Visual Interface** - Beautiful HTML/CSS UI with animations

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📱 Social Media

Follow me for more Python, AI, and tech content:

- **Instagram:** [@your_username](https://instagram.com/your_username)
- **GitHub:** [@your_username](https://github.com/your_username)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## ⭐ Star the Repository

If you like this project, please give it a star on GitHub!

[![Star History Chart](https://api.star-history.com/svg?repos=your_username/jarvis&type=Date)](https://star-history.com/#your_username/jarvis&Date)

---

## 🙏 Acknowledgments

- [edge-tts](https://github.com/rany2/edge-tts) - Microsoft Edge Text-to-Speech
- [PyAudio](https://people.csail.mit.edu/hubert/pyaudio/) - Python audio I/O
- [Open-Meteo](https://open-meteo.com/) - Weather API
- Iron Man/Marvel for the inspiration 🦾

---

## 🎉 Enjoy Your J.A.R.V.I.S.!

If you create your own version, share it on Instagram and tag me. I'd love to see your customizations!

**Happy Coding! 🚀**
