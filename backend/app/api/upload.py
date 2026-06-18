from pathlib import Path
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.entities import CVFile, Candidate, ExtractionField
from app.services.cv_parser import extract_text_from_file
from app.services.ai_extractor import extract_cv_structured
router=APIRouter(prefix='/cv', tags=['cv'])
@router.post('/upload')
async def upload_cv(position_id:int=Form(...), files:list[UploadFile]=File(...), db:Session=Depends(get_db), user=Depends(get_current_user)):
    if len(files)>20: raise HTTPException(status_code=400, detail='Batch upload limit is 20 files')
    upload_dir=Path(settings.upload_dir); upload_dir.mkdir(parents=True, exist_ok=True); results=[]
    for file in files:
        suffix=Path(file.filename).suffix.lower()
        if suffix not in ['.pdf','.docx']:
            results.append({'filename':file.filename,'status':'FAILED','error':'Only PDF/DOCX allowed'}); continue
        target=upload_dir/file.filename; target.write_bytes(await file.read())
        cv=CVFile(position_id=position_id,filename=file.filename,file_path=str(target),file_type=suffix[1:],processing_status='PROCESSING'); db.add(cv); db.commit(); db.refresh(cv)
        try:
            extracted=extract_cv_structured(extract_text_from_file(str(target)))
            c=Candidate(position_id=position_id,full_name=extracted.get('full_name',{}).get('value',''),email=extracted.get('email',{}).get('value',''),phone=extracted.get('phone',{}).get('value',''),expected_salary=extracted.get('expected_salary',{}).get('value',''),extraction_json=extracted)
            db.add(c); db.commit(); db.refresh(c)
            for field,payload in extracted.items():
                conf=float(payload.get('confidence',0)) if isinstance(payload,dict) else 0
                val=payload.get('value') if isinstance(payload,dict) else payload
                db.add(ExtractionField(candidate_id=c.id,field_name=field,field_value=val,confidence_score=conf,needs_review=conf<settings.confidence_threshold))
            cv.candidate_id=c.id; cv.processing_status='SUCCESS'; db.commit(); results.append({'filename':file.filename,'status':'SUCCESS','candidate_id':c.id})
        except Exception as e:
            cv.processing_status='FAILED'; cv.error_message=str(e); db.commit(); results.append({'filename':file.filename,'status':'FAILED','error':str(e)})
    return results
