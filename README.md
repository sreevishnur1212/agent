# Medical Reporting System (Prototype)

## ⚠️ PROTOTYPE MEDICAL DISCLAIMER ⚠️
**THIS IS A NON-CLINICAL PROTOTYPE DEVELOPED FOR HACKATHON DEMONSTRATION PURPOSES ONLY.**
**DO NOT USE FOR ACTUAL CLINICAL DECISION MAKING, DIAGNOSIS, TREATMENT, OR ANY MEDICAL PURPOSE.**
**This system is an experimental AI and can hallucinate or produce incorrect medical findings. All outputs MUST be reviewed by a certified radiologist.**

## Overview
This system provides an automated pipeline to:
1. Accept diagnostic images and mock lab results.
2. Detect findings via a computer vision module.
3. Synthesize the findings into structured medical reports via NLP.
4. Provide a Radiologist Oversight review flow.

## Project Structure
- `src/schemas.py`: Core Pydantic models mapping domain structures.
- `src/vision.py`: Image analysis logic.
- `src/nlp.py`: Lab integration and text generation mapping.
- `src/oversight.py`: Radiologist review hooks.
- `src/orchestrator.py`: Pipeline coordinator.
- `main.py`: Command Line Interface demo.
- `app.py`: Interactive Streamlit Web UI.

## Setup Instructions
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

## Running the Demo
```bash
# For the CLI Demo
python main.py

# For the Interactive Web UI
streamlit run app.py
```
