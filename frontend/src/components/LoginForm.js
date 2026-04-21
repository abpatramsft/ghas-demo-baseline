import React, { useState } from 'react';
import axios from 'axios';

const API_URL = 'http://localhost:5000';

// VULNERABILITY: Hardcoded credentials in frontend code (Secret Scanning)
const ADMIN_BACKDOOR_USER = 'admin';
const ADMIN_BACKDOOR_PASS = 'admin123!';

function LoginForm({ onLogin }) {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [message, setMessage] = useState('');

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const response = await axios.post(`${API_URL}/api/login`, {
        username,
        password,
      });
      onLogin(response.data.user);
      setMessage('Login successful!');

      // VULNERABILITY: Storing sensitive data in localStorage (CodeQL: js/clear-text-storage-of-sensitive-data)
      localStorage.setItem('user_token', response.data.token);
      localStorage.setItem('user_password', password);
    } catch (err) {
      setMessage('Login failed: ' + err.response?.data?.error);
    }
  };

  return (
    <div>
      <h2>Login</h2>
      <form onSubmit={handleLogin}>
        <div style={{ marginBottom: 10 }}>
          <label>Username: </label>
          <input
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
          />
        </div>
        <div style={{ marginBottom: 10 }}>
          <label>Password: </label>
          {/* VULNERABILITY: Password field without proper type */}
          <input
            type="text"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>
        <button type="submit">Login</button>
      </form>
      {message && <p>{message}</p>}
    </div>
  );
}

export default LoginForm;
