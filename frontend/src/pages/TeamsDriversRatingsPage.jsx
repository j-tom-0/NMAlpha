import React, { useState } from 'react';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { Loading, ErrorBox, EmptyState } from '../components/Common';
import { DriverNameLink } from '../components/DriverCardModal';
import { TeamNameLink } from '../components/TeamCardModal';
import { useNameCardModals } from '../components/useNameCardModals';

const TABS = ['Teams', 'Drivers', 'Ratings', 'Prospects', 'Free Agents'];

function TeamsTab({ openDriver, openTeam }) {
  const { data, error, loading, refetch } = useApiData(() => api.teams(), []);
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No teams found.</EmptyState>;

  return (
    <div>
      {data.map((team) => (
        <div className="box" key={team.name}>
          <div className="box-title">
            <TeamNameLink name={team.name} onOpen={openTeam} />
          </div>
          <p className="muted">
            {team.manufacturer} &middot; Car Rating: {team.car_rating} &middot; Team Strength: {team.rating?.toFixed?.(1) ?? team.rating}
          </p>
          <div className="table-scroll">
            <table>
              <thead>
                <tr><th>#</th><th>Driver</th><th>Status</th><th>Skill</th><th>Age</th></tr>
              </thead>
              <tbody>
                {team.seats.map((seat) => (
                  <tr key={seat.number}>
                    <td>#{seat.number}</td>
                    <td>
                      {seat.driver
                        ? <DriverNameLink name={seat.driver} onOpen={openDriver} />
                        : <span className="muted">Open</span>}
                    </td>
                    <td><span className="tag">{seat.status}</span></td>
                    <td>{seat.skill ?? '—'}</td>
                    <td>{seat.age ?? '—'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      ))}
    </div>
  );
}

function DriversTab({ openDriver, openTeam }) {
  const { data, error, loading, refetch } = useApiData(() => api.drivers(), []);
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No drivers found.</EmptyState>;

  return (
    <div className="box">
      <div className="box-title">DRIVERS</div>
      <div className="table-scroll">
        <table>
          <thead>
            <tr><th>#</th><th>Driver</th><th>Team</th><th>OVR</th><th>Age</th><th>Career Wins</th></tr>
          </thead>
          <tbody>
            {data.map((d) => (
              <tr key={d.name}>
                <td>{d.number ? `#${d.number}` : '—'}</td>
                <td><DriverNameLink name={d.name} onOpen={openDriver} /></td>
                <td><TeamNameLink name={d.team} onOpen={openTeam} /></td>
                <td>{d.rating}</td>
                <td>{d.age}</td>
                <td>{d.career_wins}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

const RATING_TYPES = [
  { key: 'skill', label: 'Overall' },
  { key: 'intermediate', label: 'Intermediate' },
  { key: 'short_track', label: 'Short Track' },
  { key: 'superspeedway', label: 'Superspeedway' },
  { key: 'road_course', label: 'Road Course' },
];

function RatingsTab({ openDriver, openTeam }) {
  const [ratingKey, setRatingKey] = useState('skill');
  const { data, error, loading, refetch } = useApiData(() => api.ratingsByType(ratingKey), [ratingKey]);

  return (
    <div className="box">
      <div className="box-title">RATINGS</div>
      <div className="search-row">
        {RATING_TYPES.map((rt) => (
          <button
            key={rt.key}
            className={`cta ${ratingKey === rt.key ? '' : 'secondary'}`}
            onClick={() => setRatingKey(rt.key)}
          >
            {rt.label.toUpperCase()}
          </button>
        ))}
      </div>
      {loading && <Loading />}
      {error && <ErrorBox error={error} onRetry={refetch} />}
      {data && (
        <div className="table-scroll">
          <table>
            <thead>
              <tr><th>Pos</th><th>#</th><th>Driver</th><th>{data.title}</th><th>Team</th></tr>
            </thead>
            <tbody>
              {data.rows.map((row, idx) => (
                <tr key={row.driver}>
                  <td className="pos-num">{idx + 1}</td>
                  <td>{row.team !== 'Free Agent' ? `#${row.number}` : '—'}</td>
                  <td><DriverNameLink name={row.driver} onOpen={openDriver} /></td>
                  <td>{row.rating}</td>
                  <td><TeamNameLink name={row.team} onOpen={openTeam} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

function ProspectsTab({ openDriver, openTeam }) {
  const { data, error, loading, refetch } = useApiData(() => api.prospects(), []);
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No prospects currently available.</EmptyState>;

  return (
    <div className="box">
      <div className="box-title">PROSPECTS</div>
      <div className="table-scroll">
        <table>
          <thead>
            <tr><th>Name</th><th>OVR</th><th>Age</th><th>Team</th><th>INT</th><th>ST</th><th>SS</th><th>RC</th></tr>
          </thead>
          <tbody>
            {data.map((p) => (
              <tr key={p.name}>
                <td><DriverNameLink name={p.name} onOpen={openDriver} /></td>
                <td>{p.skill}</td>
                <td>{p.age}</td>
                <td>{p.team ? <TeamNameLink name={p.team} onOpen={openTeam} /> : 'None'}</td>
                <td>{p.intermediate}</td>
                <td>{p.short_track}</td>
                <td>{p.superspeedway}</td>
                <td>{p.road_course}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

function FreeAgentsTab({ openDriver }) {
  const { data, error, loading, refetch } = useApiData(() => api.freeAgents(), []);
  if (loading) return <Loading />;
  if (error) return <ErrorBox error={error} onRetry={refetch} />;
  if (!data || data.length === 0) return <EmptyState>No free agents currently available.</EmptyState>;

  return (
    <div className="box">
      <div className="box-title">FREE AGENTS</div>
      <div className="table-scroll">
        <table>
          <thead>
            <tr><th>Name</th><th>OVR</th><th>Age</th><th>Manufacturer</th><th>Career Wins</th><th>Starts</th></tr>
          </thead>
          <tbody>
            {data.map((fa) => (
              <tr key={fa.name}>
                <td><DriverNameLink name={fa.name} onOpen={openDriver} /></td>
                <td>{fa.rating}</td>
                <td>{fa.age}</td>
                <td>{fa.manufacturer}</td>
                <td>{fa.wins}</td>
                <td>{fa.starts}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default function TeamsDriversRatingsPage() {
  const [tab, setTab] = useState('Teams');
  const { openDriver, openTeam, Modals } = useNameCardModals();

  return (
    <div>
      <div className="nav-row">
        {TABS.map((t) => (
          <button
            key={t}
            className={`nav-btn${tab === t ? ' active' : ''}`}
            onClick={() => setTab(t)}
          >
            {t}
          </button>
        ))}
      </div>
      {tab === 'Teams' && <TeamsTab openDriver={openDriver} openTeam={openTeam} />}
      {tab === 'Drivers' && <DriversTab openDriver={openDriver} openTeam={openTeam} />}
      {tab === 'Ratings' && <RatingsTab openDriver={openDriver} openTeam={openTeam} />}
      {tab === 'Prospects' && <ProspectsTab openDriver={openDriver} openTeam={openTeam} />}
      {tab === 'Free Agents' && <FreeAgentsTab openDriver={openDriver} />}
      <Modals />
    </div>
  );
}
