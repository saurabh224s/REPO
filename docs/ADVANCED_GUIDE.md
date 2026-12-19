# Advanced PaperLens — Click-by-Click Guide

## 1. Start the basic application

Follow the Python installation, repository download, and virtual-environment steps in the original [setup guide](CLICK_BY_CLICK_GUIDE.md).

In the project terminal, run:

```bash
pip install -r requirements.txt
```

## 2. Enable semantic search

1. Keep the terminal open in the repository folder.
2. Activate the virtual environment.
3. Run `pip install -r requirements.txt`.
4. Wait for installation to finish. PyTorch and transformer dependencies may take time and disk space.
5. Run `streamlit run app.py`.
6. Open the local Streamlit address in your browser.
7. Upload a text-based research PDF, TXT, or Markdown file.
8. Click **Index / replace documents**.
9. In the left sidebar, open **Search method**.
10. Select **Semantic only** or **Hybrid (recommended)**.
11. On the first search, allow the embedding model to download. An internet connection is needed for this first download.
12. Ask a question using different wording from the paper and click **Find evidence and answer**.
13. Expand each result under **Evidence used** and check the source passage.

If model loading fails, PaperLens falls back to TF-IDF. Check the terminal for package or network errors.

## 3. Generate paper summaries

1. Upload one or more research papers.
2. Click **Index / replace documents**.
3. Open the **Paper summaries** tab.
4. Click **Summarize uploaded papers**.
5. Read the Problem, Main idea, How it works, Key findings, Limitations, and takeaways sections when hosted model mode is configured.
6. Without an API key, the app displays a local extractive summary. It selects representative sentences and is not equivalent to an AI-written interpretation.

## 4. Enable hosted AI summaries and answers (optional)

1. Copy `.env.example` to a file named `.env`.
2. Open `.env` in a text editor.
3. Set `OPENAI_API_KEY`, `OPENAI_MODEL`, and, if needed, `OPENAI_BASE_URL`. The OpenAI Python client is installed with the main requirements.
4. Save the file.
5. Restart Streamlit.
6. Upload a paper and use **Paper summaries** or **Find evidence and answer**.

Do not put API keys in GitHub, screenshots, or this chat. If a key is exposed, revoke it with the provider. Hosted mode sends the relevant document text or retrieved passages to the configured provider.

## 5. Run tests

1. Open a terminal in the repository folder.
2. Activate the virtual environment.
3. Run `pip install -r requirements-dev.txt`.
4. Run `pytest -q`.
5. Run `python -m compileall -q app.py paperlens tests`.
6. Confirm pytest reports passing tests and compileall reports no syntax errors.

GitHub Actions repeats these checks on pushes and pull requests.

## 6. Try the research experiments

- **Keyword baseline:** select Keyword / TF-IDF only and ask a question using terms from the paper.
- **Semantic search:** select Semantic only and paraphrase the question.
- **Hybrid search:** select Hybrid (recommended) and compare the returned evidence.
- **Evidence audit:** inspect whether the passage actually supports the answer; do not treat similarity as factual confidence.

Record questions, relevant passage IDs, top-k results, and scores in a spreadsheet if comparing methods scientifically.

## 7. Prepare an online demo (not yet deployed)

1. Open Streamlit Community Cloud in your browser.
2. Sign in and choose **New app**.
3. Select GitHub repository `saurabh224s/REPO`.
4. Select branch `main` and main file `app.py`.
5. Keep optional API secrets blank for the no-key demo, or configure them using the platform's secrets interface.
6. Review the app's public/private visibility options.
7. Deploy only after the repository owner approves public hosting.
8. Test with public sample papers, not private or confidential documents.

Hosting authorization is intentionally not assumed. No live app URL exists until an authorized deployment succeeds.
