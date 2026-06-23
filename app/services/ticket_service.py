from datetime import datetime


class TicketService:

    def __init__(self):
        self.counter = 1000
        self.tickets = []

    def create_ticket(self, issue):

        self.counter += 1

        ticket = {
            "ticket_id": f"INC{self.counter}",
            "issue": issue,
            "created_at": datetime.now().isoformat(),
            "status": "Open"
        }

        self.tickets.append(ticket)

        return ticket


ticket_service = TicketService()