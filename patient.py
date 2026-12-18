
class Patient:
    def __init__(self, fin, name, urgency, registered_at, complaint, arrival_order):
        self.fin = fin
        self.name = name
        self.urgency = urgency

        self.registered_at = registered_at
        self.complaint = complaint
        self.arrival_order = arrival_order

    def get_priority(self):
        return (self.urgency, -self.arrival_order)

    def __str__(self):
        
        return (
            f"FIN: {self.fin} | "
            f"Name: {self.name} | "
            f"Urgency: {self.urgency} | "
            f"Time: {self.registered_at}"
        )
