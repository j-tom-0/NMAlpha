import React, { useState } from 'react';
import { api } from '../../api/client';
import { Loading, ErrorBox, EmptyState } from '../../components/Common';
import { DriverNameLink } from '../../components/DriverCardModal';
import { useNameCardModals } from '../../components/useNameCardModals';
import RaceResultSummary from '../../components/RaceResultSummary';

export default function RaceWinnerLookup() {
  const [query, setQuery] = useState('');
  const [yearRows, setYearRows] = useState(null);
  const [searchedYear, setSearchedYear] = useState(null);
  const [trackRows, setTrackRows] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [openRaceIndex, setOpenRaceIndex] = useState(null);
  const [openRaceYear, setOpenRaceYear] = useState(null);
  const { openDriver, Modals } = useNameCardModals();

  const search = async () => {
    const q = query.trim();
    if (!q) return;
    setLoading(true);
    setError(null);
    setYearRows(null);
    setTrackRows(null);
    setOpenRaceIndex(null);
    setOpenRaceYear(null);
    try {
      if (/^\d+$/.test(q)) {
        const year = parseInt(q, 10);
        const result = await api.historyRaceWinnerByYear(year);
        setYearRows(result);
        setSearchedYear(year);
      } else {
        const result = await api.historyRaceWinnerByTrack(q);
        setTrackRows(result);
      }
    } catch (err) {
      setError(err);
    } finally {
      setLoading(false);
    }
  };

  const openRace = (raceNumber, year) => {
    setOpenRaceIndex(raceNumber - 1);
    setOpenRaceYear(year);
  };

  return (
    <div className="box">
      <div className="box-title">RACE WINNER LOOKUP</div>
      <div className="search-row">
        <input
          type="text"
          placeholder="Enter year or track name..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && search()}
        />
        <button className="cta" onClick={search} disabled={loading}>SEARCH</button>
      </div>

      {loading && <Loading />}
      <ErrorBox error={error} />

      {openRaceIndex !== null && (
        <RaceResultSummary
          raceIndex={openRaceIndex}
          year={openRaceYear}
          onClose={() => { setOpenRaceIndex(null); setOpenRaceYear(null); }}
        />
      )}

      {yearRows && (
        <div className="table-scroll">
          <table>
            <thead>
              <tr><th>#</th><th>Race</th><th>Winner</th><th>Pole</th><th>Most Led</th></tr>
            </thead>
            <tbody>
              {yearRows.map((r) => (
                <tr
                  key={r.race_number}
                  className={r.completed ? 'clickable-row' : ''}
                  onClick={() => r.completed && openRace(r.race_number, searchedYear)}
                >
                  <td className="pos-num">{r.race_number}</td>
                  <td>{r.race_name}</td>
                  <td onClick={(e) => e.stopPropagation()}>
                    {r.completed
                      ? <DriverNameLink name={r.winner_name} onOpen={openDriver}>{r.winner}</DriverNameLink>
                      : <span className="muted">Not run</span>}
                  </td>
                  <td onClick={(e) => e.stopPropagation()}>
                    {r.pole ? <DriverNameLink name={r.pole} onOpen={openDriver} /> : '—'}
                  </td>
                  <td onClick={(e) => e.stopPropagation()}>
                    {r.most_laps_led_driver ? (
                      <>
                        <DriverNameLink name={r.most_laps_led_driver} onOpen={openDriver} /> ({r.most_laps_led})
                      </>
                    ) : '—'}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {trackRows && trackRows.length === 0 && <EmptyState>No race winner history found for that search.</EmptyState>}
      {trackRows && trackRows.length > 0 && (
        <div className="table-scroll">
          <table>
            <thead>
              <tr><th>Year</th><th>Race</th><th>Winner</th><th>Pole</th></tr>
            </thead>
            <tbody>
              {trackRows.map((r, idx) => (
                <tr
                  key={idx}
                  className="clickable-row"
                  onClick={() => openRace(r.race_number, r.year)}
                >
                  <td>{r.year}</td>
                  <td>({r.race_number}) {r.race_name}</td>
                  <td onClick={(e) => e.stopPropagation()}>
                    <DriverNameLink name={r.winner_name} onOpen={openDriver}>{r.winner}</DriverNameLink>
                  </td>
                  <td onClick={(e) => e.stopPropagation()}>
                    {r.pole && r.pole !== 'N/A' ? <DriverNameLink name={r.pole} onOpen={openDriver} /> : r.pole}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <Modals />
    </div>
  );
}
