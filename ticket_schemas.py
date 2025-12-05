from pydantic import BaseModel, EmailStr

class TicketIn(BaseModel):
    customer_name: str
    customer_email: EmailStr
    subject: str
    message: str

class TicketOut(TicketIn):
    id: int
    category: str
    priority: str
    ai_reply: str
