import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../api/client';
import { useApiData } from '../api/useApiData';
import { useGame } from '../GameContext';
import { Loading, ErrorBox, EmptyState } from '../components/Common';

function formatTimestamp(iso) {
  try {
    const d = new Date(iso);
    return d.toLocaleString();
  } catch {
    return iso;
  }
}

export default function SavesPage() {
  const navigate = useNavigate();
  const { hasActiveLeague, loadLeague } = useGame();
  const { data: saves, error, loading, refetch } = useApiData(() => api.listSaves(), []);

  const [saveName, setSaveName] = useState('');
  const [saving, setSaving] = useState(false);
  const [saveError, setSaveError] = useState(null);
  const [saveSuccess, setSaveSuccess] = useState(false);

  const [loadingSlot, setLoadingSlot] = useState(null);
  const [loadError, setLoadError] = useState(null);

  const [deletingSlot, setDeletingSlot] = useState(null);

  const handleSave = async () => {
    if (!saveName.trim()) return;
    setSaving(true);
    setSaveError(null);
    setSaveSuccess(false);
    try {
      await api.saveGame(saveName.trim());
      setSaveSuccess(true);
      setSaveName('');
      refetch();
    } catch (err) {
      setSaveError(err);
    } finally {
      setSaving(false);
    }
  };

  const handleLoad = async (slotName) => {
    setLoadingSlot(slotName);
    setLoadError(null);
    try {
      await loadLeague(slotName);
      navigate('/');
    } catch (err) {
      setLoadError(err);
    } finally {
      setLoadingSlot(null);
    }
  };

  const handleDelete = async (slotName) => {
    setDeletingSlot(slotName);
    try {
      await api.deleteSave(slotName);
      refetch();
    } catch (err) {
      setLoadError(err);
    } finally {
      setDeletingSlot(null);
    }
  };

  return (
    <div>
      {hasActiveLeague && (
        <div className="box">
          <div className="box-title">SAVE CURRENT LEAGUE</div>
          <div className="search-row">
            <input
              type="text"
              placeholder="Save name (e.g. my_league)"
              value={saveName}
              onChange={(e) => setSaveName(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleSave()}
            />
            <button className="cta" onClick={handleSave} disabled={saving || !saveName.trim()}>
              {saving ? 'SAVING...' : 'SAVE'}
            </button>
          </div>
          <ErrorBox error={saveError} />
          {saveSuccess && <p className="muted">Saved.</p>}
        </div>
      )}

      <div className="box">
        <div className="box-title">LOAD A SAVE</div>
        {loading && <Loading />}
        {error && <ErrorBox error={error} onRetry={refetch} />}
        <ErrorBox error={loadError} />
        {saves && saves.length === 0 && <EmptyState>No saves yet. Start a league and save it to see it here.</EmptyState>}
        {saves && saves.length > 0 && (
          <div className="table-scroll">
            <table>
              <thead>
                <tr><th>Save Name</th><th>Year</th><th>Race</th><th>Last Saved</th><th></th></tr>
              </thead>
              <tbody>
                {saves.map((s) => (
                  <tr key={s.slot_name}>
                    <td>{s.slot_name}</td>
                    <td>{s.current_year}</td>
                    <td>{s.current_race}</td>
                    <td className="muted">{formatTimestamp(s.updated_at)}</td>
                    <td>
                      <div className="cta-row" style={{ margin: 0 }}>
                        <button
                          className="cta secondary"
                          onClick={() => handleLoad(s.slot_name)}
                          disabled={loadingSlot === s.slot_name}
                        >
                          {loadingSlot === s.slot_name ? 'LOADING...' : 'LOAD'}
                        </button>
                        <button
                          className="cta danger"
                          onClick={() => handleDelete(s.slot_name)}
                          disabled={deletingSlot === s.slot_name}
                        >
                          {deletingSlot === s.slot_name ? '...' : 'DELETE'}
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}
