# AI Study Guide Generator

## Description

An AI-powered study guide generator using Google ADK, LiteLLM, and Ollama. The project uses local AI models to generate explanations, practice questions, and review study materials.

## Requirements

- Python 3.13
- Ollama
- Google ADK
- LiteLLM
- Python Dotenv

## Installation

Install the project dependencies locally:

```bash
pip install -r requirements.txt --target ./python_modules
```

Set the Python module path in Windows PowerShell:

```powershell
$env:PYTHONPATH = "$PWD\python_modules"
```

## Ollama Setup

Download the local AI model:

```bash
ollama pull llama3.1:latest
```

Run and test the model:

```bash
ollama run llama3.1:latest
```

## Environment Variables

Create a `.env` file based on `.env.example`:

```env
OLLAMA_API_BASE=http://localhost:11434
MODEL_NAME=ollama_chat/llama3.1:latest
```

## Project Structure

```text
.
├── agents/
├── tools/
├── output/
├── data/
├── python_modules/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Technologies

- Python
- Google Agent Development Kit (ADK)
- LiteLLM
- Ollama
- Llama 3.1


# Task 2 resault:
 python .\main.py
Enter a topic: for loop
**For Loop**
================

A `for` loop is a type of loop that allows us to repeat a set of instructions for a specified number of times.

**Key Concepts**
----------------

* Initialization: sets the starting value of the loop counter
* Condition: specifies when the loop should stop
* Increment: increases the loop counter by a certain amount

**Example**
-----------

Here is a simple example of a `for` loop in Python:
```python
fruits = ['apple', 'banana', 'cherry']
for i in range(len(fruits)):
    print(fruits[i])
```
This loop will print out each fruit in the list. Here's how it works:

1. `for i in range(len(fruits))`: initializes the loop counter `i` to 0, and continues until `i` is equal to the length of the `fruits` list.
2. `print(fruits[i])`: prints out the current fruit in the list, which is accessed using the loop counter `i`.

Note: This is a very basic example, and in real-world programming, you would use more complex logic inside the loop. But this should give you an idea of how a `for` loop works!


------------------------------------------

 python .\main.py
Enter a topic: if else in programming languages
**What is If-Else?**
=====================

If-else is a fundamental concept in programming that allows your code to make decisions based on conditions. It's like a fork in the road, where your code takes one path if the condition is true, and another if it's false.

**Key Concepts:**
-----------------

* **Condition**: a statement that is either true or false
* **If**: a block of code that is executed if the condition is true
* **Else**: a block of code that is executed if the condition is false

**Example:**
```python
x = 5
if x > 10:
    print("x is greater than 10")
else:
    print("x is less than or equal to 10")
```
In this example, the condition `x > 10` is false, so the code prints "x is less than or equal to 10". Try changing the value of `x` to see what happens!