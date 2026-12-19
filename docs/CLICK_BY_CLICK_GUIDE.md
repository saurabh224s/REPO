# PaperLens — Click-by-Click Setup and Usage Guide

This guide assumes you are new to Python. Follow the steps in order.

## Part A — Install the tools

### 1. Install Python

1. Open https://www.python.org/downloads/.
2. Download Python 3.10 or newer for your operating system.
3. On Windows, run the installer and tick **Add Python to PATH** before selecting Install.
4. On macOS, open the downloaded installer and follow the prompts.
5. On Linux, use your distribution's package manager if Python 3.10+ is not already installed.
6. Open a terminal (Windows: PowerShell; macOS: Terminal; Linux: Terminal).
7. Type `python --version` and press Enter. If that command is not found, try `python3 --version` (on Windows, you may use `py --version`).

### 2. Download the project

1. Open https://github.com/saurabh224s/REPO.
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Open your Downloads folder.
5. Extract the ZIP file.
6. Open the extracted `REPO` folder.

Alternative for Git users:

```bash
git clone https://github.com/saurabh224s/REPO.git
cd REPO
```

### 3. Open a terminal in the project folder

- **Windows:** Open the project folder in File Explorer, click the address bar, type `powershell`, and press Enter.
- **macOS:** In Finder, right-click the project folder and choose **New Terminal at Folder** if available, or open Terminal and use `cd` followed by the folder path.
- **Linux:** Open the folder in your file manager and choose **Open in Terminal**, if available.

Confirm you are in the folder containing `app.py`.

## Part B — Create an isolated Python environment

Run the command for your operating system.

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in that terminal and retry:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

When active, the terminal prompt usually starts with `.venv`.

## Part C — Install dependencies

1. Keep the terminal open in the project folder.
2. Run:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3. Wait for installation to finish.
4. If `python` is not recognized, use `python3` in its place.

## Part D — Start PaperLens

1. In the same terminal, run:

```bash
streamlit run app.py
```

2. Wait for Streamlit to start.
3. It normally opens a browser automatically.
4. If it does not, copy the **Local URL** printed in the terminal (usually http://localhost:8501) into Chrome, Edge, Firefox, or Safari.
5. Keep the terminal running while you use the app. To stop it, click the terminal and press Ctrl+C.

## Part E — Ask questions about a research paper

1. Open PaperLens in your browser.
2. In the upload area, click **Browse files**.
3. Select one or more PDF, TXT, or Markdown research documents.
4. Wait for the filenames to appear.
5. Click **Index documents**.
6. Wait until the app reports how many passages it indexed.
7. Type a question in the question box, such as "What problem does this paper try to solve?"
8. Click **Find evidence / answer**.
9. Read the answer.
10. Expand **Evidence used** to inspect the passages, similarity scores, filenames, and page numbers.
11. Open the original paper and verify the cited passage before using the answer in an assignment or report.

## Part F — Optional generated-answer mode

The app works without an API key. To use a hosted OpenAI-compatible model:

1. In the project folder, make a copy of `.env.example` named `.env`.
2. Open `.env` in a text editor.
3. Add your API key and model name.
4. Save the file.
5. Install the optional client: `pip install openai python-dotenv`.
6. Stop the running app with Ctrl+C.
7. Start it again with `streamlit run app.py`.
8. The app will use the configured endpoint for answer generation.

Never paste an API key into a public GitHub file, screenshot, or chat. Never commit `.env`. If a key is accidentally exposed, revoke it with the provider.

Example configuration:

```env
OPENAI_API_KEY=replace_with_your_key
OPENAI_MODEL=gpt-4o-mini
OPENAI_BASE_URL=https://api.openai.com/v1
```

A compatible provider may use a different base URL and model name. API access may incur charges according to that provider's pricing.

## Part G — Try these test questions

Use a paper with text (not only scanned images) and try:

- What problem is this paper trying to solve?
- What is the proposed method?
- What are the main steps in the method?
- What baselines or prior methods are discussed?
- What limitations do the authors mention?

A good result should show relevant passages and source labels. If the evidence is irrelevant, try a more specific question or upload the relevant paper.

## Troubleshooting

| Problem | What to do |
|---|---|
| `python` command not found | Try `python3` or `py`; reinstall Python and enable PATH on Windows |
| `pip` command not found | Run `python -m pip install -r requirements.txt` |
| Streamlit command not found | Activate `.venv` and reinstall requirements |
| PDF has zero text | It may be scanned; use a text-based PDF or OCR it first |
| No useful passages found | Ask a question using terms from the paper; check that indexing completed |
| Port 8501 is busy | Run `streamlit run app.py --server.port 8502` |
| Optional LLM not activating | Check `.env` spelling, restart Streamlit, and install optional packages |
| API error | Verify provider endpoint, model name, key permissions, and account billing |

## What happens when you click the buttons?

- **Index documents:** extracts text, creates overlapping chunks, and builds the TF-IDF search index in memory.
- **Find evidence / answer:** searches the chunks, ranks them by cosine similarity, and shows the best evidence. It then uses extractive mode or the optional LLM.
- **Evidence used:** reveals the exact passages supplied to the answer step, so you can inspect the sources.

## Privacy and safety

The core document parsing and TF-IDF retrieval run locally on your computer. If you enable the optional LLM, retrieved passages and your question are sent to the configured model provider. Do not upload confidential documents unless you are permitted to do so and understand the provider's data terms.
