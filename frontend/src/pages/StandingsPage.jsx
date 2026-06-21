import React from 'react';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { Loading, ErrorBox, EmptyState } from '../components/Common';
import { DriverNameLink } from '../components/DriverCardModal';
import { TeamNameLink } from '../components/TeamCardModal';
import { useNameCardModals } from '../components/useNameCardModals';

export default function StandingsPage() {
  const { data, error, loading, refetch } = useApiData(() => api.standings(), []);
  const { openDriver, openTeam, Modals } = useNameCardModals();

  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.rows.length === 0) return <EmptyState>No standings yet — run a race weekend first.</EmptyState>;

  return (
    <div className="box">
      <div className="box-title">{data.chase_active ? 'STANDINGS — THE CHASE' : 'STANDINGS'}</div>
      {!data.chase_active && data.regular_season_races_left > 0 && (
        <p className="muted">
          Top 16 in points qualify for the Chase. Regular-season races left: {data.regular_season_races_left}.
        </p>
      )}
      <div className="table-scroll">
        <table>
          <thead>
            <tr>
              <th>Pos</th><th>#</th><th>Driver</th><th>Team</th><th>Pts</th><th>AVG</th>
              <th>Starts</th><th>Wins</th><th>T5</th><th>T10</th>
            </tr>
          </thead>
          <tbody>
            {data.rows.map((row) => (
              <tr key={row.driver} className={row.position === 1 ? 'lead-row' : ''}>
                <td className="pos-num">{row.position}</td>
                <td>#{row.number}</td>
                <td>
                  <DriverNameLink name={row.driver} onOpen={openDriver} />
                  {row.chase_label && <span className="tag chase" style={{ marginLeft: 6 }}>{row.chase_label.trim()}</span>}
                </td>
                <td><TeamNameLink name={row.team} onOpen={openTeam} /></td>
                <td>{row.points}</td>
                <td>{row.avg_finish}</td>
                <td>{row.starts}</td>
                <td>{row.wins}</td>
                <td>{row.top5}</td>
                <td>{row.top10}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <Modals />
    </div>
  );
}
