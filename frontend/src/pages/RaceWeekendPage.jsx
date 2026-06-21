import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { useGame } from '../GameContext';
import { Loading, ErrorBox } from '../components/Common';
import { DriverNameLink } from '../components/DriverCardModal';
import { TeamNameLink } from '../components/TeamCardModal';
import { useNameCardModals } from '../components/useNameCardModals';
import RaceResultSummary from '../components/RaceResultSummary';

function EntryListView({ data, openDriver, openTeam }) {
  return (
    <div className="box">
      <div className="box-title">{data.track.display_name.toUpperCase()} — ENTRY LIST</div>
      <p className="muted">
        {data.entries.length} cars entered &middot; max {data.max_field_size} starters
      </p>
      <div className="table-scroll">
        <table>
          <thead>
            <tr><th>#</th><th>Driver</th><th>Team</th><th>Status</th></tr>
          </thead>
          <tbody>
            {data.entries.map((e) => (
              <tr key={`${e.number}-${e.driver}`}>
                <td>#{e.number}</td>
                <td>
                  <DriverNameLink name={e.driver} onOpen={openDriver} />
                  {e.replacement_for && <span className="muted"> (sub for {e.replacement_for})</span>}
                </td>
                <td><TeamNameLink name={e.team} onOpen={openTeam} /></td>
                <td><span className="tag">{e.entry_status.toUpperCase()}</span></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

function StartingLineupView({ data, openDriver, openTeam }) {
  return (
    <div className="box">
      <div className="box-title">{data.track.display_name.toUpperCase()} — STARTING LINEUP</div>
      <p className="muted">
        {data.starting_lineup.length} starters
        {data.dnq_results.length > 0 ? ` \u00b7 ${data.dnq_results.length} did not qualify` : ''}
      </p>
      <div className="table-scroll">
        <table>
          <thead>
            <tr><th>Pos</th><th>#</th><th>Driver</th><th>Team</th></tr>
          </thead>
          <tbody>
            {data.starting_lineup.map((r, idx) => (
              <tr key={r.driver} className={idx === 0 ? 'lead-row' : ''}>
                <td className="pos-num">{idx + 1}</td>
                <td>#{r.number}</td>
                <td><DriverNameLink name={r.driver} onOpen={openDriver} /></td>
                <td><TeamNameLink name={r.team} onOpen={openTeam} /></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {data.dnq_results.length > 0 && (
        <div>
          <div className="section-heading">DID NOT QUALIFY</div>
          <ul className="list-clean">
            {data.dnq_results.map((q) => (
              <li key={q.driver}>
                #{q.number} <DriverNameLink name={q.driver} onOpen={openDriver} /> — <TeamNameLink name={q.team} onOpen={openTeam} />
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

function RaceResultsView({ result, onViewFullResults, onNextRace, openDriver, openTeam }) {
  const top10 = result.race_results.slice(0, 10);

  return (
    <div>
      {!result.season_complete && (
        <div className="cta-row" style={{ marginTop: 0 }}>
          <button className="cta" onClick={onNextRace}>VIEW NEXT RACE</button>
        </div>
      )}

      <div className="box">
        <div className="box-title">{result.track.display_name.toUpperCase()} — RESULTS</div>
        <p className="muted">
          {result.track.type.replace('_', ' ')} &middot; {result.track.laps} laps &middot;{' '}
          {result.cautions} cautions &middot; {result.lead_changes} lead changes
          {result.overtime ? ' \u00b7 OVERTIME' : ''}
        </p>
        <div className="cta-row" style={{ marginTop: 0, marginBottom: 14 }}>
          <button className="cta secondary" onClick={onViewFullResults}>VIEW FULL RESULTS</button>
        </div>
        <div className="table-scroll">
          <table>
            <thead>
              <tr><th>Pos</th><th>#</th><th>Driver</th><th>Team</th><th>Started</th><th>Pts</th></tr>
            </thead>
            <tbody>
              {top10.map((r, idx) => (
                <tr key={r.driver} className={idx === 0 ? 'lead-row' : ''}>
                  <td className="pos-num">{idx + 1}</td>
                  <td>#{r.number}</td>
                  <td><DriverNameLink name={r.driver} onOpen={openDriver} /></td>
                  <td><TeamNameLink name={r.team} onOpen={openTeam} /></td>
                  <td>{r.start}</td>
                  <td>{r.race_points ?? 0}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="box">
        <div className="box-title">RACE RECAP</div>
        <div className="article-text">{result.article}</div>
      </div>

      {result.season_complete && (
        <div className="box">
          <div className="box-title">SEASON COMPLETE</div>
          <p>That was the final race of the season. Head to the Offseason page to run Silly Season.</p>
          <div className="cta-row">
            <Link to="/offseason" className="cta" style={{ textDecoration: 'none' }}>GO TO OFFSEASON</Link>
          </div>
        </div>
      )}
    </div>
  );
}

export default function RaceWeekendPage() {
  const { refreshMenuState } = useGame();
  const { data: raceInfo, error: infoError, loading: infoLoading, refetch } = useApiData(
    () => api.raceWeekendInfo(),
    []
  );
  const { openDriver, openTeam, Modals } = useNameCardModals();

  const [entryListData, setEntryListData] = useState(null);
  const [qualifyingData, setQualifyingData] = useState(null);
  const [raceResult, setRaceResult] = useState(null);
  const [fullResultsRaceIndex, setFullResultsRaceIndex] = useState(null);

  const [busy, setBusy] = useState(false);
  const [actionError, setActionError] = useState(null);

  const handleViewEntryList = async () => {
    setBusy(true);
    setActionError(null);
    try {
      const res = await api.raceWeekendEntryList();
      setEntryListData(res);
    } catch (err) {
      setActionError(err);
    } finally {
      setBusy(false);
    }
  };

  const handleRunQualifying = async () => {
    setBusy(true);
    setActionError(null);
    try {
      const res = await api.raceWeekendRunQualifying();
      setQualifyingData(res);
    } catch (err) {
      setActionError(err);
    } finally {
      setBusy(false);
    }
  };

  const handleRunRace = async () => {
    setBusy(true);
    setActionError(null);
    try {
      const res = await api.raceWeekendRunRace();
      setRaceResult(res);
      refreshMenuState();
    } catch (err) {
      setActionError(err);
    } finally {
      setBusy(false);
    }
  };

  const handleNextRace = () => {
    setEntryListData(null);
    setQualifyingData(null);
    setRaceResult(null);
    refetch();
  };

  if (fullResultsRaceIndex !== null) {
    return (
      <div>
        <RaceResultSummary
          raceIndex={fullResultsRaceIndex}
          onClose={() => setFullResultsRaceIndex(null)}
        />
        <Modals />
      </div>
    );
  }

  if (raceResult) {
    return (
      <div>
        <RaceResultsView
          result={raceResult}
          onViewFullResults={() => setFullResultsRaceIndex(raceResult.race_index)}
          onNextRace={handleNextRace}
          openDriver={openDriver}
          openTeam={openTeam}
        />
        <Modals />
      </div>
    );
  }

  if (infoLoading) return <Loading />;

  if (infoError) {
    if (infoError.status === 409) {
      return (
        <div className="box">
          <div className="box-title">SEASON COMPLETE</div>
          <p>{infoError.detail}</p>
          <div className="cta-row">
            <Link to="/offseason" className="cta" style={{ textDecoration: 'none' }}>GO TO OFFSEASON</Link>
          </div>
        </div>
      );
    }
    return <ErrorBox error={infoError} onRetry={refetch} />;
  }

  if (!raceInfo) return null;

  const qualifyingDone = qualifyingData?.qualifying_done ?? raceInfo.qualifying_done;

  return (
    <div>
      <div className="box">
        <div className="box-title">RACE {raceInfo.race_number} — {raceInfo.name.toUpperCase()}</div>
        <div className="stat-strip">
          <div><span className="label">TRACK</span><span className="value">{raceInfo.track}</span></div>
          <div><span className="label">TYPE</span><span className="value">{raceInfo.type.replace('_', ' ').toUpperCase()}</span></div>
          <div><span className="label">LAPS</span><span className="value">{raceInfo.laps}</span></div>
          <div><span className="label">MILES</span><span className="value">{raceInfo.distance_miles}</span></div>
        </div>
        <ErrorBox error={actionError} />
        {busy ? (
          <Loading label="WORKING..." />
        ) : (
          <div className="cta-row">
            <button className="cta secondary" onClick={handleViewEntryList}>VIEW ENTRY LIST</button>
            <button className="cta" onClick={handleRunQualifying}>
              {qualifyingDone ? 'STARTING LINEUP' : 'RUN QUALIFYING'}
            </button>
            <button className="cta" onClick={handleRunRace}>RUN RACE</button>
          </div>
        )}
      </div>

      {entryListData && <EntryListView data={entryListData} openDriver={openDriver} openTeam={openTeam} />}
      {qualifyingData && <StartingLineupView data={qualifyingData} openDriver={openDriver} openTeam={openTeam} />}
      <Modals />
    </div>
  );
}
