# **Prerequisites: Python and Software Basics**

**Before Day 1, reach these skills.** The 100-day track assumes you can write small Python programs, call an API, and use Git. You don't need to be an expert. You need to be comfortable enough that the AI concepts aren't blocked by syntax or setup problems.

**Time:** about 2–3 weeks part-time (1–2 hours a day).

-----

## **Part A: Python Basics (Week 1)**

Learn these in order. Each topic should include a few small exercises, not just reading.

**1. Setup**

  - Install Python 3.11 or newer, and VS Code.
  - Open a terminal and run python --version.
  - Create a project folder and run a script from the terminal.
  - *Exercise:* Print "Hello, AI engineer" from a file you ran yourself.

**2. Variables, types and input**

  - Numbers, strings, booleans, None.
  - Getting input from the user with input(), and converting types with int() and float().
  - f-strings: f"Tokens used: {count}".
  - *Exercise:* Ask for a sentence and print its word count and character count.

**3. Conditionals and loops**

  - if, elif, else.
  - for loops over lists, and while loops.
  - range().
  - *Exercise:* Loop over a list of 10 sentences and print only those longer than 50 characters.

**4. Lists, dictionaries and tuples**

  - Creating, reading, and changing lists.
  - Dictionaries as key-value stores: user = {"name": "Asha", "plan": "pro"}.
  - Looping over dictionaries with .items().
  - *Exercise:* Store 5 messages in a list of dictionaries with role and content fields, then print them.

**5. Functions**

  - Defining functions with parameters and return values.
  - Default arguments and keyword arguments.
  - *Exercise:* Write estimate_cost(input_tokens, output_tokens, price_in, price_out) and test it with three inputs.

**6. Files and error handling**

  - Reading and writing text files with open() and with.
  - Reading and writing JSON with the json module.
  - try / except for errors such as missing files or bad input.
  - *Exercise:* Save a dictionary to data.json, load it back, and handle the case where the file is missing.

**7. Modules and packages**

  - Importing standard library modules: os, json, time.
  - Installing third-party packages with pip.
  - Creating and activating a virtual environment (python -m venv .venv).
  - *Exercise:* Create a venv, install requests, and confirm it imports.

**Checkpoint:** Write a script that reads a list of questions from a JSON file, prints each question, and saves the answers to a new file. If you can do this without help, you're ready for Part B.

-----

## **Part B: Working with APIs (Week 2)**

**1. HTTP basics**

  - Request methods (GET, POST), headers, bodies, and status codes (200, 401, 429, 500).
  - Reading a JSON response into a Python dictionary.
  - *Exercise:* Call a public API such as https://api.github.com with requests and print a field from the response.

**2. Authentication and secrets**

  - Sending an API key in a header.
  - Storing keys in environment variables, not in code. Use a .env file and add it to .gitignore.
  - *Exercise:* Read a key from an environment variable and confirm the program fails clearly when it's missing.

**3. Calling an LLM API**

  - Create an account with one model provider and generate an API key. Set a monthly spending limit.
  - Send a chat request with a system message and a user message. Read the text and the token usage from the response.
  - *Exercise:* Send the same question three times and print the response text, input tokens, and output tokens for each.

**4. Handling errors**

  - Recognize 401 (bad key), 429 (rate limit), and 500 (server error).
  - Add a retry loop with a maximum attempt count and a short wait between tries.
  - *Exercise:* Deliberately use a wrong key, and confirm your program reports the error clearly without crashing.

**Checkpoint:** Write a command-line tool that takes a question, calls an LLM API, prints the answer, and appends the question, answer, and token count to a log file.

-----

## **Part C: Git and the Terminal (Week 2, alongside Part B)**

**1. Terminal basics**

  - Navigate with cd, ls (or dir on Windows), pwd, and mkdir.
  - Create, move, and delete files from the terminal.

**2. Git**

  - git init, git status, git add, git commit -m "...".
  - Viewing history with git log, and undoing changes with git restore.
  - Branches: git branch, git checkout -b, git merge.
  - Pushing to GitHub: create a repository, then git remote add and git push.
  - *Exercise:* Make three commits to a project, push it to GitHub, and view the history on the website.

**3. Good habits**

  - Write a README.md for every project.
  - Put dependencies in requirements.txt: pip freeze > requirements.txt.
  - Never commit secrets, and check git status before every commit.

**Checkpoint:** A GitHub repository with your Part B tool, a README, a .gitignore, and at least three meaningful commits.

-----

## **What You Don't Need Yet**

  - Advanced Python (decorators, metaclasses, complex generators). Learn these only when a project needs them.
  - Machine learning math or model training. The track starts from using models, not building them.
  - Docker, cloud platforms, or Kubernetes. These appear in Module 6 and Level 10.
  - Frontend development. Module 6 has a simple chat page, and you can keep it minimal.

-----

## **Optional: Level 0 of the Full Roadmap**

If you find Part A or B difficult, the full roadmap's Level 0 covers software engineering fundamentals in more depth (22 sessions across 8 modules). I haven't read its unit details yet. I can fetch them if you want a more detailed beginner path.

-----

## **Readiness Check**

Before starting Day 1, you should be able to:

  - [ ] Write a Python script with functions, loops, dictionaries, and file I/O
  - [ ] Create and activate a virtual environment and install packages
  - [ ] Call an HTTP API, read JSON, and handle errors
  - [ ] Store an API key safely in an environment variable
  - [ ] Commit and push a project to GitHub

If you can check all five, you can start Module 1.
