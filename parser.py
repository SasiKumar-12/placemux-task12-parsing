import spacy
import json
from extract_text import extract_text
from skills_taxonomy import SKILLS_TAXONOMY

nlp = spacy.load("en_core_web_sm")

def parse_document(file_path, doc_type="resume"):
    raw_text = extract_text(file_path)
    doc = nlp(raw_text.lower())

    found_skills = set()
    for skill in SKILLS_TAXONOMY:
        if skill in raw_text.lower():
            found_skills.add(skill)

    structured_output = {
        "doc_type": doc_type,
        "skills": sorted(found_skills),
        "skill_count": len(found_skills),
        "raw_text_length": len(raw_text)
    }
    return structured_output

def compare_resume_to_jd(resume_path, jd_path):
    resume_result = parse_document(resume_path, doc_type="resume")
    jd_result = parse_document(jd_path, doc_type="jd")

    resume_skills = set(resume_result["skills"])
    jd_skills = set(jd_result["skills"])

    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills
    extra = resume_skills - jd_skills

    match_percent = round(len(matched) / len(jd_skills) * 100, 1) if jd_skills else 0

    comparison = {
        "resume_skills": sorted(resume_skills),
        "jd_skills": sorted(jd_skills),
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "extra_skills": sorted(extra),
        "match_percent": match_percent
    }
    return comparison

if __name__ == "__main__":
    print("=== Resume Parsing ===")
    resume_result = parse_document("sample_resume.txt", doc_type="resume")
    print(json.dumps(resume_result, indent=2))

    print("\n=== JD Parsing ===")
    jd_result = parse_document("sample_jd.txt", doc_type="jd")
    print(json.dumps(jd_result, indent=2))

    print("\n=== Resume vs JD Comparison ===")
    comparison = compare_resume_to_jd("sample_resume.txt", "sample_jd.txt")
    print(json.dumps(comparison, indent=2))