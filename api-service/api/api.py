from fastapi import APIRouter
from api.endpoints.user import router as user_router
from api.endpoints.user_subject_score import router as user_subject_score


router = APIRouter()
router.include_router(user_router, prefix="/user", tags=["user"])
router.include_router(
    user_subject_score, prefix="/user_subject_score", tags=["user_subject_score"]
)
