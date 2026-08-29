import os
import re

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


st.set_page_config(
	page_title="AI Student Assistant",
	page_icon="🤖",
	layout="centered",
)


def study_chat(question):
	"""Return a local answer for common beginner study questions."""
	question_lower = question.lower()

	if "machine learning" in question_lower:
		return (
			"### What is Machine Learning?\n\n"
			"Machine learning is a way for computers to learn patterns from examples "
			"and use those patterns to make predictions or decisions.\n\n"
			"**Example:** If a computer sees many pictures labeled `cat` and `dog`, "
			"it can learn patterns that help it identify a new picture."
		)
	if "python function" in question_lower or "python functions" in question_lower:
		return (
			"### What is a Python Function?\n\n"
			"A function is a named, reusable block of code that performs a task. "
			"Functions can receive input, called arguments, and can return a result.\n\n"
			"**Example:** `def greet(name): return \"Hello \" + name`"
		)
	if "artificial intelligence" in question_lower or re.search(r"\bai\b", question_lower):
		return (
			"### What is Artificial Intelligence?\n\n"
			"Artificial intelligence (AI) is the field of making computers perform "
			"tasks that usually need human intelligence, such as understanding language "
			"or recognizing images.\n\n"
			"**Example:** A voice assistant uses AI to understand a spoken question."
		)

	return (
		"### Study Tip\n\n"
		"This offline assistant has prepared examples for **Machine Learning**, "
		"**Python Functions**, and **Artificial Intelligence**. Try asking about one "
		"of those topics."
	)


def online_response(instructions, user_input):
	"""Ask OpenAI for an answer when Online Mode has a configured API key."""
	api_key = os.getenv("OPENAI_API_KEY")
	if not api_key or api_key == "your_api_key_here":
		st.warning("Online Mode needs OPENAI_API_KEY in the .env file. Using Offline Mode instead.")
		return None

	try:
		client = OpenAI(api_key=api_key)
		response = client.chat.completions.create(
			model="gpt-4o-mini",
			messages=[
				{"role": "system", "content": instructions},
				{"role": "user", "content": user_input},
			],
			temperature=0.4,
		)
		return response.choices[0].message.content
	except Exception:
		st.warning("The online service is unavailable. Using Offline Mode instead.")
		return None


def generate_notes(topic):
	"""Create sample notes from a small local topic library."""
	if "python" in topic.lower() and "function" in topic.lower():
		return (
			"## Python Functions\n\n"
			"**Short definition:** A function is a reusable block of Python code that "
			"performs a specific task.\n\n"
			"**Important points:**\n"
			"- Define a function with the `def` keyword.\n"
			"- Use parentheses for parameters and arguments.\n"
			"- Use `return` to send a result back.\n"
			"- Call a function by writing its name followed by parentheses.\n\n"
			"**Simple explanation:** Functions help keep programs organized and prevent "
			"the same code from being repeated.\n\n"
			"**Example:**\n```python\ndef add(first_number, second_number):\n"
			"    return first_number + second_number\n\n"
			"print(add(2, 3))  # 5\n```\n"
			"**Key terms:** function, `def`, parameter, argument, return, call"
		)

	return (
		f"## {topic.title()}\n\n"
		"**Short definition:** This is a classroom topic.\n\n"
		"**Important points:**\n"
		"- Break the topic into small ideas.\n"
		"- Look for definitions, examples, and important vocabulary.\n"
		"- Practice explaining the idea in your own words.\n\n"
		f"**Simple explanation:** Review the main idea of **{topic}** and connect it "
		"to an example from class.\n\n"
		f"**Example:** Write one real-world example of {topic}.\n\n"
		"**Key terms:** definition, example, important points, practice"
	)


def generate_quiz():
	"""Return five fixed questions for the offline classroom assistant."""
	return """## Python and AI Practice Quiz

### 1. Which keyword defines a function in Python?
A. `function`  
B. `def`  
C. `fun`  
D. `define`  

**Correct answer:** B. `def`

### 2. What does a Python function help you do?
A. Reuse a block of code  
B. Turn off the computer  
C. Delete every variable  
D. Draw only pictures  

**Correct answer:** A. Reuse a block of code

### 3. What does AI stand for?
A. Automatic Internet  
B. Applied Information  
C. Artificial Intelligence  
D. Active Instructions  

**Correct answer:** C. Artificial Intelligence

### 4. What does machine learning use to find patterns?
A. Examples or data  
B. A paintbrush  
C. A keyboard shortcut only  
D. A blank screen  

**Correct answer:** A. Examples or data

### 5. Which value is returned by `add(2, 3)` when the function returns `2 + 3`?
A. 2  
B. 3  
C. 5  
D. 23  

**Correct answer:** C. 5
"""


def summarize_text(text):
	"""Select a few informative sentences using basic Python text processing."""
	sentences = [sentence.strip() for sentence in re.split(r"(?<=[.!?])\s+", text.strip()) if sentence.strip()]
	if len(sentences) <= 3:
		return " ".join(sentences)

	stop_words = {"the", "and", "is", "of", "to", "a", "in", "for", "on", "with"}
	scored_sentences = []
	for position, sentence in enumerate(sentences):
		words = re.findall(r"[A-Za-z']+", sentence.lower())
		score = sum(word not in stop_words for word in words)
		scored_sentences.append((score, position, sentence))

	selected = sorted(sorted(scored_sentences, reverse=True)[:3], key=lambda item: item[1])
	return " ".join(sentence for _, _, sentence in selected)


def show_chat(online_mode):
	st.header("💬 Study Chat")
	st.write("Ask a question and get a prepared, student-friendly explanation.")
	if "messages" not in st.session_state:
		st.session_state.messages = []

	for message in st.session_state.messages:
		with st.chat_message(message["role"]):
			st.markdown(message["content"])

	question = st.chat_input("Try: What is Machine Learning?")
	if question:
		st.session_state.messages.append({"role": "user", "content": question})
		if online_mode:
			answer = online_response(
				"You are a friendly study assistant. Explain topics simply for a student and include an example.",
				question,
			)
		else:
			answer = None
		if not answer:
			answer = study_chat(question)
		st.session_state.messages.append({"role": "assistant", "content": answer})
		st.rerun()


def show_notes(online_mode):
	st.header("📝 Generate Notes")
	st.write("Create sample revision notes from a topic.")
	topic = st.text_input("Topic", placeholder="Try: Python Functions")
	if st.button("Generate notes", type="primary"):
		if not topic.strip():
			st.warning("Enter a topic first.")
		else:
			if online_mode:
				notes = online_response(
					"Create beginner-friendly study notes with headings for definition, important points, simple explanation, example, and key terms.",
					topic.strip(),
				)
			else:
				notes = None
			st.markdown(notes or generate_notes(topic.strip()))


def show_quiz(online_mode):
	st.header("❓ Generate Quiz")
	st.write("Practice with five prepared Python and AI questions.")
	topic = st.text_input("Topic", placeholder="Try: Python and AI")
	if st.button("Generate quiz", type="primary"):
		if not topic.strip():
			st.warning("Enter a topic first.")
		else:
			if online_mode:
				quiz = online_response(
					"Create exactly 5 multiple-choice questions about the topic. Include four options labeled A-D, the correct answer, and a short explanation for each.",
					topic.strip(),
				)
			else:
				quiz = None
			st.markdown(quiz or generate_quiz())


def show_summarizer(online_mode):
	st.header("📄 Summarize Text")
	st.write("Choose the most informative sentences from your text.")
	text = st.text_area("Text to summarize", height=220, placeholder="Paste your text here...")
	if st.button("Summarize text", type="primary"):
		if not text.strip():
			st.warning("Paste some text first.")
		else:
			if online_mode:
				summary = online_response(
					"Summarize the text in short, simple language. Keep only the most important ideas.",
					text.strip(),
				)
			else:
				summary = None
			st.markdown("### Short Summary\n\n" + (summary or summarize_text(text)))


st.title("🤖 AI Student Assistant")
st.caption("Your simple study companion")
mode = st.sidebar.radio("Connection mode", ["Offline Mode", "Online Mode"])
online_mode = mode == "Online Mode"
st.sidebar.success(mode)
page = st.sidebar.radio(
	"Choose a tool",
	["💬 Study Chat", "📝 Generate Notes", "❓ Generate Quiz", "📄 Summarize Text"],
)

if page == "💬 Study Chat":
	show_chat(online_mode)
elif page == "📝 Generate Notes":
	show_notes(online_mode)
elif page == "❓ Generate Quiz":
	show_quiz(online_mode)
else:
	show_summarizer(online_mode)
