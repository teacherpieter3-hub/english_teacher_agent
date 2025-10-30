import os, json
from datetime import datetime

def load_template(file_name):
    with open(file_name, "r", encoding="utf-8") as f:
        return f.read()

def save_file(file_name, content):
    os.makedirs("output", exist_ok=True)
    path = os.path.join("output", file_name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ Created: {path}")

def generate_lesson(lesson_title):
    html_template = load_template("lesson_template.html")
    xml_template = load_template("quiz_template.xml")

    vocab = ["Hello", "Good morning", "How are you?", "Nice to meet you"]
    dialogue = [
        ("A", "Hi! I’m Linh. What’s your name?"),
        ("B", "Hello! My name’s Phong. Nice to meet you."),
        ("A", "Nice to meet you too! Where are you from?"),
        ("B", "I’m from Vietnam. And you?"),
        ("A", "I’m from Thailand.")
    ]

    html_output = html_template.format(
        title=lesson_title,
        vocab_list="<br>".join(vocab),
        dialogue="\n".join([f"<p><b>{a}:</b> {b}</p>" for a,b in dialogue])
    )
    xml_output = xml_template.format(title=lesson_title)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    save_file(f"{lesson_title.replace(' ', '_')}.html", html_output)
    save_file(f"{lesson_title.replace(' ', '_')}_quiz.xml", xml_output)

    print(f"\n🎓 Lesson '{lesson_title}' generated successfully!\n")

if __name__ == "__main__":
    lesson_title = input("Enter lesson title: ") or "Lesson 1 - Introducing Yourself"
    generate_lesson(lesson_title)
