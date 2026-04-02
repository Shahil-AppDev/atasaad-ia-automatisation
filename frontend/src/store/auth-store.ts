import { create } from "zustand";
import { persist } from "zustand/middleware";
import { apiClient } from "@/lib/api-client";

interface User {
  id: string;
  email: string;
  name: string;
  plan: "free" | "pro" | "enterprise";
}

interface AuthStore {
  user: User | null;
  token: string | null;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  isAuthenticated: () => boolean;
}

export const useAuthStore = create<AuthStore>()(
  persist(
    (set, get) => ({
      user: null,
      token: null,
      login: async (email, password) => {
        const { data } = await apiClient.post("/api/v1/auth/login", { email, password });
        localStorage.setItem("access_token", data.access_token);
        set({ user: data.user, token: data.access_token });
        window.location.href = "/dashboard";
      },
      logout: () => {
        localStorage.removeItem("access_token");
        set({ user: null, token: null });
        window.location.href = "/auth/login";
      },
      isAuthenticated: () => !!get().token,
    }),
    { name: "auth-storage", partialize: (state) => ({ token: state.token, user: state.user }) }
  )
);
