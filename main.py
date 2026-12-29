"""
AI-Powered Auto PowerPoint Generator
Beginner-friendly project for creating a presentation from a topic and bullet points.
"""

from pathlib import Path
import argparse
import re
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor


def clean_topic(topic: str) -> str:
    """Return a readable title from user input."""
    topic = re.sub(r"\s+", " ", topic.strip())
    if not topic:
        raise ValueError("Please enter a topic.")
    return topic


def add_title_slide(prs, topic, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = topic
    slide.placeholders[1].text = subtitle
    title = slide.shapes.title.text_frame.paragraphs[0]
    title.font.size = Pt(32)
    title.font.bold = True
    title.font.color.rgb = RGBColor(31, 78, 121)
    return slide


def add_content_slide(prs, heading, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = heading
    slide.shapes.title.text_frame.paragraphs[0].font.color.rgb = RGBColor(31, 78, 121)
    body = slide.placeholders[1].text_frame
    body.clear()
    for index, item in enumerate(bullets):
        paragraph = body.paragraphs[0] if index == 0 else body.add_paragraph()
        paragraph.text = item
        paragraph.level = 0
        paragraph.font.size = Pt(21)
        paragraph.font.color.rgb = RGBColor(55, 65, 81)
    return slide


def build_presentation(topic, output_path):
    """Build a presentation using editable PowerPoint text and shapes."""
    topic = clean_topic(topic)
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    add_title_slide(prs, topic, "An automatically generated presentation")
    add_content_slide(prs, "Introduction", [
        f"What is {topic}?",
        "Why is this topic important?",
        "Where is it used in everyday life?"
    ])
    add_content_slide(prs, "Key Concepts", [
        "Understand the basic meaning and important terms.",
        "Learn the main features and working process.",
        "Connect the concepts with practical examples."
    ])
    add_content_slide(prs, "Applications", [
        "Education and learning",
        "Business and industry",
        "Research, innovation and problem solving"
    ])
    add_content_slide(prs, "Advantages and Challenges", [
        "Advantages: saves time and supports better decisions.",
        "Challenges: requires correct information and careful use.",
        "Good results depend on planning and verification."
    ])
    add_content_slide(prs, "Conclusion", [
        f"{topic} has useful applications in the modern world.",
        "Learning the fundamentals helps us use it effectively.",
        "Continue exploring reliable resources and real examples."
    ])

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(output_path)
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Generate a PowerPoint from a topic.")
    parser.add_argument("--topic", help="Presentation topic")
    parser.add_argument("--output", default="output/presentation.pptx",
                        help="Output PowerPoint file path")
    args = parser.parse_args()

    topic = args.topic or input("Enter your presentation topic: ")
    try:
        saved = build_presentation(topic, args.output)
        print(f"Success! PowerPoint saved to: {saved.resolve()}")
    except Exception as error:
        print(f"Could not create presentation: {error}")


if __name__ == "__main__":
    main()
