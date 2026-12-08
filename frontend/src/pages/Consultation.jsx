import { useState, useRef, useEffect } from 'react'
import Layout from '../components/Layout'
import api from '../api/axios'
import { MessageSquare, Send, Bot, User, Sparkles } from 'lucide-react'

export default function Consultation() {
  const [messages, setMessages] = useState([
    {
      sender: 'bot',
      text: "Hello! I am BizExpert's Business Consultation Assistant. Ask me about inventory replenishment, financial losses, employee productivity, sales conversion, or organizational risks. How can I assist your business today?",
    },
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const chatEndRef = useRef(null)

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const handleSend = async (e) => {
    e.preventDefault()
    if (!input.trim()) return

    const userMsg = input.trim()
    setInput('')
    setMessages(prev => [...prev, { sender: 'user', text: userMsg }])
    setLoading(true)

    try {
      const res = await api.post('/consultation/ask', { question: userMsg })
      setMessages(prev => [...prev, { sender: 'bot', text: res.data.answer }])
    } catch (err) {
      setMessages(prev => [
        ...prev,
        { sender: 'bot', text: 'Error connecting to the knowledge assistant engine. Please try again.' },
      ])
    } finally {
      setLoading(false)
    }
  }

  const promptSuggestions = [
    'Which products require restocking?',
    'Why is my business experiencing losses?',
    'What are the major business risks?',
    'Which employees need attention?',
    'Why are sales declining?',
  ]

  return (
    <Layout title="Business Consultation Assistant">
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 300px', gap: 24, height: 'calc(100vh - 120px)' }}>
        {/* Chat Main Area */}
        <div className="neu-raised" style={{ display: 'flex', flexDirection: 'column', padding: 24, height: '100%' }}>
          {/* Messages list */}
          <div style={{ flex: 1, overflowY: 'auto', paddingRight: 10, display: 'flex', flexDirection: 'column', gap: 16 }}>
            {messages.map((m, idx) => (
              <div
                key={idx}
                style={{
                  display: 'flex',
                  gap: 12,
                  alignSelf: m.sender === 'user' ? 'flex-end' : 'flex-start',
                  maxWidth: '80%',
                }}
              >
                {m.sender === 'bot' && (
                  <div style={{
                    width: 36, height: 36, borderRadius: '50%',
                    background: '#526DFF', display: 'flex', alignItems: 'center', justifyContent: 'center',
                    color: 'white', flexShrink: 0
                  }}>
                    <Bot size={20} />
                  </div>
                )}
                <div
                  style={{
                    background: m.sender === 'user' ? '#526DFF' : '#E8ECF2',
                    color: m.sender === 'user' ? '#FFFFFF' : '#252B3B',
                    boxShadow: m.sender === 'user'
                      ? '-3px -3px 8px rgba(107,131,255,0.4), 3px 3px 8px rgba(50,65,180,0.4)'
                      : '-4px -4px 10px rgba(255,255,255,0.85), 4px 4px 10px rgba(163,177,198,0.45)',
                    borderRadius: 14,
                    padding: '12px 18px',
                    fontSize: 14,
                    lineHeight: 1.6,
                    whiteSpace: 'pre-wrap',
                  }}
                >
                  {m.text}
                </div>
                {m.sender === 'user' && (
                  <div style={{
                    width: 36, height: 36, borderRadius: '50%',
                    background: '#E8ECF2',
                    boxShadow: '-3px -3px 6px rgba(255,255,255,0.85), 3px 3px 6px rgba(163,177,198,0.45)',
                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                    color: '#526DFF', flexShrink: 0
                  }}>
                    <User size={20} />
                  </div>
                )}
              </div>
            ))}
            {loading && (
              <div style={{ display: 'flex', gap: 12, alignItems: 'center', color: '#7B8497', fontSize: 13 }}>
                <Bot size={20} color="#526DFF" />
                <span>Consulting live database and inference engine...</span>
              </div>
            )}
            <div ref={chatEndRef} />
          </div>

          {/* Input Bar */}
          <form onSubmit={handleSend} style={{ display: 'flex', gap: 12, marginTop: 18 }}>
            <input
              type="text"
              className="neu-input"
              placeholder="Ask a question grounded in your business database..."
              value={input}
              onChange={e => setInput(e.target.value)}
              disabled={loading}
            />
            <button
              type="submit"
              className="neu-btn neu-btn-primary"
              style={{ padding: '0 20px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}
              disabled={loading || !input.trim()}
            >
              <Send size={18} />
            </button>
          </form>
        </div>

        {/* Sidebar Suggestions */}
        <div className="neu-raised" style={{ padding: 20, height: '100%', overflowY: 'auto' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginBottom: 16 }}>
            <Sparkles size={18} color="#526DFF" />
            <h3 style={{ margin: 0, fontSize: 14, fontWeight: 800, color: '#252B3B' }}>
              Suggested Inquiries
            </h3>
          </div>
          <p style={{ fontSize: 12, color: '#7B8497', marginBottom: 14 }}>
            Click any prompt to query real records and active knowledge base rules.
          </p>

          <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
            {promptSuggestions.map((prompt, i) => (
              <button
                key={i}
                className="neu-btn"
                style={{
                  padding: '10px 14px',
                  fontSize: 12,
                  fontWeight: 600,
                  textAlign: 'left',
                  color: '#252B3B',
                  lineHeight: 1.4,
                }}
                onClick={() => setInput(prompt)}
              >
                {prompt}
              </button>
            ))}
          </div>
        </div>
      </div>
    </Layout>
  )
}

