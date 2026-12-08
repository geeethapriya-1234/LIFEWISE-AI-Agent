
import re

KEYWORDS = {
    "add": ["add", "plus", "sum"],
    "subtract": ["subtract", "minus"],
    "multiply": ["multiply", "times"],
    "divide": ["divide", "divided"],
}


def parse_request(message):
    message = message.lower()

    numbers = re.findall(r"-?\d+(?:\.\d+)?", message)

    if len(numbers) != 2:
        return None

    for tool, words in KEYWORDS.items():
        if any(word in message for word in words):
            return tool, float(numbers[0]), float(numbers[1])

    return None


if __name__ == "__main__":
    examples = [
        "What is 30 plus 60?",
        "Multiply 87 by 96",
        "Divide 100 by 4",
        "Subtract 10 from 5",
    ]

    for example in examples:
        print(example, "->", parse_request(example))
