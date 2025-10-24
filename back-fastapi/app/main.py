from fastapi import FastAPI, HTTPException
from app.models.count_table import CountTable, Base, init_count_table
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/mydatabase")
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(bind=engine)
init_count_table(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@app.get("/")
async def read_root():
    return {"message": "Bienvenue sur l'API FastAPI !"}

@app.get("/count")
async def get_count():
    session = SessionLocal()
    try:
        count_row = session.query(CountTable).first()
        if count_row is None:
            raise HTTPException(status_code=404, detail="Aucune ligne trouvée dans count_table.")
        return {"count_number": count_row.count_number}
    finally:
        session.close()

@app.post("/count/increment")
async def increment_count():
    session = SessionLocal()
    try:
        count_row = session.query(CountTable).first()
        if count_row is None:
            raise HTTPException(status_code=404, detail="Aucune ligne trouvée dans count_table.")
        count_row.count_number += 1
        session.commit()
        return {"count_number": count_row.count_number}
    finally:
        session.close()

def main():
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

if __name__ == "__main__":
    main()
