"""Simple rule-based CV extraction (standard library only).

python cv_simple.py              uses the built-in sample CV
python cv_simple.py my_cv.txt    uses another CV saved as a .txt file
"""
import json, re, sys

SAMPLE_CV = """Karen Amumpaire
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
"""

MONTH = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
YEAR = r"(?:19|20)\d{2}"
DATE = rf"(?:{MONTH}\s+)?{YEAR}(?:\s*[–-]\s*(?:{MONTH}(?:\s+{YEAR})?|{YEAR}|Present))?"


def clean_line(line):

    return re.sub(r"^[\s*•\-–]+", "", line).strip()


if __name__ == "__main__":
    text = open(sys.argv[1], encoding="utf-8", errors="ignore").read() if len(sys.argv) > 1 else SAMPLE_CV
    for line in text.splitlines():
        if line.strip():
            print(clean_line(line))