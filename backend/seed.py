from app.core.database import SessionLocal, Base, engine
from app.core.security import hash_password
from app.models.entities import User, Position
Base.metadata.create_all(bind=engine); db=SessionLocal()
if not db.query(User).filter(User.email=='hr@example.com').first(): db.add(User(email='hr@example.com', password_hash=hash_password('password123')))
if not db.query(Position).first(): db.add_all([Position(title='Software Engineer',status='OPEN'),Position(title='Data Analyst',status='OPEN'),Position(title='Product Manager',status='ON_HOLD')])
db.commit(); db.close(); print('Seed completed: hr@example.com / password123')
