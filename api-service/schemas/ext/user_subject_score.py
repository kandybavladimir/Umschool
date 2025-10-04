from pydantic import BaseModel


class UerSubjectsScoreExtSchema(BaseModel):
    subject_name: str
    score: int
