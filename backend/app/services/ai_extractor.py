import json
from openai import OpenAI
from app.core.config import settings
EMPTY={k:{'value':([] if k in ['education','experience','skills','certifications','languages'] else ''),'confidence':0} for k in ['full_name','email','phone','education','experience','skills','certifications','languages','expected_salary']}
def extract_cv_structured(text: str) -> dict:
    if not text.strip() or not settings.openai_api_key:
        return {**EMPTY, 'full_name': {'value':'Manual Review Required','confidence':0.2}}
    client=OpenAI(api_key=settings.openai_api_key)
    prompt=f"""Extract CV information. Return JSON only. Do not infer missing info.
Each field shape: {{"value":...,"confidence":0-1}}.
Fields: full_name,email,phone,education,experience,skills,certifications,languages,expected_salary.
CV:\n{text[:12000]}"""
    res=client.chat.completions.create(model=settings.openai_model, messages=[{'role':'user','content':prompt}], temperature=0)
    try: return json.loads(res.choices[0].message.content or '{}')
    except Exception: return EMPTY
