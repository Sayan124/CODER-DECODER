# 🔐 Python Message Coder & Decoder

A **Python-based text encoder and decoder** that securely transforms messages using string manipulation and random character injection.  
This project demonstrates strong fundamentals of **Python logic, string operations, and control flow**, all implemented in a **client-side CLI application**.

---

## ✨ Overview

This tool allows users to:
- **Encode** a message by scrambling each word with random characters
- **Decode** an encoded message back to its original form
- Handle both short and long words intelligently
- Run continuously in a loop for repeated operations

> 🎯 Built for learning, experimentation, and showcasing Python problem-solving skills.

---

## 🚀 Features

- 🔄 Encode & decode text messages
- 🔐 Adds random characters for obfuscation
- 🧠 Smart handling of short vs long words
- 🖥️ Command-line based (CLI)
- ♻️ Runs continuously until manually stopped
- 📜 Clean and beginner-friendly Python code

---

## 🧰 Tech Stack

<p align="left">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Type-CLI%20Tool-orange" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

### Concepts Used
- String slicing & manipulation  
- Random character generation  
- Loops & conditionals  
- Lists and list operations  
- User input handling  

---

## 📦 Project File

coderORdecoder.py

---

## ▶️ How to Run the Program

### Requirements
- Python 3.x installed on your system

### Steps

```bash
git clone https://github.com/Sayan124/CODER-DECODER.git
cd 'CODER-DECODER'
python coderORdecoder.py
```

---

🕹️ How It Works (Logic Explained)

🔒 Encoding Process

For each word in the message:

If the word length is 3 or more:

Remove the first letter

Append it to the end

Add 3 random lowercase letters at the start and end


If the word length is less than 3:

Simply reverse the word



🔓 Decoding Process

For each encoded word:

If the word length is 3 or more:

Remove the first and last 3 random characters

Move the last character back to the front


If the word length is less than 3:

Reverse it back




---

🧪 Example

Input

Enter the Message: hello world
1) code or 2)decode: 1

Encoded Output (example)

abcello hxyz orldw pqr

Decoded Output

hello world

(Random characters vary each time)


---

📚 Learning Outcomes

Practical understanding of string slicing

Better control over loops and conditions

Hands-on experience with encoding logic

Confidence in building CLI utilities in Python



---

🔮 Future Improvements

Option to regenerate random keys per word

GUI version using Tkinter

Save encoded messages to a file

Add encryption strength levels

Exit command instead of infinite loop



---

⚠️ Disclaimer

This project is intended for educational purposes only.
It is not designed for real-world encryption or secure communication.


---

👨‍💻 Author

Sayan Nandi
Student | Aspiring AI & Software Developer


---

⭐ If you find this project useful, consider starring the repository!
