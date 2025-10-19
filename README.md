# Bunty Voice Agent

Offline AI Voice Ordering System  
**Wake word:** “bunty” | **Speech Recognition:** Local (Vosk) | **Wake Word Engine:** Porcupine

---

## Features

- Wake word detection (“bunty”) using Picovoice Porcupine (offline, highly accurate)
- Fast, offline speech-to-text via [Vosk](https://alphacephei.com/vosk/)
- Menu/order flow with customizable items & quantities
- Text-to-speech agent responses (pyttsx3)
- Local SQLite database for menu & order storage
- Multiple utilities/testing scripts

---

##  Project Structure

- `config/` – Config files, app variables, secrets, etc.
- `data/` – Local database, backups
- `scripts/` – Management/utility/startup scripts
- `src/` – Core agent/source code (API, dialogue, database, speech, wake word)
- `vosk-model-small-en-in-0.4/` – Place Vosk English model here (download not tracked in git)
- `bunty.ppn` – Your custom Porcupine wake word model file

---

## Setup

1. **Clone this repo:**  
   `git clone https://github.com/YOUR_GITHUB_USERNAME/Bunty-Voice-Agent.git`
2. **[Recommended] Create/activate a Python virtualenv.**
3. **Install dependencies:**  
   `pip install -r requirements.txt`
4. **Download Vosk model:**  
   From [here](https://alphacephei.com/vosk/models) (vosk-model-small-en-in-0.4)  
   Unzip, rename/move folder to `vosk-model-small-en-in-0.4` in root.
5. **Add your [Picovoice Access Key](https://console.picovoice.ai/) to `.env`:**
