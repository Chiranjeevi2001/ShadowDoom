import React, { useState, useEffect } from 'react';
import Terminal from './components/Terminal';
import { startGame } from './api';
import { MapPin, Briefcase, ShieldAlert, Activity } from 'lucide-react';

function App() {
  const [playerId, setPlayerId] = useState(null);
  const [gameState, setGameState] = useState({
    current_location: 'Initializing...',
    mission_status: 'Standby',
    health: 100,
    cognitive_level: 100,
    history: []
  });
  const [initializing, setInitializing] = useState(true);

  useEffect(() => {
    const initGame = async () => {
      try {
        const data = await startGame();
        setPlayerId(data.player_id);
        setGameState(prev => ({
          ...prev,
          history: [{ role: 'assistant', content: "Secure connection established. Awaiting directive." }]
        }));
      } catch (error) {
        console.error("Failed to start game:", error);
      } finally {
        setInitializing(false);
      }
    };
    initGame();
  }, []);

  const handleStateUpdate = (newData) => {
    setGameState(prev => ({
      ...prev,
      current_location: newData.location || prev.current_location,
      mission_status: newData.mission_status || prev.mission_status,
      health: newData.health !== undefined ? newData.health : prev.health,
      cognitive_level: newData.cognitive_level !== undefined ? newData.cognitive_level : prev.cognitive_level,
      history: newData.history || prev.history
    }));
  };

  if (initializing) {
    return (
      <div className="h-screen w-screen bg-black flex items-center justify-center text-green-500 font-mono">
        <div className="animate-pulse flex flex-col items-center gap-4">
          <Activity size={48} />
          <span className="tracking-widest">ESTABLISHING SECURE CONNECTION...</span>
        </div>
      </div>
    );
  }

  return (
    <div className="h-screen w-screen bg-zinc-950 text-green-500 font-mono flex overflow-hidden">
      {/* Sidebar */}
      <div className="w-80 border-r border-green-900/50 bg-black/50 p-6 flex flex-col gap-8 hidden md:flex">
        <div>
          <h1 className="text-2xl font-bold tracking-tighter mb-2 text-white">SHADOW<span className="text-green-600">DOOM</span></h1>
          <p className="text-xs text-green-700">TACTICAL ESPIONAGE INTERFACE</p>
        </div>

        <div className="space-y-6">
          <div className="space-y-2">
            <div className="flex items-center gap-2 text-green-400">
              <Activity size={16} />
              <span className="text-sm font-bold uppercase">Vitals</span>
            </div>
            <div className="space-y-3">
              <div>
                <div className="flex justify-between text-xs mb-1">
                  <span>HEALTH</span>
                  <span>{gameState.health}%</span>
                </div>
                <div className="h-1 bg-green-900/30 rounded-full overflow-hidden">
                  <div
                    className="h-full bg-green-500 transition-all duration-500"
                    style={{ width: `${gameState.health}%` }}
                  />
                </div>
              </div>
              <div>
                <div className="flex justify-between text-xs mb-1">
                  <span>COGNITIVE</span>
                  <span>{gameState.cognitive_level}%</span>
                </div>
                <div className="h-1 bg-green-900/30 rounded-full overflow-hidden">
                  <div
                    className="h-full bg-blue-500 transition-all duration-500"
                    style={{ width: `${gameState.cognitive_level}%` }}
                  />
                </div>
              </div>
            </div>
          </div>

          <div className="space-y-2">
            <div className="flex items-center gap-2 text-green-400">
              <MapPin size={16} />
              <span className="text-sm font-bold uppercase">Location</span>
            </div>
            <div className="p-3 bg-green-900/10 border border-green-900/50 rounded text-sm">
              {gameState.current_location}
            </div>
          </div>

          <div className="space-y-2">
            <div className="flex items-center gap-2 text-green-400">
              <Briefcase size={16} />
              <span className="text-sm font-bold uppercase">Mission Status</span>
            </div>
            <div className="p-3 bg-green-900/10 border border-green-900/50 rounded text-sm">
              {gameState.mission_status}
            </div>
          </div>

          <div className="space-y-2">
            <div className="flex items-center gap-2 text-green-400">
              <ShieldAlert size={16} />
              <span className="text-sm font-bold uppercase">Threat Level</span>
            </div>
            <div className="p-3 bg-green-900/10 border border-green-900/50 rounded text-sm text-red-400 animate-pulse">
              ELEVATED
            </div>
          </div>
        </div>

        <div className="mt-auto text-xs text-green-800">
          SYSTEM ID: {playerId?.slice(0, 8)}<br />
          ENCRYPTION: AES-256-GCM
        </div>
      </div>

      {/* Main Terminal Area */}
      <div className="flex-1 p-4 md:p-8 bg-[radial-gradient(ellipse_at_center,_var(--tw-gradient-stops))] from-green-900/10 via-black to-black">
        <Terminal
          playerId={playerId}
          initialHistory={gameState.history}
          onUpdateState={handleStateUpdate}
        />
      </div>
    </div>
  );
}

export default App;
