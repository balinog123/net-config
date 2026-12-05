from app.database import SessionLocal
from app.models.user import User
from app.core.security import hash_password

def seed():
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.username == "admin").first()
        if existing:
            print("Admin már létezik.")
            return
        admin = User(
            username="admin",
            email="admin@netconfig.local",
            hashed_password=hash_password("admin"),
            role="admin"
        )
        db.add(admin)
        db.commit()
        print("Admin létrehozva. User: admin, Pass: admin")
    finally:
        db.close()

if __name__ == "__main__":
    seed()