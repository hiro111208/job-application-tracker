from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from database import get_db
from models import Application

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    applications = db.query(Application).order_by(Application.id).all()
    return templates.TemplateResponse(
        request,
        "index.html",
        {"applications": applications},
    )
