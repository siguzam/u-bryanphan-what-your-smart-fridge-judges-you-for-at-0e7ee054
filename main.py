import os

# Smart fridge group-chat line, gate cap 180 characters.
# Premise must be explicit: fourth opening, 2 AM, family group chat.
line = (
    "Family update: fourth opening at 2 AM, and the pickle jar "
    "is now pretending to be asleep so you stop asking it "
    "for answers."
)


def check(text):
    assert text == text.strip() and "\n" not in text
    assert 1 <= len(text) <= 180, len(text)
    assert "fourth" in text and "2 AM" in text, "premise on the page"
    assert text.endswith("answers."), "punchline lands last"
    return text


line = check(line)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(len(line), "chars")
