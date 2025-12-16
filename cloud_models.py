import ollama
response = ollama.chat(model='gpt-oss:120b-cloud', messages=[
  {
    'role': 'user',
    'content': 'Explain AI engineering to me',
  },
])
print(response['message']['content'])