import React from 'react';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { Loading, ErrorBox } from './Common';

/**
 * Lightweight popup card showing a driver's bio, career totals, year-by-year
 * stats, and accomplishments -- the same data as History > Driver Lookup,
 * without navigating away from whatever page triggered it. Render
 * conditionally: <DriverCardModal driverName={x} onClose={...} /> only
 * when driverName is non-null.
 */
export default function DriverCardModal({ driverName, onClose, onOpenTeam }) {
  const { data: driver, error, loading, refetch } = useApiData(
    () => api.historyDriver(driverName),
    [driverName]
  );

  const handleOverlayClick = (e) => {
    if (e.target === e.currentTarget) onClose();
  };

  const teamIsClickable = onOpenTeam && driver?.bio?.team && !['Free Agent', 'Retired/Inactive', 'Not active'].includes(driver.bio.team);

  return (
    <div className="modal-overlay" onClick={handleOverlayClick}>
      <div className="modal-card">
        <button className="modal-close" onClick={onClose} aria-label="Close">X</button>

        {loading && <Loading />}
        {error && <ErrorBox error={error} onRetry={refetch} />}

        {driver && (
          <div>
            <div className="section-heading">{driver.name.toUpperCase()}</div>
            <div className="stat-strip">
              <div>
                <span className="label">TEAM</span>
                <span className="value">
                  {teamIsClickable ? (
                    <button className="driver-name-link" onClick={() => onOpenTeam(driver.bio.team)}>
                      {driver.bio.team}
                    </button>
                  ) : driver.bio.team}
                </span>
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
                        <th>Year</th><th>Team</th><th>#</th><th>Pts</th><th>Starts</th>
                        <th>Wins</th><th>T5</th><th>T10</th><th>AVG</th><th>Pos</th>
                      </tr>
                    </thead>
                    <tbody>
                      {driver.yearly_stats.map((y) => (
                        <tr key={y.year}>
                          <td>{y.year}</td>
                          <td>{y.team}</td>
                          <td>#{y.number}</td>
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
 * Clickable driver name button that opens the DriverCardModal when clicked.
 * Drop-in replacement for plain text wherever a driver name is displayed.
 * Usage: <DriverNameLink name={row.driver} onOpen={setSelectedDriver} />
 * By default renders `name` as the button text; pass `children` to show
 * different display text (e.g. "#35 Riley Herbst") while still looking up
 * by the raw `name`.
 */
export function DriverNameLink({ name, onOpen, children }) {
  if (!name) return null;
  return (
    <button className="driver-name-link" onClick={() => onOpen(name)}>
      {children ?? name}
    </button>
  );
}
