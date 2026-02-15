from fastapi import APIRouter, Depends
from app.deps import get_current_user
from app.schemas import UserOut

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserOut)
def get_profile(user=Depends(get_current_user)):
    return user
