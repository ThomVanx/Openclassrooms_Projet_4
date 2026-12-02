"""Base Model"""
import uuid


class BaseModel:
    """Base of all the models."""

    def __init__(self, model_id: str = None):
        """Create unique id or use existing one."""
        self.model_id = model_id if model_id is not None else str(uuid.uuid4())

    def to_dict(self):
        """Converts class info into a dictionary."""
        return {"model_id": self.model_id}
