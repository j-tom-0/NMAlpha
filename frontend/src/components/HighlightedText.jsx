import React from 'react';
import { DriverNameLink } from './DriverCardModal';

/**
 * Renders `text` with any substring matching a name in `knownNames` wrapped
 * in a clickable DriverNameLink (opens the driver card popup via onOpen).
 * Plain text otherwise. Used for offseason move descriptions ("Kyle Larson
 * re-signs with Hendrick Motorsports...") where driver names appear inside
 * free-form sentences rather than as a separate structured field.
 *
 * Matching is longest-name-first so a short name that happens to be a
 * substring of a longer one (rare, but e.g. distinguishing two drivers
 * who share a last name) doesn't steal the match -- and matches only at
 * word boundaries so e.g. "Ty" doesn't match inside "Tyler".
 */
export default function HighlightedText({ text, knownNames, onOpenDriver }) {
  if (!text || !knownNames || knownNames.length === 0) {
    return <>{text}</>;
  }

  // Longest names first so "Kyle Larson Jr." (if it existed) would be
  // tried before "Kyle Larson", avoiding a partial match stealing the spot.
  const sortedNames = [...knownNames].sort((a, b) => b.length - a.length);

  const pattern = sortedNames
    .map((name) => name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))
    .join('|');
  const regex = new RegExp(`\\b(${pattern})\\b`, 'g');

  const parts = [];
  let lastIndex = 0;
  let match;
  let key = 0;

  while ((match = regex.exec(text)) !== null) {
    if (match.index > lastIndex) {
      parts.push(<React.Fragment key={key++}>{text.slice(lastIndex, match.index)}</React.Fragment>);
    }
    parts.push(<DriverNameLink key={key++} name={match[0]} onOpen={onOpenDriver} />);
    lastIndex = match.index + match[0].length;
  }
  if (lastIndex < text.length) {
    parts.push(<React.Fragment key={key++}>{text.slice(lastIndex)}</React.Fragment>);
  }

  return <>{parts}</>;
}
