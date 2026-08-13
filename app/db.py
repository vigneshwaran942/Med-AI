from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import importlib
try:
    _mod = importlib.import_module("passlib.context")
    CryptContext = getattr(_mod, "CryptContext")
except Exception:
    # Fallback: simple CryptContext-like wrapper using PBKDF2 if passlib is not available.
    import os
    import binascii
    import hashlib
    import hmac

    class CryptContext:
        def __init__(self, schemes=None, deprecated="auto"):
            self.schemes = schemes or ["pbkdf2_sha256"]
            self.iterations = 100000

        def hash(self, password):
            if isinstance(password, str):
                password = password.encode("utf-8")
            salt = os.urandom(16)
            dk = hashlib.pbkdf2_hmac("sha256", password, salt, self.iterations)
            return "pbkdf2_sha256$%d$%s$%s" % (
                self.iterations,
                binascii.hexlify(salt).decode(),
                binascii.hexlify(dk).decode(),
            )

        def verify(self, password, hashed):
            try:
                if isinstance(password, str):
                    password = password.encode("utf-8")
                parts = hashed.split("$", 3)
                if len(parts) != 4:
                    return False
                algo, iter_s, salt_hex, dk_hex = parts
                iterations = int(iter_s)
                salt = binascii.unhexlify(salt_hex)
                dk = binascii.unhexlify(dk_hex)
                new_dk = hashlib.pbkdf2_hmac("sha256", password, salt, iterations)
                return hmac.compare_digest(new_dk, dk)
            except Exception:
                return False

engine = create_engine("sqlite:///./users.db")
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)

Base.metadata.create_all(bind=engine)
