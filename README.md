# LinguaVoice AI

LinguaVoice AI is a Generative AI-powered web application built using Streamlit, Google Gemini API, and Google Text-to-Speech (gTTS). It enables users to translate text into multiple languages, convert the translated text into speech, and download the generated audio.

## Features

🌍 **Translate** text into multiple languages  
🤖 **Powered by Google Gemini API** for high-quality translation  
🔊 **Convert** translated text to speech using Google Text-to-Speech (gTTS)  
💾 **Download** translated speech as an MP3 file  
🎨 **Clean and interactive** Streamlit user interface  
⚡ **Fast and easy** to use  

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Web Application Framework |
| Google Gemini API (`google-genai`) | AI-powered Translation |
| Google Text-to-Speech (gTTS) | Text-to-Speech Conversion |

## Project Structure

```
LinguaVoice-AI/
│
├── app.py                     # Thin Streamlit entry point
├── linguavoice/               # Application package
│   ├── __init__.py
│   ├── config.py              # Settings and language definitions
│   ├── services.py            # Gemini, gTTS, and file integrations
│   └── ui.py                  # Streamlit presentation layer
├── .streamlit/
│   ├── config.toml             # Streamlit configuration
│   └── secrets.toml            # Local secrets; never commit
├── requirements.txt            # Project dependencies
├── README.md                   # Documentation
└── tests/                      # Automated tests (recommended)
```

The code is organized by responsibility: the entry point starts the application, `config.py` owns configuration, `services.py` contains external integrations and processing, and `ui.py` contains Streamlit rendering. This keeps provider integrations testable and makes future changes easier without growing a single monolithic file.

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/deblina436/LinguaVoice-AI.git

cd LinguaVoice-AI
```

### Step 2: Create a Virtual Environment

**Windows**
```bash
python -m venv venv

venv\Scripts\activate
```

**Linux / Mac**
```bash
python3 -m venv venv

source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Gemini API Setup

The application uses the Google Gemini API to perform language translation.

### Step 1: Create a Gemini API Key

- Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
- Sign in using your Google account
- Create a new API Key
- Copy the generated API key

> ⚠️ **Security Note:** Google recommends storing the key securely (for example, in an environment variable) instead of hard-coding it into your application.

### Step 2: Configure Streamlit Secrets

Create or update `.streamlit/secrets.toml` locally:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Replace `YOUR_GEMINI_API_KEY` with your actual Gemini API Key.

Do not commit this file. For hosted deployments, configure `GEMINI_API_KEY` using the platform's secret-management settings.

## Running the Application

Start the Streamlit server:

```bash
streamlit run app.py
```

The application will launch in your browser at: **http://localhost:8501**

### Health Check

Use the following URL to verify that the Streamlit application is running:

```text
http://localhost:8501/?health=1
```

The health check returns a `healthy` status without calling Gemini or gTTS, so it can be used by a deployment monitor or load balancer to confirm that the application process is responding. Replace `localhost:8501` with the deployed application host and port when running outside your local environment.

## How to Use

1. Launch the application
2. Enter the text you want to translate
3. Select the target language
4. Click **Translate**
5. Review the translated text
6. Click **Generate Speech**
7. Listen to the generated audio
8. Download the MP3 file

## Supported Languages

The current user interface supports:

- Spanish
- French
- German
- Hindi
- Bengali

> **Note:** The language list is configured in `linguavoice/config.py` and can be extended when the translation and speech providers support the additional language.

## Requirements

- Python 3.10+
- Internet Connection
- Google Gemini API Key
- Streamlit
- gTTS
- PyPDF2
- pandas

## Testing

Run the unit tests from the project root after installing the development dependency `pytest`:

```bash
pip install pytest
pytest
```

## Important Notes

### Security

- ⚠️ Never hard-code your API key
- Keep `.streamlit/secrets.toml` out of version control
- Rotate the key immediately if it has ever been exposed

```
.streamlit/secrets.toml
```

### Requirements & Limitations

- Requires an active internet connection
- A valid Gemini API Key is required
- Translation quality depends on the Gemini model
- gTTS may have pronunciation limitations for certain languages or proper nouns
- API usage subject to quotas and rate limits

## Future Enhancements

🎤 **Speech-to-Text** input  
🌐 **Automatic language detection**  
📄 **PDF/Text document** translation  
📚 **Translation history**  
❤️ **Favorite translations**  
🎧 **Multiple voice** options  
☁️ **Cloud deployment** (Streamlit Cloud/Azure/AWS)  
🔐 **User authentication**  
📱 **Mobile-responsive UI**  

## Author

**Deblina Sen**  
Tech Lead | Java Full Stack Developer | AI & ML Enthusiast

### GitHub Repository

[LinguaVoice-AI](https://github.com/deblina436/LinguaVoice-AI)
