import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { useGame } from '../GameContext';
import { Loading, ErrorBox } from '../components/Common';
import { DriverNameLink } from '../components/DriverCardModal';
import { TeamNameLink } from '../components/TeamCardModal';
import { useNameCardModals } from '../components/useNameCardModals';

const RACE_PRESETS = [
  { label: 'Sim 6 Races', getRaces: (m) => 6 },
  { label: 'Sim Half-Season', getRaces: (m) => Math.max(1, Math.floor(m.total_races / 2)) },
  { label: 'Sim to End of Season', getRaces: (m) => m.total_races - m.current_race_index },
  {
    label: 'Sim to Chase',
    getRaces: (m) => Math.max(0, m.regular_season_races - m.current_race_index),
    disabledIf: (m) => m.current_race_index >= m.regular_season_races,
    disabledLabel: 'Already at or past the start of the Chase',
  },
];

const YEAR_PRESETS = [5, 10, 25, 50, 100];

function SkipAheadSummary({ result }) {
  const { openDriver, openTeam, Modals } = useNameCardModals();

  return (
    <div className="box">
      <div className="box-title">SKIP AHEAD COMPLETE</div>
      <p>
        Simulated forward from Race {result.starting_race_number}, {result.starting_year} to{' '}
        {result.season_complete
          ? `the start of ${result.ending_year}`
          : `Race ${result.ending_race_number}, ${result.ending_year}`}
        .
      </p>
      <div className="stat-strip">
        <div><span className="label">RACES SIMULATED</span><span className="value">{result.races_simulated}</span></div>
        <div><span className="label">SEASONS COMPLETED</span><span className="value">{result.seasons_completed}</span></div>
        <div><span className="label">NOW</span><span className="value">{result.ending_year}</span></div>
      </div>

      {result.champions.length > 0 && (
        <div>
          <div className="section-heading">CHAMPIONS</div>
          <ul className="list-clean">
            {result.champions.map((c) => (
              <li key={c.year}>
                {c.year} — #{c.champion_number}{' '}
                <DriverNameLink name={c.champion} onOpen={openDriver} /> —{' '}
                <TeamNameLink name={c.champion_team} onOpen={openTeam} /> ({c.champion_wins} wins)
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="section-heading">{result.current_leader ? 'CURRENT POINTS LEADER' : 'CURRENT SEASON'}</div>
      {result.current_leader ? (
        <p>
          #{result.current_leader.number}{' '}
          <DriverNameLink name={result.current_leader.driver} onOpen={openDriver} /> —{' '}
          <TeamNameLink name={result.current_leader.team} onOpen={openTeam} />
        </p>
      ) : (
        <p className="muted">No races have been run yet in {result.ending_year}.</p>
      )}

      {result.recent_winners.length > 0 && (
        <div>
          <div className="section-heading">RECENT RACE WINNERS</div>
          <ul className="list-clean">
            {result.recent_winners.map((w) => (
              <li key={w.race_number}>
                Race {w.race_number} — {w.race_name}:{' '}
                <DriverNameLink name={w.winner_name} onOpen={openDriver}>{w.winner}</DriverNameLink>
              </li>
            ))}
          </ul>
        </div>
      )}

      <div className="cta-row">
        <Link to="/standings" className="cta" style={{ textDecoration: 'none' }}>VIEW STANDINGS</Link>
        <Link to="/schedule" className="cta secondary" style={{ textDecoration: 'none' }}>VIEW SCHEDULE</Link>
      </div>

      <Modals />
    </div>
  );
}

export default function SkipAheadPage() {
  const { refreshMenuState } = useGame();
  const { data: menuState, error: menuError, loading: menuLoading, refetch } = useApiData(
    () => api.menuState(),
    []
  );

  const [running, setRunning] = useState(false);
  const [runError, setRunError] = useState(null);
  const [result, setResult] = useState(null);

  const runRaces = async (races) => {
    if (races <= 0) return;
    setRunning(true);
    setRunError(null);
    try {
      const res = await api.skipAheadRaces(races);
      setResult(res);
      refreshMenuState();
    } catch (err) {
      setRunError(err);
    } finally {
      setRunning(false);
    }
  };

  const runYears = async (years) => {
    setRunning(true);
    setRunError(null);
    try {
      const res = await api.skipAheadYears(years);
      setResult(res);
      refreshMenuState();
    } catch (err) {
      setRunError(err);
    } finally {
      setRunning(false);
    }
  };

  const handleRunAgain = () => {
    setResult(null);
    refetch();
  };

  if (menuLoading) return <Loading />;
  if (menuError) return <ErrorBox error={menuError} onRetry={refetch} />;
  if (!menuState) return null;

  return (
    <div>
      {result && (
        <div>
          <SkipAheadSummary result={result} />
          <div className="cta-row">
            <button className="cta secondary" onClick={handleRunAgain}>SKIP AHEAD AGAIN</button>
          </div>
        </div>
      )}

      {!result && (
        <div>
          <div className="box">
            <div className="box-title">SKIP AHEAD</div>
            <p className="muted">
              {menuState.season_complete
                ? `${menuState.current_year} season complete — next skip will run the offseason first.`
                : `Currently at Race ${menuState.current_race_index + 1} of ${menuState.total_races}, ${menuState.current_year}.`}
            </p>
            <ErrorBox error={runError} />
            {running ? (
              <Loading label="SIMULATING..." />
            ) : (
              <div className="cta-row">
                {RACE_PRESETS.map((preset) => {
                  const disabled = preset.disabledIf ? preset.disabledIf(menuState) : false;
                  return (
                    <button
                      key={preset.label}
                      className="cta"
                      disabled={disabled}
                      title={disabled ? preset.disabledLabel : undefined}
                      onClick={() => runRaces(preset.getRaces(menuState))}
                    >
                      {preset.label.toUpperCase()}
                    </button>
                  );
                })}
              </div>
            )}
          </div>

          <div className="box">
            <div className="box-title">SKIP WAY AHEAD</div>
            <p className="muted">Simulate multiple full seasons (races + offseason) at once.</p>
            {!running && (
              <div className="cta-row">
                {YEAR_PRESETS.map((years) => (
                  <button key={years} className="cta secondary" onClick={() => runYears(years)}>
                    SIM {years} YEAR{years !== 1 ? 'S' : ''}
                  </button>
                ))}
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
