import React, { useState } from 'react';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { Loading, ErrorBox, EmptyState } from '../components/Common';
import { DriverNameLink } from '../components/DriverCardModal';
import { useNameCardModals } from '../components/useNameCardModals';
import RaceResultSummary from '../components/RaceResultSummary';

export default function SchedulePage() {
  const { data, error, loading, refetch } = useApiData(() => api.schedule(), []);
  const [openRaceIndex, setOpenRaceIndex] = useState(null);
  const { openDriver, Modals } = useNameCardModals();

  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No schedule found.</EmptyState>;

  return (
    <div>
      {openRaceIndex !== null && (
        <RaceResultSummary raceIndex={openRaceIndex} onClose={() => setOpenRaceIndex(null)} />
      )}
      <div className="box">
        <div className="box-title">SCHEDULE / RESULTS</div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr><th>#</th><th>Race</th><th>Type</th><th>Status</th></tr>
            </thead>
            <tbody>
              {data.map((race) => (
                <tr
                  key={race.race_number}
                  className={`${race.is_next ? 'lead-row' : ''} ${race.completed ? 'clickable-row' : ''}`}
                  onClick={() => race.completed && setOpenRaceIndex(race.race_number - 1)}
                >
                  <td className="pos-num">{race.race_number}</td>
                  <td>{race.name}</td>
                  <td>{race.type.replace('_', ' ')}</td>
                  <td>
                    {race.completed
                      ? (
                        <span onClick={(e) => e.stopPropagation()}>
                          Winner: <DriverNameLink name={race.winner_name} onOpen={openDriver}>{race.winner}</DriverNameLink>
                        </span>
                      )
                      : race.is_next
                        ? <span className="tag win">NEXT RACE</span>
                        : <span className="muted">Not run</span>}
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
