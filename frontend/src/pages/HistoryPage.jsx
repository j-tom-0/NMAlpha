import React, { useState } from 'react';
import DriverLookup from './history/DriverLookup';
import RaceWinnerLookup from './history/RaceWinnerLookup';
import SeasonRecapLookup from './history/SeasonRecapLookup';
import SeriesHistory from './history/SeriesHistory';
import MiscStats from './history/MiscStats';
import TeamLookup from './history/TeamLookup';

const TABS = {
  'Series History': SeriesHistory,
  'Driver Lookup': DriverLookup,
  'Race Winner Lookup': RaceWinnerLookup,
  'Season Recap': SeasonRecapLookup,
  'Misc. Stats': MiscStats,
  'Team Lookup': TeamLookup,
};

export default function HistoryPage() {
  const [tab, setTab] = useState('Series History');
  const Component = TABS[tab];

  return (
    <div>
      <div className="nav-row">
        {Object.keys(TABS).map((t) => (
          <button
            key={t}
            className={`nav-btn${tab === t ? ' active' : ''}`}
            onClick={() => setTab(t)}
          >
            {t}
          </button>
        ))}
      </div>
      <Component />
    </div>
  );
}
