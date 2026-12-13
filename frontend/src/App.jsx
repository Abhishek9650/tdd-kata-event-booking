
import { useEffect, useState } from "react";
import api from "./api";
import Auth from "./Auth";
import MyBookings from "./MyBookings";

import {
  Search,
  MapPin,
  CalendarDays,
  Ticket,
  User,
  Music,
  Code,
  Trophy,
  Palette,
  ArrowRight,
  RefreshCw,
  LayoutDashboard,
  Plus,
  Pencil,
  Trash2,
  X,
  LogOut,
  ShieldCheck,
} from "lucide-react";

import "./App.css";

const categoryStyles = {
  technology: { icon: Code, color: "technology" },
  music: { icon: Music, color: "music" },
  sports: { icon: Trophy, color: "sports" },
  arts: { icon: Palette, color: "arts" },
};

function getCategoryStyle(category) {
  const key = category?.toLowerCase();

  return (
    categoryStyles[key] || {
      icon: Ticket,
      color: "technology",
    }
  );
}

function formatEventDate(date) {
  if (!date) return "Date unavailable";

  const parsedDate = new Date(date);

  if (Number.isNaN(parsedDate.getTime())) {
    return "Date unavailable";
  }

  return parsedDate.toLocaleString("en-IN", {
    day: "numeric",
    month: "long",
    year: "numeric",
    hour: "numeric",
    minute: "2-digit",
  });
}

// Convert an event date into a value suitable for datetime-local input.
function toDateTimeLocal(date) {
  if (!date) return "";

  const parsedDate = new Date(date);

  if (Number.isNaN(parsedDate.getTime())) return "";

  const offset = parsedDate.getTimezoneOffset() * 60000;

  return new Date(parsedDate.getTime() - offset)
    .toISOString()
    .slice(0, 16);
}

// ADMIN DASHBOARD
function AdminDashboard({ events, onRefresh }) {
  const emptyForm = {
    name: "",
    venue: "",
    category: "Technology",
    date: "",
    price: "",
    total_seats: "",
  };

  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [messageType, setMessageType] = useState("success");
  const [addingSeatsEvent, setAddingSeatsEvent] = useState(null);
  const [seatsToAdd, setSeatsToAdd] = useState("1");
  const [addingSeatsLoading, setAddingSeatsLoading] = useState(false);

  const resetForm = () => {
    setForm(emptyForm);
    setEditingId(null);
  };

  const handleChange = (e) => {
    const { name, value } = e.target;

    setForm((previous) => ({
      ...previous,
      [name]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    setMessage("");

    const price = Number(form.price);
    const totalSeats = Number(form.total_seats);

    if (!Number.isFinite(price) || price < 0) {
      setMessageType("danger");
      setMessage("Please enter a valid event price.");
      return;
    }

    if (!Number.isInteger(totalSeats) || totalSeats < 1) {
      setMessageType("danger");
      setMessage("Total seats must be a positive whole number.");
      return;
    }

    try {
      setLoading(true);

      const eventData = {
        name: form.name.trim(),
        venue: form.venue.trim(),
        category: form.category,
        date: new Date(form.date).toISOString(),
        price,
        total_seats: totalSeats,
      };

      if (editingId) {
        await api.put(`/events/${editingId}`, eventData);
        setMessage("Event updated successfully!");
      } else {
        await api.post("/events", eventData);
        setMessage("Event created successfully!");
      }

      setMessageType("success");
      resetForm();
      await onRefresh();
    } catch (err) {
      setMessageType("danger");
      setMessage(
        err.response?.data?.detail ||
          "Unable to save event. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleEdit = (event) => {
    setEditingId(event.id);

    setForm({
      name: event.name || "",
      venue: event.venue || "",
      category: event.category || "Technology",
      date: toDateTimeLocal(event.date),
      price: String(event.price ?? ""),
      total_seats: String(event.total_seats ?? ""),
    });

    setMessage("");
    document.getElementById("admin-dashboard")?.scrollIntoView({
      behavior: "smooth",
    });
  };

  const handleDelete = async (event) => {
    const confirmed = window.confirm(
      `Are you sure you want to delete "${event.name}"?`
    );

    if (!confirmed) return;

    try {
      setLoading(true);
      setMessage("");

      await api.delete(`/events/${event.id}`);

      setMessageType("success");
      setMessage("Event deleted successfully!");

      if (editingId === event.id) {
        resetForm();
      }

      await onRefresh();
    } catch (err) {
      setMessageType("danger");
      setMessage(
        err.response?.data?.detail ||
          "Unable to delete event. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleAddSeats = async (e) => {
    e.preventDefault();

    const seats = Number(seatsToAdd);

    if (!Number.isInteger(seats) || seats < 1) {
      setMessageType("danger");
      setMessage("Please enter a positive whole number of seats.");
      return;
    }

    try {
      setAddingSeatsLoading(true);
      setMessage("");

      await api.post(`/events/${addingSeatsEvent.id}/add-seats`, {
        seats,
      });

      setMessageType("success");
      setMessage(`${seats} seats added successfully to ${addingSeatsEvent.name}!`);
      setAddingSeatsEvent(null);
      setSeatsToAdd("1");
      await onRefresh();
    } catch (err) {
      setMessageType("danger");
      setMessage(
        err.response?.data?.detail ||
          "Unable to add seats. Please try again."
      );
    } finally {
      setAddingSeatsLoading(false);
    }
  };

  return (
    <section
      className="container py-5"
      id="admin-dashboard"
    >
      <div className="d-flex flex-wrap justify-content-between align-items-center gap-3 mb-4">
        <div>
          <p className="section-subtitle">ADMINISTRATION</p>
          <h2 className="section-title">
            <LayoutDashboard size={28} className="me-2" />
            Admin Dashboard
          </h2>
          <p className="text-secondary mb-0">
            Manage events and ticket availability.
          </p>
        </div>

        <span className="badge bg-dark p-3">
          <ShieldCheck size={16} className="me-1" />
          Administrator
        </span>
      </div>

      {message && (
        <div className={`alert alert-${messageType}`}>
          {message}
        </div>
      )}

      <div className="row g-4">
        {/* EVENT FORM */}
        <div className="col-lg-5">
          <div className="card border-0 shadow-sm rounded-4 p-4">
            <div className="d-flex justify-content-between align-items-center mb-4">
              <h5 className="fw-bold mb-0">
                {editingId ? "Edit Event" : "Create New Event"}
              </h5>

              {editingId && (
                <button
                  type="button"
                  className="btn btn-sm btn-outline-secondary"
                  onClick={resetForm}
                >
                  <X size={16} /> Cancel
                </button>
              )}
            </div>

            <form onSubmit={handleSubmit}>
              <div className="mb-3">
                <label className="form-label fw-semibold">
                  Event Name
                </label>
                <input
                  type="text"
                  name="name"
                  className="form-control"
                  placeholder="Enter event name"
                  value={form.name}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="mb-3">
                <label className="form-label fw-semibold">
                  Venue
                </label>
                <input
                  type="text"
                  name="venue"
                  className="form-control"
                  placeholder="Enter venue"
                  value={form.venue}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="mb-3">
                <label className="form-label fw-semibold">
                  Category
                </label>
                <select
                  name="category"
                  className="form-select"
                  value={form.category}
                  onChange={handleChange}
                  required
                >
                  <option value="Technology">Technology</option>
                  <option value="Music">Music</option>
                  <option value="Sports">Sports</option>
                  <option value="Arts">Arts</option>
                </select>
              </div>

              <div className="mb-3">
                <label className="form-label fw-semibold">
                  Event Date and Time
                </label>
                <input
                  type="datetime-local"
                  name="date"
                  className="form-control"
                  value={form.date}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="row">
                <div className="col-6 mb-3">
                  <label className="form-label fw-semibold">
                    Ticket Price (₹)
                  </label>
                  <input
                    type="number"
                    name="price"
                    className="form-control"
                    min="0"
                    step="0.01"
                    value={form.price}
                    onChange={handleChange}
                    required
                  />
                </div>

                <div className="col-6 mb-3">
                  <label className="form-label fw-semibold">
                    Total Seats
                  </label>
                  <input
                    type="number"
                    name="total_seats"
                    className="form-control"
                    min="1"
                    step="1"
                    value={form.total_seats}
                    onChange={handleChange}
                    required
                  />
                </div>
              </div>

              <button
                type="submit"
                className="btn btn-primary w-100 py-2"
                disabled={loading}
              >
                {loading ? (
                  "Please wait..."
                ) : editingId ? (
                  <>
                    <Pencil size={17} className="me-2" />
                    Update Event
                  </>
                ) : (
                  <>
                    <Plus size={18} className="me-2" />
                    Create Event
                  </>
                )}
              </button>
            </form>
          </div>
        </div>

        {/* EVENT MANAGEMENT TABLE */}
        <div className="col-lg-7">
          <div className="card border-0 shadow-sm rounded-4 p-4">
            <div className="d-flex justify-content-between align-items-center mb-4">
              <h5 className="fw-bold mb-0">
                Manage Events
              </h5>

              <span className="badge bg-primary">
                {events.length} Events
              </span>
            </div>

            {events.length === 0 ? (
              <div className="text-center py-5">
                <Ticket size={40} className="text-secondary mb-3" />
                <p className="text-secondary">
                  No events available yet.
                </p>
              </div>
            ) : (
              <div className="table-responsive">
                <table className="table align-middle">
                  <thead>
                    <tr>
                      <th>Event</th>
                      <th>Price</th>
                      <th>Seats Available</th>
                      <th>Actions</th>
                    </tr>
                  </thead>

                  <tbody>
                    {events.map((event) => (
                      <tr key={event.id}>
                        <td>
                          <strong>{event.name}</strong>
                          <small className="d-block text-secondary">
                            {event.category}
                          </small>
                        </td>

                        <td>₹{event.price}</td>

                        <td>
                          {event.available_seats ?? 0}
                        </td>

                        <td>
                          <div className="d-flex gap-2 flex-wrap">
                            <button
                              type="button"
                              className="btn btn-sm btn-outline-success"
                              title="Add seats"
                              onClick={() => {
                                setAddingSeatsEvent(event);
                                setSeatsToAdd("1");
                                setMessage("");
                              }}
                              disabled={loading || addingSeatsLoading}
                            >
                              <Plus size={15} />
                            </button>

                            <button
                              type="button"
                              className="btn btn-sm btn-outline-primary"
                              title="Edit event"
                              onClick={() => handleEdit(event)}
                            >
                              <Pencil size={15} />
                            </button>

                            <button
                              type="button"
                              className="btn btn-sm btn-outline-danger"
                              title="Delete event"
                              onClick={() => handleDelete(event)}
                              disabled={loading}
                            >
                              <Trash2 size={15} />
                            </button>
                          </div>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}

            <button
              type="button"
              className="btn btn-outline-secondary mt-3"
              onClick={onRefresh}
            >
              <RefreshCw size={16} className="me-2" />
              Refresh Events
            </button>
          </div>
        </div>
      </div>

      {/* ADD SEATS MODAL */}
      {addingSeatsEvent && (
        <div className="auth-overlay">
          <div className="auth-card">
            <button
              type="button"
              className="auth-close"
              onClick={() => setAddingSeatsEvent(null)}
              disabled={addingSeatsLoading}
              aria-label="Close"
            >
              ×
            </button>

            <h3 className="fw-bold mb-2">Add More Seats</h3>
            <p className="text-secondary mb-3">
              Event: <strong>{addingSeatsEvent.name}</strong>
            </p>

            <div className="bg-light rounded p-3 mb-3">
              <div className="d-flex justify-content-between">
                <span>Total seats</span>
                <strong>{addingSeatsEvent.total_seats}</strong>
              </div>
              <div className="d-flex justify-content-between mt-2">
                <span>Available seats</span>
                <strong>{addingSeatsEvent.available_seats}</strong>
              </div>
            </div>

            <form onSubmit={handleAddSeats}>
              <div className="mb-3">
                <label className="form-label fw-semibold">
                  Number of additional seats
                </label>
                <input
                  type="number"
                  className="form-control"
                  min="1"
                  step="1"
                  value={seatsToAdd}
                  onChange={(e) => setSeatsToAdd(e.target.value)}
                  disabled={addingSeatsLoading}
                  required
                  autoFocus
                />
              </div>

              <button
                type="submit"
                className="btn btn-success w-100 py-2"
                disabled={
                  addingSeatsLoading ||
                  !Number.isInteger(Number(seatsToAdd)) ||
                  Number(seatsToAdd) < 1
                }
              >
                {addingSeatsLoading ? "Adding seats..." : "Add Seats"}
              </button>
            </form>
          </div>
        </div>
      )}
    </section>
  );
}


// MAIN APPLICATION
function App() {
  const [events, setEvents] = useState([]);
  const [search, setSearch] = useState("");
  const [category, setCategory] = useState("All");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Authentication state
  const [showAuth, setShowAuth] = useState(false);

  const [currentUser, setCurrentUser] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem("user"));
    } catch {
      return null;
    }
  });

  // Booking state
  const [selectedEvent, setSelectedEvent] = useState(null);
  const [ticketCount, setTicketCount] = useState(1);
  const [bookingLoading, setBookingLoading] = useState(false);
  const [bookingMessage, setBookingMessage] = useState("");
  const [bookingSuccess, setBookingSuccess] = useState(false);

  // Fetch events from backend
  const fetchEvents = async () => {
    try {
      setLoading(true);
      setError("");

      const response = await api.get("/events");

      setEvents(Array.isArray(response.data) ? response.data : []);
    } catch (err) {
      console.error("Error fetching events:", err);

      setError(
        err.response?.data?.detail ||
          "Unable to load events. Please check whether the backend is running."
      );
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchEvents();
  }, []);

  // Verify stored login details against the backend.
  useEffect(() => {
    const verifyUser = async () => {
      const token = localStorage.getItem("access_token");

      if (!token) {
        setCurrentUser(null);
        return;
      }

      try {
        const response = await api.get("/auth/me");
        setCurrentUser(response.data);
        localStorage.setItem("user", JSON.stringify(response.data));
      } catch {
        localStorage.removeItem("access_token");
        localStorage.removeItem("user");
        setCurrentUser(null);
      }
    };

    verifyUser();
  }, []);

  // Open booking popup
  const openBooking = (event) => {
    if (!currentUser) {
      setShowAuth(true);
      return;
    }

    setSelectedEvent(event);
    setTicketCount(1);
    setBookingMessage("");
    setBookingSuccess(false);
  };


// Confirm ticket booking
const confirmBooking = async () => {
  if (!selectedEvent) return;

  const tickets = Number(ticketCount);

  if (
    !Number.isInteger(tickets) ||
    tickets < 1 ||
    tickets > selectedEvent.available_seats
  ) {
    setBookingMessage("Please enter a valid number of tickets.");
    return;
  }

  try {
    setBookingLoading(true);
    setBookingMessage("");
    setBookingSuccess(false);

    await api.post(
      `/bookings/events/${selectedEvent.id}/book`,
      { tickets }
    );

    setBookingSuccess(true);
    setBookingMessage("Booking confirmed successfully!");

    // Refresh event availability
    await fetchEvents();

    // Refresh My Bookings
    window.dispatchEvent(
      new Event("snapseat:booking-updated")
    );

    // Close the booking modal after success
    setTimeout(() => {
      setSelectedEvent(null);
      setBookingMessage("");
      setBookingSuccess(false);
    }, 1800);

  } catch (err) {
    setBookingSuccess(false);

    setBookingMessage(
      err.response?.data?.detail ||
      "Booking failed. Please try again."
    );

  } finally {
    setBookingLoading(false);
  }
};

  // Logout function
  const handleLogout = () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("user");

    setCurrentUser(null);
    setSelectedEvent(null);
    setShowAuth(false);
  };

  // Search and category filtering
  const filteredEvents = events.filter((event) => {
    const eventName = (event.name || "").toLowerCase();
    const eventVenue = (event.venue || "").toLowerCase();
    const eventCategory = (event.category || "").toLowerCase();

    const matchesSearch =
      eventName.includes(search.toLowerCase()) ||
      eventVenue.includes(search.toLowerCase());

    const matchesCategory =
      category === "All" ||
      eventCategory === category.toLowerCase();

    return matchesSearch && matchesCategory;
  });

  const isAdmin = currentUser?.role === "admin";

  return (
    <div className="app-container">
      {/* PREMIUM SNAPSEAT NAVBAR */}
      <nav className="ss-navbar navbar navbar-expand-lg">
        <div className="container">
          <a className="navbar-brand ss-brand" href="#home" aria-label="SnapSeat home">
            <span className="ss-brand-mark"><Ticket size={22} strokeWidth={2.5} /></span>
            <span>Snap<span>Seat</span></span>
          </a>

          <button
            className="navbar-toggler ss-toggler"
            type="button"
            data-bs-toggle="collapse"
            data-bs-target="#mainNavbar"
            aria-controls="mainNavbar"
            aria-expanded="false"
            aria-label="Toggle navigation"
          >
            <span className="navbar-toggler-icon"></span>
          </button>

          <div className="collapse navbar-collapse" id="mainNavbar">
            <div className="navbar-nav ms-auto align-items-lg-center gap-lg-4">
              <a className="nav-link" href="#home">Home</a>
              <a className="nav-link" href="#events">Events</a>
              <a className="nav-link" href="#categories">Categories</a>
              {currentUser && <a className="nav-link" href="#my-bookings">My Bookings</a>}
              {isAdmin && <a className="nav-link" href="#admin-dashboard"><LayoutDashboard size={15} className="me-1" /> Admin</a>}
              {currentUser ? (
                <div className="d-flex align-items-center gap-2 ss-account">
                  <span className="ss-user-name"><User size={16} className="me-1" />{currentUser.name || currentUser.email}</span>
                  <button className="ss-button ss-button-outline" onClick={handleLogout}><LogOut size={15} className="me-1" /> Logout</button>
                </div>
              ) : (
                <button className="ss-button ss-button-outline" onClick={() => setShowAuth(true)}>Login</button>
              )}
              {!currentUser && <a className="ss-button ss-button-primary" href="#events">Get Started <ArrowRight size={16} /></a>}
            </div>
          </div>
        </div>
      </nav>

      {/* PREMIUM HERO */}
      <section className="ss-hero" id="home">
        <div className="ss-glow ss-glow-one"></div>
        <div className="ss-glow ss-glow-two"></div>
        <div className="container ss-hero-inner">
          <div className="row align-items-center gy-5">
            <div className="col-lg-6 ss-hero-copy">
              <div className="ss-eyebrow"><span className="ss-live-dot"></span> BOOK EVENTS. LIVE EXPERIENCES.</div>
              <h1>Your Moment.<br />Your <span>Seat.</span></h1>
              <p>Discover amazing events, book your tickets in seconds, and create unforgettable memories.</p>
              <div className="d-flex flex-wrap gap-3 ss-hero-actions">
                <a href="#events" className="ss-button ss-button-primary ss-button-large">Explore Events <ArrowRight size={18} /></a>
                <a href="#why-snapseat" className="ss-button ss-button-outline ss-button-large"><Ticket size={17} /> How It Works</a>
              </div>
              <div className="ss-benefits" id="why-snapseat">
                <span><Ticket size={17} /> Instant Booking</span>
                <span><ShieldCheck size={18} /> Secure Accounts</span>
                <span><CalendarDays size={17} /> Live Availability</span>
              </div>
            </div>
            <div className="col-lg-6">
              <div className="ss-ticket-stage" aria-label="SnapSeat event ticket illustration">
                <div className="ss-orbit ss-orbit-one"></div>
                <div className="ss-orbit ss-orbit-two"></div>
                <div className="ss-ticket-glow"></div>
                <div className="ss-ticket-visual">
                  <div className="ss-ticket-photo">
                    <div className="ss-stage-lights"></div>
                    <div className="ss-crowd">✦　✦　✦　✦　✦</div>
                    <span className="ss-ticket-caption">MAKE IT A NIGHT TO REMEMBER</span>
                  </div>
                  <div className="ss-ticket-stub">
                    <span className="ss-stub-brand">SnapSeat</span>
                    <div className="ss-qr-grid"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
                    <small>ADMIT ONE</small>
                  </div>
                </div>
                <div className="ss-float-tag"><span className="ss-live-dot"></span> Your next experience awaits</div>
              </div>
            </div>
          </div>

          <div className="ss-stats row g-0">
            <div className="col-6 col-lg-3 ss-stat"><CalendarDays /><div><strong>{events.length}+</strong><span>Events listed</span></div></div>
            <div className="col-6 col-lg-3 ss-stat"><Ticket /><div><strong>{events.reduce((sum, event) => sum + Number(event.available_seats || 0), 0)}+</strong><span>Seats available</span></div></div>
            <div className="col-6 col-lg-3 ss-stat"><MapPin /><div><strong>{new Set(events.map(event => event.venue).filter(Boolean)).size}+</strong><span>Venues</span></div></div>
            <div className="col-6 col-lg-3 ss-stat"><ShieldCheck /><div><strong>Easy</strong><span>Secure booking</span></div></div>
          </div>
        </div>
      </section>

      {/* EVENT CATEGORIES */}
      <section className="ss-category-section" id="categories">
        <div className="container">
          <div className="ss-section-heading text-center">
            <span className="ss-section-kicker">EXPLORE BY CATEGORY</span>
            <h2>Find Events You’ll Love</h2>
            <p>From tech talks to music nights, discover experiences that match your vibe.</p>
          </div>
          <div className="row g-3 ss-category-grid">
            {[
              { name: "Technology", icon: Code, style: "technology" },
              { name: "Music", icon: Music, style: "music" },
              { name: "Sports", icon: Trophy, style: "sports" },
              { name: "Arts & Culture", icon: Palette, style: "arts" },
            ].map(({ name, icon: CategoryIcon, style }) => (
              <div className="col-6 col-md-3" key={name}>
                <button className={`ss-category-tile ${style}`} onClick={() => { setCategory(name === "Arts & Culture" ? "Arts" : name); document.getElementById("events")?.scrollIntoView({ behavior: "smooth" }); }}>
                  <CategoryIcon size={29} />
                  <span>{name}</span>
                </button>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ADMIN DASHBOARD */}
      {isAdmin && (
        <AdminDashboard
          events={events}
          onRefresh={fetchEvents}
        />
      )}

      {/* EVENTS SECTION */}
      <main className="container ss-events-section py-5" id="events">
        <div className="d-flex flex-wrap justify-content-between align-items-end mb-4 gap-3">
          <div>
            <p className="ss-section-kicker">FEATURED EXPERIENCES</p>
            <h2 className="ss-events-title">Upcoming Events</h2>
          </div>

          <span className="text-secondary">
            {loading
              ? "Loading events..."
              : `${filteredEvents.length} events available`}
          </span>
        </div>

        {/* SEARCH AND FILTER */}
        <div className="search-panel ss-search-panel shadow-sm p-3 mb-4">
          <div className="row g-3 align-items-center">
            <div className="col-lg-8">
              <div className="search-input">
                <Search size={20} />

                <input
                  type="text"
                  className="form-control border-0 shadow-none"
                  placeholder="Search events or venues..."
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                />
              </div>
            </div>

            <div className="col-lg-4">
              <select
                className="form-select border-0 shadow-none"
                value={category}
                onChange={(e) => setCategory(e.target.value)}
              >
                <option value="All">All Categories</option>
                <option value="Technology">Technology</option>
                <option value="Music">Music</option>
                <option value="Sports">Sports</option>
                <option value="Arts">Arts</option>
              </select>
            </div>
          </div>
        </div>

        {/* LOADING */}
        {loading && (
          <div className="text-center py-5">
            <div className="spinner-border text-primary" role="status">
              <span className="visually-hidden">Loading...</span>
            </div>

            <p className="text-secondary mt-3">
              Loading upcoming events...
            </p>
          </div>
        )}

        {/* ERROR */}
        {!loading && error && (
          <div className="alert alert-danger d-flex justify-content-between align-items-center">
            <span>{error}</span>

            <button
              className="btn btn-outline-danger btn-sm"
              onClick={fetchEvents}
            >
              <RefreshCw size={15} className="me-1" />
              Retry
            </button>
          </div>
        )}

        {/* EVENT CARDS */}
        {!loading && !error && (
          <div className="row g-4">
            {filteredEvents.map((event) => {
              const style = getCategoryStyle(event.category);
              const EventIcon = style.icon;

              return (
                <div className="col-md-6 col-lg-4" key={event.id}>
                  <div className="event-card ss-event-card h-100">
                    <div className={`event-art ss-event-art ${style.color}`}>
                      <EventIcon size={65} strokeWidth={1.3} />

                      <span className="event-category">
                        {event.category}
                      </span>
                    </div>

                    <div className="ss-event-info p-3 p-lg-4">
                      <h5 className="fw-bold mb-3">
                        {event.name}
                      </h5>

                      <p className="event-info">
                        <CalendarDays size={16} />
                        {formatEventDate(event.date)}
                      </p>

                      <p className="event-info">
                        <MapPin size={16} />
                        {event.venue}
                      </p>

                      <div className="d-flex justify-content-between align-items-center mt-4">
                        <div>
                          <small className="text-secondary">
                            Starting from
                          </small>

                          <h5 className="fw-bold mb-0">
                            ₹{event.price}
                          </h5>
                        </div>

                        <button
                          className="ss-button ss-button-primary ss-book-button"
                          disabled={!event.available_seats}
                          onClick={() => openBooking(event)}
                        >
                          Book <ArrowRight size={15} />
                        </button>
                      </div>

                      <small className="text-secondary d-block mt-3">
                        {event.available_seats} seats available
                      </small>
                    </div>
                  </div>
                </div>
              );
            })}

            {filteredEvents.length === 0 && (
              <div className="col-12 text-center py-5">
                <Ticket size={45} className="text-secondary mb-3" />

                <h5>No events found</h5>

                <p className="text-secondary">
                  Try another search or category.
                </p>
              </div>
            )}
          </div>
        )}
      </main>

      {/* MY BOOKINGS */}
      {currentUser && <MyBookings />}

      {/* FOOTER */}
      <footer className="footer-section py-4">
        <div className="container d-flex flex-wrap justify-content-between gap-2">
          <strong className="ss-footer-brand"><Ticket size={18} /> SnapSeat</strong>
          <span>© 2026 SnapSeat. All rights reserved.</span>
        </div>
      </footer>

      {/* TICKET BOOKING MODAL */}
      {selectedEvent && (
        <div className="auth-overlay">
          <div className="auth-card ss-booking-modal">
            <div className="ss-modal-heading">
              <span className="ss-modal-icon"><Ticket size={22} /></span>
              <div><span className="ss-modal-kicker">RESERVE YOUR EXPERIENCE</span><h3 className="fw-bold mb-0">Book Your Tickets</h3></div>
            </div>
            <button
              className="auth-close ss-modal-close"
              onClick={() => setSelectedEvent(null)}
              disabled={bookingLoading}
            >
              ×
            </button>

            <h5 className="ss-booking-event-title mb-3">
              {selectedEvent.name}
            </h5>

            <p className="ss-booking-meta">
              <MapPin size={16} />
              {selectedEvent.venue}
            </p>

            <p className="ss-booking-meta">
              <CalendarDays size={16} />
              {formatEventDate(selectedEvent.date)}
            </p>

            <div className="mb-3">
              <label className="form-label fw-semibold">
                Number of Tickets
              </label>

              <input
                type="number"
                className="form-control"
                min="1"
                max={selectedEvent.available_seats}
                value={ticketCount}
                disabled={bookingLoading || bookingSuccess}
                onChange={(e) => setTicketCount(e.target.value)}
              />

              <small className="text-secondary">
                Maximum {selectedEvent.available_seats} tickets available
              </small>
            </div>

            <div className="ss-price-summary mb-3">
              <div className="d-flex justify-content-between">
                <span>Price per ticket</span>
                <strong>₹{selectedEvent.price}</strong>
              </div>

              <div className="d-flex justify-content-between mt-2">
                <span>Number of tickets</span>
                <strong>{ticketCount || 0}</strong>
              </div>

              <hr />

              <div className="d-flex justify-content-between">
                <strong>Total Amount</strong>

                <strong className="ss-total-price">
                  ₹
                  {Number(selectedEvent.price) *
                    Number(ticketCount || 0)}
                </strong>
              </div>
            </div>

            {bookingMessage && (
              <div
                className={`alert ss-booking-alert ${
                  bookingSuccess ? "alert-success" : "alert-danger"
                }`}
              >
                {bookingMessage}
              </div>
            )}

            <button
              className="ss-button ss-button-primary ss-confirm-booking w-100"
              disabled={
                bookingLoading ||
                bookingSuccess ||
                !Number.isInteger(Number(ticketCount)) ||
                Number(ticketCount) < 1 ||
                Number(ticketCount) > selectedEvent.available_seats
              }
              onClick={confirmBooking}
            >
              {bookingLoading
                ? "Processing..."
                : bookingSuccess
                ? "Booking Confirmed"
                : "Confirm Booking"}
            </button>
          </div>
        </div>
      )}

      {/* AUTHENTICATION MODAL */}
      {showAuth && (
        <Auth
          onLogin={(user) => {
            setCurrentUser(user);
            fetchEvents();
          }}
          onClose={() => setShowAuth(false)}
        />
      )}
    </div>
  );
}

export default App;
