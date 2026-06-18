from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.entities import Position, Candidate
from app.schemas.dto import PositionCreate
router=APIRouter(prefix='/positions', tags=['positions'])
@router.get('')
def list_positions(db: Session=Depends(get_db), user=Depends(get_current_user)):
    return [{'id':p.id,'title':p.title,'status':p.status,'description':p.description,'candidate_count':db.query(Candidate).filter(Candidate.position_id==p.id).count()} for p in db.query(Position).all()]
@router.post('')
def create_position(data: PositionCreate, db: Session=Depends(get_db), user=Depends(get_current_user)):
    p=Position(**data.model_dump()); db.add(p); db.commit(); db.refresh(p); return p
