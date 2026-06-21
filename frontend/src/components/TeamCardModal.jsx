import React from 'react';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { Loading, ErrorBox } from './Common';

/**
 * Lightweight popup card showing a team's manufacturer, rating, all-time
 * record, driver history, and current lineup -- the same data as
 * History > Team Lookup, without navigating away. Render conditionally:
 * <TeamCardModal teamName={x} onClose={...} /> only when teamName is
 * non-null.
 */
export default function TeamCardModal({ teamName, onClose, onOpenDriver }) {
  const { data: team, error, loading, refetch } = useApiData(
    () => api.historyTeam(teamName),
    [teamName]
  );

  const handleOverlayClick = (e) => {
    if (e.target === e.currentTarget) onClose();
  };

  return (
    <div className="modal-overlay" onClick={handleOverlayClick}>
      <div className="modal-card">
        <button className="modal-close" onClick={onClose} aria-label="Close">X</button>

        {loading && <Loading />}
        {error && <ErrorBox error={error} onRetry={refetch} />}

        {team && (
          <div>
            <div className="section-heading">{team.name.toUpperCase()}</div>
            {team.is_active && (
              <p className="muted" style={{ marginTop: 0 }}>
                {team.manufacturer} &middot; Current Team Rating: {team.car_rating}
              </p>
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
                      <tr><th>Driver</th><th>#</th><th>Years</th><th>Starts</th><th>Wins</th><th>T5</th><th>T10</th></tr>
                    </thead>
                    <tbody>
                      {team.driver_history.map((d) => (
                        <tr key={d.driver}>
                          <td>
                            {onOpenDriver ? (
                              <button className="driver-name-link" onClick={() => onOpenDriver(d.driver)}>
                                {d.driver}
                              </button>
                            ) : d.driver}
                          </td>
                          <td>{d.numbers.join(', ')}</td>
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
                        {onOpenDriver && seat.driver !== 'Open' ? (
                          <button className="driver-name-link" onClick={() => onOpenDriver(seat.driver)}>
                            {seat.driver}
                          </button>
                        ) : seat.driver}
                        {' '}<span className="tag">{seat.status}</span>
                      </li>
                    ))}
                  </ul>
                )}
              </div>
            )}
          </div>
        )}

        <div className="cta-row">
          <button className="cta secondary" onClick={onClose}>CLOSE</button>
        </div>
      </div>
    </div>
  );
}

/**
 * Clickable team name button that opens the TeamCardModal when clicked.
 * Drop-in replacement for plain text wherever a team name is displayed.
 * Usage: <TeamNameLink name={row.team} onOpen={setSelectedTeam} />
 */
export function TeamNameLink({ name, onOpen }) {
  if (!name || name === 'Free Agent') return null;
  return (
    <button className="driver-name-link" onClick={() => onOpen(name)}>
      {name}
    </button>
  );
}
