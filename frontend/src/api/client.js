// The frontend is served by the same FastAPI process as the API (see
// backend/app/main.py), so requests are same-origin -- no need for an
// absolute http://localhost:8000 base URL, which would break if the user's
// browser or OS does anything unexpected with localhost resolution.
const BASE_URL = '';

class ApiError extends Error {
  constructor(status, detail) {
    super(detail || `Request failed (${status})`);
    this.status = status;
    this.detail = detail;
  }
}

async function request(path, options = {}) {
  let res;
  try {
    res = await fetch(`${BASE_URL}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      credentials: 'include',
      ...options,
    });
  } catch (err) {
    throw new ApiError(0, 'Could not reach the NManager backend. Is it running on localhost:8000?');
  }

  if (!res.ok) {
    let detail = `Request failed (${res.status})`;
    try {
      const body = await res.json();
      detail = body.detail || detail;
    } catch {
      // ignore, use default detail
    }
    throw new ApiError(res.status, detail);
  }

  if (res.status === 204) return null;
  return res.json();
}

const get = (path) => request(path, { method: 'GET' });
const post = (path, body) => request(path, { method: 'POST', body: body ? JSON.stringify(body) : undefined });
const del = (path) => request(path, { method: 'DELETE' });

export const api = {
  // League lifecycle
  newLeague: () => post('/api/new-league'),
  menuState: () => get('/api/menu-state'),
  nascarNews: () => get('/api/nascar-news'),

  // Teams / Drivers / Ratings
  teams: () => get('/api/teams'),
  drivers: () => get('/api/drivers'),
  prospects: () => get('/api/prospects'),
  freeAgents: () => get('/api/free-agents'),
  ratingsByType: (ratingKey) => get(`/api/ratings/by-type/${encodeURIComponent(ratingKey)}`),
  ratingsForDriver: (driverName) => get(`/api/ratings/driver/${encodeURIComponent(driverName)}`),
  ratingsSearch: (q) => get(`/api/ratings/search?q=${encodeURIComponent(q)}`),

  // Race weekend
  raceWeekendInfo: () => get('/api/race-weekend'),
  raceWeekendEntryList: () => post('/api/race-weekend/entry-list'),
  raceWeekendRunQualifying: () => post('/api/race-weekend/qualifying'),
  raceWeekendRunRace: () => post('/api/race-weekend/race'),

  // Standings / Schedule
  standings: () => get('/api/standings'),
  schedule: () => get('/api/schedule'),
  raceResultDetail: (raceIndex) => get(`/api/schedule/${raceIndex}`),
  raceResultDetailByYear: (year, raceIndex) => get(`/api/history/race-result/${year}/${raceIndex}`),

  // Offseason / Silly Season
  offseasonStatus: () => get('/api/offseason-status'),
  runSillySeason: () => post('/api/silly-season/run'),

  // Skip Ahead
  skipAheadRaces: (races) => post('/api/skip-ahead/races', { races }),
  skipAheadYears: (years) => post('/api/skip-ahead/years', { years }),

  // History
  historyDriverSearch: (q) => get(`/api/history/driver/search?q=${encodeURIComponent(q)}`),
  historyDriver: (driverName) => get(`/api/history/driver/${encodeURIComponent(driverName)}`),
  historyStandings: (year) => get(`/api/history/standings/${year}`),
  historySeries: () => get('/api/history/series'),
  historyRaceWinnerByYear: (year) => get(`/api/history/race-winner/by-year/${year}`),
  historyRaceWinnerByTrack: (q) => get(`/api/history/race-winner/by-track?q=${encodeURIComponent(q)}`),
  historySeasonRecap: (year) => get(`/api/history/season-recap/${year}`),
  historyTeam: (teamName) => get(`/api/history/team/${encodeURIComponent(teamName)}`),
  historyMiscFlips: () => get('/api/history/misc/flips'),
  historyMiscPhotoFinishes: () => get('/api/history/misc/photo-finishes'),
  historyMiscInjuries: () => get('/api/history/misc/injuries'),
  historyMiscSuspensions: () => get('/api/history/misc/suspensions'),
  historyMiscWinStreaks: () => get('/api/history/misc/win-streaks'),
  historyMiscWinlessStreaks: () => get('/api/history/misc/winless-streaks'),
  historyMiscMostWins: () => get('/api/history/misc/most-wins'),
  historyMiscTransfers: () => get('/api/history/misc/transfers'),
  historyMiscFirstTimeWinners: () => get('/api/history/misc/first-time-winners'),
  knownDriverNames: () => get('/api/known-driver-names'),

  // Save / Load
  saveGame: (slotName) => post('/api/save', { slot_name: slotName }),
  listSaves: () => get('/api/saves'),
  loadGame: (slotName) => post('/api/load', { slot_name: slotName }),
  deleteSave: (slotName) => del(`/api/saves/${encodeURIComponent(slotName)}`),
};

export { ApiError };
