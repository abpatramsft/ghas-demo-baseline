import React, { useState } from 'react';
import LoginForm from './components/LoginForm';
import Dashboard from './components/Dashboard';
import AdminPanel from './components/AdminPanel';

function App() {
  const [user, setUser] = useState(null);
  const [page, setPage] = useState('login');

  return (
    <div style={{ fontFamily: 'Arial, sans-serif', maxWidth: 900, margin: '0 auto', padding: 20 }}>
      <header style={{ borderBottom: '2px solid #333', paddingBottom: 10, marginBottom: 20 }}>
        <h1>GHAS Demo Application</h1>
        <nav>
          <button onClick={() => setPage('login')}>Login</button>{' '}
          <button onClick={() => setPage('dashboard')}>Dashboard</button>{' '}
          <button onClick={() => setPage('admin')}>Admin</button>
        </nav>
      </header>

      {page === 'login' && <LoginForm onLogin={setUser} />}
      {page === 'dashboard' && <Dashboard user={user} />}
      {page === 'admin' && <AdminPanel />}
    </div>
  );
}

export default App;
