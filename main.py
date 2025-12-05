from typing import List
from fastapi import FastAPI, HTTPException

from app.ticket_schemas import TicketIn, TicketOut
from app.ai_engine import analyze_ticket
from app.storage import init_db, insert_ticket, list_tickets, get_ticket

app = FastAPI(
    title="AI Support Ticket Automation",
    description="AI-powered ticket classification & reply API for automation tools like n8n, Zapier, Make.",
    version="1.0.0",
)

init_db()

@app.get("/")
def root():
    return {"message": "AI Support Ticket Automation API is running"}

@app.post("/tickets/create", response_model=TicketOut)
def create_ticket(ticket: TicketIn):
    category, priority, ai_reply = analyze_ticket(ticket.subject, ticket.message)
    data = ticket.dict()
    data.update({"category": category, "priority": priority, "ai_reply": ai_reply})
    ticket_id = insert_ticket(data)
    return TicketOut(id=ticket_id, **data)

@app.get("/tickets", response_model=List[TicketOut])
def get_tickets():
    tickets = list_tickets()
    return [TicketOut(**t) for t in tickets]

@app.get("/tickets/{ticket_id}", response_model=TicketOut)
def get_ticket_by_id(ticket_id: int):
    ticket = get_ticket(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return TicketOut(**ticket)
