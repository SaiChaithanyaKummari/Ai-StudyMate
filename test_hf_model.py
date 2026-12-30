
from smolagents import InferenceClientModel

print("Connecting to Hugging Face model...")

model = InferenceClientModel(
    model_id="openai/gpt-oss-20b",
    provider="groq",
    max_tokens=150,
)

response = model.generate([
    {
        "role": "user",
        "content": "Explain supervised learning in simple words in 3 sentences."
    }
])

print("\nModel response:\n")
print(response.content)
