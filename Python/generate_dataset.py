import pandas as pd
import random

num_students = 1000

student_ids = [f"STU{1000+i}" for i in range(num_students)]

genders = ["Male", "Female"]

departments = ["CSE", "ECE", "ME", "Civil", "MBA", "BCA"]

courses = {
    "CSE": "B.Tech",
    "ECE": "B.Tech",
    "ME": "B.Tech",
    "Civil": "B.Tech",
    "MBA": "MBA",
    "BCA": "BCA"
}

subjects = {
    ("CSE", 1): ["Mathematics", "Programming in C", "Physics", "English", "Basic Electronics"],
    ("CSE", 2): ["Data Structures", "Digital Logic", "OOPs", "Discrete Mathematics", "EVS"],
    ("CSE", 3): ["DBMS", "Operating System", "Computer Organization", "Java", "Statistics"],
    ("CSE", 4): ["Computer Networks", "Python", "Software Engineering", "Web Technology", "AI Basics"],
    ("CSE", 5): ["Machine Learning", "Cloud Computing", "Cyber Security", "Compiler Design", "IoT"],
    ("CSE", 6): ["Big Data", "Deep Learning", "Data Mining", "Blockchain", "Mobile Computing"],
    ("CSE", 7): ["Artificial Intelligence", "DevOps", "NLP", "Software Testing", "Project Phase 1"],
    ("CSE", 8): ["Major Project", "Research Methodology", "Ethical Hacking", "Seminar", "Internship"],

    ("ECE", 1): ["Engineering Physics", "Basic Electronics", "Mathematics", "English", "Workshop"],
    ("ECE", 2): ["Circuit Theory", "Signals", "Network Analysis", "Programming in C", "EVS"],
    ("ECE", 3): ["Digital Electronics", "Analog Circuits", "Electronic Devices", "Control Systems", "Probability"],
    ("ECE", 4): ["Microprocessor", "Communication Systems", "EMFT", "VLSI Basics", "Linear IC"],

    ("ME", 1): ["Engineering Mechanics", "Mathematics", "Physics", "Workshop", "English"],
    ("ME", 2): ["Thermodynamics", "Manufacturing Process", "Material Science", "Programming", "EVS"],
    ("ME", 3): ["Fluid Mechanics", "Machine Drawing", "Strength of Materials", "Kinematics", "Statistics"],
    ("ME", 4): ["Machine Design", "Heat Transfer", "Dynamics", "Metrology", "Hydraulics"],

    ("Civil", 1): ["Engineering Drawing", "Mathematics", "Physics", "Workshop", "English"],
    ("Civil", 2): ["Building Materials", "Surveying", "Mechanics", "Programming", "EVS"],
    ("Civil", 3): ["Structural Analysis", "Fluid Mechanics", "Concrete Technology", "Soil Mechanics", "Statistics"],
    ("Civil", 4): ["Transportation Engineering", "Hydrology", "Environmental Engineering", "Steel Structures", "CAD"],

    ("MBA", 1): ["Management Principles", "Business Economics", "Accounting", "Communication", "Statistics"],
    ("MBA", 2): ["Marketing", "Finance", "HRM", "Operations", "Business Law"],
    ("MBA", 3): ["Strategic Management", "Supply Chain", "Entrepreneurship", "Consumer Behavior", "Project Management"],
    ("MBA", 4): ["International Business", "Digital Marketing", "Leadership", "Corporate Governance", "Major Project"],

    ("BCA", 1): ["Computer Fundamentals", "Programming Basics", "Mathematics", "English", "Digital Logic"],
    ("BCA", 2): ["C Programming", "Data Structures", "DBMS Basics", "Web Basics", "Statistics"],
    ("BCA", 3): ["Operating System", "Java Programming", "Computer Networks", "Python", "Software Engineering"],
    ("BCA", 4): ["DBMS", "Web Development", "Cloud Basics", "AI Fundamentals", "Cyber Security"]
}

sections = ["A", "B", "C"]

def grade(total):
    percentage = (total / 160) * 100

    if percentage >= 85:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 65:
        return "B+"
    elif percentage >= 55:
        return "B"
    elif percentage >= 45:
        return "C"
    elif percentage >= 35:
        return "D"
    else:
        return "F"

def result_status(total):
    percentage = (total / 160) * 100

    if percentage >= 40:
        return "Pass"
    else:
        return "Fail"

data = []

for sid in student_ids:

    dept = random.choice(departments)
    course = courses[dept]

    if course == "MBA":
        sem = random.randint(1, 4)
    elif course == "BCA":
        sem = random.randint(1, 4)
    else:
        sem = random.randint(1, 4)

    section = random.choice(sections)
    gender = random.choice(genders)

    subject_list = subjects[(dept, sem)]

    for sub in subject_list:

        internal = random.randint(10, 30)
        external = random.randint(20, 70)
        assignment = random.randint(5, 20)
        quiz = random.randint(5, 20)
        project = random.randint(5, 20)

        total = internal + external + assignment + quiz + project
        max_marks = 160
        percentage = round((total / max_marks) * 100, 2)

        record = {
            "Student_ID": sid,
            "Gender": gender,
            "Department": dept,
            "Course": course,
            "Semester": sem,
            "Section": section,
            "Subject_Name": sub,
            "Internal_Marks": internal,
            "External_Marks": external,
            "Assignment_Score": assignment,
            "Quiz_Score": quiz,
            "Project_Score": project,
            "Total_Marks": total,
            "Max_Marks": max_marks,
            "Percentage": percentage,
            "Grade": grade(total),
            "Attendance_Percentage": random.randint(55, 100),
            "Result_Status": result_status(total)
        }

        data.append(record)

df = pd.DataFrame(data)

df.to_csv("dataset/student_academic_performance_1000.csv", index=False)

print("Dataset Generated Successfully!")
print(df.head())