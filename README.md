# AI-Powered Auto PowerPoint Generator

A beginner-friendly Python project that automatically creates an editable PowerPoint presentation from a topic. It uses the `python-pptx` library and creates a title slide, introduction, key concepts, applications, advantages/challenges, and conclusion.

## Features
- Accepts a topic from the command line or interactive prompt.
- Creates a six-slide editable `.pptx` presentation.
- Uses a consistent layout, font sizes, and colours.
- Lets the user choose the output file name.

## Requirements
- Python 3.9 or later
- python-pptx

## Installation
```bash
python -m pip install -r requirements.txt
```

## Run the project
Interactive:
```bash
python main.py
```

Or provide a topic directly:
```bash
python main.py --topic "Artificial Intelligence" --output output/ai_presentation.pptx
```

Open the generated `.pptx` file using Microsoft PowerPoint, LibreOffice Impress, or Google Slides.

## Project structure
```text
ai-powerpoint-generator/
├── main.py
├── requirements.txt
└── README.md
```

## How it works
1. The program reads the topic.
2. It checks and cleans the input.
3. It creates a PowerPoint presentation.
4. It adds six slides with editable text.
5. It saves the presentation at the selected path.

## Limitations
This starter version creates a structured draft using reusable educational text. It does not perform live internet research or verify facts automatically. Review and customize the slide content before presenting.

## Future improvements
- Add a graphical user interface.
- Allow users to enter their own bullet points.
- Add charts, images, and more themes.
- Connect a trusted research source to create topic-specific content.

## Internship project
Created as a learning project for the Pynexia Artificial Intelligence training and internship program.
