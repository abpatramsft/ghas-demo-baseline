import React, { useState } from 'react';
import axios from 'axios';

const API_URL = 'http://localhost:5000';

function Dashboard({ user }) {
  const [searchQuery, setSearchQuery] = useState('');
  const [results, setResults] = useState([]);
  const [urlToFetch, setUrlToFetch] = useState('');
  const [fetchedContent, setFetchedContent] = useState('');

  const handleSearch = async () => {
    const response = await axios.get(`${API_URL}/api/users/search?q=${searchQuery}`);
    setResults(response.data.users);
  };

  const handleFetchUrl = async () => {
    const response = await axios.post(`${API_URL}/api/fetch-url`, { url: urlToFetch });
    setFetchedContent(response.data.body);
  };

  return (
    <div>
      <h2>Dashboard</h2>
      <p>Welcome, {user || 'Guest'}!</p>

      <section style={{ marginBottom: 30 }}>
        <h3>User Search</h3>
        <input
          type="text"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          placeholder="Search users..."
        />
        <button onClick={handleSearch}>Search</button>

        {/* VULNERABILITY: XSS via dangerouslySetInnerHTML (CodeQL: js/xss) */}
        <div>
          {results.map((user, i) => (
            <div key={i} dangerouslySetInnerHTML={{ __html: `<p>User: ${user[1]} - Email: ${user[2]}</p>` }} />
          ))}
        </div>
      </section>

      <section style={{ marginBottom: 30 }}>
        <h3>URL Fetcher</h3>
        <input
          type="text"
          value={urlToFetch}
          onChange={(e) => setUrlToFetch(e.target.value)}
          placeholder="Enter URL to fetch..."
          style={{ width: 300 }}
        />
        <button onClick={handleFetchUrl}>Fetch</button>

        {/* VULNERABILITY: Rendering fetched HTML content unsafely */}
        {fetchedContent && (
          <div dangerouslySetInnerHTML={{ __html: fetchedContent }} />
        )}
      </section>

      <section>
        <h3>Debug Info</h3>
        {/* VULNERABILITY: Exposing debug info in production */}
        <pre>{JSON.stringify({ localStorage: { ...localStorage } }, null, 2)}</pre>
      </section>
    </div>
  );
}

export default Dashboard;
