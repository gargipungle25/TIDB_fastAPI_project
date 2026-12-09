from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = (
    "mysql+pymysql://3JphaCeFTkBFYjD.root:GaLDR6pl5LpEpBhu@gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/company_db"
    )

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)