
import json, os, re, sys

current_cv = """Karen Amumpaire
+353 83 0239005
karen.amumpaire@mymtu.ie
https://www.linkedin.com/in/karenamumpaire/

Profile:

I am a computing student specializing in software development, with a strong foundation in technology and a deep commitment to community engagement through the Global Citizenship Scholarship program. Experience includes STEM mentorship and public relations, demonstrating a dedication to innovation, communication, and collaboration. Skilled at navigating dynamic, multicultural environments while balancing academic responsibilities, part-time employment, and leadership roles.

Education:

* BSc (Hons) in Computing (Software Development) | September 2023 – Present.
* Munster Technological University (MTU) Kerry.
* Key Modules: Computer Architecture, Structured Programming, Web Development, Mathematics, User Interfaces, Database Programming, Client- Side Scripting, Object-Oriented Programming, Server-Side Scripting, Requirements and Software Engineering and Software Testing.

* General Certificate of Education Advanced Level (GCE A-Levels) | 2021 – 2022.
* Vienna College, Kampala, Uganda
* Grades: Mathematics (B), Economics (B), Business (A), French (A)

Work Experience:

* Student Engagement Associate – January 2024 – Present.
* Munster Technological University (MTU) Kerry.
* Provided student support and fostered community engagement.
* Coordinated events and assisted in project development.

* Student Social Media Ambassador – March 2024 – July.
* Munster Technological University (MTU) Kerry.
* Created engaging content for university social media platforms.
* Increased audience interaction and brand engagement.
* Represented the university's digital brand in student campaigns.

Voluntary:

* Public Relation Officer, International Society, MTU Kerry | January 2024- Present.
* Designed marketing materials and promotional posters for events.
* Managed official communication and email correspondence.
* Represented international student interests within society.

* Peer Mentor, Foroige | June 2024- Present.
* Provided guidance and mentorship to young individuals.
* Developed leadership and relationship-building skills.
Skills:
Python, Java, SQL, HTML, CSS, JavaScript, Teamwork, Communication
"""

headings={"skills": "skills", "technical skills": "skills",
            "education": "education",
            "work experience": "work_experience", "experience": "work_experience",
            "voluntary": "work_experience", "voluntary experience": "work_experience",
            "volunteering": "work_experience",
            "projects": "projects"}
notneeded_sections=["profile","summary"]
def clean_line(line):
    return re.sub(r"^[\s*•\-–]+", "", line).strip()


def split_sec(text):
    sections = {"personal_info": [], "skills": [], "education": [], "work_experience": [], "projects": []}
    current_section = "personal_info"
    for line in text.splitlines():
        line = clean_line(line)
        if line == "":
            continue
        heading = line.lower().rstrip(":")
        if heading in notneeded_sections:
            current_section = None
        elif heading in headings:
            current_section = headings[heading]
        elif current_section is not None:
            sections[current_section].append(line)
    return sections
def extract_personal_info(lines):
    text = " ".join(lines)
    email = re.search(r"[\w.+-]+@[\w.+-]+", text)
    phone = re.search(r"\+?\d[\d\s()-]{7,}\d", text)
    info = {"name": "", "email": "", "phone": ""}
    if len(lines) > 0:
        info["name"] = lines[0]
    if email:
        info["email"] = email.group(0)
    if phone:
        info["phone"] = phone.group(0).strip()
    return info
def has_year(line):
    return re.search(r"\d{4}", line) is not None


def split_line(line):

    line = line.strip(" .")
    if " | " in line:
        left, dates = line.split(" | ", 1)
    elif " – " in line:
        left, dates = line.split(" – ", 1)
    else:
        left, _, dates = line.rpartition(",")
    parts = left.split(",", 1)
    title = parts[0].strip()
    company = ""
    if len(parts) > 1:
        company = parts[1].strip()
    return title, company, dates.strip()


def extract_education(lines):
    education = []
    for line in lines:

        if has_year(line) and len(line.split()) <= 15:
            degree, institution, dates = split_line(line)
            if "Present" in dates:
                year = "Present"
            else:
                year = re.findall(r"\d{4}", dates)[-1]
            education.append({"degree": degree, "institution": institution, "graduation_year": year})
        elif len(education) > 0 and education[-1]["institution"] == "":
            education[-1]["institution"] = line.strip(" .")
    return education
def extract_work_experience(lines):
    jobs = []
    for line in lines:
        if has_year(line) and len(line.split()) <= 15:
            title, company, dates = split_line(line)
            jobs.append({"job_title": title, "company": company, "duration": dates,"key_achievements":[]})
        elif len(jobs) > 0 :
            job=jobs[-1]
            if job["company"] == "" and len(job["key_achievements"]) == 0:
                job["company"] = line.strip(" .")
            else:
                job["key_achievements"].append(line)

    return jobs
def extract_skills(lines):
    soft_words = ["teamwork", "communication", "leadership", "problem solving", "time management"]
    core_skills = []
    soft_skills = []
    for line in lines:
        for skill in line.split(","):
            skill = skill.strip(" .")
            if skill == "":
                continue
            if skill.lower() in soft_words:
                soft_skills.append(skill)
            else:
                core_skills.append(skill)
    return {"core_skills": core_skills, "soft_skills": soft_skills}


def extract_projects(lines):
    projects = []
    for line in lines:
        if " - " in line:
            name, description = line.split(" - ", 1)
        else:
            name, description = line, ""
        projects.append({"project_name": name.strip(), "description": description.strip(" .")})
    return projects


def extract_cv(text):
    # the five sections from Table 2
    sections = split_sec(text)
    return {"personal_info": extract_personal_info(sections["personal_info"]),
            "skills": extract_skills(sections["skills"]),
            "education": extract_education(sections["education"]),
            "work_experience": extract_work_experience(sections["work_experience"]),
            "projects": extract_projects(sections["projects"])}


def read_cv(path):
    if os.path.splitext(path)[1].lower() != ".txt":
        print("Please upload a valid document")
        sys.exit(1)
    file = open(path, encoding="utf-8")
    text = file.read()
    file.close()
    return text


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cv_text = read_cv(sys.argv[1])
    else:
        cv_text = current_cv
    print(json.dumps(extract_cv(cv_text), indent=2, ensure_ascii=False))
