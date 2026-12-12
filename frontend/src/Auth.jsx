
import { useState } from "react";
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

      // Step 1: Login and receive JWT
      const loginResponse = await api.post("/auth/login", {
        email,
        password,
      });

      const token = loginResponse.data.access_token;

      // Step 2: Save token before requesting protected endpoint
      localStorage.setItem("access_token", token);

      // Step 3: Retrieve actual user details and role from backend
      const userResponse = await api.get("/auth/me");
      const user = userResponse.data;

      // Step 4: Save user details
      localStorage.setItem("user", JSON.stringify(user));

      // Step 5: Update React application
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
    <div className="auth-overlay">
      <div className="auth-card">
        <button
          className="auth-close"
          onClick={onClose}
          aria-label="Close"
        >
          ×
        </button>

        <h3 className="fw-bold mb-2">
          {isRegister ? "Create Account" : "Welcome Back"}
        </h3>

        <p className="text-secondary mb-4">
          {isRegister
            ? "Register to discover and book events."
            : "Login to continue to Eventify."}
        </p>

        <form onSubmit={handleSubmit}>
          {isRegister && (
            <div className="mb-3">
              <label className="form-label">Full Name</label>
              <input
                className="form-control"
                value={name}
                onChange={(e) => setName(e.target.value)}
                required
              />
            </div>
          )}

          <div className="mb-3">
            <label className="form-label">Email Address</label>
            <input
              type="email"
              className="form-control"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>

          <div className="mb-3">
            <label className="form-label">Password</label>
            <input
              type="password"
              className="form-control"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              minLength={8}
              required
            />
          </div>

          {error && (
            <div className="alert alert-danger">{error}</div>
          )}

          <button
            type="submit"
            className="btn btn-primary w-100 py-2"
            disabled={loading}
          >
            {loading
              ? "Please wait..."
              : isRegister
                ? "Create Account"
                : "Login"}
          </button>
        </form>

        <p className="text-center mt-4 mb-0">
          {isRegister
            ? "Already have an account?"
            : "Don't have an account?"}{" "}
          <button
            className="btn btn-link p-0"
            onClick={() => {
              setIsRegister(!isRegister);
              setError("");
            }}
          >
            {isRegister ? "Login" : "Register"}
          </button>
        </p>
      </div>
    </div>
  );
}

export default Auth;
