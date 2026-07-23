# PlaceMux — Task 12: Resume/JD Parsing v0

**Phase 2 · Week 4 · AI/ML Engineer · AI-ML Trust Layer (Offers & E-Sign)**

## Overview

This is a v0 implementation of a resume and job description (JD) parser that extracts structured skills data from unstructured text. It supports `.pdf`, `.docx`, and `.txt` input files, and includes a resume-vs-JD comparison feature that computes matched skills, missing skills, and a match percentage.

## Features

- **Text extraction** from PDF, DOCX, and TXT files
- **Skill extraction** using a rule-based keyword taxonomy matched against document text
- **Structured JSON output** for each parsed document (skills list, skill count, text length)
- **Resume-vs-JD comparison** — matched skills, missing skills (gap analysis), extra skills, and a match percentage score

## Project Structure

```
placemux-parsing-v0/
├── skills_taxonomy.py    # Reference list of known skills
├── extract_text.py       # Text extraction from PDF/DOCX/TXT
├── parser.py             # Core parsing logic + comparison + demo entry point
├── sample_resume.txt      # Sample resume for testing
├── sample_jd.txt          # Sample job description for testing
└── README.md
```

## Setup

```bash
python -m venv venv

# Activate:
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

pip install spacy pdfplumber python-docx pandas click
python -m spacy download en_core_web_sm
```

## Usage

Run the parser directly:

```bash
python parser.py
```

This will:
1. Parse `sample_resume.txt` → print structured skills
2. Parse `sample_jd.txt` → print structured skills
3. Compare resume vs JD → print matched/missing/extra skills and match percentage

To parse your own file, edit the filenames in the `if __name__ == "__main__":` block at the bottom of `parser.py`, or import the functions:

```python
from parser import parse_document, compare_resume_to_jd

result = parse_document("my_resume.pdf", doc_type="resume")
comparison = compare_resume_to_jd("my_resume.pdf", "my_jd.txt")
```

## Example Output

```json
{
  "doc_type": "resume",
  "skills": ["agile", "aws", "communication", "docker", "git", "leadership", "python", "react", "sql"],
  "skill_count": 9,
  "raw_text_length": 174
}
```

Comparison output includes `matched_skills`, `missing_skills`, `extra_skills`, and `match_percent`.

## Known Limitations (v0 scope)

- Skill matching is rule-based (string/keyword matching), not ML-based (e.g., no NER or embeddings model yet)
- Skills taxonomy is a small manually curated list (~30 skills) and would need to be expanded for production use
- Not yet tested against real-world, messily formatted PDF resumes (columns, tables, headers/footers may affect extraction quality)

## Next Steps (future versions)

- Expand skills taxonomy or integrate an external skills database/API
- Replace keyword matching with an NLP model (e.g., spaCy PhraseMatcher, NER, or embeddings-based similarity)
- Test and harden PDF extraction against real-world resume formats
- Add a lightweight UI or API endpoint for the parsing service

## Task Reference

**Task 12 · E-Sign Integration & Tamper-Evidence** (AI/ML Trust Layer track)
**Focus:** Build resume/JD parsing v0
**Done when:** Parsing v0 produces structured skills ✅
