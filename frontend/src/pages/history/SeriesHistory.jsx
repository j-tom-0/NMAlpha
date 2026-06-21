import React, { useState } from 'react';
import { api } from '../../api/client';
import { useApiData } from '../../api/useApiData';
import { Loading, ErrorBox, EmptyState } from '../../components/Common';
import { DriverNameLink } from '../../components/DriverCardModal';
import { TeamNameLink } from '../../components/TeamCardModal';
import { useNameCardModals } from '../../components/useNameCardModals';

function YearStandingsDetail({ year, onClose }) {
  const { data: rows, error, loading, refetch } = useApiData(() => api.historyStandings(year), [year]);
  const { openDriver, openTeam, Modals } = useNameCardModals();

  return (
    <div className="box">
      <div className="box-title">{year} STANDINGS</div>
      {loading && <Loading />}
      {error && <ErrorBox error={error} onRetry={refetch} />}
      {rows && rows.length === 0 && <EmptyState>No standings found for {year}.</EmptyState>}
      {rows && rows.length > 0 && (
        <div className="table-scroll">
          <table>
            <thead>
              <tr><th>Pos</th><th>#</th><th>Driver</th><th>Team</th><th>Pts</th><th>Wins</th><th>T5</th><th>T10</th></tr>
            </thead>
            <tbody>
              {rows.map((r) => (
                <tr key={r.driver} className={r.position === 1 ? 'lead-row' : ''}>
                  <td className="pos-num">{r.position}</td>
                  <td>#{r.number}</td>
                  <td>
                    <DriverNameLink name={r.driver} onOpen={openDriver} />
                    {r.made_chase && <span className="tag chase" style={{ marginLeft: 6 }}>CHASE</span>}
                  </td>
                  <td><TeamNameLink name={r.team} onOpen={openTeam} /></td>
                  <td>{r.points}</td>
                  <td>{r.wins}</td>
                  <td>{r.top5}</td>
                  <td>{r.top10}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      <div className="cta-row">
        <button className="cta secondary" onClick={onClose}>CLOSE</button>
      </div>
      <Modals />
    </div>
  );
}

export default function SeriesHistory() {
  const { data, error, loading, refetch } = useApiData(() => api.historySeries(), []);
  const [openYear, setOpenYear] = useState(null);
  const { openDriver, openTeam, Modals } = useNameCardModals();

  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No completed seasons in history yet.</EmptyState>;

  return (
    <div>
      {openYear !== null && (
        <YearStandingsDetail year={openYear} onClose={() => setOpenYear(null)} />
      )}
      <div className="box">
        <div className="box-title">SERIES HISTORY</div>
        <p className="muted">Click a season to view its full final standings.</p>
        <div className="table-scroll">
          <table>
            <thead>
              <tr><th>Year</th><th>Cup Champion</th><th>National Series</th><th>Truck Series</th><th>Rookie of Year</th></tr>
            </thead>
            <tbody>
              {data.map((row) => (
                <tr key={row.year} className="clickable-row" onClick={() => setOpenYear(row.year)}>
                  <td className="pos-num">{row.year}</td>
                  <td onClick={(e) => e.stopPropagation()}>
                    {row.champion ? (
                      <>
                        #{row.champion_number} <DriverNameLink name={row.champion} onOpen={openDriver} /> (
                        <TeamNameLink name={row.champion_team} onOpen={openTeam} />, {row.champion_wins} wins)
                      </>
                    ) : 'No Champion'}
                  </td>
                  <td>{row.oreilly_series_champion}</td>
                  <td>{row.truck_series_champion}</td>
                  <td onClick={(e) => e.stopPropagation()}>
                    {row.rookie_of_year ? <DriverNameLink name={row.rookie_of_year} onOpen={openDriver} /> : '—'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <Modals />
      </div>
    </div>
  );
}
