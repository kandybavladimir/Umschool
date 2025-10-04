from pydantic import BaseModel


class EnterUserSubjectScoreInSchema(BaseModel):
    subject_id: int
    social_site_id: str
    score: int
