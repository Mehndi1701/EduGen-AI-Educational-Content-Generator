import gradio as gr
from content_generator import generate_content

def generate(topic, level):
    if topic.strip() == "":
        return "Please enter a topic.", "", ""

    notes, mcqs, questions = generate_content(topic, level)
    return notes, mcqs, questions

with gr.Blocks(title="EduGen - AI Educational Content Generator") as demo:

    gr.Markdown(
        """
       # 📚 EduGen - AI Educational Content Generator

### Generate Smart Study Material using Artificial Intelligence

#### Features
✅ Study Notes
✅ Learning Objectives
✅ Key Concepts
✅ MCQs
✅ Short Answer Questions
✅ Key Takeaways
        """
    )

    topic = gr.Textbox(
        label="Enter Topic",
        placeholder="Example: Artificial Intelligence"
    )

    level = gr.Dropdown(
        ["Beginner", "Intermediate", "Advanced"],
        value="Beginner",
        label="Difficulty Level"
    )

    generate_btn = gr.Button("Generate Content")

    notes = gr.Textbox(
        label="Study Notes",
        lines=18
    )

    mcqs = gr.Textbox(
        label="MCQs",
        lines=15
    )

    questions = gr.Textbox(
        label="Short Answer Questions",
        lines=8
    )

    generate_btn.click(
        fn=generate,
        inputs=[topic, level],
        outputs=[notes, mcqs, questions]
    )

demo.launch()
