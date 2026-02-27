<h1 align="center">
  📄 PDF Optimizer & Compressor
</h1>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Version"></a>
  <a href="https://streamlit.io/"><img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white" alt="Streamlit"></a>
  <a href="https://pymupdf.readthedocs.io/en/latest/"><img src="https://img.shields.io/badge/PyMuPDF-FFD43B?style=for-the-badge&logo=python&logoColor=darkgreen" alt="PyMuPDF"></a>
  <a href="https://github.com/somentebruno/otimizador-pdf/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"></a>
</p>

<p align="center">
  <strong>A lightning-fast, secure, and purely in-memory PDF compression web application built with Python.</strong>
  <br>
  <i><a href="README-pt.md">Leia a versão em Português (PT-BR) aqui 🇧🇷</a></i>
</p>

<hr>

## 🚀 Features

* **100% In-Memory Processing**: Zero disk I/O. Your files are processed securely in RAM (`io.BytesIO`) and are never saved to the server's hard drive.
* **Aggressive Structural Optimization**: Uses PyMuPDF's advanced `insert_pdf` routing to strip bloated cross-reference (xref) revision histories from PDFs, ensuring mathematically smaller files.
* **Intelligent Image Compression**: Includes a "Aggressive Optimization" toggle that traverses the PDF structure, identifies embedded images, and dynamically applies lossy JPEG downsampling (`quality=40`) without requiring heavy external dependencies like Ghostscript.
* **Safety Net Architecture**: Built-in verification guarantees that the optimized output will *never* be larger than the original file.
* **Beautiful UI**: Powered by Streamlit, offering drag-and-drop capabilities, interactive progressive spinners, and modern metric displays.

## 🛠️ Technology Stack

* **Language:** Python
* **Frontend/Web Engine:** [Streamlit](https://streamlit.io/)
* **Core PDF Processing:** [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/en/latest/)

## ⚙️ How it Works (Under the Hood)

When a user uploads a PDF, the application:
1. Validates the file and ensures it respects the `server.maxUploadSize` limit (default 50MB to prevent OOM attacks).
2. Checks for document encryption/passwords, gracefully ejecting protected files.
3. Transplants the raw pages into a fresh, unbloated PDF structure.
4. If "Aggressive Mode" is checked, it locates all internal images (`Pixmap`), compresses them, and rewrites the image streams.
5. Saves the final binary buffer applying `garbage=4` (removing unused objects), `deflate=True` (stream compression), and `clean=True` (sanitization).

---

## 💻 Getting Started

### Prerequisites

You need **Python 3.11 or higher** installed on your machine.

### Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/somentebruno/otimizador-pdf.git
   cd otimizador-pdf
   ```

2. **Create a virtual environment (Recommended):**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   
   # Linux/macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Execute the following command at the root of the project:

```bash
streamlit run app.py
```

The application will automatically open in your default browser at `http://localhost:8501`.

## 🧪 How to Test

1. Start the server using the instructions above.
2. Drag and drop any `.pdf` file into the upload zone.
3. Observe the "Original Size" metric.
4. Click **Optimize PDF** (Standard Lossless).
5. If the PDF size does not reduce significantly (this happens if the PDF is heavily composed of uncompressed images rather than text), toggle the **🔥 Aggressive Optimization** checkbox and optimize again.
6. Check the final percentage reduction metrics and download the `otimizado_` prefixed file.

## 🔒 Security & Privacy

Privacy by design: Since no files are written to the host OS filesystem (`open()`, `write()`), any uploaded data is transient and completely destroyed when the python garbage collector clears the session buffer.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
