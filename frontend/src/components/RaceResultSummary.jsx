import React, { useState } from 'react';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { Loading, ErrorBox } from './Common';
import { DriverNameLink } from './DriverCardModal';
import { TeamNameLink } from './TeamCardModal';
import { useNameCardModals } from './useNameCardModals';

/**
 * Shows a past race the way the post-race screen in Race Weekend does:
 * truncated top-10 results + the full recap article first, with a
 * "View Full Results" button revealing the complete finishing order.
 * Backed by GET /api/schedule/{race_index} (current season) or
 * GET /api/history/race-result/{year}/{race_index} (any completed season,
 * when `year` is passed) -- both return the same build_saved_race_result
 * shape including the recap article, so this is purely a frontend
 * presentation choice, no new backend data needed beyond the year-aware
 * lookup itself.
 *
 * Used by SchedulePage (clicking a completed race, current season only)
 * and RaceWinnerLookup (clicking a race row, which can span any year),
 * so all three views land on the exact same component.
 *
 * Usage: <RaceResultSummary raceIndex={n} onClose={...} />
 *        <RaceResultSummary raceIndex={n} year={2026} onClose={...} />
 */
export default function RaceResultSummary({ raceIndex, year, onClose }) {
  const { data, error, loading, refetch } = useApiData(
    () => (year != null ? api.raceResultDetailByYear(year, raceIndex) : api.raceResultDetail(raceIndex)),
    [raceIndex, year]
  );
  const [showFullResults, setShowFullResults] = useState(false);
  const { openDriver, openTeam, Modals } = useNameCardModals();

  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data) return null;

  const top10 = data.results.slice(0, 10);
  const rows = showFullResults ? data.results : top10;

  return (
    <div className="box">
      <div className="box-title">{data.race_name?.toUpperCase() || `RACE ${raceIndex + 1}`} — RESULTS</div>
      <p className="muted">
        {data.type?.replace('_', ' ')} &middot; {data.race_laps} laps &middot;{' '}
        {data.lead_changes} lead changes
        {data.weather_type && data.weather_type !== 'clear' ? ` \u00b7 ${data.weather_note || data.weather_type}` : ''}
      </p>

      {!showFullResults && (
        <div className="cta-row" style={{ marginTop: 0, marginBottom: 14 }}>
          <button className="cta secondary" onClick={() => setShowFullResults(true)}>VIEW FULL RESULTS</button>
        </div>
      )}

      <div className="table-scroll">
        <table>
          <thead>
            <tr><th>Pos</th><th>#</th><th>Driver</th><th>Team</th><th>Started</th><th>Pts</th><th>Status</th></tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.driver} className={r.position === 1 ? 'lead-row' : ''}>
                <td className="pos-num">{r.position}</td>
                <td>#{r.number}</td>
                <td><DriverNameLink name={r.driver} onOpen={openDriver} /></td>
                <td><TeamNameLink name={r.team} onOpen={openTeam} /></td>
                <td>{r.start}</td>
                <td>{r.race_points ?? 0}</td>
                <td>{r.status || '—'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {!showFullResults && data.article && (
        <div style={{ marginTop: 16 }}>
          <div className="section-heading">RACE RECAP</div>
          <div className="article-text">{data.article}</div>
        </div>
      )}

      <div className="cta-row">
        {showFullResults && (
          <button className="cta secondary" onClick={() => setShowFullResults(false)}>HIDE FULL RESULTS</button>
        )}
        {onClose && <button className="cta secondary" onClick={onClose}>CLOSE</button>}
      </div>

      <Modals />
    </div>
  );
}
