sentences = [
    "Models predict tokens.",
    "Tokens are the units a language model reads, and they are not the same as words.",
    "Python is readable.",
    "A context window holds the instructions, the history, and the documents together.",
    "Chunks need context.",
    "Retrieval finds the passages most relevant to a question before the model answers.",
    "Evals catch regressions.",
    "An agent decides its next step by looking at the result of the previous one.",
    "Keep prompts short.",
    "Always keep API keys in environment variables and never commit them to git.",
]


for s in sentences: 
  if(len(s) > 50):
     print(s)
  else:
    print("\n")



   