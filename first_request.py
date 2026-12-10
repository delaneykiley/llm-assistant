import anthropic

client = anthropic.Anthropic()
message = client.messages.create(model="claude-haiku-5-5", max_tokens=300,
                                 messages=[{"role": "user", "content": "Say hello and tell me one fun fact about auto parts."}])

print(message.content[0].text)
print(message.usage)