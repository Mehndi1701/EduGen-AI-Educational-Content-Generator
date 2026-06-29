import random

def generate_content(topic, level):
    notes = f"""
📘 TOPIC: {topic}

Difficulty: {level}

Introduction
{topic} is an important subject that helps learners understand its concepts and real-world applications.

Learning Objectives
• Understand the basic concepts of {topic}
• Learn important terminology
• Explore practical applications
• Develop analytical thinking

Detailed Notes
{topic} involves principles, techniques, and practical implementations.
Students should understand the fundamentals before moving to advanced concepts.
Learning {topic} improves problem-solving skills and technical knowledge.

Real World Applications
• Education
• Healthcare
• Business
• Robotics
• Artificial Intelligence
• Research

Summary
This topic provides essential knowledge that forms the foundation for further learning.

Key Takeaways
✔ Understand the concept
✔ Learn applications
✔ Practice regularly
✔ Explore advanced topics
"""

    mcqs = f"""
1. What is the main purpose of studying {topic}?
A. Entertainment
B. Understanding concepts ✅
C. Playing games
D. None

2. {topic} is mainly used in:
A. Education ✅
B. Cooking
C. Dancing
D. Singing

3. Which skill improves by learning {topic}?
A. Problem Solving ✅
B. Sleeping
C. Forgetting
D. None

4. {topic} is useful for:
A. Research ✅
B. Ignoring technology
C. Avoiding education
D. None

5. Learning {topic} helps students:
A. Gain knowledge ✅
B. Waste time
C. Forget concepts
D. None
"""

    questions = f"""
1. Define {topic}.

2. Explain the applications of {topic}.

3. Write short notes on {topic}.
"""

    return notes, mcqs, questions
