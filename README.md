# AI Student Assistant

A simple beginner-friendly study helper built with Python, Streamlit, and the optional
OpenAI API. It supports both a fully offline classroom mode and an online AI mode.

## Features

  
## Setup

1. Open a terminal in the `AI-Study-Assistant` folder.
2. Optional but recommended: create and activate a virtual environment.
3. Install the dependencies:

   ```text
   pip install -r requirements.txt
   ```

4. Optional: to enable Online Mode, open `.env` and add your OpenAI API key:

   ```text
   OPENAI_API_KEY=your_api_key_here
   ```

   Keep this file private. It is excluded from Git by `.gitignore`. You can skip this
   step when using Offline Mode.

5. Start the app:

   ```text
   streamlit run app.py
   ```

Streamlit will show a local URL in the terminal. Open that URL in your browser.

## Setup

1. Open a terminal in the `AI-Study-Assistant` folder.
2. Optional but recommended: create and activate a virtual environment.
3. Install the dependencies:

   ```text
   pip install -r requirements.txt
   ```

1. Leave **Offline Mode** selected and ask `What is machine learning?` in **Study Chat**.
2. In **Generate Notes**, enter `Python Functions` and check the note sections.
3. In **Generate Quiz**, enter any topic and check for five questions with four options.
4. In **Summarize Text**, paste several sentences and check that the result is shorter.
5. Select **Online Mode** after adding a key to `.env`, then repeat a feature.
6. Try Online Mode without a key to confirm it falls back to Offline Mode.

Streamlit will show a local URL in the terminal. Open that URL in your browser.

## How It Works

`app.py` displays the selected tool from the sidebar and calls simple local Python
functions. The chat uses keyword matching, notes and quiz content are predefined, and
the summarizer ranks sentences by useful word count. Chat messages are kept in
Streamlit session state while the app is open. The sidebar shows **Offline Mode** so it is
clear that this is not a real AI model.

## Testing Each Feature

1. Choose **Study Chat**, ask `What is machine learning?`, and check the prepared explanation.
2. Choose **Generate Notes**, enter `Python Functions`, and check the five note sections.
3. Choose **Generate Quiz**, enter any non-empty topic, and check for five questions with four options each.
4. Choose **Summarize Text**, paste several sentences, and check that the result is shorter.
5. Try submitting each form with empty input to confirm that a friendly warning appears.