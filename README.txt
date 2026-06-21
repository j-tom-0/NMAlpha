================================================================
 NManager — Cup Series League Sim (Web Edition)
 README
================================================================

HOW TO PLAY (this is all you need)
----------------------------------------------------------------

1. Unzip this folder somewhere you'll remember (Desktop, Documents,
   wherever).

2. Double-click the launcher for your operating system:

       Mac:      "Play NManager (Mac).command"
       Windows:  "Play NManager (Windows).bat"

3. A black/dark window will pop up and start setting things up.
   The FIRST time you do this, it needs to download some files, so
   it can take a few minutes and your computer needs to be online.
   Every time after that, it starts in just a few seconds, and you
   don't need to be online.

4. When it's ready, your web browser will open automatically to the
   game. Leave the dark window open in the background while you
   play -- that's the game running. Closing it stops the game.

That's the whole process. You should not need a terminal, "cd", pip,
npm, or anything else -- the launcher handles all of that for you.

If a security pop-up appears (Mac or Windows may warn you about
running a file from an unidentified developer / unknown publisher,
since this isn't a signed, store-distributed app) choose "Open
Anyway" / "Run Anyway". See TROUBLESHOOTING below for exact steps.


WHAT YOU NEED INSTALLED FIRST
----------------------------------------------------------------

Just two things, both free:

  - Python 3.10 or newer: https://www.python.org/downloads/
      On Windows, check the box "Add Python to PATH" during install.

  - Node.js (any recent "LTS" version): https://nodejs.org
      This is only needed for the very first launch, to build the
      game's web interface. After that, the launcher never needs it
      again.

If you're not sure whether you already have these, just try the
launcher first -- it will tell you clearly if something's missing
and what to do about it.


TROUBLESHOOTING
----------------------------------------------------------------

Mac says "cannot be opened because it is from an unidentified
developer":
  -> Right-click (or Control-click) the .command file and choose
     "Open" from the menu, then click "Open" again in the dialog
     that appears. You only need to do this once.

Windows shows a blue "Windows protected your PC" screen:
  -> Click "More info", then click "Run anyway".

Double-clicking does nothing at all:
  -> Open a terminal/command prompt yourself, navigate into this
     folder, and run:
         python3 play.py        (Mac/Linux)
         python play.py         (Windows)
     Whatever error appears will tell us what's actually wrong.

"Python was not found" / "command not found: python3":
  -> Python isn't installed, or isn't on your system PATH. Install
     it from the link above. On Windows, make sure you checked "Add
     Python to PATH" -- if you already installed it without that
     checked, the easiest fix is to reinstall and check the box.

It got partway through and showed an error during setup:
  -> Read the error message in the window -- it's written to explain
     what failed in plain language. Common causes: no internet
     connection on first run, or a firewall blocking the download.
     Fix the underlying issue and just run the launcher again --
     it's safe to re-run any time, including after a failure.

Error mentions "linker", "Microsoft Visual C++", "Building wheel...
did not run successfully", or similar compiler/build language:
  -> This means you're on a very new version of Python that some
     package doesn't have a ready-to-use download for yet, so pip
     tried to compile it from source and couldn't (most computers
     don't have a compiler installed, which is normal -- you don't
     need one to play this game). The launcher's error message
     explains this and links to a well-supported Python version to
     install instead (3.12). After installing it, delete the
     "backend/venv" folder and run the launcher again.

"Address already in use" / the game won't start because port 8000
is busy:
  -> Something else on your computer is already using that port
     (maybe another copy of this game is already running). Close
     other copies of this launcher, or restart your computer, then
     try again.

I changed something and want to start completely fresh:
  -> Close the game (Ctrl+C in the dark window, or just close it),
     then delete the file "backend/nmanager_saves.db" to clear all
     saved leagues. To force a full reinstall, also delete the
     "backend/venv" and "frontend/node_modules" folders -- the
     launcher will rebuild everything from scratch next time.


WHAT'S IN THIS VERSION (PHASE 1)
----------------------------------------------------------------

This is the first phase of the web conversion. It covers:

  - League spectator mode: drop into a full Cup Series league of
    AI teams and drivers (no player team/team creation yet -- that's
    coming in a later phase, along with the Upgrade Shop)
  - Race weekends: step through View Entry List, Run Qualifying
    (shows the starting lineup and any DNQs), and Run Race -- with
    stage points, cautions, incidents, full race recaps, and a
    "View Full Results" button for the complete finishing order.
    Saving mid-race-weekend (e.g. after qualifying, before the race)
    and loading that save later resumes exactly where you left off.
  - Standings and full season schedule/results -- click any driver's
    name anywhere in the app to pop up their full bio and career
    stats, and click any completed race to see full results
  - Complete Offseason / Silly Season: retirements, driver signings,
    contract extensions, the charter market, manufacturer changes
  - Skip Ahead: jump forward by a set number of races (6, half a
    season, to end of season, to the Chase) or simulate multiple
    full seasons at once (5/10/25/50/100 years), automatically
    running the offseason whenever a skip crosses into a new season
  - Full League History: Series History (click any season for its
    full standings), Driver Lookup, Race Winner Lookup, Season Recap,
    Misc. Stats (flips, photo finishes, injuries, suspensions,
    win/winless streaks, most wins, transfers, first-time winners),
    and Team Lookup -- retired drivers and closed/merged teams stay
    fully searchable here even after they leave the active league
  - NASCAR News: a few generated headlines for the current race week
    (or offseason), shown on the main Menu page alongside truncated
    Standings and Schedule previews
  - NASCAR News: a few generated headlines for the current race week
    (or offseason), shown on the main Menu page alongside truncated
    Standings and Schedule previews
  - Save and load multiple leagues by name

Not yet included (planned for later phases): team creation and the
Upgrade Shop.

If anything looks wrong or behaves unexpectedly, that's useful to
know about -- just describe what happened.


----------------------------------------------------------------
 APPENDIX: manual / developer setup
----------------------------------------------------------------

You do NOT need any of this to play the game -- it's only relevant
if you want to edit the code yourself (e.g. tweak the frontend and
see changes live, without a full rebuild each time).

Backend, with live reload:

    cd backend
    python3 -m venv venv
    source venv/bin/activate        (Windows: venv\Scripts\activate.bat)
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Frontend, with live reload (in a second terminal):

    cd frontend
    npm install
    npm run dev

Then open http://localhost:5173 -- this talks to the backend on
port 8000 directly (CORS is left open for exactly this case) rather
than serving the built static files, so frontend changes show up
immediately without re-running "npm run build".

To produce the static build that play.py / the launchers use:

    cd frontend
    npm run build

This outputs to frontend/dist/, which backend/app/main.py serves
automatically whenever that folder exists.
