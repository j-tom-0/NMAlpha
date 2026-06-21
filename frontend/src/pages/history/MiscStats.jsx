import React, { useState } from 'react';
import { api } from '../../api/client';
import { useApiData } from '../../api/useApiData';
import { Loading, ErrorBox, EmptyState } from '../../components/Common';
import { DriverNameLink } from '../../components/DriverCardModal';
import { TeamNameLink } from '../../components/TeamCardModal';
import { useNameCardModals } from '../../components/useNameCardModals';
import HighlightedText from '../../components/HighlightedText';

const MISC_TABS = [
  'Flips',
  'Photo Finishes',
  'Injuries',
  'Suspensions',
  'Win Streaks',
  'Winless Streaks',
  'Most Wins',
  'Transfers',
  'First-Time Winners',
];

function Flips() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscFlips(), []);
  const { openDriver, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No flips have been recorded yet.</EmptyState>;
  return (
    <div>
      <ul className="list-clean">
        {data.map((f, idx) => (
          <li key={idx}>
            {f.year} {f.race_name || f.track} — <DriverNameLink name={f.driver} onOpen={openDriver} /> rolled {f.rolls} time(s)
          </li>
        ))}
      </ul>
      <Modals />
    </div>
  );
}

function PhotoFinishes() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscPhotoFinishes(), []);
  const { openDriver, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No photo finishes have been recorded yet.</EmptyState>;
  return (
    <div>
      <ul className="list-clean">
        {data.map((f, idx) => (
          <li key={idx}>
            {f.year} {f.race_name || f.track} —{' '}
            <DriverNameLink name={f.winner} onOpen={openDriver} /> over{' '}
            <DriverNameLink name={f.runner_up} onOpen={openDriver} /> by{' '}
            {typeof f.margin === 'number' ? `${f.margin.toFixed(3)} seconds` : 'unknown margin'}
          </li>
        ))}
      </ul>
      <Modals />
    </div>
  );
}

function Injuries() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscInjuries(), []);
  const { openDriver, openTeam, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No driver injuries have been recorded yet.</EmptyState>;
  return (
    <div>
      <ul className="list-clean">
        {data.map((i, idx) => (
          <li key={idx}>
            {i.year} &middot; {i.race} &middot; #{i.number}{' '}
            <DriverNameLink name={i.driver} onOpen={openDriver} /> ({i.team ? <TeamNameLink name={i.team} onOpen={openTeam} /> : null}) —{' '}
            {i.career_ending ? 'career-ending injury' : `missed ${i.races_missed} race${i.races_missed !== 1 ? 's' : ''}`}
            {i.substitute && i.substitute !== 'TBD' ? (
              <> | Substitute: <DriverNameLink name={i.substitute} onOpen={openDriver} /></>
            ) : ''}
          </li>
        ))}
      </ul>
      <Modals />
    </div>
  );
}

function Suspensions() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscSuspensions(), []);
  const { openDriver, openTeam, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No driver suspensions have been recorded yet.</EmptyState>;
  return (
    <div>
      <ul className="list-clean">
        {data.map((s, idx) => (
          <li key={idx}>
            {s.year} &middot; {s.race} &middot; #{s.number}{' '}
            <DriverNameLink name={s.driver} onOpen={openDriver} /> ({s.team ? <TeamNameLink name={s.team} onOpen={openTeam} /> : null}) —{' '}
            {s.races} race suspension for {s.reason}
            {s.victim ? <> after an incident with <DriverNameLink name={s.victim} onOpen={openDriver} /></> : ''}
          </li>
        ))}
      </ul>
      <Modals />
    </div>
  );
}

function WinStreaks() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscWinStreaks(), []);
  const { openDriver, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No winning streaks of 2+ races have been recorded yet.</EmptyState>;
  return (
    <div>
      <ul className="list-clean">
        {data.map((s, idx) => (
          <li key={idx}>
            {s.start_year} &middot; <DriverNameLink name={s.driver} onOpen={openDriver} /> — {s.length} in a row<br />
            <span className="muted">({s.start_race_number}) {s.start_race_name} through ({s.end_race_number}) {s.end_race_name}</span>
          </li>
        ))}
      </ul>
      <Modals />
    </div>
  );
}

function WinlessStreaks() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscWinlessStreaks(), []);
  const { openDriver, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No active previous winners have a winless streak yet.</EmptyState>;
  return (
    <div>
      <ul className="list-clean">
        {data.map((s, idx) => (
          <li key={idx}>
            <DriverNameLink name={s.driver} onOpen={openDriver} /> — {s.races_since_win} races since last win
            <br /><span className="muted">Last win: {s.last_win_year} ({s.last_win_race_number}) {s.last_win_race_name}</span>
          </li>
        ))}
      </ul>
      <Modals />
    </div>
  );
}

function MostWins() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscMostWins(), []);
  const { openDriver, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No win data available.</EmptyState>;
  return (
    <div className="table-scroll">
      <table>
        <thead><tr><th>Rank</th><th>Driver</th><th>Wins</th></tr></thead>
        <tbody>
          {data.map((row) => (
            <tr key={row.driver}>
              <td className="pos-num">{row.rank}</td>
              <td><DriverNameLink name={row.driver} onOpen={openDriver} /></td>
              <td>{row.wins}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <Modals />
    </div>
  );
}

function Transfers() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscTransfers(), []);
  const { data: knownNames } = useApiData(() => api.knownDriverNames(), []);
  const { openDriver, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No charter transfers or manufacturer changes have been recorded yet.</EmptyState>;
  return (
    <div>
      {data.map((yearBlock) => (
        <div key={yearBlock.year}>
          <div className="section-heading">{yearBlock.year}</div>
          {yearBlock.charter_transfers.length > 0 && (
            <div>
              <strong>Charter Transfers:</strong>
              <ul className="list-clean">
                {yearBlock.charter_transfers.map((t, idx) => (
                  <li key={idx}>
                    <HighlightedText text={t} knownNames={knownNames || []} onOpenDriver={openDriver} />
                  </li>
                ))}
              </ul>
            </div>
          )}
          {yearBlock.manufacturer_changes.length > 0 && (
            <div>
              <strong>Manufacturer Changes:</strong>
              <ul className="list-clean">
                {yearBlock.manufacturer_changes.map((t, idx) => (
                  <li key={idx}>
                    <HighlightedText text={t} knownNames={knownNames || []} onOpenDriver={openDriver} />
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      ))}
      <Modals />
    </div>
  );
}

function FirstTimeWinners() {
  const { data, error, loading, refetch } = useApiData(() => api.historyMiscFirstTimeWinners(), []);
  const { openDriver, openTeam, Modals } = useNameCardModals();
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No first-time winners have been recorded in this save yet.</EmptyState>;
  return (
    <div>
      <ul className="list-clean">
        {data.map((w, idx) => (
          <li key={idx}>
            {w.year} Race {w.race_number} - {w.race_name}: #{w.number}{' '}
            <DriverNameLink name={w.driver} onOpen={openDriver} />
            {w.team ? <> | <TeamNameLink name={w.team} onOpen={openTeam} /></> : ''}
          </li>
        ))}
      </ul>
      <Modals />
    </div>
  );
}

const MISC_COMPONENTS = {
  'Flips': Flips,
  'Photo Finishes': PhotoFinishes,
  'Injuries': Injuries,
  'Suspensions': Suspensions,
  'Win Streaks': WinStreaks,
  'Winless Streaks': WinlessStreaks,
  'Most Wins': MostWins,
  'Transfers': Transfers,
  'First-Time Winners': FirstTimeWinners,
};

export default function MiscStats() {
  const [tab, setTab] = useState('Flips');
  const Component = MISC_COMPONENTS[tab];

  return (
    <div className="box">
      <div className="box-title">MISC. STATS</div>
      <div className="search-row">
        {MISC_TABS.map((t) => (
          <button
            key={t}
            className={`cta ${tab === t ? '' : 'secondary'}`}
            onClick={() => setTab(t)}
            style={{ fontSize: '0.55rem' }}
          >
            {t.toUpperCase()}
          </button>
        ))}
      </div>
      <Component />
    </div>
  );
}
