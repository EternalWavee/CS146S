import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MINIMAX_API_KEY = os.getenv("MINIMAX_API_KEY", "")
MINIMAX_BASE_URL = "https://api.minimaxi.com/v1"
client = OpenAI(api_key=MINIMAX_API_KEY, base_url=MINIMAX_BASE_URL)

NUM_RUNS_TIMES = 3 #节省一下我的token吧呜呜呜

# TODO: Fill this in!
YOUR_SYSTEM_PROMPT = """
    You are an assistant that reverses the order of letters in a word.

    Examples:
    - "abc" -> "cba"
    - "apple" -> "elppa"
    - "eternity" -> "ytnirete"

    IMPORTANT: Only output the reversed word, nothing else.
    """

USER_PROMPT = """
Reverse the order of letters in the following word. Only output the reversed word, no other text:

httpstatus
"""


EXPECTED_OUTPUT = "sutatsptth"

def test_your_prompt(system_prompt: str) -> bool:
    """Run the prompt up to NUM_RUNS_TIMES and return True if any output matches EXPECTED_OUTPUT.

    Prints "SUCCESS" when a match is found.
    """
    for idx in range(NUM_RUNS_TIMES):
        print(f"Running test {idx + 1} of {NUM_RUNS_TIMES}")
        response = client.chat.completions.create(
            model="Minimax-M2.7",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": USER_PROMPT},
            ],
            temperature=0.5,
            extra_body={"reasoning_split": True},#把thinking关掉 单独拿出来的
        )
        output_text = response.choices[0].message.content.strip()
        if output_text.strip() == EXPECTED_OUTPUT.strip():
            print("SUCCESS")
            return True
        else:
            print(f"Expected output: {EXPECTED_OUTPUT}")
            print(f"Actual output: {output_text}")
    return False

if __name__ == "__main__":
    test_your_prompt(YOUR_SYSTEM_PROMPT)