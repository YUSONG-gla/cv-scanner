from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.entities import Position, Candidate, CVFile
router=APIRouter(prefix='/dashboard', tags=['dashboard'])
@router.get('')
def dashboard(db: Session=Depends(get_db), user=Depends(get_current_user)):
    positions=db.query(Position).all()
    return {'open_positions':db.query(Position).filter(Position.status=='OPEN').count(),'active_candidates':db.query(Candidate).filter(Candidate.review_status!='REJECTED').count(),'new_cvs':db.query(CVFile).count(),'positions':[{'id':p.id,'title':p.title,'status':p.status,'candidate_count':db.query(Candidate).filter(Candidate.position_id==p.id).count()} for p in positions]}
