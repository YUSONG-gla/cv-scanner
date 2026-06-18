from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, dashboard, positions, candidates, upload
app=FastAPI(title='AI CV Screening API')
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:5173','http://localhost:3000'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])
app.include_router(auth.router, prefix='/api'); app.include_router(dashboard.router, prefix='/api'); app.include_router(positions.router, prefix='/api'); app.include_router(candidates.router, prefix='/api'); app.include_router(upload.router, prefix='/api')
@app.get('/')
def root(): return {'status':'ok'}
