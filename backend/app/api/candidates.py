from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.entities import Candidate, EvaluationNote, EditLog
from app.schemas.dto import CandidateUpdate, NoteCreate
router=APIRouter(prefix='/candidates', tags=['candidates'])
@router.get('')
def search_candidates(position_id:int|None=None, status:str|None=None, q:str|None=None, db:Session=Depends(get_db), user=Depends(get_current_user)):
    query=db.query(Candidate)
    if position_id: query=query.filter(Candidate.position_id==position_id)
    if status: query=query.filter(Candidate.review_status==status)
    if q:
        like=f'%{q}%'; query=query.filter((Candidate.full_name.ilike(like)) | (Candidate.email.ilike(like)))
    return query.order_by(Candidate.created_at.desc()).all()
@router.get('/{candidate_id}')
def get_candidate(candidate_id:int, db:Session=Depends(get_db), user=Depends(get_current_user)):
    return {'candidate':db.get(Candidate,candidate_id),'notes':db.query(EvaluationNote).filter(EvaluationNote.candidate_id==candidate_id).all()}
@router.patch('/{candidate_id}')
def update_candidate(candidate_id:int, data:CandidateUpdate, db:Session=Depends(get_db), user=Depends(get_current_user)):
    c=db.get(Candidate,candidate_id)
    for f,v in data.model_dump(exclude_unset=True).items():
        old=getattr(c,f); setattr(c,f,v); db.add(EditLog(candidate_id=c.id,field_name=f,original_value=old,corrected_value=v,edited_by=user.id))
    db.commit(); db.refresh(c); return c
@router.post('/{candidate_id}/notes')
def add_note(candidate_id:int, data:NoteCreate, db:Session=Depends(get_db), user=Depends(get_current_user)):
    n=EvaluationNote(candidate_id=candidate_id, author_id=user.id, note=data.note); db.add(n); db.commit(); db.refresh(n); return n
