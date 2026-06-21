import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { useGame } from '../GameContext';
import { Loading, ErrorBox } from '../components/Common';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { DriverNameLink } from '../components/DriverCardModal';
import { useNameCardModals } from '../components/useNameCardModals';

function StartScreen() {
  const { startNewLeague } = useGame();
  const [starting, setStarting] = useState(false);
  const [error, setError] = useState(null);

  const handleStart = async () => {
    setStarting(true);
    setError(null);
    try {
      await startNewLeague();
    } catch (err) {
      setError(err);
      setStarting(false);
    }
  };

  return (
    <div className="box">
      <div className="box-title">WELCOME</div>
      <p>
        No league is currently active. Start a new Cup Series league to seed
        a fresh field of teams and drivers and begin the season, or load a
        save from the Save / Load page.
      </p>
      <ErrorBox error={error} onRetry={handleStart} />
      <div className="cta-row">
        <button className="cta" onClick={handleStart} disabled={starting}>
          {starting ? 'STARTING...' : 'START NEW LEAGUE'}
        </button>
        <Link to="/saves" className="cta secondary" style={{ textDecoration: 'none', display: 'inline-flex', alignItems: 'center' }}>
          LOAD A SAVE
        </Link>
      </div>
    </div>
  );
}

function NewsBox() {
  const { data, error, loading, refetch } = useApiData(() => api.nascarNews(), []);

  return (
    <div className="box">
      <div className="box-title">NASCAR NEWS</div>
      {loading && <Loading />}
      {error && <ErrorBox error={error} onRetry={refetch} />}
      {data && (
        <div>
          <p className="muted" style={{ marginTop: 0 }}>{data.heading}</p>
          <ul className="list-clean">
            {data.stories.map((story, idx) => (
              <li key={idx}>{story}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

function MiniStandingsBox() {
  const { data, error, loading, refetch } = useApiData(() => api.standings(), []);
  const { openDriver, Modals } = useNameCardModals();
  const rows = data?.rows?.slice(0, 5) || [];

  return (
    <div className="box">
      <div className="box-title">STANDINGS</div>
      {loading && <Loading />}
      {error && <ErrorBox error={error} onRetry={refetch} />}
      {data && rows.length === 0 && <p className="muted">No standings yet — run a race weekend first.</p>}
      {data && rows.length > 0 && (
        <div>
          <table>
            <tbody>
              {rows.map((row) => (
                <tr key={row.driver} className={row.position === 1 ? 'lead-row' : ''}>
                  <td className="pos-num">{row.position}</td>
                  <td>#{row.number}</td>
                  <td><DriverNameLink name={row.driver} onOpen={openDriver} /></td>
                  <td>{row.points} pts</td>
                </tr>
              ))}
            </tbody>
          </table>
          <div className="cta-row">
            <Link to="/standings" className="cta secondary" style={{ textDecoration: 'none' }}>FULL STANDINGS</Link>
          </div>
          <Modals />
        </div>
      )}
    </div>
  );
}

function MiniScheduleBox() {
  const { data, error, loading, refetch } = useApiData(() => api.schedule(), []);
  const { openDriver, Modals } = useNameCardModals();
  // Show a small window centered on "next race": a couple completed races
  // for context, plus the upcoming ones.
  let rows = [];
  if (data && data.length > 0) {
    const nextIndex = data.findIndex((r) => r.is_next);
    const centerIndex = nextIndex === -1 ? data.length - 1 : nextIndex;
    const start = Math.max(0, centerIndex - 1);
    rows = data.slice(start, start + 5);
  }

  return (
    <div className="box">
      <div className="box-title">SCHEDULE</div>
      {loading && <Loading />}
      {error && <ErrorBox error={error} onRetry={refetch} />}
      {data && rows.length > 0 && (
        <div>
          <table>
            <tbody>
              {rows.map((race) => (
                <tr key={race.race_number} className={race.is_next ? 'lead-row' : ''}>
                  <td className="pos-num">{race.race_number}</td>
                  <td>{race.name}</td>
                  <td>
                    {race.completed
                      ? <DriverNameLink name={race.winner_name} onOpen={openDriver}>{race.winner}</DriverNameLink>
                      : race.is_next
                        ? <span className="tag win">NEXT</span>
                        : <span className="muted">—</span>}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          <Modals />
          <div className="cta-row">
            <Link to="/schedule" className="cta secondary" style={{ textDecoration: 'none' }}>FULL SCHEDULE</Link>
          </div>
        </div>
      )}
    </div>
  );
}

function Dashboard() {
  const { menuState } = useGame();
  if (!menuState) return <Loading />;

  const { current_year, current_race_index, total_races, season_complete, chase_active, next_race } = menuState;

  return (
    <div className="grid-2">
      <div>
        <div className="box">
          <div className="box-title">LEAGUE STATUS</div>
          <div className="stat-strip">
            <div><span className="label">YEAR</span><span className="value">{current_year}</span></div>
            <div><span className="label">RACE</span><span className="value">{current_race_index}/{total_races}</span></div>
            <div><span className="label">CHASE</span><span className="value">{chase_active ? 'YES' : 'NO'}</span></div>
          </div>
        </div>

        <div className="box">
          <div className="box-title">QUICK LINKS</div>
          <ul className="list-clean">
            <li><Link to="/teams">View Teams, Drivers, Ratings</Link></li>
            <li><Link to="/skip-ahead">Skip Ahead</Link></li>
            <li><Link to="/standings">View Standings</Link></li>
            <li><Link to="/schedule">View Schedule / Results</Link></li>
            <li><Link to="/history">League History</Link></li>
          </ul>
        </div>

        <NewsBox />
      </div>

      <div>
        {season_complete ? (
          <div className="box">
            <div className="box-title">SEASON COMPLETE</div>
            <p>The {current_year} season has wrapped up. Head to the Offseason page to run Silly Season and advance the league to {current_year + 1}.</p>
            <div className="cta-row">
              <Link to="/offseason" className="cta" style={{ textDecoration: 'none' }}>GO TO OFFSEASON</Link>
            </div>
          </div>
        ) : next_race ? (
          <div className="box">
            <div className="box-title">NEXT RACE — {next_race.name.toUpperCase()}</div>
            <p>
              {next_race.track} &middot; {next_race.track_length}mi {next_race.type.replace('_', ' ')} &middot;{' '}
              {next_race.laps} laps &middot; {next_race.distance_miles}mi
            </p>
            <div className="cta-row">
              <Link to="/race-weekend" className="cta" style={{ textDecoration: 'none' }}>GO TO RACE WEEKEND</Link>
            </div>
          </div>
        ) : null}

        <MiniStandingsBox />
        <MiniScheduleBox />
      </div>
    </div>
  );
}

export default function MenuPage() {
  const { hasActiveLeague, checking, menuState } = useGame();

  if (checking || hasActiveLeague === null) return <Loading label="CHECKING LEAGUE STATUS..." />;
  if (!hasActiveLeague) return <StartScreen />;
  return <Dashboard />;
}

