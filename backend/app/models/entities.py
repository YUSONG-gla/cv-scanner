from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Float, Boolean, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base
class User(Base):
    __tablename__='users'; id=Column(Integer, primary_key=True); email=Column(String(255), unique=True, index=True, nullable=False); password_hash=Column(String(255), nullable=False); role=Column(String(50), default='HR'); failed_attempts=Column(Integer, default=0); locked_until=Column(DateTime); last_login_at=Column(DateTime); created_at=Column(DateTime, default=datetime.utcnow)
class Position(Base):
    __tablename__='positions'; id=Column(Integer, primary_key=True); title=Column(String(255), nullable=False); status=Column(String(50), default='OPEN'); description=Column(Text, default=''); created_at=Column(DateTime, default=datetime.utcnow); candidates=relationship('Candidate', back_populates='position')
class Candidate(Base):
    __tablename__='candidates'; id=Column(Integer, primary_key=True); position_id=Column(Integer, ForeignKey('positions.id')); full_name=Column(String(255), default=''); email=Column(String(255), index=True, default=''); phone=Column(String(100), default=''); review_status=Column(String(50), default='NEW'); expected_salary=Column(String(100), default=''); extraction_json=Column(JSON, default={}); created_at=Column(DateTime, default=datetime.utcnow); updated_at=Column(DateTime, default=datetime.utcnow); position=relationship('Position', back_populates='candidates'); notes=relationship('EvaluationNote', back_populates='candidate')
class CVFile(Base):
    __tablename__='cv_files'; id=Column(Integer, primary_key=True); candidate_id=Column(Integer, ForeignKey('candidates.id')); position_id=Column(Integer, ForeignKey('positions.id')); filename=Column(String(255), nullable=False); file_path=Column(String(500), nullable=False); file_type=Column(String(20), nullable=False); processing_status=Column(String(50), default='PROCESSING'); error_message=Column(Text, default=''); uploaded_at=Column(DateTime, default=datetime.utcnow)
class ExtractionField(Base):
    __tablename__='extraction_fields'; id=Column(Integer, primary_key=True); candidate_id=Column(Integer, ForeignKey('candidates.id')); field_name=Column(String(100), nullable=False); field_value=Column(JSON); confidence_score=Column(Float, default=0); needs_review=Column(Boolean, default=False)
class EditLog(Base):
    __tablename__='edit_logs'; id=Column(Integer, primary_key=True); candidate_id=Column(Integer, ForeignKey('candidates.id')); field_name=Column(String(100), nullable=False); original_value=Column(JSON); corrected_value=Column(JSON); edited_by=Column(Integer, ForeignKey('users.id')); edited_at=Column(DateTime, default=datetime.utcnow)
class EvaluationNote(Base):
    __tablename__='evaluation_notes'; id=Column(Integer, primary_key=True); candidate_id=Column(Integer, ForeignKey('candidates.id')); author_id=Column(Integer, ForeignKey('users.id')); note=Column(Text, nullable=False); created_at=Column(DateTime, default=datetime.utcnow); candidate=relationship('Candidate', back_populates='notes')
