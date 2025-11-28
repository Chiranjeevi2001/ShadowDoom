import axios from 'axios';

const API_URL = 'http://localhost:8000';

export const startGame = async () => {
  const response = await axios.post(`${API_URL}/game/start`);
  return response.data;
};

export const sendTurn = async (playerId, inputText) => {
  const response = await axios.post(`${API_URL}/game/turn`, {
    player_id: playerId,
    input_text: inputText,
  });
  return response.data;
};

export const getState = async (playerId) => {
  const response = await axios.get(`${API_URL}/game/state/${playerId}`);
  return response.data;
};
