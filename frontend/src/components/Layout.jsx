import React from 'react';
import { NavLink } from 'react-router-dom';
import { useGame } from '../GameContext';

const NAV_ITEMS = [
  { to: '/', label: 'Menu', end: true },
  { to: '/teams', label: 'Teams/Drivers' },
  { to: '/race-weekend', label: 'Race Weekend' },
  { to: '/skip-ahead', label: 'Skip Ahead' },
  { to: '/standings', label: 'Standings' },
  { to: '/schedule', label: 'Schedule' },
  { to: '/offseason', label: 'Offseason' },
  { to: '/history', label: 'History' },
  { to: '/saves', label: 'Save / Load' },
];

export default function Layout({ children }) {
  const { menuState } = useGame();

  return (
    <div className="frame">
      <div className="header">
        <h1>★ NMANAGER CUP SERIES ★</h1>
        {menuState && (
          <div className="badge">
            {menuState.season_complete
              ? `${menuState.current_year} — SEASON COMPLETE`
              : `${menuState.current_year} — RACE ${menuState.current_race_index + 1}/${menuState.total_races}`}
          </div>
        )}
      </div>

      <nav className="nav-row">
        {NAV_ITEMS.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            end={item.end}
            className={({ isActive }) => `nav-btn${isActive ? ' active' : ''}`}
          >
            {item.label}
          </NavLink>
        ))}
      </nav>

      {children}
    </div>
  );
}
