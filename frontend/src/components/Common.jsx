import React from 'react';

export function Loading({ label = 'LOADING...' }) {
  return <div className="loading-line">{label}</div>;
}

export function ErrorBox({ error, onRetry }) {
  if (!error) return null;
  const message = error.detail || error.message || 'Something went wrong.';
  return (
    <div className="error-box">
      <div>{message}</div>
      {onRetry && (
        <div className="cta-row">
          <button className="cta secondary" onClick={onRetry}>RETRY</button>
        </div>
      )}
    </div>
  );
}

export function EmptyState({ children }) {
  return <div className="empty-state">{children}</div>;
}
