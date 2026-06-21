import React, { useState } from 'react';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { useGame } from '../GameContext';
import { Loading, ErrorBox } from '../components/Common';
import { groupOffseasonEvents } from '../offseasonEvents';
import HighlightedText from '../components/HighlightedText';
import { DriverNameLink } from '../components/DriverCardModal';
import { TeamNameLink } from '../components/TeamCardModal';
import { useNameCardModals } from '../components/useNameCardModals';

function SillySeasonResults({ result }) {
  const recap = result.season_recap;
  const grouped = groupOffseasonEvents(result.silly_season_events || []);
  const knownNames = result.known_driver_names || [];
  const scheduleChanges = recap?.schedule_changes || [];
  const { openDriver, openTeam, Modals } = useNameCardModals();

  return (
    <div>
      {recap && (
        <div className="box">
          <div className="box-title">{result.completed_year} SEASON RECAP</div>
          <div className="stat-strip">
            <div>
              <span className="label">CHAMPION</span>
              <span className="value">
                <DriverNameLink name={recap.champion} onOpen={openDriver} />
                {recap.champion_team && recap.champion_team !== 'Unknown' && (
                  <> — <TeamNameLink name={recap.champion_team} onOpen={openTeam} /></>
                )}
              </span>
            </div>
            <div>
              <span className="label">MOST WINS</span>
              <span className="value">
                <DriverNameLink name={recap.most_wins_driver} onOpen={openDriver} /> ({recap.most_wins})
              </span>
            </div>
            <div>
              <span className="label">ROOKIE OF YEAR</span>
              <span className="value">
                <DriverNameLink name={recap.rookie_of_year} onOpen={openDriver} />
              </span>
            </div>
          </div>
        </div>
      )}

      <div className="box">
        <div className="box-title">{result.completed_year} OFFSEASON MOVES</div>
        {Object.keys(grouped).length === 0 && <p className="muted">No major moves were recorded.</p>}
        {Object.entries(grouped).map(([label, texts]) => (
          <div key={label}>
            <div className="section-heading">{label.toUpperCase()}</div>
            <ul className="list-clean">
              {texts.map((text, idx) => (
                <li key={idx}>
                  <HighlightedText text={text} knownNames={knownNames} onOpenDriver={openDriver} />
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>

      <div className="box">
        <div className="box-title">{result.new_year} SCHEDULE CHANGES</div>
        {scheduleChanges.length === 0 ? (
          <p className="muted">No changes to next season's schedule.</p>
        ) : (
          <ul className="list-clean">
            {scheduleChanges.map((change, idx) => <li key={idx}>{change}</li>)}
          </ul>
        )}
      </div>

      <div className="box">
        <div className="box-title">{result.new_year} SEASON</div>
        <p>The league has advanced to {result.new_year}. Head to Race Weekend to begin the new season.</p>
      </div>

      <Modals />
    </div>
  );
}

export default function OffseasonPage() {
  const { refreshMenuState } = useGame();
  const { data: status, error: statusError, loading: statusLoading, refetch } = useApiData(
    () => api.offseasonStatus(),
    []
  );
  const [running, setRunning] = useState(false);
  const [runError, setRunError] = useState(null);
  const [result, setResult] = useState(null);

  const handleRun = async () => {
    setRunning(true);
    setRunError(null);
    try {
      const res = await api.runSillySeason();
      setResult(res);
      refreshMenuState();
    } catch (err) {
      setRunError(err);
    } finally {
      setRunning(false);
    }
  };

  if (result) return <SillySeasonResults result={result} />;

  if (statusLoading) return <Loading />;
  if (statusError) return <ErrorBox error={statusError} onRetry={refetch} />;
  if (!status) return null;

  if (!status.season_complete) {
    return (
      <div className="box">
        <div className="box-title">OFFSEASON</div>
        <p>The {status.current_year} season isn't finished yet. Complete every race weekend before running Silly Season.</p>
      </div>
    );
  }

  return (
    <div className="box">
      <div className="box-title">{status.current_year} OFFSEASON</div>
      <p>
        The {status.current_year} season is complete. Running Silly Season will process retirements,
        driver signings, contract extensions, the charter market, and manufacturer changes, then
        advance the league to {status.current_year + 1}.
      </p>
      <ErrorBox error={runError} onRetry={handleRun} />
      <div className="cta-row">
        <button className="cta" onClick={handleRun} disabled={running}>
          {running ? 'RUNNING SILLY SEASON...' : 'RUN SILLY SEASON'}
        </button>
      </div>
    </div>
  );
}
