# <!-- 
# # Exercise 3: Basic Chat Model Interaction

# **Objective**: Build conversational interactions using chat models

# **Concepts**: Chat models, Message formatting, System prompts, Conversation flow

# ### Instructions

# 1. Load a Google chat model from your config
# 2. Create a message structure with system and user roles
# 3. Use the chat model to respond to questions
# 4. Experiment with different system prompts to change AI behavior -->

### Starter Code


from config import load_google_chat_model

# Load chat model
chat_model = load_google_chat_model()

# Create messages array with system and user messages
messages = [
    ("system", "You are a helpful assistant specialized in generative AI."),
    ("user", "How can I fine-tune a language model?")
]

# Get response using invoke()
response = chat_model.invoke(messages)
print(response)

# Test different system prompts
messages[0] = ("system", "You are a strict instructor focused on best practices.")
response = chat_model.invoke(messages)
print(response)

### Expected Message Format


messages = [
    ("system", "You are a helpful assistant specialized in..."),
    ("user", "Your question here")
]

