import React, { useEffect } from 'react';
import { HashRouter, Routes, Route } from 'react-router-dom';
import { GameProvider, useGame } from './GameContext';
import Layout from './components/Layout';
import { Loading } from './components/Common';

import MenuPage from './pages/MenuPage';
import TeamsDriversRatingsPage from './pages/TeamsDriversRatingsPage';
import RaceWeekendPage from './pages/RaceWeekendPage';
import SkipAheadPage from './pages/SkipAheadPage';
import StandingsPage from './pages/StandingsPage';
import SchedulePage from './pages/SchedulePage';
import OffseasonPage from './pages/OffseasonPage';
import HistoryPage from './pages/HistoryPage';
import SavesPage from './pages/SavesPage';

function RequireLeague({ children }) {
  const { hasActiveLeague, checking } = useGame();

  if (checking || hasActiveLeague === null) return <Loading label="CHECKING LEAGUE STATUS..." />;

  if (!hasActiveLeague) {
    return (
      <div className="box">
        <div className="box-title">NO ACTIVE LEAGUE</div>
        <p>Start a new league or load a save from the Menu page first.</p>
      </div>
    );
  }

  return children;
}

function AppRoutes() {
  const { checkActiveLeague } = useGame();

  useEffect(() => {
    checkActiveLeague();
  }, [checkActiveLeague]);

  return (
    <Layout>
      <Routes>
        <Route path="/" element={<MenuPage />} />
        <Route path="/teams" element={<RequireLeague><TeamsDriversRatingsPage /></RequireLeague>} />
        <Route path="/race-weekend" element={<RequireLeague><RaceWeekendPage /></RequireLeague>} />
        <Route path="/skip-ahead" element={<RequireLeague><SkipAheadPage /></RequireLeague>} />
        <Route path="/standings" element={<RequireLeague><StandingsPage /></RequireLeague>} />
        <Route path="/schedule" element={<RequireLeague><SchedulePage /></RequireLeague>} />
        <Route path="/offseason" element={<RequireLeague><OffseasonPage /></RequireLeague>} />
        <Route path="/history" element={<RequireLeague><HistoryPage /></RequireLeague>} />
        <Route path="/saves" element={<SavesPage />} />
      </Routes>
    </Layout>
  );
}

export default function App() {
  return (
    <GameProvider>
      <HashRouter>
        <AppRoutes />
      </HashRouter>
    </GameProvider>
  );
}
