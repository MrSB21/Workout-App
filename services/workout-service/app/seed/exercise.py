from app.models.exercise import Exercise
from app.db import SessionLocal

exercise_data = [
    {"name": "Pushups", "description": "Chest press with bodyweight", "muscle_group": "Chest", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/UIcct-7b6oE?si=YuN3a8RjLsF_SNuR"},
    {"name": "Squats", "description": "Leg compound exercise", "muscle_group": "Legs", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/MLoZuAkIyZI?si=RWI8LH6-fdQALYhL"},
    {"name": "Lat Pulldowns", "description": "Back lat activation", "muscle_group": "Back", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/bNmvKpJSWKM?si=Ta-e7hCwxpmUzC1t"},
    {"name": "Tricep Pushdown", "description": "Tricep cable push", "muscle_group": "Arms", "difficulty": "Beginner", "video_url": "https://youtu.be/6Fzep104f0s?si=S0NlTW03j__xpct5"},
    {"name": "Walking Lunges", "description": "Leg movement for quads and glutes", "muscle_group": "Legs", "difficulty": "Intermediate", "video_url": "https://youtu.be/tQNktxPkSeE?si=_qAu0NLvB8JTr469"},
    {"name": "Cable Chest Flys", "description": "Chest isolation", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": "https://youtu.be/Cj6P91eFXkM?si=iJobqWG8HEVwk8KW"},
    {"name": "Bicep Curls", "description": "Bicep dumbbell curls", "muscle_group": "Arms", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/MKWBV29S6c0?si=OMgKCWeRUVrb_rkS"},
    {"name": "Incline Chest Press", "description": "Upper chest press", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/AUJtWOQRHPI?si=Iv1PZLynArRswBWi"},
    {"name": "Bench Press", "description": "Barbell chest press", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/hWbUlkb5Ms4?si=xtS0tMpFGSFxfLR2"},
    {"name": "Seated Shoulder Press", "description": "Shoulder press machine", "muscle_group": "Shoulder", "difficulty": "Intermediate", "video_url": "https://youtu.be/HzIiNhHhhtA?si=dCmS6Yaa_j6iKU3B"},
    {"name": "Lateral Raises", "description": "Shoulder side raise", "muscle_group": "Shoulder", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/JIhbYYA1Q90?si=xR6FmVu_KatcpeBx"},
    {"name": "Dips", "description": "Bodyweight dips", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": "https://youtube.com/shorts/ci5tcFgIntI?si=72qCJctvrsTQEjsU"},
    {"name": "Flat Dumbell Press", "description": "Chest dumbbell press", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": ""},
    {"name": "Chest Dips", "description": "Chest body dips", "muscle_group": "Chest", "difficulty": "Intermediate", "video_url": ""},
    {"name": "Quad extensions", "description": "Leg extension machine", "muscle_group": "Legs", "difficulty": "Beginner", "video_url": ""},
    {"name": "Hamstring Curls", "description": "Hamstring isolation curl", "muscle_group": "Legs", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/eKGgmvTVHDg?si=-sgUgb6F4KJPXA6t"},
    {"name": "Lateral Pulldowns", "description": "Back and lat exercise", "muscle_group": "Back", "difficulty": "Beginner", "video_url": ""},
    {"name": "T Bar Rows", "description": "Mid back row", "muscle_group": "Back", "difficulty": "Intermediate", "video_url": "https://youtu.be/yPis7nlbqdY?si=-Tec7POU8VALFDBc"},
    {"name": "Face Pulls", "description": "Rear delts and posture", "muscle_group": "Back", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/IeOqdw9WI90?si=3JDou5GlvcFwgu9i"},
    {"name": "Hammer Curls", "description": "Forearm and bicep focus", "muscle_group": "Arms", "difficulty": "Beginner", "video_url": "https://youtube.com/shorts/8H5oWMNWWeQ?si=1-n79RSnJat1DlbV"},
    {"name": "Interval Sprints", "description": "HIIT sprinting", "muscle_group": "Legs", "difficulty": "Advanced", "video_url": ""},
    {"name": "Sitting Shoulder Press", "description": "Machine shoulder press", "muscle_group": "Shoulder", "difficulty": "Beginner", "video_url": ""},
    {"name": "Chest Flys", "description": "Machine or dumbbell flys", "muscle_group": "Chest", "difficulty": "Beginner", "video_url": ""},
    {"name": "Seated Back Rows", "description": "Back pulling machine", "muscle_group": "Back", "difficulty": "Beginner", "video_url": ""},
    {"name": "Incline Treadmill Walk", "description": "Fat burning cardio", "muscle_group": "Legs", "difficulty": "Beginner", "video_url": ""},
    {"name": "Assault Bikes", "description": "HIIT cycling cardio", "muscle_group": "Legs", "difficulty": "Advanced", "video_url": ""},
    {"name": "Back rows", "description": "Back row general", "muscle_group": "Back", "difficulty": "Intermediate", "video_url": ""},
    {"name": "Dumbell Shoulder Press", "description": "Dumbbell overhead press", "muscle_group": "Shoulder", "difficulty": "Intermediate", "video_url": ""},
    {"name": "Dumbell Curls", "description": "Freeweight curls", "muscle_group": "Arms", "difficulty": "Beginner", "video_url": ""},
    {"name": "Tricep Pushdowns", "description": "Tricep rope extension", "muscle_group": "Arms", "difficulty": "Beginner", "video_url": "https://youtu.be/-xa-6cQaZKY?si=0V2T4Ug4_rxINpgb"}
]


def seed_exercises():
    db = SessionLocal()
    for data in exercise_data:
        if not db.query(Exercise).filter_by(name=data["name"]).first():
            db.add(Exercise(**data))
    db.commit()
    db.close()
    print("✅ Seeded all exercises.")

if __name__ == "__main__":
    seed_exercises()

