import { useState } from 'react';
import DriverCardModal from './DriverCardModal';
import TeamCardModal from './TeamCardModal';

/**
 * Manages "which driver card / team card popup is currently open" state,
 * and returns both the open/close handlers and a ready-to-render
 * <Modals /> element. Since driver and team names are clickable together
 * on most pages now, and clicking a driver inside an open team card (or
 * vice versa) should switch which popup is showing, this centralizes that
 * so every page doesn't reimplement the same two useState pairs.
 *
 * Usage:
 *   const { openDriver, openTeam, Modals } = useNameCardModals();
 *   <DriverNameLink name={row.driver} onOpen={openDriver} />
 *   <TeamNameLink name={row.team} onOpen={openTeam} />
 *   ...
 *   <Modals />
 */
export function useNameCardModals() {
  const [selectedDriver, setSelectedDriver] = useState(null);
  const [selectedTeam, setSelectedTeam] = useState(null);

  const openDriver = (name) => {
    setSelectedTeam(null);
    setSelectedDriver(name);
  };

  const openTeam = (name) => {
    setSelectedDriver(null);
    setSelectedTeam(name);
  };

  function Modals() {
    return (
      <>
        {selectedDriver && (
          <DriverCardModal
            driverName={selectedDriver}
            onClose={() => setSelectedDriver(null)}
            onOpenTeam={openTeam}
          />
        )}
        {selectedTeam && (
          <TeamCardModal
            teamName={selectedTeam}
            onClose={() => setSelectedTeam(null)}
            onOpenDriver={openDriver}
          />
        )}
      </>
    );
  }

  return { openDriver, openTeam, Modals };
}
