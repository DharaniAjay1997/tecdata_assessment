import { useState } from "react";
import Dashboard from "./components/Dashboard";
import "./index.css";

const generateCaptcha = () => {
  const characters = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";

  return Array.from({ length: 5 }, () =>
    characters[Math.floor(Math.random() * characters.length)]
  ).join("");
};

function Login() {
  const [captcha, setCaptcha] = useState(generateCaptcha());
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [captchaInput, setCaptchaInput] = useState("");
  const [error, setError] = useState("");

  const refreshCaptcha = () => {
    setCaptcha(generateCaptcha());
    setCaptchaInput("");
  };

  const handleLogin = (event) => {
    event.preventDefault();
    setError("");

    if (!username || !password || !captchaInput) {
      setError("Please fill in all fields.");
      return;
    }

    if (captchaInput.toUpperCase() !== captcha) {
      setError("Invalid CAPTCHA.");
      refreshCaptcha();
      return;
    }

    if (
      username !== "admin" ||
      password !== "admin123"
    ) {
      setError("Invalid username or password.");
      return;
    }

    localStorage.setItem(
      "isAuthenticated",
      "true"
    );

    window.location.reload();
  };

  return (
    <div className="login-container">

      <div className="login-card">

        <div className="login-header">
          <h1>Employee Portal</h1>
          <p>Sign in to continue</p>
        </div>

        <form onSubmit={handleLogin}>

          <div className="form-group">
            <label htmlFor="username">
              Username
            </label>

            <input
              id="username"
              data-testid="username"
              type="text"
              placeholder="Enter username"
              value={username}
              onChange={(event) =>
                setUsername(event.target.value)
              }
            />
          </div>

          <div className="form-group">
            <label htmlFor="password">
              Password
            </label>

            <input
              id="password"
              data-testid="password"
              type="password"
              placeholder="Enter password"
              value={password}
              onChange={(event) =>
                setPassword(event.target.value)
              }
            />
          </div>

          <div className="form-group">

            <label htmlFor="captcha-input">
              CAPTCHA
            </label>

            <div className="captcha-container">

              <div
                className="captcha-image"
                data-testid="captcha-image"
              >
                {captcha}
              </div>

              <button
                type="button"
                className="refresh-button"
                data-testid="captcha-refresh"
                onClick={refreshCaptcha}
              >
                ↻
              </button>

            </div>

            <input
              id="captcha-input"
              data-testid="captcha-input"
              type="text"
              placeholder="Enter CAPTCHA"
              value={captchaInput}
              onChange={(event) =>
                setCaptchaInput(event.target.value)
              }
            />

          </div>

          {error && (
            <div
              className="error-message"
              data-testid="login-error"
              role="alert"
            >
              {error}
            </div>
          )}

          <button
            type="submit"
            className="login-button"
            data-testid="login-button"
          >
            Login
          </button>

        </form>

        <div className="test-credentials">
          <strong>Test Credentials</strong>
          <div>Username: admin</div>
          <div>Password: admin123</div>
        </div>

      </div>

    </div>
  );
}

function App() {
  const isAuthenticated =
    localStorage.getItem("isAuthenticated") === "true";

  if (isAuthenticated) {
    return <Dashboard />;
  }

  return <Login />;
}

export default App;