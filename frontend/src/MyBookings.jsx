
import { useEffect, useState } from "react";
import {
  Ticket,
  CalendarDays,
  MapPin,
  XCircle,
  RefreshCw,
  CheckCircle2,
  Clock3,
  Receipt,
} from "lucide-react";
import api from "./api";
import "./MyBookings.css";

function MyBookings() {
  const [bookings, setBookings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [cancellingId, setCancellingId] = useState(null);

  const fetchBookings = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await api.get("/bookings/me");
      setBookings(Array.isArray(response.data) ? response.data : []);
    } catch (err) {
      setError(
        err.response?.data?.detail || "Unable to load your bookings."
      );
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchBookings();
  }, []);

  const cancelBooking = async (bookingId) => {
    const confirmed = window.confirm(
      "Are you sure you want to cancel this booking?"
    );

    if (!confirmed) return;

    try {
      setCancellingId(bookingId);
      setMessage("");

      await api.patch(`/bookings/${bookingId}/cancel`);

      setMessage("Your booking has been cancelled successfully.");
      await fetchBookings();

      // Refresh event availability after cancellation.
      setTimeout(() => window.location.reload(), 1200);
    } catch (err) {
      setMessage(
        err.response?.data?.detail || "Unable to cancel this booking."
      );
    } finally {
      setCancellingId(null);
    }
  };

  const formatDate = (date) => {
    if (!date) return "Date unavailable";

    const parsed = new Date(date);

    if (Number.isNaN(parsed.getTime())) return "Date unavailable";

    return parsed.toLocaleString("en-IN", {
      dateStyle: "medium",
      timeStyle: "short",
    });
  };

  return (
    <section className="my-bookings-section" id="my-bookings">
      <div className="container">
        <div className="my-bookings-header">
          <div>
            <span className="bookings-eyebrow">YOUR SNAPSEAT ACCOUNT</span>
            <h2 className="bookings-heading">My Bookings</h2>
            <p className="bookings-description">
              All your event tickets, together in one place.
            </p>
          </div>

          <button
            className="bookings-refresh"
            onClick={fetchBookings}
            disabled={loading}
          >
            <RefreshCw size={17} className={loading ? "spin-icon" : ""} />
            <span>Refresh</span>
          </button>
        </div>

        {message && (
          <div className="booking-notice">
            {message}
          </div>
        )}

        {loading && (
          <div className="bookings-loading">
            <div className="spinner-border text-primary" role="status" />
            <p>Loading your tickets...</p>
          </div>
        )}

        {!loading && error && (
          <div className="bookings-error">{error}</div>
        )}

        {!loading && !error && bookings.length === 0 && (
          <div className="bookings-empty">
            <div className="empty-ticket-icon">
              <Ticket size={38} />
            </div>
            <h3>No bookings yet</h3>
            <p>
              Your next great experience is waiting. Explore events and
              book your first ticket!
            </p>
          </div>
        )}

        {!loading && !error && bookings.length > 0 && (
          <>
            <div className="booking-count">
              <span>
                {bookings.length} {bookings.length === 1 ? "booking" : "bookings"}
              </span>
              <span className="booking-count-dot" />
              <span>Your ticket collection</span>
            </div>

            <div className="row g-4">
              {bookings.map((booking) => (
                <div className="col-md-6 col-xl-4" key={booking.id}>
                  <article className="snap-booking-card">
                    <div className="booking-card-top">
                      <div className="booking-ticket-icon">
                        <Ticket size={24} />
                      </div>

                      <span
                        className={`booking-status ${
                          booking.status === "confirmed"
                            ? "status-confirmed"
                            : "status-cancelled"
                        }`}
                      >
                        {booking.status === "confirmed" ? (
                          <CheckCircle2 size={14} />
                        ) : (
                          <XCircle size={14} />
                        )}
                        {booking.status}
                      </span>
                    </div>

                    <h3 className="booking-event-name">
                      {booking.event_name || "Event booking"}
                    </h3>

                    <div className="booking-detail">
                      <CalendarDays size={17} />
                      <div>
                        <span>Booking date</span>
                        <strong>{formatDate(booking.booking_date)}</strong>
                      </div>
                    </div>

                    <div className="booking-detail">
                      <Ticket size={17} />
                      <div>
                        <span>Tickets booked</span>
                        <strong>
                          {booking.tickets} {booking.tickets === 1 ? "ticket" : "tickets"}
                        </strong>
                      </div>
                    </div>

                    <div className="booking-detail">
                      <MapPin size={17} />
                      <div>
                        <span>Booking reference</span>
                        <strong className="booking-reference">
                          {booking.event_id || "Unavailable"}
                        </strong>
                      </div>
                    </div>

                    <div className="booking-price">
                      <div>
                        <span>Total amount</span>
                        <strong>₹{Number(booking.total_price || 0).toLocaleString("en-IN")}</strong>
                      </div>
                      <Receipt size={22} />
                    </div>

                    {booking.status === "confirmed" && (
                      <button
                        className="booking-cancel-button"
                        onClick={() => cancelBooking(booking.id)}
                        disabled={cancellingId === booking.id}
                      >
                        <XCircle size={17} />
                        {cancellingId === booking.id
                          ? "Cancelling..."
                          : "Cancel booking"}
                      </button>
                    )}

                    {booking.status === "cancelled" && (
                      <div className="cancelled-note">
                        <Clock3 size={16} />
                        This booking has been cancelled.
                      </div>
                    )}
                  </article>
                </div>
              ))}
            </div>
          </>
        )}
      </div>
    </section>
  );
}

export default MyBookings;
