# 📃 AI Resume Critiquer

A Streamlit web application that provides AI-powered resume analysis and feedback using local Ollama models.

## Features

- **PDF & Text Support**: Upload resumes in PDF or TXT format
- **Local AI Analysis**: Uses Ollama with Llama 3.2 (no API costs)
- **Job-Specific Feedback**: Tailored advice for specific job roles
- **Comprehensive Analysis**: Reviews content clarity, skills presentation, and experience descriptions
- **Web Interface**: Easy-to-use Streamlit interface

## Prerequisites

- Python 3.8+
- [Ollama](https://ollama.com/) installed and running
- [uv](https://docs.astral.sh/uv/) package manager

## Installation

1. **Install Ollama** (if not already installed):
   ```bash
   # macOS
   brew install ollama
   ```

2. **Start Ollama service**:
   ```bash
   ollama serve
   ```

3. **Pull the Llama 3.2 model**:
   ```bash
   ollama pull llama3.2
   ```

4. **Install Python dependencies**:
   ```bash
   uv add streamlit pypdf2 requests
   ```

## Usage

1. **Start the application**:
   ```bash
   uv run streamlit run main.py
   ```

2. **Open your browser** to `http://localhost:8501`

3. **Test AI connection** by clicking "Test AI Connection"

4. **Upload your resume** (PDF or TXT format)

5. **Enter target job role** (optional but recommended)

6. **Click "Analyze Resume"** and wait for AI feedback

## Features Overview

| Feature | Description |
|---------|-------------|
| **File Upload** | Drag & drop PDF/TXT files up to 200MB |
| **Text Extraction** | Automatic text extraction from PDF files |
| **AI Analysis** | Comprehensive resume review using Llama 3.2 |
| **Job Targeting** | Customized feedback for specific roles |
| **Progress Tracking** | Real-time status updates during analysis |

## Sample Analysis Areas

- ✅ Content clarity and impact
- ✅ Skills presentation and relevance  
- ✅ Experience descriptions effectiveness
- ✅ Job-specific improvement recommendations
- ✅ Overall resume structure and flow

## Troubleshooting

- **Connection Error**: Ensure Ollama is running (`ollama serve`)
- **No Text Extracted**: Check if PDF contains readable text (not scanned images)
- **Slow Analysis**: First-time model loading can take 30-60 seconds
- **Timeout Error**: Large resumes may need more processing time

## Project Structure

```
project2/
├── main.py          # Streamlit application
├── README.md        # This file
└── pyproject.toml   # Dependencies
```

## License

MIT License