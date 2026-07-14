# 💻 AI Code Comment Generator

AI Code Comment Generator is a web application built using **Python**, **Streamlit**, and the **OpenAI API** that automatically generates meaningful comments and documentation for source code.

The application analyzes code written in multiple programming languages and adds clear inline comments and function documentation without modifying the original logic. It helps developers improve code readability, maintainability, and documentation quality.

This tool is useful for software developers, students, code reviewers, and technical teams.

---

# 🚀 Features

* AI-powered code commenting
* Supports multiple programming languages
* Generates inline comments
* Adds function documentation
* Preserves original code logic
* Clean and responsive Streamlit interface
* Beginner-friendly and easy to use

---

# 📂 Project Structure

```text id="g8r2pj"
ai-code-comment-generator/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── src/
│   ├── generator.py
│   └── prompts.py
│
└── screenshots/
    └── demo.png
```

---

# 🛠️ Tech Stack

* Python
* Streamlit
* OpenAI API
* python-dotenv

---

# 📋 Prerequisites

Before running the application, ensure you have:

* Python 3.9 or later
* OpenAI API Key
* Git (optional)

---

# ⚙️ Installation

## Clone the Repository

```bash id="a2m6qr"
git clone https://github.com/summykumari567/ai-code-comment-generator.git

cd ai-code-comment-generator
```

## Create a Virtual Environment

### Windows

```bash id="b9v7nx"
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash id="w3r8pk"
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash id="r5q1yt"
pip install -r requirements.txt
```

---

# 🔑 Configure API Key

Create a `.env` file in the project root directory.

```env id="m6p4zw"
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Application

```bash id="x1t8ls"
streamlit run app.py
```

Open your browser:

```text id="y7k9ad"
http://localhost:8501
```

---

# 💻 How to Use

1. Select the programming language.
2. Paste your source code into the editor.
3. Click **Generate Comments**.
4. Review the AI-generated commented code.
5. Copy the updated code into your project if desired.

---

# 📌 Example Input

```python id="e2r5mn"
def add(a, b):
    return a + b
```

---

# 📌 Example Output

```python id="u9v4kc"
# Function to add two numbers
def add(a, b):
    # Return the sum of the two input values
    return a + b
```

---

# 📸 Screenshot

Save your application screenshot inside:

```text id="h8m2wr"
screenshots/demo.png
```

Display it using:

```markdown id="k4x7nb"
![Application Screenshot](screenshots/demo.png)
```

---

# 🔮 Future Enhancements

* Support more programming languages
* Generate complete documentation
* Export commented code
* Code quality suggestions
* Complexity analysis
* Integration with GitHub repositories
* One-click copy functionality

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

# 👩‍💻 Author

**Summy Kumari**

GitHub: https://github.com/summykumari567

---

# 📄 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub. Your support helps improve future AI projects.
