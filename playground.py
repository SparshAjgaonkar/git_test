from google import genai

client = genai.Client()

INPUT_FILE = "prompts.txt"
OUTPUT_FILE = "output.txt"

def read_prompts(file_path: str) -> list[str]:
    """Read prompts from a text file (one prompt per line)."""
    with open(file_path, "r", encoding="utf-8") as file:
        prompts = [line.strip() for line in file if line.strip()]
    return prompts

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=read_prompts(INPUT_FILE),
)

# print(response.text)
data = response.model_dump_json()

def save_responses(responses, file_path: str):
    """Save all responses to a JSON file."""
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(responses)

save_responses(data, OUTPUT_FILE)
# pprint(data)