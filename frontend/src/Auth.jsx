
import { useState } from "react";
import { Ticket, X, ArrowRight, Sparkles } from "lucide-react";
import api from "./api";
import "./Auth.css";

function Auth({ onLogin, onClose }) {
  const [isRegister, setIsRegister] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    try {
      if (isRegister) {
        await api.post("/auth/register", {
          name,
          email,
          password,
        });
      }

      const loginResponse = await api.post("/auth/login", {
        email,
        password,
      });

      const token = loginResponse.data.access_token;
      localStorage.setItem("access_token", token);

      const userResponse = await api.get("/auth/me");
      const user = userResponse.data;

      localStorage.setItem("user", JSON.stringify(user));

      onLogin(user);
      onClose();
    } catch (err) {
      localStorage.removeItem("access_token");
      localStorage.removeItem("user");

      setError(
        err.response?.data?.detail ||
        "Authentication failed. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-overlay" onMouseDown={onClose}>
      <div
        className="auth-card"
        onMouseDown={(e) => e.stopPropagation()}
      >
        <button
          className="auth-close"
          onClick={onClose}
          aria-label="Close"
          type="button"
        >
          <X size={21} />
        </button>

        <div className="auth-brand">
          <div className="auth-brand-icon">
            <Ticket size={25} />
          </div>
          <span>SnapSeat</span>
        </div>

        <div className="auth-heading">
          <div className="auth-eyebrow">
            <Sparkles size={14} />
            YOUR NEXT EXPERIENCE STARTS HERE
          </div>

          <h2>
            {isRegister ? (
              <>Create your <span>account.</span></>
            ) : (
              <>Welcome <span>back.</span></>
            )}
          </h2>

          <p>
            {isRegister
              ? "Join SnapSeat and discover experiences worth remembering."
              : "Sign in to discover events and pick up where you left off."}
          </p>
        </div>

        <form onSubmit={handleSubmit} className="auth-form">
          {isRegister && (
            <div className="auth-field">
              <label htmlFor="auth-name">Full name</label>
              <input
                id="auth-name"
                type="text"
                placeholder="Enter your full name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                autoComplete="name"
                required
              />
            </div>
          )}

          <div className="auth-field">
            <label htmlFor="auth-email">Email address</label>
            <input
              id="auth-email"
              type="email"
              placeholder="you@example.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              autoComplete="email"
              required
            />
          </div>

          <div className="auth-field">
            <label htmlFor="auth-password">Password</label>
            <input
              id="auth-password"
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              minLength={8}
              autoComplete={isRegister ? "new-password" : "current-password"}
              required
            />
          </div>

          {error && (
            <div className="auth-error" role="alert">
              {error}
            </div>
          )}

          <button
            type="submit"
            className="auth-submit"
            disabled={loading}
          >
            <span>
              {loading
                ? "Please wait..."
                : isRegister
                  ? "Create Account"
                  : "Sign In"}
            </span>
            {!loading && <ArrowRight size={19} />}
          </button>
        </form>

        <div className="auth-switch">
          {isRegister
            ? "Already have an account?"
            : "New to SnapSeat?"}

          <button
            type="button"
            onClick={() => {
              setIsRegister(!isRegister);
              setError("");
            }}
          >
            {isRegister ? "Sign in" : "Create account"}
          </button>
        </div>

        <div className="auth-bottom">
          YOUR MOMENT. YOUR SEAT. YOUR EXPERIENCE.
        </div>
      </div>
    </div>
  );
}

export default Auth;
