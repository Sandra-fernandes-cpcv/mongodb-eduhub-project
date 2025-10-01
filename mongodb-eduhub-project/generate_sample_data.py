# generate_sample_data.py
import random
from datetime import datetime, timedelta
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client['eduhub_db']

def generate_users(n_students=16, n_instructors=4):
    users=[]
    total = n_students + n_instructors
    for i in range(1, total+1):
        role = "instructor" if i <= n_instructors else "student"
        users.append({
            "userId": f"u_{i:03d}",
            "email": f"user{i:03d}@example.com",
            "firstName": f"Nome{i}",
            "lastName": f"Sob{i}",
            "role": role,
            "dateJoined": datetime.utcnow() - timedelta(days=random.randint(0,800)),
            "profile":{"bio":"Bio curta","skills": ["skill1","skill2"]},
            "isActive": True
        })
    return users

def generate_courses(n=8, instructors=None):
    categories = ["programming","data","business","design","marketing"]
    levels = ["beginner","intermediate","advanced"]
    courses=[]
    for i in range(1,n+1):
        instr = random.choice(instructors)['userId']
        courses.append({
            "courseId": f"c_{i:03d}",
            "title": f"Curso {i}",
            "description": f"Descrição do curso {i}",
            "instructorId": instr,
            "category": random.choice(categories),
            "level": random.choice(levels),
            "duration": round(random.uniform(5,40),1),
            "price": random.choice([0,19,50,75,120,200]),
            "tags":["tag1","tag2"],
            "createdAt": datetime.utcnow() - timedelta(days=random.randint(0,365)),
            "updatedAt": datetime.utcnow(),
            "isPublished": random.choice([True,False])
        })
    return courses

def main():
    users = generate_users()
    instructors = [u for u in users if u['role']=='instructor']
    courses = generate_courses(8, instructors)

    # inserir no mongodb
    db.users.insert_many(users)
    db.courses.insert_many(courses)

    # criar aulas
    lessons=[]
    for i in range(1,26):
        c = random.choice(courses)['courseId']
        lessons.append({
            "lessonId": f"l_{i:03d}",
            "courseId": c,
            "title": f"Aula {i}",
            "content":"Conteúdo",
            "order": random.randint(1,12),
            "duration": round(random.uniform(0.2,2.0),2),
            "createdAt": datetime.utcnow()
        })
    db.lessons.insert_many(lessons)

    # enrollments
    enrollments=[]
    for i in range(1,16):
        user = random.choice([u for u in users if u['role']=='student'])
        course = random.choice(courses)
        enrollments.append({
            "enrollmentId": f"e_{i:03d}",
            "courseId": course['courseId'],
            "userId": user['userId'],
            "enrolledAt": datetime.utcnow() - timedelta(days=random.randint(0,180)),
            "progress": round(random.uniform(0,1),2),
            "completed": random.choice([True,False]),
            "grade": round(random.uniform(40,100),2)
        })
    db.enrollments.insert_many(enrollments)

    # assignments
    assignments=[]
    for i in range(1,11):
        course = random.choice(courses)
        assignments.append({
            "assignmentId": f"a_{i:03d}",
            "courseId": course['courseId'],
            "title": f"Tarefa {i}",
            "description":"Descrição da tarefa",
            "createdAt": datetime.utcnow() - timedelta(days=random.randint(0,90)),
            "dueDate": datetime.utcnow() + timedelta(days=random.randint(-10,20))
        })
    db.assignments.insert_many(assignments)

    # submissions
    subs=[]
    for i in range(1,13):
        s = random.choice(enrollments)
        a = random.choice(assignments)
        subs.append({
            "submissionId": f"s_{i:03d}",
            "assignmentId": a['assignmentId'],
            "courseId": a['courseId'],
            "userId": s['userId'],
            "submittedAt": datetime.utcnow() - timedelta(days=random.randint(0,30)),
            "grade": round(random.uniform(50,100),2),
            "feedback":"Bom trabalho"
        })
    db.submissions.insert_many(subs)
    print("Dados de amostra gerados e inseridos no MongoDB.")

if __name__ == "__main__":
    main()
