import axios from 'axios';

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const chat = async (query) => {
  try {
    const response = await apiClient.post('/chat', { query });
    return response.data;
  } catch (error) {
    console.error('Error in chat API call:', error);
    throw error;
  }
};

export const addToCart = async (product) => {
  try {
    const response = await apiClient.post('/cart/add', product);
    return response.data;
  } catch (error) {
    console.error('Error in addToCart API call:', error);
    throw error;
  }
};

export const viewCart = async () => {
  try {
    const response = await apiClient.get('/cart/view');
    return response.data;
  } catch (error) {
    console.error('Error in viewCart API call:', error);
    throw error;
  }
};
