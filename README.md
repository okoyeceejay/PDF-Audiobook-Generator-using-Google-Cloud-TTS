# 📚 PDF to Audiobook Converter

A Python script that converts text from PDF files into speech, creating audiobooks. This project combines file handling, text extraction, and text-to-speech technology to provide a simple way to turn documents into audio.

---

## 🚀 Features

- Extracts text from PDF files
- Converts extracted text to speech
- Supports multiple PDF files
- Saves audio as MP3
- Lightweight and easy to use

---

## 🛠 Technologies Used

- **Python**  
- `PyPDF2` – for extracting text from PDFs  
- `gTTS` (Google Text-to-Speech) – for converting text to audio  
- `os` – for file handling  
- `playsound` (optional) – for playing audio directly  

---

## 📂 Project Structure
pdf-audiobook-converter/
│
├── main.py # Main script to run the converter
├── requirements.txt # Required Python libraries
├── sample.pdf # Example PDF file
└── README.md # Project documentation

---

## ⚙️ How It Works

1. The user selects a PDF file.  
2. The script extracts all readable text from the PDF.  
3. The text is converted into an audio file (MP3) using Google Text-to-Speech.  
4. The user can listen to the audiobook immediately or save it for later.

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/yourusername/pdf-audiobook-converter.git
```

2. Install dependencies


```
pip install -r requirements.txt
```

3. Run the script
   ```
   pythin app.py
   ```
4. Input the PDF filename when prompted.

5. Your audiobook will be saved as output.mp3 (or a chosen filename).


📚 What I Learned

  Handling PDF files with Python
  
  Extracting and processing text data
  
  Integrating third-party APIs (gTTS) for text-to-speech
  
  Automating a real-world task with Python


📌 Future Improvements

  Add support for multiple languages
  
  Handle scanned PDFs using OCR (Tesseract)
  
  Add GUI for easier interaction
  
  Allow chapter-wise splitting of audiobooks

  Add OCR support for scanned PDFs

  Support multiple languages

  Add GUI for easier usage

  Split audiobooks into chapters


👨‍💻 Author

Python developer building real-world projects while completing the 100 Days of Code Python Bootcamp. Passionate about automation, AI, and data-driven solutions.
Github: github.com/ChidiogoOkoye
Linkedin: www.linkedin.com/in/chidiogo-okoye-ab03081a3
