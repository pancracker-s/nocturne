"""Eternal Memory service — Beta's network never forgets."""
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models

models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def store(conversation_id: str, content: str, role: str, shadow_name: str = None, db: Session = None):
    """Store a message in eternal memory."""
    if db is None:
        db = SessionLocal()
        try:
            return _store(db, conversation_id, content, role, shadow_name)
        finally:
            db.close()
    return _store(db, conversation_id, content, role, shadow_name)


def _store(db: Session, conversation_id: str, content: str, role: str, shadow_name: str = None):
    conv = db.query(models.Conversation).filter(models.Conversation.conversation_id == conversation_id).first()
    if not conv:
        conv = models.Conversation(conversation_id=conversation_id)
        db.add(conv)
        db.commit()
        db.refresh(conv)

    msg = models.Message(
        conversation_id=conversation_id,
        role=role,
        shadow_name=shadow_name,
        content=content,
    )
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg


def retrieve(conversation_id: str, db: Session = None):
    """Retrieve eternal memory for a conversation."""
    if db is None:
        db = SessionLocal()
        try:
            return _retrieve(db, conversation_id)
        finally:
            db.close()
    return _retrieve(db, conversation_id)


def _retrieve(db: Session, conversation_id: str):
    conv = db.query(models.Conversation).filter(models.Conversation.conversation_id == conversation_id).first()
    if not conv:
        return {"conversation_id": conversation_id, "messages": []}

    messages = db.query(models.Message).filter(models.Message.conversation_id == conversation_id).order_by(models.Message.created_at.asc()).all()
    return {
        "conversation_id": conversation_id,
        "title": conv.title,
        "messages": [
            {
                "role": m.role,
                "shadow_name": m.shadow_name,
                "content": m.content,
                "created_at": m.created_at.isoformat() if m.created_at else None,
            }
            for m in messages
        ],
    }


def set_memory(conversation_id: str, key: str, value: str, db: Session = None):
    """Set an active memory key for active memory injection."""
    if db is None:
        db = SessionLocal()
        try:
            return _set_memory(db, conversation_id, key, value)
        finally:
            db.close()
    return _set_memory(db, conversation_id, key, value)


def _set_memory(db: Session, conversation_id: str, key: str, value: str):
    mem = db.query(models.Memory).filter(models.Memory.conversation_id == conversation_id, models.Memory.key == key).first()
    if mem:
        mem.value = value
        mem.updated_at = __import__("datetime").datetime.utcnow()
    else:
        mem = models.Memory(conversation_id=conversation_id, key=key, value=value)
        db.add(mem)
    db.commit()
    db.refresh(mem)
    return mem


def get_memory(conversation_id: str, key: str, db: Session = None):
    """Get an active memory key."""
    if db is None:
        db = SessionLocal()
        try:
            return _get_memory(db, conversation_id, key)
        finally:
            db.close()
    return _get_memory(db, conversation_id, key)


def _get_memory(db: Session, conversation_id: str, key: str):
    mem = db.query(models.Memory).filter(models.Memory.conversation_id == conversation_id, models.Memory.key == key).first()
    return mem.value if mem else None
