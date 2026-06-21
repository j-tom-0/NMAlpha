import React, { createContext, useContext, useState, useCallback } from 'react';
import { api } from './api/client';

const GameContext = createContext(null);

export function GameProvider({ children }) {
  const [hasActiveLeague, setHasActiveLeague] = useState(null); // null = unknown yet
  const [menuState, setMenuState] = useState(null);
  const [checking, setChecking] = useState(true);

  const refreshMenuState = useCallback(async () => {
    try {
      const state = await api.menuState();
      setMenuState(state);
      setHasActiveLeague(true);
      return state;
    } catch (err) {
      if (err.status === 409) {
        setHasActiveLeague(false);
        setMenuState(null);
      }
      throw err;
    }
  }, []);

  const checkActiveLeague = useCallback(async () => {
    setChecking(true);
    try {
      await refreshMenuState();
    } catch {
      // hasActiveLeague already set to false by refreshMenuState on 409;
      // any other error (e.g. backend unreachable) we just leave as unknown
      // and let pages surface their own connection errors.
    } finally {
      setChecking(false);
    }
  }, [refreshMenuState]);

  const startNewLeague = useCallback(async () => {
    const state = await api.newLeague();
    setMenuState(state);
    setHasActiveLeague(true);
    return state;
  }, []);

  const loadLeague = useCallback(async (slotName) => {
    const state = await api.loadGame(slotName);
    setMenuState(state);
    setHasActiveLeague(true);
    return state;
  }, []);

  return (
    <GameContext.Provider
      value={{
        hasActiveLeague,
        menuState,
        checking,
        checkActiveLeague,
        refreshMenuState,
        startNewLeague,
        loadLeague,
      }}
    >
      {children}
    </GameContext.Provider>
  );
}

export function useGame() {
  const ctx = useContext(GameContext);
  if (!ctx) throw new Error('useGame must be used within a GameProvider');
  return ctx;
}
