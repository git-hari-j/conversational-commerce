import {create} from 'zustand';

const useStore = create((set) => ({
  // State
  chatHistory: [],
  searchResults: [],
  selectedProduct: null,
  cartItems: [],
  isLoading: false,

  // Actions
  addMessage: (message) =>
    set((state) => ({ chatHistory: [...state.chatHistory, message] })),

  setSearchResults: (results) => set({ searchResults: results }),

  setSelectedProduct: (product) => set({ selectedProduct: product }),

  addToCart: (item) =>
    set((state) => ({ cartItems: [...state.cartItems, item] })),

  setLoading: (loading) => set({ isLoading: loading }),
}));

export default useStore;
