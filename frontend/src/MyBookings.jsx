
import { useEffect, useState } from "react";
import {
  Ticket,
  CalendarDays,
  MapPin,
  XCircle,
  RefreshCw,
} from "lucide-react";
import api from "./api";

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

      setBookings(
        Array.isArray(response.data) ? response.data : []
      );
    } catch (err) {
      setError(
        err.response?.data?.detail ||
          "Unable to load your bookings."
      );
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchBookings();
  }, []);

  // Cancel booking and refresh the application
  const cancelBooking = async (bookingId) => {
    const confirmed = window.confirm(
      "Are you sure you want to cancel this booking?"
    );

    if (!confirmed) return;

    try {
      setCancellingId(bookingId);
      setMessage("");

      await api.patch(`/bookings/${bookingId}/cancel`);

      setMessage("Booking cancelled successfully!");

      // Refresh the booking list
      await fetchBookings();

      // Refresh Eventify to display updated seat counts
      setTimeout(() => {
        window.location.reload();
      }, 1000);

    } catch (err) {
      console.error("Cancellation error:", err.response || err);

      setMessage(
        err.response?.data?.detail ||
          "Unable to cancel this booking."
      );
    } finally {
      setCancellingId(null);
    }
  };

  const formatDate = (date) => {
    if (!date) return "Date unavailable";

    const parsed = new Date(date);

    if (Number.isNaN(parsed.getTime())) {
      return "Date unavailable";
    }

    return parsed.toLocaleString("en-IN", {
      dateStyle: "medium",
      timeStyle: "short",
    });
  };

  return (
    <section className="container py-5" id="my-bookings">

      {/* Header */}
      <div className="d-flex justify-content-between align-items-center mb-4">
        <div>
          <p className="section-subtitle">YOUR TICKETS</p>
          <h2 className="section-title">My Bookings</h2>
        </div>

        <button
          className="btn btn-outline-primary rounded-pill"
          onClick={fetchBookings}
          disabled={loading}
        >
          <RefreshCw size={16} className="me-2" />
          Refresh
        </button>
      </div>

      {/* Success or Error Message */}
      {message && (
        <div className="alert alert-info">
          {message}
        </div>
      )}

      {/* Loading */}
      {loading && (
        <div className="text-center py-5">
          <div
            className="spinner-border text-primary"
            role="status"
          />

          <p className="text-secondary mt-3">
            Loading bookings...
          </p>
        </div>
      )}

      {/* Error */}
      {!loading && error && (
        <div className="alert alert-danger">
          {error}
        </div>
      )}

      {/* Empty State */}
      {!loading && !error && bookings.length === 0 && (
        <div className="text-center py-5 bg-light rounded-4">
          <Ticket
            size={50}
            className="text-secondary mb-3"
          />

          <h5>No bookings yet</h5>

          <p className="text-secondary">
            Your booked tickets will appear here.
          </p>
        </div>
      )}

      {/* Booking Cards */}
      {!loading && !error && bookings.length > 0 && (
        <div className="row g-4">

          {bookings.map((booking) => (
            <div
              className="col-md-6 col-lg-4"
              key={booking.id}
            >
              <div className="card border-0 shadow-sm h-100 rounded-4">

                <div className="card-body p-4">

                  {/* Booking Header */}
                  <div className="d-flex justify-content-between align-items-start mb-3">

                    <div className="bg-primary-subtle rounded-3 p-3">
                      <Ticket
                        size={25}
                        className="text-primary"
                      />
                    </div>

                    <span
                      className={`badge ${
                        booking.status === "confirmed"
                          ? "bg-success"
                          : "bg-secondary"
                      }`}
                    >
                      {booking.status}
                    </span>

                  </div>

                  <h5 className="fw-bold mb-3">
                    {booking.event_name}
                  </h5>

                  {/* Booking Details */}
                  <p className="text-secondary mb-2">
                    <CalendarDays
                      size={16}
                      className="me-2"
                    />
                    Booked: {formatDate(booking.booking_date)}
                  </p>

                  <p className="text-secondary mb-2">
                    <Ticket
                      size={16}
                      className="me-2"
                    />
                    Tickets: {booking.tickets}
                  </p>

                  <p className="text-secondary mb-2">
                    <MapPin
                      size={16}
                      className="me-2"
                    />
                    Event ID: {booking.event_id}
                  </p>

                  <hr />

                  {/* Total Price */}
                  <div className="d-flex justify-content-between mb-3">
                    <span className="text-secondary">
                      Total paid
                    </span>

                    <strong className="text-primary fs-5">
                      ₹{booking.total_price}
                    </strong>
                  </div>

                  {/* Cancel Button */}
                  {booking.status === "confirmed" && (
                    <button
                      className="btn btn-outline-danger w-100 rounded-pill"
                      onClick={() =>
                        cancelBooking(booking.id)
                      }
                      disabled={cancellingId === booking.id}
                    >
                      <XCircle
                        size={16}
                        className="me-2"
                      />

                      {cancellingId === booking.id
                        ? "Cancelling..."
                        : "Cancel Booking"}
                    </button>
                  )}

                  {/* Cancelled Status */}
                  {booking.status === "cancelled" && (
                    <div className="alert alert-secondary text-center mb-0">
                      This booking has been cancelled.
                    </div>
                  )}

                </div>
              </div>
            </div>
          ))}

        </div>
      )}

    </section>
  );
}

export default MyBookings;
