# 🚀 Quick Start Guide

## Setup (5 minutes)

1. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up your OpenAI API key**
   - Copy `env.example.txt` to `.env`
   - Add your API key: `OPENAI_API_KEY=sk-your-key-here`
   - Get your key at: https://platform.openai.com/api-keys

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will open automatically at `http://localhost:8501`

## Using the App

### Step 1: Upload Documents
1. Go to "Upload Documents" tab
2. Click "Choose PDF files"
3. Select one or more PDFs
4. Click "Process Documents"
5. Wait for processing (may take a minute)

### Step 2: Ask Questions
1. Navigate to "Chat with Assistant" tab
2. Type your question in the chat box
3. Press Enter or click send
4. Get instant, context-aware answers!

## Example Use Cases

### Study for Exams
- "Summarize the key concepts from chapter 3"
- "Explain the difference between X and Y"
- "What are the important formulas?"

### Research Papers
- "What was the main hypothesis of this study?"
- "Explain the methodology used"
- "What were the conclusions?"

### Technical Docs
- "How do I implement feature X?"
- "What are the requirements for Y?"
- "List all the API endpoints"

## Tips

✅ **Good Edge Cases:**
- Multiple documents provide richer context
- Specific questions get better answers
- Processing may take 30-60 seconds for large PDFs

❌ **Avoid:**
- Asking before uploading documents
- Very vague questions
- Questions unrelated to your documents

## Troubleshooting

**Problem:** "Please upload and process documents first"
- **Solution:** Go to Upload Documents tab and process files

**Problem:** API Key error
- **Solution:** Check your .env file has the correct key

**Problem:** Slow processing
- **Solution:** This is normal for large PDFs. Be patient!

**Problem:** Import errors
- **Solution:** Run `pip install -r requirements.txt` again

## Need Help?

Check the main README.md for detailed documentation.

---

Happy Studying! 📚

