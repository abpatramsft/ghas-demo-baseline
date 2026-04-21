import React, { useState } from 'react';
import axios from 'axios';

const API_URL = 'http://localhost:5000';

function AdminPanel() {
  const [host, setHost] = useState('');
  const [domain, setDomain] = useState('');
  const [pingResult, setPingResult] = useState('');
  const [lookupResult, setLookupResult] = useState('');
  const [filename, setFilename] = useState('');
  const [fileContent, setFileContent] = useState('');

  // VULNERABILITY: No authentication check for admin panel
  const handlePing = async () => {
    const response = await axios.post(`${API_URL}/api/system/ping`, { host });
    setPingResult(response.data.output);
  };

  const handleLookup = async () => {
    const response = await axios.post(`${API_URL}/api/system/lookup`, { domain });
    setLookupResult(response.data.output);
  };

  const handleReadFile = async () => {
    const response = await axios.get(`${API_URL}/api/files/read?filename=${filename}`);
    setFileContent(response.data.content);
  };

  // VULNERABILITY: Using eval on user input (CodeQL: js/eval-call)
  const handleRunScript = (script) => {
    try {
      const result = eval(script);
      return result;
    } catch (e) {
      return e.message;
    }
  };

  return (
    <div>
      <h2>Admin Panel</h2>
      <p style={{ color: 'red' }}>⚠️ This panel has no access controls!</p>

      <section style={{ marginBottom: 30 }}>
        <h3>Network Tools</h3>
        <div style={{ marginBottom: 10 }}>
          <label>Ping Host: </label>
          <input value={host} onChange={(e) => setHost(e.target.value)} placeholder="e.g., 8.8.8.8" />
          <button onClick={handlePing}>Ping</button>
        </div>
        <div style={{ marginBottom: 10 }}>
          <label>DNS Lookup: </label>
          <input value={domain} onChange={(e) => setDomain(e.target.value)} placeholder="e.g., example.com" />
          <button onClick={handleLookup}>Lookup</button>
        </div>
        {pingResult && <pre style={{ background: '#f0f0f0', padding: 10 }}>{pingResult}</pre>}
        {lookupResult && <pre style={{ background: '#f0f0f0', padding: 10 }}>{lookupResult}</pre>}
      </section>

      <section style={{ marginBottom: 30 }}>
        <h3>File Reader</h3>
        <input value={filename} onChange={(e) => setFilename(e.target.value)} placeholder="filename.txt" />
        <button onClick={handleReadFile}>Read File</button>
        {fileContent && <pre style={{ background: '#f0f0f0', padding: 10 }}>{fileContent}</pre>}
      </section>

      <section>
        <h3>Script Runner</h3>
        <textarea
          rows={4}
          cols={50}
          placeholder="Enter JavaScript to execute..."
          onBlur={(e) => {
            const result = handleRunScript(e.target.value);
            alert('Result: ' + result);
          }}
        />
      </section>
    </div>
  );
}

export default AdminPanel;
