import React, { useState } from 'react';
import { api } from '../../api/client';
import { Loading, ErrorBox } from '../../components/Common';
import { groupOffseasonEvents } from '../../offseasonEvents';
import HighlightedText from '../../components/HighlightedText';
import { DriverNameLink } from '../../components/DriverCardModal';
import { TeamNameLink } from '../../components/TeamCardModal';
import { useNameCardModals } from '../../components/useNameCardModals';

export default function SeasonRecapLookup() {
  const [year, setYear] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const { openDriver, openTeam, Modals } = useNameCardModals();

  const search = async () => {
    const y = parseInt(year, 10);
    if (Number.isNaN(y)) return;
    setLoading(true);
    setError(null);
    try {
      const res = await api.historySeasonRecap(y);
      setResult(res);
    } catch (err) {
      setError(err);
      setResult(null);
    } finally {
      setLoading(false);
    }
  };

  const recap = result?.season_recap;
  const grouped = groupOffseasonEvents(result?.silly_season_events);
  const knownNames = result?.known_driver_names || [];
  const scheduleChanges = recap?.schedule_changes || [];

  return (
    <div className="box">
      <div className="box-title">SEASON RECAP LOOKUP</div>
      <div className="search-row">
        <input
          type="number"
          placeholder="Enter year (e.g. 2026)"
          value={year}
          onChange={(e) => setYear(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && search()}
        />
        <button className="cta" onClick={search} disabled={loading}>SEARCH</button>
      </div>

      {loading && <Loading />}
      <ErrorBox error={error} />

      {recap && (
        <div>
          <div className="stat-strip">
            <div>
              <span className="label">CHAMPION</span>
              <span className="value"><DriverNameLink name={recap.champion} onOpen={openDriver} /></span>
            </div>
            <div>
              <span className="label">TEAM</span>
              <span className="value"><TeamNameLink name={recap.champion_team} onOpen={openTeam} /></span>
            </div>
            <div>
              <span className="label">MOST WINS</span>
              <span className="value">
                <DriverNameLink name={recap.most_wins_driver} onOpen={openDriver} /> ({recap.most_wins})
              </span>
            </div>
            <div>
              <span className="label">ROOKIE OF YEAR</span>
              <span className="value"><DriverNameLink name={recap.rookie_of_year} onOpen={openDriver} /></span>
            </div>
          </div>
          <p className="muted" style={{ marginTop: 10 }}>
            National Series Champion: {recap.oreilly_series_champion} &middot; Truck Series Champion: {recap.truck_series_champion}
          </p>
        </div>
      )}

      {Object.keys(grouped).length > 0 && (
        <div>
          <div className="section-heading">OFFSEASON MOVES</div>
          {Object.entries(grouped).map(([label, texts]) => (
            <div key={label}>
              <div className="section-heading" style={{ fontSize: '0.6rem' }}>{label.toUpperCase()}</div>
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
      )}

      {recap && scheduleChanges.length > 0 && (
        <div>
          <div className="section-heading">{parseInt(year, 10) + 1} SCHEDULE CHANGES</div>
          <ul className="list-clean">
            {scheduleChanges.map((change, idx) => <li key={idx}>{change}</li>)}
          </ul>
        </div>
      )}

      <Modals />
    </div>
  );
}
