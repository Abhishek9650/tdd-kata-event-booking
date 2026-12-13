
import { useEffect, useState, useCallback } from "react";
import {
  Ticket,
  CalendarDays,
  MapPin,
  XCircle,
  RefreshCw,
  CheckCircle2,
  Clock3,
  Receipt,
  Sparkles,
} from "lucide-react";
import api from "./api";
import "./MyBookings.css";

function MyBookings() {
  const [bookings, setBookings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [cancellingId, setCancellingId] = useState(null);

  // Fetch the latest bookings from the backend
  const fetchBookings = useCallback(async (showLoader = true) => {
    try {
      if (showLoader) setLoading(true);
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
      if (showLoader) setLoading(false);
    }
  }, []);

  // Initial load + automatic refresh after a successful booking
  useEffect(() => {
    fetchBookings();

    const handleBookingUpdate = () => {
      setMessage("Your bookings have been updated.");
      fetchBookings(false);
    };

    window.addEventListener(
      "snapseat:booking-updated",
      handleBookingUpdate
    );

    return () => {
      window.removeEventListener(
        "snapseat:booking-updated",
        handleBookingUpdate
      );
    };
  }, [fetchBookings]);

  // Cancel a booking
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

      // Refresh bookings and event availability without reloading the page
      await fetchBookings(false);

      window.dispatchEvent(
        new Event("snapseat:booking-updated")
      );
    } catch (err) {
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
    <section className="my-bookings-section" id="my-bookings">
      <div className="container">

        {/* SECTION HEADER */}
        <div className="my-bookings-header">
          <div>
            <span className="bookings-eyebrow">
              <Sparkles size={14} />
              YOUR SNAPSEAT ACCOUNT
            </span>

            <h2 className="bookings-heading">
              My <span>Bookings.</span>
            </h2>

            <p className="bookings-description">
              Your favourite experiences, all in one place.
            </p>
          </div>

          <button
            className="bookings-refresh"
            onClick={() => fetchBookings()}
            disabled={loading}
          >
            <RefreshCw
              size={17}
              className={loading ? "spin-icon" : ""}
            />
            <span>Refresh</span>
          </button>
        </div>

        {/* SUCCESS MESSAGE */}
        {message && (
          <div className="booking-notice">
            <CheckCircle2 size={18} />
            {message}
          </div>
        )}

        {/* LOADING */}
        {loading && (
          <div className="bookings-loading">
            <div className="spinner-border" role="status" />
            <p>Loading your tickets...</p>
          </div>
        )}

        {/* ERROR */}
        {!loading && error && (
          <div className="bookings-error">
            <XCircle size={19} />
            {error}
          </div>
        )}

        {/* EMPTY STATE */}
        {!loading && !error && bookings.length === 0 && (
          <div className="bookings-empty">
            <div className="empty-ticket-icon">
              <Ticket size={38} />
            </div>

            <h3>No bookings yet</h3>

            <p>
              Your next great experience is waiting.
              Explore events and book your first ticket!
            </p>
          </div>
        )}

        {/* BOOKING LIST */}
        {!loading && !error && bookings.length > 0 && (
          <>
            <div className="booking-count">
              <span>
                {bookings.length}{" "}
                {bookings.length === 1 ? "booking" : "bookings"}
              </span>

              <span className="booking-count-dot" />

              <span>Your ticket collection</span>
            </div>

            <div className="row g-4">
              {bookings.map((booking) => (
                <div
                  className="col-md-6 col-xl-4"
                  key={booking.id}
                >
                  <article className="snap-booking-card">

                    {/* CARD HEADER */}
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

                    {/* EVENT NAME */}
                    <h3 className="booking-event-name">
                      {booking.event_name || "Event booking"}
                    </h3>

                    {/* BOOKING DATE */}
                    <div className="booking-detail">
                      <CalendarDays size={18} />

                      <div>
                        <span>Booking date</span>
                        <strong>
                          {formatDate(booking.booking_date)}
                        </strong>
                      </div>
                    </div>

                    {/* TICKETS */}
                    <div className="booking-detail">
                      <Ticket size={18} />

                      <div>
                        <span>Tickets booked</span>
                        <strong>
                          {booking.tickets}{" "}
                          {booking.tickets === 1
                            ? "ticket"
                            : "tickets"}
                        </strong>
                      </div>
                    </div>

                    {/* REFERENCE */}
                    <div className="booking-detail">
                      <MapPin size={18} />

                      <div>
                        <span>Event reference</span>
                        <strong className="booking-reference">
                          {booking.event_id || "Unavailable"}
                        </strong>
                      </div>
                    </div>

                    {/* TOTAL PRICE */}
                    <div className="booking-price">
                      <div>
                        <span>Total amount</span>

                        <strong>
                          ₹
                          {Number(
                            booking.total_price || 0
                          ).toLocaleString("en-IN")}
                        </strong>
                      </div>

                      <Receipt size={23} />
                    </div>

                    {/* CANCEL BUTTON */}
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

                    {/* CANCELLED STATE */}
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
