
class BookingService:

    def __init__(self, booking_repository):
        self.booking_repository = booking_repository

    def book_tickets(self, event_id, tickets, current_user):

        if not isinstance(tickets, int) or isinstance(tickets, bool):
            raise ValueError("Ticket count must be a whole number")

        if tickets < 1:
            raise ValueError("You must book at least 1 ticket")

        return self.booking_repository.create_booking(
            event_id,
            tickets,
            current_user["email"]
        )
    def get_user_bookings(self, current_user):
        return self.booking_repository.get_user_bookings(
            current_user["email"]
        )    

    def cancel_booking(self, booking_id, current_user):
        return self.booking_repository.cancel_booking(
            booking_id,
            current_user["email"]
        )