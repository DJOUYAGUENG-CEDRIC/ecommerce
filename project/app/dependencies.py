from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db

# Exemple : dépendance simple
def get_db_session():
    return Depends(get_db)
