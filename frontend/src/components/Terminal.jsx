import React, { useState, useEffect, useRef } from 'react';
import { Send, Terminal as TerminalIcon, MapPin, Briefcase, ShieldAlert } from 'lucide-react';
import { sendTurn } from '../api';

const Terminal = ({ playerId, initialHistory, onUpdateState }) => {
    const [input, setInput] = useState('');
    const [history, setHistory] = useState(initialHistory || []);
    const [loading, setLoading] = useState(false);
    const bottomRef = useRef(null);

    useEffect(() => {
        if (bottomRef.current) {
            bottomRef.current.scrollIntoView({ behavior: 'smooth' });
        }
    }, [history]);

    const handleSubmit = async (e) => {
        e.preventDefault();
        if (!input.trim() || loading) return;

        const userMessage = { role: 'user', content: input };
        setHistory((prev) => [...prev, userMessage]);
        setInput('');
        setLoading(true);

        try {
            const data = await sendTurn(playerId, input);
            setHistory(data.history);
            onUpdateState(data);
        } catch (error) {
            console.error("Failed to send turn:", error);
            setHistory((prev) => [...prev, { role: 'system', content: 'Error: Connection lost.' }]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="flex flex-col h-full bg-black text-green-500 font-mono p-4 rounded-lg border border-green-800 shadow-[0_0_20px_rgba(0,255,0,0.2)]">
            <div className="flex items-center gap-2 mb-4 border-b border-green-800 pb-2">
                <TerminalIcon size={20} />
                <span className="text-sm uppercase tracking-widest">Secure Uplink // {playerId ? playerId.slice(0, 8) : 'OFFLINE'}</span>
            </div>

            <div className="flex-1 overflow-y-auto space-y-4 mb-4 scrollbar-thin scrollbar-thumb-green-900 scrollbar-track-black">
                {history.map((msg, idx) => (
                    <div key={idx} className={`flex flex-col ${msg.role === 'user' ? 'items-end' : 'items-start'}`}>
                        <div className={`max-w-[80%] p-3 rounded ${msg.role === 'user' ? 'bg-green-900/20 border border-green-800' : 'bg-black border-l-2 border-green-600'}`}>
                            <span className="text-xs opacity-50 mb-1 block uppercase">{msg.role === 'user' ? '>> Operative' : '>> System'}</span>
                            <p className="whitespace-pre-wrap">{msg.content}</p>
                        </div>
                    </div>
                ))}
                {loading && (
                    <div className="flex items-center gap-2 text-green-700 animate-pulse">
                        <span>Decrypting response...</span>
                    </div>
                )}
                <div ref={bottomRef} />
            </div>

            <form onSubmit={handleSubmit} className="flex gap-2 border-t border-green-800 pt-4">
                <span className="text-green-500 pt-2">{'>'}</span>
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    className="flex-1 bg-transparent border-none outline-none text-green-400 placeholder-green-800 focus:ring-0"
                    placeholder="Enter command..."
                    autoFocus
                />
                <button type="submit" disabled={loading} className="text-green-600 hover:text-green-400 disabled:opacity-50">
                    <Send size={20} />
                </button>
            </form>
        </div>
    );
};

export default Terminal;
