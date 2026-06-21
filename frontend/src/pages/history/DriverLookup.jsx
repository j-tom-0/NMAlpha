import React, { useState } from 'react';
import { api } from '../../api/client';
import { Loading, ErrorBox, EmptyState } from '../../components/Common';
import { TeamNameLink } from '../../components/TeamCardModal';
import { useNameCardModals } from '../../components/useNameCardModals';

export default function DriverLookup() {
  const [query, setQuery] = useState('');
  const [matches, setMatches] = useState(null);
  const [driver, setDriver] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const { openTeam, Modals } = useNameCardModals();

  const search = async () => {
    if (!query.trim()) return;
    setLoading(true);
    setError(null);
    setDriver(null);
    try {
      const results = await api.historyDriverSearch(query.trim());
      if (results.length === 0) {
        setMatches([]);
      } else if (results.length === 1) {
        await loadDriver(results[0]);
      } else {
        setMatches(results);
      }
    } catch (err) {
      setError(err);
    } finally {
      setLoading(false);
    }
  };

  const loadDriver = async (name) => {
    setLoading(true);
    setError(null);
    setMatches(null);
    try {
      const result = await api.historyDriver(name);
      setDriver(result);
    } catch (err) {
      setError(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="box">
      <div className="box-title">DRIVER LOOKUP</div>
      <div className="search-row">
        <input
          type="text"
          placeholder="Enter driver name..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && search()}
        />
        <button className="cta" onClick={search} disabled={loading}>SEARCH</button>
      </div>

      {loading && <Loading />}
      <ErrorBox error={error} />

      {matches && matches.length === 0 && <EmptyState>No driver found.</EmptyState>}
      {matches && matches.length > 1 && (
        <ul className="list-clean">
          {matches.map((name) => (
            <li key={name}>
              <button className="cta secondary" onClick={() => loadDriver(name)}>{name}</button>
            </li>
          ))}
        </ul>
      )}

      {driver && (
        <div>
          <div className="section-heading">{driver.name.toUpperCase()}</div>
          <div className="stat-strip">
            <div>
              <span className="label">TEAM</span>
              <span className="value"><TeamNameLink name={driver.bio.team} onOpen={openTeam} /></span>
            </div>
            <div><span className="label">CAR</span><span className="value">#{driver.bio.number}</span></div>
            <div><span className="label">AGE</span><span className="value">{driver.bio.age}</span></div>
            <div><span className="label">STATUS</span><span className="value">{driver.bio.seat_status}</span></div>
          </div>

          <div className="section-heading">CAREER TOTALS</div>
          {driver.career_totals && (
            <p>
              Starts: {driver.career_totals.starts || 0} &middot; Wins: {driver.career_totals.wins || 0} &middot;{' '}
              Top 5s: {driver.career_totals.top5 || 0} &middot; Top 10s: {driver.career_totals.top10 || 0} &middot;{' '}
              Championships: {driver.career_totals.championships || 0}
            </p>
          )}

          {driver.yearly_stats.length > 0 && (
            <div>
              <div className="section-heading">YEAR-BY-YEAR</div>
              <div className="table-scroll">
                <table>
                  <thead>
                    <tr>
                      <th>Year</th><th>#</th><th>Team</th><th>Pts</th><th>Starts</th>
                      <th>Wins</th><th>T5</th><th>T10</th><th>AVG</th><th>Pos</th>
                    </tr>
                  </thead>
                  <tbody>
                    {driver.yearly_stats.map((y) => (
                      <tr key={y.year}>
                        <td>{y.year}</td>
                        <td>#{y.number}</td>
                        <td><TeamNameLink name={y.team} onOpen={openTeam} /></td>
                        <td>{y.points}</td>
                        <td>{y.starts}</td>
                        <td>{y.wins}</td>
                        <td>{y.top5}</td>
                        <td>{y.top10}</td>
                        <td>{typeof y.avg_finish === 'number' ? y.avg_finish.toFixed(1) : '--'}</td>
                        <td className="pos-num">{y.standings_position}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {(driver.accomplishments.length > 0 || driver.career_wins.length > 0) && (
            <div>
              <div className="section-heading">ACCOMPLISHMENTS</div>
              {driver.accomplishments.length > 0 && (
                <ul className="list-clean">
                  {driver.accomplishments.map((a, idx) => <li key={idx}>{a}</li>)}
                </ul>
              )}

              {driver.career_wins.length > 0 && (
                <div>
                  <div className="section-heading" style={{ fontSize: '0.6rem' }}>RACE WINS ({driver.career_wins.length})</div>
                  <ul className="list-clean">
                    {driver.career_wins.map((w, idx) => (
                      <li key={idx}>{w.year} — {w.race_name || w.track}</li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          )}

          <Modals />
        </div>
      )}
    </div>
  );
}
