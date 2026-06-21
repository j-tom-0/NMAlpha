import React, { useState } from 'react';
import { api } from '../../api/client';
import { Loading, ErrorBox } from '../../components/Common';
import { DriverNameLink } from '../../components/DriverCardModal';
import { useNameCardModals } from '../../components/useNameCardModals';

export default function TeamLookup() {
  const [query, setQuery] = useState('');
  const [team, setTeam] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const { openDriver, Modals } = useNameCardModals();

  const search = async () => {
    if (!query.trim()) return;
    setLoading(true);
    setError(null);
    try {
      const result = await api.historyTeam(query.trim());
      setTeam(result);
    } catch (err) {
      setError(err);
      setTeam(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="box">
      <div className="box-title">TEAM LOOKUP</div>
      <div className="search-row">
        <input
          type="text"
          placeholder="Enter team name..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && search()}
        />
        <button className="cta" onClick={search} disabled={loading}>SEARCH</button>
      </div>

      {loading && <Loading />}
      <ErrorBox error={error} />

      {team && (
        <div>
          <div className="section-heading">{team.name.toUpperCase()}</div>
          {team.is_active && (
            <p className="muted">{team.manufacturer} &middot; Current Team Rating: {team.car_rating}</p>
          )}
          <div className="stat-strip">
            <div><span className="label">STARTS</span><span className="value">{team.starts}</span></div>
            <div><span className="label">WINS</span><span className="value">{team.wins}</span></div>
            <div><span className="label">TOP 5s</span><span className="value">{team.top5}</span></div>
            <div><span className="label">TOP 10s</span><span className="value">{team.top10}</span></div>
            <div><span className="label">TITLES</span><span className="value">{team.championships}</span></div>
          </div>

          {team.driver_history.length > 0 && (
            <div>
              <div className="section-heading">DRIVERS IN TEAM HISTORY</div>
              <div className="table-scroll">
                <table>
                  <thead>
                    <tr><th>#</th><th>Driver</th><th>Years</th><th>Starts</th><th>Wins</th><th>T5</th><th>T10</th></tr>
                  </thead>
                  <tbody>
                    {team.driver_history.map((d) => (
                      <tr key={d.driver}>
                        <td>{d.numbers.join(', ')}</td>
                        <td><DriverNameLink name={d.driver} onOpen={openDriver} /></td>
                        <td>{d.years.length > 1 ? `${d.years[0]}-${d.years[d.years.length - 1]}` : d.years[0]}</td>
                        <td>{d.starts}</td>
                        <td>{d.wins}</td>
                        <td>{d.top5}</td>
                        <td>{d.top10}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          )}

          {team.is_active && (
            <div>
              <div className="section-heading">CURRENT LINEUP</div>
              {team.current_lineup.length === 0 ? (
                <p className="muted">No active cars.</p>
              ) : (
                <ul className="list-clean">
                  {team.current_lineup.map((seat) => (
                    <li key={seat.number}>
                      #{seat.number}{' '}
                      {seat.driver !== 'Open' ? (
                        <DriverNameLink name={seat.driver} onOpen={openDriver} />
                      ) : seat.driver}
                      {' '}<span className="tag">{seat.status}</span>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          )}

          <Modals />
        </div>
      )}
    </div>
  );
}
