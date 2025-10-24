# from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class CountTable(Base):
	__tablename__ = "count_table"
	id = Column(Integer, primary_key=True, index=True)
	count_number = Column(Integer, nullable=False)


def init_count_table(database_url):
	from sqlalchemy import create_engine
	from sqlalchemy.orm import sessionmaker

	engine = create_engine(database_url)
	SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

	# Crée la table si elle n'existe pas
	Base.metadata.create_all(bind=engine)

	session = SessionLocal()
	try:
		# Vide la table
		session.query(CountTable).delete()
		# Ajoute une ligne avec count_number = 0
		count = CountTable(count_number=0)
		session.add(count)
		session.commit()
	finally:
		session.close()
