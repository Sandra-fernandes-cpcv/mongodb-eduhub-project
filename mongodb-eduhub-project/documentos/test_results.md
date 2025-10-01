# Test Results - EduHub MongoDB Project

## Setup
- MongoDB: v8.x
- Python: 3.x
- Data inserted: users=20, courses=8, enrollments=15, lessons=25, assignments=10, submissions=12

## Principais queries e tempo (exemplos)
1. Query: buscar courses by price (50-200)
   - before: (exemplo) 120ms
   - after index: (exemplo) 15ms
   - explain: IXSCAN usado

2. Aggregation: enrollment_stats_by_course
   - tempo: (exemplo) 35ms
