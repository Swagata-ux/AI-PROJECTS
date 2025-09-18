import streamlit as st
import PyPDF2
import io
import requests
import json

st.set_page_config(page_title="AI Resume Critiquer", page_icon="📃", layout="centered")

st.title("AI Resume Critiquer")
st.markdown("Upload your resume and get AI-powered feedback tailored to your needs!")

OLLAMA_URL = "http://localhost:11434/api/generate"

uploaded_file = st.file_uploader("Upload your resume (PDF or TXT)", type=["pdf", "txt"])
job_role = st.text_input("Enter the job role you're targeting (optional)", placeholder="e.g., Software Engineer, Data Scientist")

col1, col2 = st.columns(2)
with col1:
    analyze = st.button("Analyze Resume", type="primary")
with col2:
    test_connection = st.button("Test AI Connection")

if test_connection:
    with st.spinner('Testing AI connection...'):
        try:
            response = requests.post(OLLAMA_URL, json={
                "model": "llama3.2",
                "prompt": "Say hello in one sentence.",
                "stream": False
            }, timeout=10)
            if response.status_code == 200:
                result = response.json()
                st.success("✅ AI connection working!")
                st.info(f"AI says: {result['response']}")
            else:
                st.error(f"❌ Connection failed: {response.status_code}")
        except Exception as e:
            st.error(f"❌ Connection test failed: {str(e)}")

def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")

if analyze and uploaded_file:
    with st.spinner('Analyzing your resume...'):
        try:
            file_content = extract_text_from_file(uploaded_file)
            
            if not file_content.strip():
                st.error("File does not have any content...")
                st.stop()
            
            st.info(f"Extracted {len(file_content)} characters from your resume.")
            
            prompt = f"""Please analyze this resume and provide constructive feedback. 
            Focus on the following aspects:
            1. Content clarity and impact
            2. Skills presentation
            3. Experience descriptions
            4. Specific improvements for {job_role if job_role else 'general job applications'}
            
            Resume content:
            {file_content}
            
            Please provide your analysis in a clear, structured format with specific recommendations."""
            
            # Combine system and user messages for Ollama
            full_prompt = "You are an expert resume reviewer with years of experience in HR and recruitment.\n\n" + prompt
            
            # Call Ollama API
            st.info("Sending to AI for analysis...")
            response = requests.post(OLLAMA_URL, json={
                "model": "llama3.2",
                "prompt": full_prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "num_predict": 1000
                }
            }, timeout=60)
            
            if response.status_code == 200:
                result = response.json()
                st.success("Analysis complete!")
                st.markdown("### 📋 Resume Analysis Results")
                st.markdown(result["response"])
            else:
                st.error(f"Ollama API error: {response.status_code} - {response.text}")
        
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to Ollama. Make sure Ollama is running with 'ollama serve'")
        except requests.exceptions.Timeout:
            st.error("⏱️ Request timed out. The AI model might be loading. Please try again.")
        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")
            st.write("Debug info:", type(e).__name__)