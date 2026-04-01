from pydantic import BaseModel

class SendEmailSchema(BaseModel):
    email: str