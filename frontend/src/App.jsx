import { useState } from 'react';
import axios from 'axios';
import Dashboard from './components/Dashboard';
import './App.css';

function App() {
  const [chatMessage, setChatMessage] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const sendChatMessage = async (e) => {
    e.preventDefault();
    if (!chatMessage.trim()) return;

    const userMsg = chatMessage;
    setChatHistory([...chatHistory, { role: 'user', content: userMsg }]);
    setChatMessage('');
    setLoading(true);

    try {
      const res = await axios.post('http://localhost:8000/chat', { message: userMsg });
      setChatHistory(prev => [...prev, { role: 'qwen', content: res.data.reply }]);
    } catch (err) {
      console.error(err);
      setChatHistory(prev => [...prev, { role: 'qwen', content: "Sorry, I couldn't connect to the AI service." }]);
    }
    setLoading(false);
  };

  return (
    <div className="App" style={{ fontFamily: 'Arial, sans-serif', backgroundColor: '#f4f7f6', minHeight: '100vh', margin: 0 }}>
      <header style={{ backgroundColor: '#2c3e50', color: 'white', padding: '1rem', textAlign: 'center' }}>
        <h1>MediEdge — AI Health Monitoring Agent</h1>
        <p>Global AI Hackathon Series with QwenCloud</p>
      </header>

      <main style={{ maxWidth: '1200px', margin: '0 auto', padding: '20px' }}>
        <Dashboard />

        <div style={{ marginTop: '40px', background: 'white', padding: '20px', borderRadius: '8px', boxShadow: '0 2px 5px rgba(0,0,0,0.1)' }}>
          <h2>Ask Qwen Health Agent</h2>
          <div style={{ border: '1px solid #ccc', borderRadius: '5px', padding: '10px', height: '300px', overflowY: 'auto', marginBottom: '15px', background: '#fafafa' }}>
            {chatHistory.length === 0 && <p style={{ color: '#888' }}>Ask me about your current vitals or general health advice...</p>}
            {chatHistory.map((msg, i) => (
              <div key={i} style={{ textAlign: msg.role === 'user' ? 'right' : 'left', margin: '10px 0' }}>
                <span style={{ 
                  display: 'inline-block', 
                  padding: '10px', 
                  borderRadius: '15px', 
                  backgroundColor: msg.role === 'user' ? '#3498db' : '#ecf0f1',
                  color: msg.role === 'user' ? 'white' : 'black',
                  maxWidth: '70%'
                }}>
                  {msg.content}
                </span>
              </div>
            ))}
            {loading && <div style={{ textAlign: 'left', margin: '10px 0' }}><span style={{ padding: '10px', borderRadius: '15px', backgroundColor: '#ecf0f1', display: 'inline-block' }}>Thinking...</span></div>}
          </div>
          <form onSubmit={sendChatMessage} style={{ display: 'flex', gap: '10px' }}>
            <input 
              type="text" 
              value={chatMessage} 
              onChange={(e) => setChatMessage(e.target.value)} 
              placeholder="Type your question..." 
              style={{ flex: 1, padding: '10px', borderRadius: '5px', border: '1px solid #ccc' }}
            />
            <button type="submit" disabled={loading} style={{ padding: '10px 20px', borderRadius: '5px', border: 'none', backgroundColor: '#2ecc71', color: 'white', cursor: 'pointer' }}>
              Send
            </button>
          </form>
        </div>
      </main>
    </div>
  );
}

export default App;
