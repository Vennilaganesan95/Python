"""
Resume Formatter
- Clean unwanted whitespace/tabs
- Capitalize headings, use upper() for section titles
- Align fields with padding
- Accepts lists for experiences/education/skills and formats them neatly
"""

from textwrap import wrap

def clean_text(s: str) -> str:
    """Remove repeated spaces/tabs and trim."""
    return ' '.join(s.replace('\t', ' ').split())

def titleize_heading(s: str) -> str:
    """Return an uppercase section title (can be changed to title case if desired)."""
    return clean_text(s).upper()

def format_contact(name: str, email: str = '', phone: str = '', linkedin: str = '') -> str:
    name = clean_text(name).title()
    contact_items = [clean_text(x) for x in (email, phone, linkedin) if x]
    contact_line = " | ".join(contact_items)
    return f"{name}\n{contact_line}\n"

def format_profile(profile_text: str, width: int = 72) -> str:
    p = clean_text(profile_text)
    wrapped = "\n".join(wrap(p, width=width))
    return f"{wrapped}\n"

def format_section(title: str, body: str) -> str:
    heading = titleize_heading(title)
    return f"{heading}\n{body}\n"

def format_bullets(bullets, indent: int = 4, width: int = 72) -> str:
    out_lines = []
    pad = ' ' * indent
    for b in bullets:
        clean_b = clean_text(b)
        wrapped = wrap(clean_b, width=width - indent)
        if wrapped:
            out_lines.append(pad + "- " + wrapped[0])
            for cont in wrapped[1:]:
                out_lines.append(pad + "  " + cont)
        else:
            out_lines.append(pad + "- ")
    return "\n".join(out_lines) + "\n"

def format_experience(entry: dict, width: int = 72) -> str:
    """
    entry keys:
      - title (e.g., 'Senior Developer')
      - company (e.g., 'ACME Corp')
      - location (optional)
      - start_end (e.g., 'Jan 2020 - Present')
      - bullets: list of bullet strings
    """
    title = clean_text(entry.get('title', '')).title()
    company = clean_text(entry.get('company', ''))
    location = clean_text(entry.get('location', ''))
    date = clean_text(entry.get('start_end', ''))
    header_right = date.rjust(20)  # aligns dates to the right
    left = f"{title} — {company}" + (f", {location}" if location else "")
    # Ensure the header and date sit on same line nicely
    header_line = f"{left:{width - 22}}{header_right}"
    bullets = format_bullets(entry.get('bullets', []), indent=4, width=width)
    return f"{header_line}\n{bullets}"

def format_education(entry: dict, width: int = 72) -> str:
    degree = clean_text(entry.get('degree', '')).title()
    school = clean_text(entry.get('school', ''))
    date = clean_text(entry.get('date', ''))
    header_right = date.rjust(20)
    left = f"{degree} — {school}"
    header_line = f"{left:{width - 22}}{header_right}"
    notes = clean_text(entry.get('notes', ''))
    extra = ("\n    " + notes) if notes else ""
    return f"{header_line}{extra}\n"

def format_skills(skills, per_line=6) -> str:
    cleaned = [clean_text(s) for s in skills]
    rows = []
    for i in range(0, len(cleaned), per_line):
        rows.append(", ".join(cleaned[i:i+per_line]))
    return "\n".join("    " + r for r in rows) + "\n"

def build_resume(data: dict, width: int = 72) -> str:
    parts = []
    parts.append(format_contact(data.get('name', ''), data.get('email',''), data.get('phone',''), data.get('linkedin','')))
    if data.get('profile'):
        parts.append(format_section('Profile', format_profile(data['profile'], width)))
    if data.get('experience'):
        exp_str = "\n".join(format_experience(e, width) for e in data['experience'])
        parts.append(format_section('Experience', exp_str))
    if data.get('education'):
        edu_str = "\n".join(format_education(e, width) for e in data['education'])
        parts.append(format_section('Education', edu_str))
    if data.get('skills'):
        sk = format_skills(data['skills'])
        parts.append(format_section('Skills', sk))
    if data.get('projects'):
        proj_lines = []
        for p in data['projects']:
            name = clean_text(p.get('name',''))
            desc = clean_text(p.get('description',''))
            proj_lines.append(f"    {name}\n    " + "\n    ".join(wrap(desc, width=width-4)))
        parts.append(format_section('Projects', "\n\n".join(proj_lines) + "\n"))
    return "\n".join(parts)

# -------------------------
# Example usage
# -------------------------
if __name__ == "__main__":
    sample = {
        "name": "  jane   doe ",
        "email": "jane.doe@example.com",
        "phone": "+1 (555) 123-4567",
        "linkedin": "linkedin.com/in/janedoe",
        "profile": "Experienced software engineer with a background in backend development, distributed systems, and mentoring junior engineers. Passionate about building scalable services and improving developer experience.",
        "experience": [
            {
                "title": "senior backend engineer",
                "company": "Acme Corporation",
                "location": "Remote",
                "start_end": "Mar 2021 - Present",
                "bullets": [
                    "Led the redesign of the payments microservice which increased throughput by 3x and reduced latency by 40%.",
                    "Mentored 5 junior engineers and ran monthly architecture reviews.",
                    "Improved CI pipeline to decrease build time from 18 minutes to 6 minutes using caching and parallelization."
                ]
            },
            {
                "title": "software engineer",
                "company": "BetaTech",
                "location": "San Francisco, CA",
                "start_end": "Jun 2017 - Feb 2021",
                "bullets": [
                    "Built RESTful APIs in Python and Go.",
                    "Collaborated with product to define and ship analytics features used by internal teams."
                ]
            }
        ],
        "education": [
            {"degree": "b.sc. computer science", "school": "State University", "date": "2013 - 2017", "notes": "GPA: 3.8 / Relevant coursework: Algorithms, Databases"}
        ],
        "skills": ["Python", "Go", "Distributed Systems", "CI/CD", "Docker", "Kubernetes", "PostgreSQL", "Redis", "Microservices"],
        "projects": [
            {"name": "Open Source Widget", "description": "A lightweight library to handle X, used by 200+ projects. Implemented plugin architecture and extended tests."}
        ]
    }

    print(build_resume(sample))
