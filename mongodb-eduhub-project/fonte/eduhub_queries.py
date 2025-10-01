# eduhub_queries.py
from pymongo import MongoClient, ASCENDING, DESCENDING
from pymongo.errors import DuplicateKeyError, WriteError
from datetime import datetime, timedelta

MONGO_URI = "mongodb://localhost:27017/"
client = MongoClient(MONGO_URI)
db = client['eduhub_db']

# ---------- USERS ----------
def add_user_doc(user):
    try:
        db.users.insert_one(user)
        return {"ok": True}
    except DuplicateKeyError as e:
        return {"ok": False, "error": "duplicate", "msg": str(e)}

def find_active_students():
    return list(db.users.find({"role":"student","isActive":True}, {"_id":0}))

def update_user_profile(userId, profile_updates):
    return db.users.update_one({"userId":userId}, {"$set":{"profile":profile_updates}})

# ---------- COURSES ----------
def create_course(course):
    course.setdefault("createdAt", datetime.utcnow())
    course.setdefault("updatedAt", datetime.utcnow())
    try:
        return db.courses.insert_one(course)
    except WriteError as e:
        raise

def publish_course(courseId):
    return db.courses.update_one({"courseId":courseId}, {"$set":{"isPublished":True,"updatedAt":datetime.utcnow()}})

def add_tag_to_course(courseId, tag):
    return db.courses.update_one({"courseId":courseId}, {"$addToSet":{"tags":tag}})

# ---------- ENROLLMENTS ----------
def enroll_student(enrollment):
    try:
        return db.enrollments.insert_one(enrollment)
    except DuplicateKeyError:
        return None

def remove_enrollment(enrollmentId):
    return db.enrollments.delete_one({"enrollmentId":enrollmentId})

# ---------- LESSONS ----------
def add_lesson(lesson):
    return db.lessons.insert_one(lesson)

def remove_lesson(lessonId):
    return db.lessons.delete_one({"lessonId":lessonId})

# ---------- AGGREGATIONS ----------
def enrollment_stats_by_course():
    pipeline = [
        {"$group": {"_id":"$courseId", "totalEnrollments":{"$sum":1}, "avgGrade":{"$avg":"$grade"}}},
        {"$sort": {"totalEnrollments": -1}}
    ]
    return list(db.enrollments.aggregate(pipeline))

def students_top_performers(limit=10):
    pipeline = [
        {"$group":{"_id":"$userId","avgGrade":{"$avg":"$grade"}}},
        {"$sort":{"avgGrade":-1}},
        {"$limit":limit}
    ]
    return list(db.submissions.aggregate(pipeline))

# ---------- INDEXES & EXPLAIN ----------
def create_indexes():
    db.users.create_index([("email", ASCENDING)], unique=True, name="idx_email")
    db.courses.create_index([("title","text")], name="idx_title_text")
    db.assignments.create_index([("dueDate", ASCENDING)], name="idx_dueDate")
    db.enrollments.create_index([("userId", ASCENDING), ("courseId", ASCENDING)], name="idx_user_course")

def explain_query(collection, q):
    return db[collection].find(q).explain()

# ---------- UTIL ----------
def export_sample_data(filename='sample_data.json'):
    import json
    data = {}
    for coll in ['users','courses','enrollments','lessons','assignments','submissions']:
        data[coll] = list(db[coll].find({}, {"_id":0}))
    with open(filename,'w',encoding='utf-8') as f:
        json.dump(data,f,default=str,indent=2)
    return filename
