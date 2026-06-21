import random
import re

#RACE SCHEDULE
schedule = [
    {"name": "Daytona", "type": "superspeedway", "track_length": 2.5, "laps": 200, "race_name": "Daytona 500"},
    {"name": "Atlanta", "type": "superspeedway", "track_length": 1.54, "laps": 260, "race_name": "Atlanta 400"},
    {"name": "CoTA", "type": "road_course", "track_length": 2.4, "laps": 95, "race_name": "Texas Grand Prix"},
    {"name": "Phoenix", "type": "short_track", "track_length": 1.0, "laps": 312, "race_name": "Arizona 500"},
    {"name": "Las Vegas", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Nevada 400"},
    {"name": "Darlington", "type": "intermediate", "track_length": 1.366, "laps": 293, "race_name": "Darlington 400"},
    {"name": "Martinsville", "type": "short_track", "track_length": 0.526, "laps": 400, "race_name": "Martinsville 400"},
    {"name": "Bristol", "type": "short_track", "track_length": 0.533, "laps": 500, "race_name": "Bristol 500"},
    {"name": "Kansas", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Kansas City 400"},
    {"name": "Talladega", "type": "superspeedway", "track_length": 2.66, "laps": 188, "race_name": "Talladega 500"},
    {"name": "Texas", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Texas 400"},
    {"name": "Watkins Glen", "type": "road_course", "track_length": 2.45, "laps": 90, "race_name": "NASCAR at the Glen"},
    {"name": "Charlotte", "type": "intermediate", "track_length": 1.5, "laps": 400, "race_name": "World 600"},
    {"name": "Nashville", "type": "intermediate", "track_length": 1.333, "laps": 300, "race_name": "Nashville 400"},
    {"name": "Michigan", "type": "intermediate", "track_length": 2.0, "laps": 200, "race_name": "Michigan 400"},
    {"name": "Pocono", "type": "intermediate", "track_length": 2.5, "laps": 160, "race_name": "Pocono 400"},
    {"name": "San Diego", "type": "road_course", "track_length": 2.2, "laps": 100, "race_name": "San Diego Street Race"},
    {"name": "Sonoma", "type": "road_course", "track_length": 1.99, "laps": 110, "race_name": "Sonoma 199"},
    {"name": "Chicagoland", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Chicagoland 400"},
    {"name": "Atlanta", "type": "superspeedway", "track_length": 1.54, "laps": 260, "race_name": "Georgia 400"},
    {"name": "North Wilkesboro", "type": "short_track", "track_length": 0.625, "laps": 400, "race_name": "North Wilkesboro 400"},
    {"name": "Indianapolis", "type": "intermediate", "track_length": 2.5, "laps": 160, "race_name": "Brickyard 400"},
    {"name": "Iowa", "type": "short_track", "track_length": 0.875, "laps": 350, "race_name": "Iowa 300"},
    {"name": "Richmond", "type": "short_track", "track_length": 0.75, "laps": 400, "race_name": "Richmond 400"},
    {"name": "New Hampshire", "type": "short_track", "track_length": 1.058, "laps": 301, "race_name": "New Hampshire 301"},
    {"name": "Daytona", "type": "superspeedway", "track_length": 2.5, "laps": 160, "race_name": "Firecracker 400"},
    {"name": "Darlington", "type": "intermediate", "track_length": 1.366, "laps": 367, "race_name": "Southern 500"},
    {"name": "Gateway", "type": "short_track", "track_length": 1.25, "laps": 240, "race_name": "Gateway 300"},
    {"name": "Bristol", "type": "short_track", "track_length": 0.533, "laps": 500, "race_name": "Bristol Night Race"},
    {"name": "Kansas", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Kansas 500"},
    {"name": "Las Vegas", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Las Vegas 400"},
    {"name": "Charlotte", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Charlotte 400"},
    {"name": "Phoenix", "type": "short_track", "track_length": 1.0, "laps": 312, "race_name": "Phoenix 500"},
    {"name": "Talladega", "type": "superspeedway", "track_length": 2.66, "laps": 188, "race_name": "Alabama 500"},
    {"name": "Martinsville", "type": "short_track", "track_length": 0.526, "laps": 500, "race_name": "Martinsville 500"},
    {"name": "Homestead-Miami", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Homestead-Miami 400"}
]
#RACES THAT CAN BE ADDED TO THE SCHEDULE
potential_races = [
    {"name": "Dover", "type": "intermediate", "track_length": 1, "laps": 400, "race_name": "Dover 400"},
    {"name": "Bowman Gray", "type": "short_track", "track_length": 0.25, "laps": 400, "race_name": "Bowman Gray 400"},
    {"name": "Lime Rock", "type": "road_course", "track_length": 1.5, "laps": 150, "race_name": "Lime Rock 225"},
    {"name": "IRP", "type": "short_track", "track_length": 0.686, "laps": 350, "race_name": "IRP 350"},
    {"name": "Road Atlanta", "type": "road_course", "track_length": 2.54, "laps": 90, "race_name": "Atlanta Grand Prix"},
    {"name": "Rockingham", "type": "short_track", "track_length": 0.94, "laps": 400, "race_name": "Rockingham 400"},
    {"name": "Sebring", "type": "road_course", "track_length": 3.74, "laps": 75, "race_name": "Sebring 280"},
    {"name": "Kentucky", "type": "intermediate", "track_length": 1.5, "laps": 267, "race_name": "Kentucky 400"},
    {"name": "Mexico City", "type": "road_course", "track_length": 2.518, "laps": 100, "race_name": "Mexico City 250"},
    {"name": "CTMP", "type": "road_course", "track_length": 2.459, "laps": 100, "race_name": "Canadian Tire 245"},
    {"name": "Mid-Ohio", "type": "road_course", "track_length": 2.4, "laps": 100, "race_name": "Ohio Grand Prix"},
    {"name": "Portland", "type": "road_course", "track_length": 1.97, "laps": 120, "race_name": "Portland 200"},
    {"name": "Road America", "type": "road_course", "track_length": 4.048, "laps": 60, "race_name": "Road America 240"},
    {"name": "California", "type": "short_track", "track_length": 0.5, "laps": 400, "race_name": "Auto Club 400"},
    {"name": "Milwaukee", "type": "intermediate", "track_length": 1.015, "laps": 400, "race_name": "Milwaukee 400"},
    {"name": "Mansfield", "type": "short_track", "track_length": 0.44, "laps": 400, "race_name": "Mansfield 400"},
    {"name": "Nashville Fairgrounds", "type": "short_track", "track_length": 0.596, "laps": 400, "race_name": "Fairgrounds 400"},
    {"name": "South Boston", "type": "short_track", "track_length": 0.375, "laps": 500, "race_name": "South Boston 500"},
    {"name": "LA Coliseum", "type": "short_track", "track_length": 0.25, "laps": 500, "race_name": "Los Angeles 500"},
    {"name": "Laguna Seca", "type": "road_course", "track_length": 2.238, "laps": 89, "race_name": "Laguna Seca 200"},
]
street_courses = [
    {"name": "Chicago", "type": "road_course", "track_length": 2.14, "laps": 100, "race_name": "Chicago Street Race"},
    {"name": "New York City", "type": "road_course", "track_length": 1.8, "laps": 100, "race_name": "NYC Street Race"},
    {"name": "Houston", "type": "road_course", "track_length": 2.6, "laps": 90, "race_name": "Houston Street Race"},
    {"name": "Pittsburgh", "type": "road_course", "track_length": 2.1, "laps": 100, "race_name": "Pittsburgh Street Race"},
    {"name": "San Francisco", "type": "road_course", "track_length": 2.2, "laps": 85, "race_name": "Bay Area Street Race"},
    {"name": "Seattle", "type": "road_course", "track_length": 1.2, "laps": 135, "race_name": "Seattle Street Race"},
    {"name": "Denver", "type": "road_course", "track_length": 1.4, "laps": 110, "race_name": "Denver Street Race"},
    {"name": "Detroit", "type": "road_course", "track_length": 1.645, "laps": 100, "race_name": "Detroit Street Race"},
    {"name": "Arlington", "type": "road_course", "track_length": 2.73, "laps": 75, "race_name": "Arlington Street Race"},
    {"name": "Long Beach", "type": "road_course", "track_length": 1.968, "laps": 100, "race_name": "Long Beach Street Race"},
    {"name": "St. Petersburg", "type": "road_course", "track_length": 1.8, "laps": 100, "race_name": "St. Pete Street Race"},
    {"name": "Boston", "type": "road_course", "track_length": 1.7, "laps": 100, "race_name": "Boston Street Race"},
    {"name": "Washington D.C.", "type": "road_course", "track_length": 1.7, "laps": 100, "race_name": "D.C. Street Race"},
    {"name": "Toronto", "type": "road_course", "track_length": 1.8, "laps": 100, "race_name": "Toronto Street Race"},
]


def get_race_distance_miles(race):
    return int(round(race.get("track_length", 1.0) * race.get("laps", 0)))


def get_race_display_name(race):
    # Prefer the schedule's explicit race_name field for display text.
    # This avoids rebuilding names like "Michigan 400" or "Charlotte 600"
    # from track name + calculated mileage, while keeping a fallback for older saves.
    if race.get("race_name"):
        return race["race_name"]
    return f"{race.get('name', 'Unknown')} {get_race_distance_miles(race)}"


def format_track_length(race):
    length = race.get("track_length", 0)
    return f"{length:g} mi"


# OFFSEASON SCHEDULE CHANGE SYSTEM
#======================================================
MAX_ROAD_COURSES = 6
SCHEDULE_CHANGE_CHANCE = 55
SCHEDULE_SWAP_CHANCE = 30
MIN_SAME_TRACK_SPACING = 8

UNTOUCHABLE_RACE_NAMES = {
    "Daytona 500",
    "Firecracker 400",
    "Talladega 500",
    "Alabama 500",
    "Atlanta 400",
    "Georgia 400",
    "World 600",
    "Southern 500",
    "Bristol Night Race",
    "Brickyard 400",
}
UNTOUCHABLE_TRACK_NAMES = {"Daytona", "Talladega", "Atlanta"}


def copy_race(race):
    return dict(race)


def is_street_course(race):
    return "Street Race" in race.get("race_name", "") or race.get("name") in {course.get("name") for course in street_courses}


def is_untouchable_race(race):
    return race.get("race_name") in UNTOUCHABLE_RACE_NAMES or race.get("name") in UNTOUCHABLE_TRACK_NAMES


def get_street_course_index():
    for index, race in enumerate(schedule):
        if is_street_course(race):
            return index
    # Fallback to the original San Diego street-race slot if an older save loses the label.
    return 16 if len(schedule) > 16 else None


def get_track_counts(test_schedule=None):
    target_schedule = test_schedule if test_schedule is not None else schedule
    counts = {}
    for race in target_schedule:
        track_name = race.get("name", "Unknown")
        counts[track_name] = counts.get(track_name, 0) + 1
    return counts


def count_road_courses(test_schedule=None):
    target_schedule = test_schedule if test_schedule is not None else schedule
    return sum(1 for race in target_schedule if race.get("type") == "road_course")


def would_exceed_road_course_limit(slot_index, new_race, test_schedule=None):
    target_schedule = test_schedule if test_schedule is not None else schedule
    current_race = target_schedule[slot_index]
    road_count = count_road_courses(target_schedule)
    if current_race.get("type") == "road_course":
        road_count -= 1
    if new_race.get("type") == "road_course":
        road_count += 1
    return road_count > MAX_ROAD_COURSES


def get_mutable_schedule_indices(allow_street_slot=False):
    street_index = get_street_course_index()
    mutable = []
    for index, race in enumerate(schedule):
        if is_untouchable_race(race):
            continue
        if index == street_index and not allow_street_slot:
            continue
        mutable.append(index)
    return mutable


def get_duplicate_track_replacement_indices():
    """Prefer changing the extra dates for tracks that currently have two races.

    Untouchable events are never eligible, but tracks such as Kansas, Las Vegas,
    Phoenix, Martinsville, and the non-protected Bristol/Darlington/Charlotte
    dates are good targets because removing one date creates schedule variety
    without creating a new duplicated track.
    """
    track_counts = get_track_counts()
    return [
        index for index in get_mutable_schedule_indices()
        if track_counts.get(schedule[index].get("name"), 0) >= 2
    ]


def has_same_track_too_close(test_schedule, min_spacing=MIN_SAME_TRACK_SPACING):
    track_positions = {}
    for index, race in enumerate(test_schedule):
        track_name = race.get("name", "Unknown")
        track_positions.setdefault(track_name, []).append(index)

    for positions in track_positions.values():
        if len(positions) < 2:
            continue
        positions.sort()
        for first, second in zip(positions, positions[1:]):
            if abs(second - first) < min_spacing:
                return True
    return False


def is_legal_schedule_after_change(test_schedule, previous_track_counts=None):
    if count_road_courses(test_schedule) > MAX_ROAD_COURSES:
        return False
    if has_same_track_too_close(test_schedule):
        return False

    if previous_track_counts is not None:
        new_track_counts = get_track_counts(test_schedule)
        for track_name, new_count in new_track_counts.items():
            old_count = previous_track_counts.get(track_name, 0)
            # Do not allow a track that previously had 0 or 1 date to become a two-date track.
            if old_count < 2 and new_count >= 2:
                return False
    return True


def choose_next_street_course():
    street_index = get_street_course_index()
    current_name = schedule[street_index].get("race_name") if street_index is not None else ""
    choices = [copy_race(course) for course in street_courses if course.get("race_name") != current_name]
    if not choices:
        choices = [copy_race(course) for course in street_courses]
    return random.choice(choices) if choices else None


def get_schedule_replacement_candidates(slot_index, previous_track_counts):
    """Return potential races that can replace the selected slot.

    The important rule is that a new race should not create a new two-date track.
    In practice, that means most replacements must be tracks not already on the
    schedule after the old race is removed.
    """
    old_race = schedule[slot_index]
    schedule_without_old = [copy_race(race) for race in schedule]
    schedule_without_old.pop(slot_index)
    tracks_after_removal = {race.get("name") for race in schedule_without_old}
    candidates = []

    for candidate in potential_races:
        if candidate.get("race_name") == old_race.get("race_name"):
            continue
        # Avoid adding a second date to a track unless that track already had two dates before.
        if candidate.get("name") in tracks_after_removal and previous_track_counts.get(candidate.get("name"), 0) < 2:
            continue
        test_schedule = [copy_race(race) for race in schedule]
        test_schedule[slot_index] = copy_race(candidate)
        if not is_legal_schedule_after_change(test_schedule, previous_track_counts):
            continue
        candidates.append(copy_race(candidate))

    return candidates


def choose_safe_swap_indices(previous_track_counts):
    mutable_indices = get_mutable_schedule_indices()
    if len(mutable_indices) < 2:
        return None

    possible_pairs = []
    for first_index in mutable_indices:
        for second_index in mutable_indices:
            if second_index <= first_index:
                continue
            test_schedule = [copy_race(race) for race in schedule]
            test_schedule[first_index], test_schedule[second_index] = test_schedule[second_index], test_schedule[first_index]
            if is_legal_schedule_after_change(test_schedule, previous_track_counts):
                possible_pairs.append((first_index, second_index))

    return random.choice(possible_pairs) if possible_pairs else None


def choose_finale_rotation_index(previous_track_counts):
    """Pick a safe intermediate/short-track race to swap into the finale slot."""
    if not schedule:
        return None
    final_index = len(schedule) - 1
    if is_untouchable_race(schedule[final_index]):
        return None

    candidates = []
    for index in get_mutable_schedule_indices():
        if index == final_index:
            continue
        race = schedule[index]
        if is_street_course(race):
            continue
        if race.get("type") not in ["intermediate", "short_track"]:
            continue
        test_schedule = [copy_race(race) for race in schedule]
        test_schedule[final_index], test_schedule[index] = test_schedule[index], test_schedule[final_index]
        if is_legal_schedule_after_change(test_schedule, previous_track_counts):
            candidates.append(index)
    return random.choice(candidates) if candidates else None


def apply_offseason_schedule_changes(year):
    """Build next season's schedule and return readable change notes.

    Rules enforced:
    - The street-race slot stays in the same schedule position, but rotates every offseason.
    - Daytona, Talladega, Atlanta, World 600, Southern 500, Bristol Night Race, and Brickyard 400 never move or change.
    - Normal schedule changes target tracks with two current dates first, except untouchable races.
    - Added races cannot create a new two-date track.
    - Same-track races are kept at least MIN_SAME_TRACK_SPACING races apart.
    - No schedule may contain more than six road courses.
    - There is a chance for a normal race replacement and a chance for two mutable races to swap dates.
    """
    global schedule
    changes = []
    previous_track_counts = get_track_counts()

    street_index = get_street_course_index()
    if street_index is not None:
        old_street = copy_race(schedule[street_index])
        new_street = choose_next_street_course()
        if new_street:
            test_schedule = [copy_race(race) for race in schedule]
            test_schedule[street_index] = copy_race(new_street)
            if is_legal_schedule_after_change(test_schedule, previous_track_counts):
                schedule[street_index] = new_street
                changes.append(
                    f"Street race rotation: Race {street_index + 1} changes from {get_race_display_name(old_street)} to {get_race_display_name(new_street)}."
                )

    if random.randint(1, 100) <= 35:
        finale_index = choose_finale_rotation_index(previous_track_counts)
        if finale_index is not None:
            final_index = len(schedule) - 1
            old_finale = copy_race(schedule[final_index])
            new_finale = copy_race(schedule[finale_index])
            schedule[final_index], schedule[finale_index] = schedule[finale_index], schedule[final_index]
            changes.append(
                f"Championship finale rotation: {get_race_display_name(new_finale)} becomes the season finale, "
                f"while {get_race_display_name(old_finale)} moves to Race {finale_index + 1}."
            )

    if random.randint(1, 100) <= SCHEDULE_CHANGE_CHANCE:
        target_indices = get_duplicate_track_replacement_indices()
        if not target_indices:
            target_indices = get_mutable_schedule_indices()
        random.shuffle(target_indices)

        for slot_index in target_indices:
            old_race = copy_race(schedule[slot_index])
            possible_replacements = get_schedule_replacement_candidates(slot_index, previous_track_counts)
            if not possible_replacements:
                continue
            new_race = random.choice(possible_replacements)
            schedule[slot_index] = new_race
            changes.append(
                f"Schedule change: Race {slot_index + 1} changes from {get_race_display_name(old_race)} to {get_race_display_name(new_race)}."
            )
            break

    if random.randint(1, 100) <= SCHEDULE_SWAP_CHANCE:
        swap_pair = choose_safe_swap_indices(previous_track_counts)
        if swap_pair:
            first_index, second_index = swap_pair
            first_race = copy_race(schedule[first_index])
            second_race = copy_race(schedule[second_index])
            schedule[first_index], schedule[second_index] = schedule[second_index], schedule[first_index]
            changes.append(
                f"Date swap: {get_race_display_name(first_race)} moves to Race {second_index + 1}, "
                f"while {get_race_display_name(second_race)} moves to Race {first_index + 1}."
            )

    if count_road_courses() > MAX_ROAD_COURSES or has_same_track_too_close(schedule):
        # Safety fallback. This should rarely run, but it prevents future edits from
        # saving an illegal schedule.
        fallback_schedule = [copy_race(race) for race in schedule]
        for index in get_mutable_schedule_indices():
            if is_legal_schedule_after_change(fallback_schedule, previous_track_counts):
                break
            candidates = get_schedule_replacement_candidates(index, previous_track_counts)
            non_road_candidates = [race for race in candidates if race.get("type") != "road_course"]
            safe_candidates = non_road_candidates or candidates
            if safe_candidates:
                fallback_schedule[index] = random.choice(safe_candidates)
        if is_legal_schedule_after_change(fallback_schedule, previous_track_counts):
            schedule = fallback_schedule

    if not changes:
        changes.append("No major schedule changes were announced for next season.")

    schedule_change_history[year] = changes
    return changes

race_history = [None] * len(schedule)
current_year = 2026
standings_history = {}
race_winner_history = {}
driver_yearly_stats = {}
season_recap_history = {}
schedule_change_history = {}
silly_season_history = {}
flip_database = []
photo_finish_database = []
current_offseason_events = []
is_offseason_running = False

# Offseason movement locks stop the same seat/driver from being changed multiple
# times during one silly season. This prevents odd chains like one team promoting
# a prospect, immediately replacing him with another prospect, then signing the
# first prospect again later in the same offseason.
offseason_locked_seats = set()
offseason_locked_drivers = set()
# Drivers replaced from full-time chartered/open seats get priority landing spots
# before the next season starts. This prevents mid-pack Cup veterans from
# randomly sitting out a year after being displaced by an elite prospect.
offseason_displaced_full_time_drivers = []
# Retirement-tour announcements made one offseason ahead. Each entry is
# executed after the announced final season ends so the promised successor
# actually takes over that seat.
pending_announced_retirement_moves = []


def get_offseason_seat_key(team_data, seat):
    return (team_data.get("name", "Unknown"), str(seat.get("number", "?")))


def is_offseason_seat_locked(team_data, seat):
    return get_offseason_seat_key(team_data, seat) in offseason_locked_seats


def is_offseason_driver_locked(driver_name):
    return bool(driver_name) and driver_name in offseason_locked_drivers


def get_pending_announced_retirement_move_for_driver(driver_name):
    """Return an unexecuted final-season announcement for this driver."""
    if not driver_name:
        return None
    for move in pending_announced_retirement_moves:
        if move.get("driver") == driver_name and move.get("retire_after_year", 0) > current_year:
            return move
    return None


def is_driver_announced_final_season(driver_name):
    """True while a driver is owed their announced farewell season."""
    return get_pending_announced_retirement_move_for_driver(driver_name) is not None


def is_driver_pending_retirement_successor(driver_name):
    """True while a prospect/driver has been promised a future retirement seat."""
    if not driver_name:
        return False
    return any(
        move.get("successor") == driver_name and move.get("replacement_year", 0) > current_year
        for move in pending_announced_retirement_moves
    )


def is_pending_announced_retirement_seat(team_data, seat):
    """Return True if this exact seat belongs to an announced final-season driver."""
    if not team_data or not seat:
        return False
    team_name = team_data.get("name")
    number = str(seat.get("number"))
    current_driver = seat.get("driver", "")
    for move in pending_announced_retirement_moves:
        if move.get("retire_after_year", 0) <= current_year:
            continue
        if move.get("team") == team_name and str(move.get("number")) == number and move.get("driver") == current_driver:
            return True
    return False


def lock_pending_announced_retirement_moves():
    """Re-apply locks for already-announced farewell seasons and promised successors."""
    for move in pending_announced_retirement_moves:
        if move.get("retire_after_year", 0) <= current_year:
            continue
        team_data = get_team_by_name(move.get("team"))
        if not team_data:
            continue
        seat = next((s for s in team_data.get("seats", []) if str(s.get("number")) == str(move.get("number"))), None)
        if seat and seat.get("driver") == move.get("driver"):
            lock_offseason_move(team_data, seat, move.get("driver"), move.get("successor"))


def lock_offseason_move(team_data, seat, *driver_names):
    offseason_locked_seats.add(get_offseason_seat_key(team_data, seat))
    for driver_name in driver_names:
        if driver_name:
            offseason_locked_drivers.add(driver_name)


def reset_offseason_move_locks():
    offseason_locked_seats.clear()
    offseason_locked_drivers.clear()
    offseason_displaced_full_time_drivers.clear()


def get_team_by_name(team_name):
    if not team_name:
        return None
    for team_data in teams:
        if team_data.get("name", "").lower() == str(team_name).lower():
            return team_data
    return None


def should_return_driver_to_prospects(driver):
    """Cup drivers younger than 25 can return to development only before a true Cup promotion.

    Once a prospect has been promoted into a full-time Cup ride, he should be
    treated like a normal Cup driver. Earlier versions returned promoted
    prospects back into the prospect pool whenever they lost a seat, which let
    teams "promote" the same driver again and again in later offseasons.
    """
    if not driver:
        return False
    if driver.get("is_player"):
        return False
    if driver.get("cup_promoted") or driver.get("cup_promotion_year"):
        return False
    if driver.get("age", 99) >= 25:
        return False
    if is_protected_driver_owner(driver.get("name", "")):
        return False
    return True


def return_released_driver_to_prospects(driver_or_name, former_team_name="", reason="released"):
    """Move an under-25 released/replaced driver into prospects instead of FA.

    Returns True when the driver was handled as a prospect. Older drivers return
    False so callers can place them into normal free agency.
    """
    driver = driver_or_name if isinstance(driver_or_name, dict) else get_driver_data(driver_or_name)
    if not should_return_driver_to_prospects(driver):
        return False

    driver_name = driver.get("name")
    if not driver_name:
        return False

    remove_contract_extension_event(driver_name)
    if driver_name in free_agents:
        free_agents.remove(driver_name)
    free_agent_unsigned_years.pop(driver_name, None)

    prospect_entry = dict(driver)
    prospect_entry["former_cup_driver"] = True
    prospect_entry["former_team"] = former_team_name or get_driver_team_name(driver_name)
    prospect_entry["development_reason"] = reason
    prospect_entry["cup_veteran"] = driver.get("cup_veteran", False)
    prospect_entry["contract_years"] = max(1, min(3, driver.get("contract_years", 1) if driver.get("contract_years", 1) > 0 else random.randint(1, 3)))

    if former_team_name:
        prospect_entry["team"] = former_team_name
    elif not prospect_entry.get("team") or str(prospect_entry.get("team")).lower() in ["none", "free agent"]:
        current_team = get_driver_team_name(driver_name)
        prospect_entry["team"] = current_team if current_team and current_team != "Free Agent" else "None"

    # Replace any older prospect copy with the latest Cup ratings/history.
    prospects[:] = [p for p in prospects if p.get("name") != driver_name]
    prospects.append(prospect_entry)

    # Remove from the active Cup driver pool so he will not appear as an unsigned
    # Cup free agent. He can re-enter through normal prospect promotion logic.
    if driver in drivers:
        drivers.remove(driver)
    standings.pop(driver_name, None)
    season_stats.pop(driver_name, None)

    return True


def move_driver_to_free_agent_or_prospect(driver_or_name, former_team_name="", reason="released"):
    """Route a displaced driver to prospects if under 25, otherwise free agency."""
    driver = driver_or_name if isinstance(driver_or_name, dict) else get_driver_data(driver_or_name)
    driver_name = driver.get("name") if driver else (driver_or_name if isinstance(driver_or_name, str) else "")
    if not driver_name:
        return "none"
    if return_released_driver_to_prospects(driver or driver_name, former_team_name, reason):
        return "prospect"
    if driver_name not in free_agents:
        free_agents.append(driver_name)
    return "free_agent"


def maybe_top_prospects_switch_team_associations():
    """Let unsigned top prospects move their development ties to stronger teams."""
    if not prospects:
        return []

    active_teams = [
        team_data for team_data in teams
        if team_data.get("name") and not team_data.get("closed") and get_full_time_seats(team_data)
    ]
    if not active_teams:
        return []

    top_teams = sorted(active_teams, key=lambda t: (t.get("car_rating", 75), get_charter_count(t)), reverse=True)[:8]
    changes = []

    top_unsigned = sorted(
        [p for p in prospects if p.get("skill", 0) >= 82 and p.get("age", 99) < 25 and can_prospect_switch_team_association(p)],
        key=lambda p: (p.get("skill", 0), p.get("consistency", 70), -p.get("age", 99)),
        reverse=True
    )[:10]

    for prospect in top_unsigned:
        current_team_name = normalize_prospect_team_name(prospect) if 'normalize_prospect_team_name' in globals() else prospect.get("team", "None")
        current_team = get_team_by_name(current_team_name)
        current_rating = current_team.get("car_rating", 70) if current_team else 70
        # Better prospects are more likely to attract another top organization,
        # especially if their current team has no realistic Cup path for them.
        chance = 24 + max(0, prospect.get("skill", 82) - 82) * 6
        if prospect.get("former_cup_driver"):
            chance += 10
        if prospect_has_real_affiliated_team(prospect) and not affiliated_team_has_realistic_cup_path(prospect):
            chance += 16
        if random.randint(1, 100) > min(70, chance):
            continue

        candidate_teams = []
        for team_data in top_teams:
            if team_data is current_team:
                continue
            rating_gain = team_data.get("car_rating", 75) - current_rating
            if rating_gain < 4 and team_data.get("car_rating", 75) < 88:
                continue
            score = team_data.get("car_rating", 75) * 2 + rating_gain * 5
            if prospect.get("manufacturer") == team_data.get("manufacturer"):
                score += 12
            score += random.randint(-6, 6)
            candidate_teams.append((score, team_data))

        if not candidate_teams:
            continue
        candidate_teams.sort(key=lambda item: item[0], reverse=True)
        new_team = candidate_teams[0][1]
        old_team_text = current_team_name if current_team_name and current_team_name != "None" else "an independent development program"
        prospect["team"] = new_team.get("name", "None")
        prospect["manufacturer"] = new_team.get("manufacturer", prospect.get("manufacturer", "Chevrolet"))
        series = random.randint(1,2)
        note = f"Top prospect {prospect.get('name')} signs with {new_team.get('name')} and will race a {new_team.get('manufacturer')} in the National Series next year."
        record_offseason_event("free_agent", note, event_type="prospect_affiliation", driver=prospect.get("name"))
        changes.append(note)

    return changes


def mark_displaced_full_time_driver(driver_name, former_team_name=""):
    remove_contract_extension_event(driver_name)
    """Track viable Cup drivers who lost full-time seats this offseason.

    Average-to-good drivers who get replaced by elite prospects should usually
    find another ride immediately instead of sitting out an entire season and
    returning one year later. Lower-level drivers can still fall into normal
    free agency.
    """
    if not driver_name:
        return
    driver = next((d for d in drivers if d.get("name") == driver_name), None)
    if not driver or driver.get("is_player"):
        return
    if move_driver_to_free_agent_or_prospect(driver, former_team_name, reason="replaced") == "prospect":
        return
    if driver.get("skill", 70) >= 79 or career_stats.get(driver_name, {}).get("wins", 0) > 0:
        entry = {"name": driver_name, "former_team": former_team_name}
        if not any(item.get("name") == driver_name for item in offseason_displaced_full_time_drivers):
            offseason_displaced_full_time_drivers.append(entry)


def get_all_full_time_seat_options():
    options = []
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if is_full_time_seat(seat):
                options.append((team_data, seat))
    return options


def place_displaced_full_time_drivers():
    """Give recently displaced viable Cup drivers first chance at another ride.

    This runs after prospect/elite-driver moves. It first fills any empty
    full-time seats. If none are open, it lets a recently displaced strong
    veteran replace a clearly weaker, unlocked full-time driver. That avoids
    examples like Alex Bowman missing a full season right after losing his seat
    to Corey Day, while still allowing true backmarkers to fall out of Cup.
    """
    if not offseason_displaced_full_time_drivers:
        return

    driver_lookup = {driver["name"]: driver for driver in drivers}
    full_time_names = get_full_time_driver_names()
    ordered_entries = sorted(
        [
            entry for entry in offseason_displaced_full_time_drivers
            if entry.get("name") in driver_lookup and entry.get("name") not in get_full_time_driver_names()
        ],
        key=lambda entry: driver_lookup.get(entry.get("name"), {}).get("skill", 70),
        reverse=True
    )

    for entry in ordered_entries:
        driver_name = entry.get("name")
        driver_data = driver_lookup.get(driver_name)
        if not driver_data:
            continue
        if driver_name in get_full_time_driver_names():
            if driver_name in free_agents:
                free_agents.remove(driver_name)
            continue
        if is_offseason_driver_locked(driver_name):
            continue
        if not can_driver_sign_cup_seat(driver_data, allow_rare_under_21=True):
            continue

        landing_options = []
        development_team_name = normalize_prospect_team_name(driver_data) if is_development_pipeline_driver(driver_data) else "None"
        linked_development_driver = (
            is_development_pipeline_driver(driver_data)
            and development_team_name.lower() != "none"
            and prospect_has_real_affiliated_team(driver_data)
        )
        for team_data, seat in get_all_full_time_seat_options():
            if linked_development_driver and development_team_name.lower() != team_data.get("name", "").lower():
                continue
            if is_offseason_seat_locked(team_data, seat):
                continue
            current_name = seat.get("driver", "")
            current_driver = driver_lookup.get(current_name)

            if not current_name:
                score = 160 + team_data.get("car_rating", 75) / 4
                if driver_data.get("manufacturer") == team_data.get("manufacturer"):
                    score += 6
                landing_options.append({"team": team_data, "seat": seat, "replaced": None, "score": score})
                continue

            if current_name == driver_name or not current_driver or current_driver.get("is_player"):
                continue
            if is_offseason_driver_locked(current_name):
                continue
            if not can_replace_current_driver(current_driver, driver_data, team_data, seat, reason="displaced_driver_placement"):
                continue

            skill_gap = driver_data.get("skill", 70) - current_driver.get("skill", 70)
            current_points = standings.get(current_name, 0)
            current_is_subpar = current_driver.get("skill", 70) <= 78 or current_points < 70

            # A displaced driver needs to be a real upgrade. However, recently
            # displaced viable Cup veterans should not miss a whole season if
            # several weaker full-time seats exist.
            required_gap = 3 if driver_data.get("skill", 70) >= 82 else 4
            if skill_gap < required_gap and not (driver_data.get("skill", 70) >= 84 and current_is_subpar):
                continue

            score = skill_gap * 8 + team_data.get("car_rating", 75) / 6
            if current_is_subpar:
                score += 14
            if driver_data.get("manufacturer") == team_data.get("manufacturer"):
                score += 5
            if is_open_seat(seat) and seat.get("open_full_time"):
                score -= 8
            score += random.randint(-4, 4)
            landing_options.append({"team": team_data, "seat": seat, "replaced": current_name, "score": score})

        if not landing_options:
            continue

        landing_options.sort(key=lambda option: option["score"], reverse=True)
        chosen = landing_options[0]
        team_data = chosen["team"]
        seat = chosen["seat"]
        replaced_driver = chosen["replaced"]

        remove_driver_signing_event(driver_name)
        remove_prospect_affiliation_event(driver_name)
        remove_driver_from_part_time_seats(driver_name)
        seat["driver"] = driver_name
        driver_data["contract_years"] = random.randint(1, 3)
        if driver_name in free_agents:
            free_agents.remove(driver_name)

        if replaced_driver:
            move_driver_to_free_agent_or_prospect(replaced_driver, team_data.get("name", ""), reason="replaced")
            remove_contract_extension_event(replaced_driver)
            record_offseason_event("signing", build_offseason_seat_move_text(team_data, driver_name, seat, "signs", replaced_driver=replaced_driver))
            lock_offseason_move(team_data, seat, driver_name)
        else:
            record_offseason_event("signing", build_offseason_seat_move_text(team_data, driver_name, seat, "signs"))
            lock_offseason_move(team_data, seat, driver_name)
        ensure_driver_records(driver_name)

    normalize_rosters()

# Weekly NASCAR News cache. The menu regenerates this once per race week.
nascar_news_cache = {
    "year": None,
    "race_index": None,
    "stories": []
}
manufacturer_change_history = {}
charter_transfer_history = {}
team_history = {}
new_car_generation_years = []
new_manufacturers_joined = []
manufacturers_left_nascar = []
current_car_generation = 7
current_car_generation_start_year = 2022

# 2026 NASCAR Cup Series Chase settings
REGULAR_SEASON_RACES = 26
CHASE_RACES = 10
CHASE_FIELD_SIZE = 16
CHASE_SEED_POINTS = [2100, 2075, 2065, 2060, 2055, 2050, 2045, 2040, 2035, 2030, 2025, 2020, 2015, 2010, 2005, 2000]
chase_active = False
chase_field = []
regular_season_standings = []
chase_eliminated_drivers = set()


def record_offseason_event(category, text, **metadata):
    # Store offseason notes so they can be printed once in grouped, readable
    # sections instead of appearing as one long mixed play-by-play list.
    event = {"category": category, "text": text}
    event.update(metadata)
    current_offseason_events.append(event)


def remove_contract_extension_event(driver_name):
    """Remove extension notes once that driver leaves or is replaced in the same offseason."""
    if not driver_name:
        return
    current_offseason_events[:] = [
        event for event in current_offseason_events
        if not (event.get("category") == "extension" and event.get("driver") == driver_name)
    ]


def remove_driver_signing_event(driver_name):
    """Remove only that driver's earlier signing/move note, not notes where he was replaced.

    Earlier versions removed any signing text containing the driver's name. That
    accidentally deleted legitimate recap lines like "Hendrick promotes Corey
    Day, replacing Alex Bowman" when Alex Bowman later signed elsewhere. This
    version removes an event only when the driver is the *announced incoming
    driver* for that event.
    """
    if not driver_name:
        return

    def is_event_for_incoming_driver(event):
        if event.get("category") not in ("signing", "move"):
            return False
        if event.get("driver") == driver_name:
            return True
        text = event.get("text", "")
        escaped = re.escape(driver_name)
        incoming_patterns = [
            rf"\bsigns {escaped}\b",
            rf"\bpromotes prospect {escaped}\b",
            rf"\bpromotes {escaped}\b",
            rf"\b{escaped} signs with\b",
        ]
        return any(re.search(pattern, text) for pattern in incoming_patterns)

    current_offseason_events[:] = [
        event for event in current_offseason_events
        if not is_event_for_incoming_driver(event)
    ]




def remove_prospect_affiliation_event(driver_name):
    """Remove development-series affiliation notes once the prospect reaches Cup that same offseason.

A top prospect can switch National/Truck affiliations early in silly season,
then later earn a Cup seat. When that happens, the development-series note is
no longer accurate and should not appear alongside the Cup signing.
    """
    if not driver_name:
        return
    current_offseason_events[:] = [
        event for event in current_offseason_events
        if not (
            event.get("category") == "free_agent"
            and event.get("event_type") == "prospect_affiliation"
            and event.get("driver") == driver_name
        )
    ]


def prospect_changed_affiliation_this_offseason(driver_name):
    """Return True if this prospect already changed development teams this offseason.

    A prospect who just signed with a new National/Truck organization should not
    immediately be loaned out by that new team in the same offseason. Otherwise
    the recap can look like a team is loaning a driver it never controlled,
    especially because Cup-promotion cleanup removes the earlier affiliation note.
    """
    if not driver_name:
        return False
    return any(
        event.get("category") == "free_agent"
        and event.get("event_type") == "prospect_affiliation"
        and event.get("driver") == driver_name
        for event in current_offseason_events
    )


def get_verified_prospect_loaning_team(prospect):
    """Return the prospect's real current affiliated team for loan logic.

    Loans are only valid when the loaning team exactly matches the prospect's
    current development affiliation and that affiliation was not newly created
    earlier in the same offseason.
    """
    if not prospect or prospect_changed_affiliation_this_offseason(prospect.get("name", "")):
        return None
    affiliated_team = get_prospect_affiliated_team(prospect)
    if not affiliated_team:
        return None
    if normalize_prospect_team_name(prospect).lower() != affiliated_team.get("name", "").lower():
        return None
    return affiliated_team


def cleanup_invalid_contract_extension_events():
    """Keep extension recap lines only if the driver still occupies that exact seat."""
    cleaned_events = []
    for event in current_offseason_events:
        if event.get("category") != "extension":
            cleaned_events.append(event)
            continue
        driver_name = event.get("driver")
        team_name = event.get("team")
        car_number = str(event.get("number", ""))
        team_data, seat = find_team_and_seat(driver_name) if driver_name else (None, None)
        if team_data and seat and team_data.get("name") == team_name and str(seat.get("number")) == car_number:
            cleaned_events.append(event)
    current_offseason_events[:] = cleaned_events


def get_full_time_roster_snapshot():
    """Snapshot full-time Cup seats for offseason recap reconciliation."""
    snapshot = {}
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if not is_full_time_seat(seat):
                continue
            driver_name = seat.get("driver", "")
            if not driver_name:
                continue
            key = (team_data.get("name", "Unknown Team"), str(seat.get("number", "?")))
            snapshot[key] = {
                "team": team_data.get("name", "Unknown Team"),
                "number": str(seat.get("number", "?")),
                "driver": driver_name,
                "status": get_seat_status(seat),
            }
    return snapshot


def offseason_event_mentions_incoming_driver(driver_name, team_name, number):
    """Return True if the recap already announces this driver entering this seat/team."""
    if not driver_name:
        return True
    escaped_driver = re.escape(driver_name)
    escaped_team = re.escape(team_name or "")
    number_text = str(number)
    for event in current_offseason_events:
        if event.get("category") not in ("signing", "move", "charter", "manufacturer"):
            continue
        text = event.get("text", "")
        if event.get("driver") == driver_name and (event.get("team") == team_name or str(event.get("number", "")) == number_text):
            return True
        if not re.search(escaped_driver, text):
            continue
        mentions_team_or_number = (team_name and re.search(escaped_team, text)) or re.search(r"#" + re.escape(number_text) + r"\b", text)
        if not mentions_team_or_number:
            continue
        incoming_patterns = [
            rf"\bsigns {escaped_driver}\b",
            rf"\bpromotes prospect {escaped_driver}\b",
            rf"\bpromotes {escaped_driver}\b",
            rf"\b{escaped_driver} signs with\b",
            rf"\b{escaped_driver} starts\b",
            rf"\b{escaped_driver} stays with\b",
        ]
        if any(re.search(pattern, text) for pattern in incoming_patterns):
            return True
    return False


def ensure_full_time_roster_changes_logged(before_snapshot):
    """Add a recap line for any full-time Cup seat change missed by a specific code path.

    This is a final safety net for multi-step silly-season chains. It compares the
    pre-silly-season View Teams-style full-time roster to the final roster and
    only adds a note when no existing offseason event already announces the
    incoming driver for that team/number.
    """
    if not before_snapshot:
        return
    after_snapshot = get_full_time_roster_snapshot()
    for key, after in sorted(after_snapshot.items()):
        before = before_snapshot.get(key)
        before_driver = before.get("driver") if before else None
        after_driver = after.get("driver")
        if not after_driver or before_driver == after_driver:
            continue
        team_name = after.get("team", key[0])
        number = after.get("number", key[1])
        if offseason_event_mentions_incoming_driver(after_driver, team_name, number):
            continue
        remove_driver_signing_event(after_driver)
        remove_prospect_affiliation_event(after_driver)
        actual_replaced = get_verified_replaced_driver_for_seat(before_driver, get_team_by_name(team_name), {"number": number})
        if actual_replaced:
            remove_contract_extension_event(actual_replaced)
            text = f"{team_name} signs {after_driver}, replacing {actual_replaced} in the #{number} car."
        else:
            text = f"{team_name} signs {after_driver} to drive the #{number} car."
        record_offseason_event(
            "signing",
            text,
            driver=after_driver,
            team=team_name,
            number=str(number),
            event_type="roster_reconciliation",
        )



def _get_known_driver_names_for_event_cleanup():
    names = set()
    for collection in (drivers, prospects, retired_drivers_history):
        for item in collection:
            if isinstance(item, dict) and item.get("name"):
                names.add(item.get("name"))
    for name in free_agents:
        if name:
            names.add(name)
    for name in career_stats.keys():
        if name:
            names.add(name)
    return sorted(names, key=len, reverse=True)


def _extract_event_driver_name(text, preferred=None):
    if preferred:
        return preferred
    if not text:
        return None
    names = _get_known_driver_names_for_event_cleanup()
    for name in names:
        escaped = re.escape(name)
        patterns = [
            rf"\bsigns {escaped}\b",
            rf"\bpromotes prospect {escaped}\b",
            rf"\bpromotes {escaped}\b",
            rf"\bloans {escaped}\b",
            rf"^{escaped} becomes a free agent\b",
            rf"^{escaped} returns to the prospect pool\b",
            rf"^{escaped} signs with\b",
        ]
        if any(re.search(pattern, text) for pattern in patterns):
            return name
    return None


def _extract_event_team_and_number(text, event=None):
    event = event or {}
    team_name = event.get("team")
    number = str(event.get("number", "") or "")
    if not team_name and text:
        # Loan text uses the receiving team after "to".
        loan_match = re.search(r"\bloans .*? to (.*?) to (?:replace|drive)\b", text)
        if loan_match:
            team_name = loan_match.group(1).strip()
        else:
            for team_data in sorted(teams, key=lambda t: len(t.get("name", "")), reverse=True):
                name = team_data.get("name", "")
                if name and text.startswith(name + " "):
                    team_name = name
                    break
    if not number and text:
        number_match = re.search(r"#([A-Za-z0-9]+)\s+car", text)
        if number_match:
            number = number_match.group(1)
    return team_name, number


def _current_full_time_driver_in_seat(team_name, number):
    if not team_name or not number:
        return None
    for team_data in teams:
        if team_data.get("name") != team_name:
            continue
        for seat in team_data.get("seats", []):
            if str(seat.get("number")) == str(number) and is_full_time_seat(seat):
                return seat.get("driver")
    return None


def _current_full_time_seat_for_driver(driver_name):
    if not driver_name:
        return None, None
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if seat.get("driver") == driver_name and is_full_time_seat(seat):
                return team_data, seat
    return None, None


def _event_is_stale_signing_or_move(event):
    if event.get("category") not in ("signing", "move"):
        return False
    text = event.get("text", "")
    driver_name = _extract_event_driver_name(text, event.get("driver"))
    team_name, number = _extract_event_team_and_number(text, event)
    if not driver_name:
        return False
    # If a specific seat is mentioned, the event is only valid if that driver
    # actually ends the offseason in that exact full-time seat. This removes
    # confusing chains like "Team signs A" followed by "Team signs B, replacing A".
    if team_name and number:
        final_driver = _current_full_time_driver_in_seat(team_name, number)
        if final_driver is not None and final_driver != driver_name:
            return True
    # If the event announces a full-time/chartered move but the driver is not in
    # any full-time Cup seat by the end of the offseason, it is stale.
    lower_text = text.lower()
    looks_full_time = (
        "full-time" in lower_text
        or "chartered" in lower_text
        or "replacing" in lower_text
        or re.search(r"#\w+\s+car", text)
    )
    if looks_full_time:
        final_team, final_seat = _current_full_time_seat_for_driver(driver_name)
        if final_team is None or final_seat is None:
            return True
    return False


def _event_is_stale_free_agent_note(event):
    if event.get("category") != "free_agent":
        return False
    text = event.get("text", "")
    driver_name = _extract_event_driver_name(text, event.get("driver"))
    if not driver_name:
        return False
    # Development affiliation notes are handled by the prospect-affiliation cleanup.
    if event.get("event_type") == "prospect_affiliation":
        return False
    final_team, final_seat = _current_full_time_seat_for_driver(driver_name)
    if final_team and final_seat:
        return True
    if "becomes a free agent" in text and driver_name not in free_agents:
        return True
    if "returns to the prospect pool" in text and not any(p.get("name") == driver_name for p in prospects):
        return True
    return False


def _has_contract_extension_event(driver_name, team_name=None, number=None):
    for event in current_offseason_events:
        if event.get("category") != "extension":
            continue
        if event.get("driver") != driver_name:
            continue
        if team_name and event.get("team") != team_name:
            continue
        if number and str(event.get("number", "")) != str(number):
            continue
        return True
    return False




def cleanup_unverified_replacement_clauses():
    """Remove stale ', replacing X in the # car' clauses from recap events.

    This catches hand-written loan/scripted/reconciliation text that does not go
    through build_offseason_seat_move_text.
    """
    pattern = re.compile(r", replacing (.*?) in the #(\w+) car")
    for event in current_offseason_events:
        text = event.get("text", "")
        if not text or "replacing" not in text:
            continue
        team_name, event_number = _extract_event_team_and_number(text, event) if '_extract_event_team_and_number' in globals() else (event.get("team"), event.get("number"))
        team_data = get_team_by_name(team_name) if team_name else None

        def replace_if_unverified(match):
            replaced_name = match.group(1).strip()
            number = match.group(2).strip()
            check_number = event_number or number
            if get_verified_replaced_driver_for_seat(replaced_name, team_data, {"number": check_number}):
                return match.group(0)
            return ""

        event["text"] = pattern.sub(replace_if_unverified, text)

def cleanup_promoted_driver_prospect_wording():
    """Do not describe established Cup drivers as brand-new prospect promotions.

    If a former prospect has already been promoted to Cup in a previous
    offseason, later moves should read as normal signings/loans rather than
    another team "promoting prospect" the same driver again.
    """
    for event in current_offseason_events:
        text = event.get("text", "")
        if not text or "promotes prospect" not in text:
            continue
        driver_name = _extract_event_driver_name(text, event.get("driver"))
        driver_data = get_driver_data(driver_name) if driver_name else None
        if not driver_data:
            continue
        if driver_data.get("cup_promoted") or driver_data.get("cup_promotion_year"):
            event["text"] = text.replace("promotes prospect", "signs")
            event["event_type"] = event.get("event_type", "") or "cup_promoted_driver_signing_cleanup"

def cleanup_redundant_offseason_events(before_snapshot=None):
    """Remove confusing offseason headlines that no longer reflect final rosters.

    Several late-offseason systems can touch the same seat: charter sales, prospect
    loans, talent-floor enforcement, and empty-charter fallback signings. Earlier
    notes such as "Team signs Driver A" can become misleading once Driver B is the
    actual next-season driver. This cleanup runs after all roster logic and keeps
    only events that match the final full-time lineup.
    """
    before_snapshot = before_snapshot or {}
    removed_events = []
    cleaned_events = []

    for event in current_offseason_events:
        if _event_is_stale_signing_or_move(event) or _event_is_stale_free_agent_note(event):
            removed_events.append(event)
            continue
        cleaned_events.append(event)

    current_offseason_events[:] = cleaned_events
    cleanup_unverified_replacement_clauses()
    cleanup_promoted_driver_prospect_wording()

    # If a driver briefly hit free agency but ultimately remains in the same
    # full-time seat, show that as a contract extension instead of free-agent churn.
    for event in removed_events:
        driver_name = _extract_event_driver_name(event.get("text", ""), event.get("driver"))
        if not driver_name:
            continue
        final_team, final_seat = _current_full_time_seat_for_driver(driver_name)
        if not final_team or not final_seat:
            continue
        key = (final_team.get("name"), str(final_seat.get("number")))
        before = before_snapshot.get(key)
        if not before or before.get("driver") != driver_name:
            continue
        if _has_contract_extension_event(driver_name, final_team.get("name"), str(final_seat.get("number"))):
            continue
        driver_data = get_driver_data(driver_name) if 'get_driver_data' in globals() else None
        years = driver_data.get("contract_years", 1) if driver_data else 1
        years = max(1, years)
        number_text = get_seat_number_text(final_seat)
        record_offseason_event(
            "extension",
            f"{driver_name} re-signs with {final_team.get('name')} in the {number_text} car for {years} year{'s' if years != 1 else ''}.",
            driver=driver_name,
            team=final_team.get("name"),
            number=str(final_seat.get("number")),
            event_type="recap_cleanup_extension",
        )



def get_active_prospect_pipeline_teams():
    """Return active Cup teams that can reasonably host/claim prospects.

    A prospect affiliation should point to a real Cup organization with at least
    one full-time seat. Part-time-only or inactive programs can still race, but
    they should not continue controlling prospects in long saves.
    """
    active = []
    for team_data in teams:
        if team_data.get("closed") or is_user_team_data(team_data):
            continue
        if not get_full_time_seats(team_data):
            continue
        active.append(team_data)
    return active


def refresh_prospect_team_affiliations():
    """Keep prospect affiliations tied to current, active organizations.

    Long saves used to leave prospects attached to teams that had closed or lost
    their Cup operation. This also lets strong prospects drift toward teams that
    have become elite instead of freezing all pipeline ties at game start.
    """
    if not prospects:
        return []

    active_teams = get_active_prospect_pipeline_teams()
    active_team_names = {team_data.get("name") for team_data in active_teams}
    top_teams = sorted(
        [team_data for team_data in active_teams if team_data.get("car_rating", 75) >= 84],
        key=lambda team_data: (team_data.get("car_rating", 75), get_charter_count(team_data)),
        reverse=True
    )[:10]

    changes = []
    for prospect in prospects:
        prospect_name = prospect.get("name", "Unknown Prospect")
        old_team_name = normalize_prospect_team_name(prospect)
        old_team = get_team_by_name(old_team_name)
        old_team_active = old_team_name in active_team_names and old_team and not old_team.get("closed")

        if old_team_name.lower() != "none" and not old_team_active:
            candidates = [
                team_data for team_data in top_teams
                if team_data.get("manufacturer") == prospect.get("manufacturer")
            ] or top_teams
            if candidates and prospect.get("skill", 65) >= 76 and prospect.get("age", 99) >= 18:
                new_team = random.choice(candidates[:min(4, len(candidates))])
                prospect["team"] = new_team.get("name", "None")
                prospect["manufacturer"] = new_team.get("manufacturer", prospect.get("manufacturer", "Chevrolet"))
                note = f"{prospect_name}'s development rights shift to {new_team.get('name')} after {old_team_name} is no longer an active Cup organization."
                record_offseason_event("free_agent", note, event_type="prospect_affiliation", driver=prospect_name)
                changes.append(note)
            else:
                prospect["team"] = "None"
                note = f"{prospect_name} becomes an unaffiliated prospect after {old_team_name} is no longer an active Cup organization."
                record_offseason_event("free_agent", note, event_type="prospect_affiliation", driver=prospect_name)
                changes.append(note)
            continue

        if not old_team_active or prospect.get("age", 99) < 18 or prospect.get("skill", 65) < 82:
            continue

        old_rating = old_team.get("car_rating", 75)
        if old_rating >= 86 and affiliated_team_has_realistic_cup_path(prospect):
            continue

        better_teams = [
            team_data for team_data in top_teams
            if team_data.get("name") != old_team_name
            and team_data.get("manufacturer") == prospect.get("manufacturer")
            and team_data.get("car_rating", 75) >= old_rating + 5
        ]
        if not better_teams:
            continue

        switch_chance = 14 + max(0, prospect.get("skill", 82) - 82) * 4
        if not affiliated_team_has_realistic_cup_path(prospect):
            switch_chance += 12
        if random.randint(1, 100) > min(45, switch_chance):
            continue

        new_team = random.choice(better_teams[:min(3, len(better_teams))])
        prospect["team"] = new_team.get("name", "None")
        prospect["manufacturer"] = new_team.get("manufacturer", prospect.get("manufacturer", "Chevrolet"))
        note = f"Top prospect {prospect_name} leaves {old_team_name} for {new_team.get('name')}."
        record_offseason_event("free_agent", note, event_type="prospect_affiliation", driver=prospect_name)
        changes.append(note)

    return changes


def score_part_time_open_candidate(driver_data, team_data, seat):
    """Rate free agents/prospects for a part-time open program."""
    score = driver_data.get("skill", 65) + driver_data.get("consistency", 65) / 4
    age = driver_data.get("age", 30)
    if age >= 38:
        score += 10
    elif age >= 32:
        score += 6
    elif age < 25:
        score -= 10
    if driver_data.get("manufacturer") == team_data.get("manufacturer"):
        score += 6
    if prospect_team_matches(driver_data, team_data):
        score += 20
    if driver_data.get("skill", 65) >= 84 and age < 38:
        score -= 30
    return score + random.randint(-4, 4)


def sign_driver_to_part_time_open_seat(team_data, seat, used_drivers=None):
    """Give a scheduled part-time open car a stable offseason driver."""
    used_drivers = used_drivers or set()
    if seat.get("driver"):
        return seat.get("driver")

    active_names = get_active_driver_names()
    driver_lookup = {driver.get("name"): driver for driver in drivers}
    candidates = []

    for name in list(dict.fromkeys(free_agents)):
        driver_data = driver_lookup.get(name)
        if not driver_data or name in active_names or name in used_drivers:
            continue
        if driver_data.get("is_player") or is_protected_driver_owner(name):
            continue
        if driver_data.get("age", 30) < 28 and driver_data.get("skill", 65) >= 78:
            continue
        candidates.append(("free_agent", driver_data, score_part_time_open_candidate(driver_data, team_data, seat)))

    for prospect in prospects:
        if prospect.get("name") in used_drivers:
            continue
        if prospect.get("skill", 65) < 74:
            continue
        if prospect_has_real_affiliated_team(prospect) and not prospect_team_matches(prospect, team_data):
            continue
        candidates.append(("prospect", prospect, score_part_time_open_candidate(prospect, team_data, seat) - 6))

    if candidates:
        candidates.sort(key=lambda item: item[2], reverse=True)
        source, new_driver, _ = candidates[0]
        if source == "prospect":
            prospects[:] = [p for p in prospects if p.get("name") != new_driver.get("name")]
            new_driver["former_prospect"] = True
            if not any(d.get("name") == new_driver.get("name") for d in drivers):
                drivers.append(new_driver)
        else:
            free_agents[:] = [name for name in free_agents if name != new_driver.get("name")]
    else:
        new_driver = generate_prospects()
        base_name = new_driver.get("name", "Generated Driver")
        existing_names = {driver.get("name") for driver in drivers} | used_drivers
        counter = 1
        while new_driver.get("name") in existing_names:
            counter += 1
            new_driver["name"] = f"{base_name} {counter}"
        drivers.append(new_driver)

    new_driver["contract_years"] = 1
    seat["driver"] = new_driver.get("name")
    ensure_driver_records(new_driver.get("name"))
    used_drivers.add(new_driver.get("name"))
    record_offseason_event(
        "signing",
        f"{team_data.get('name')} signs {new_driver.get('name')} to drive part-time in the open #{seat.get('number')} car.",
        driver=new_driver.get("name"),
        team=team_data.get("name"),
        number=str(seat.get("number")),
        event_type="part_time_open_signing",
    )
    return new_driver.get("name")


def ensure_part_time_open_cars_have_drivers():
    """Scheduled part-time open programs should have a signed driver.

    They should not wait until race-day entry generation to invent a driver, and
    they should not sit blank across long saves.
    """
    used_drivers = set(get_active_driver_names())
    signed = []
    for team_data in teams:
        if team_data.get("closed"):
            continue
        for seat in team_data.get("seats", []):
            if not is_open_seat(seat) or seat.get("open_full_time", False):
                continue
            if not (seat.get("planned_part_time_open") or seat.get("single_car_open_team") or seat.get("charter_market_open")):
                continue
            if seat.get("driver"):
                used_drivers.add(seat.get("driver"))
                continue
            driver_name = sign_driver_to_part_time_open_seat(team_data, seat, used_drivers)
            if driver_name:
                signed.append((team_data.get("name"), str(seat.get("number")), driver_name))
    return signed


def update_seat_prestige_from_completed_season():
    """Let individual seat prestige rise/fall based on performance.

    Earlier versions only changed prestige when charters were bought/sold, so the
    #48 or #21 could remain frozen for decades. This keeps changes gradual while
    making long-save seat quality respond to wins, standings, and starts.
    """
    if not season_stats:
        return 0

    standings_order = sort_standings_items([(driver, points) for driver, points in standings.items()])
    rank_by_driver = {driver: index for index, (driver, points) in enumerate(standings_order, start=1)}
    changed = 0

    for team_data in teams:
        team_rating = team_data.get("car_rating", 75)
        for seat in team_data.get("seats", []):
            if is_inactive_seat(seat):
                continue
            driver_name = seat.get("driver", "")
            stats = season_stats.get(driver_name, {})
            starts = stats.get("starts", 0)
            if not driver_name or starts <= 0:
                continue

            old_prestige = int(seat.get("prestige", team_rating))
            rank = rank_by_driver.get(driver_name, 99)
            wins = stats.get("wins", 0)
            top5 = stats.get("top5", 0)
            top10 = stats.get("top10", 0)
            avg_finish = get_avg_finish_from_stats(stats) if 'get_avg_finish_from_stats' in globals() else None

            delta = 0
            if wins >= 3 or rank <= 5:
                delta += 3
            elif wins >= 1 or rank <= 12:
                delta += 2
            elif rank <= 20 or top10 >= max(8, starts // 4):
                delta += 1

            if rank >= 31 and starts >= 20:
                delta -= 2
            elif rank >= 25 and starts >= 20:
                delta -= 1
            if avg_finish and avg_finish >= 25 and starts >= 20:
                delta -= 1
            if top5 == 0 and top10 <= 1 and starts >= 25:
                delta -= 1

            if is_open_seat(seat) and not seat.get("open_full_time", False):
                # Part-time prestige should move, but not swing wildly from a
                # handful of starts.
                if starts < 8:
                    delta = max(-1, min(1, delta))
                else:
                    delta = max(-2, min(2, delta))

            if delta == 0:
                continue

            if is_chartered_seat(seat):
                low, high = 50, 99
            elif seat.get("open_full_time", False):
                low, high = 45, max(50, team_rating - 2)
            else:
                low, high = 40, max(45, team_rating - OPEN_SEAT_CAR_RATING_PENALTY + 4)

            new_prestige = max(low, min(high, old_prestige + delta))
            if new_prestige != old_prestige:
                seat["prestige"] = new_prestige
                changed += 1

    return changed


def had_strong_recent_season(driver_name):
    """Return True when a driver just won or made the Chase.

    These drivers should be much less likely to retire immediately after a
    successful season, but they can still retire at very advanced ages.
    """
    if not driver_name:
        return False
    recent_stats = season_stats.get(driver_name, {})
    if recent_stats.get("wins", 0) > 0:
        return True
    if driver_name in chase_field:
        return True
    return False


def get_retirement_chance(driver):
    """Calculate retirement odds with success-based protection.

    Race winners and Chase drivers are heavily protected from sudden retirement
    the very next offseason. Ages 48+ still carry meaningful retirement risk so
    legends do not race forever.
    """
    # Denny Hamlin has a scripted retirement after the 2027 season.
    # Do not allow random retirement to remove him before that planned move.
    if driver.get("name") == "Denny Hamlin" and current_year in (2026, 2027):
        return 0
    age = driver.get("age", 0)
    chance = 0
    if age >= 50:
        chance = 72
    elif age >= 48:
        chance = 60
    elif age >= 46:
        chance = 35
    elif age >= 42:
        chance = 15
    elif age >= 38:
        chance = 5

    if had_strong_recent_season(driver.get("name")):
        if age >= 50:
            chance = min(chance, 35)
        elif age >= 48:
            chance = min(chance, 20)
        elif age >= 46:
            chance = min(chance, 10)
        elif age >= 42:
            chance = min(chance, 4)
        else:
            chance = min(chance, 1)

    return max(0, min(95, chance))


def get_age_skill_change(driver):
    """Age/development curve for offseason skill movement."""
    age = driver.get("age", 0)
    wins = season_stats.get(driver.get("name", ""), {}).get("wins", 0)

    if age <= 30:
        improvement = random.randint(-2, 4)
        if wins >= 1:
            improvement += 1
        if wins >= 3:
            improvement += wins - 2
        return improvement
    if age <= 38:
        return random.randint(-2, 2)
    if age <= 41:
        return -random.randint(1, 5)
    if age <= 44:
        return -random.randint(2, 7)
    if age <= 47:
        return -random.randint(3, 9)
    return -random.randint(4, 11)


def get_age_category_change(driver):
    """Older drivers lose track-type sharpness faster after 42."""
    age = driver.get("age", 0)
    if age <= 38:
        return random.randint(-1, 2)
    if age <= 41:
        return random.randint(-2, 1)
    if age <= 44:
        return random.randint(-3, 0)
    if age <= 47:
        return random.randint(-4, 0)
    return random.randint(-5, -1)


def get_race_number_for_track(track):
    for index, race in enumerate(schedule, start=1):
        if race is track:
            return index
    race_name = get_race_display_name(track) if 'get_race_display_name' in globals() else track.get("race_name", track.get("name", "Unknown"))
    for index, race in enumerate(schedule, start=1):
        compare_name = get_race_display_name(race) if 'get_race_display_name' in globals() else race.get("race_name", race.get("name", "Unknown"))
        if compare_name == race_name:
            return index
    return None


def record_flip_incidents_for_session(session):
    race_number = get_race_number_for_track(session.get("track", {}))
    race_name = get_race_display_name(session.get("track", {})) if 'get_race_display_name' in globals() else session.get("track", {}).get("race_name", session.get("track", {}).get("name", "Unknown"))
    track_name = session.get("track", {}).get("name", "Unknown")

    for incident in session.get("incidents", []):
        if incident.get("type") != "Flip" or incident.get("recorded"):
            continue
        flip_database.append({
            "year": current_year,
            "race_number": race_number if race_number is not None else "?",
            "race_name": race_name,
            "track": track_name,
            "driver": incident.get("driver", "Unknown"),
            "rolls": incident.get("rolls", 0),
            "note": incident.get("text", "")
        })
        incident["recorded"] = True


def record_photo_finish_for_session(session, margin):
    """Store photo finishes for the History menu, sorted later by closest margin."""
    results = session.get("race_results", [])
    if len(results) < 2:
        return

    race_number = get_race_number_for_track(session.get("track", {}))
    race_name = get_race_display_name(session.get("track", {})) if 'get_race_display_name' in globals() else session.get("track", {}).get("race_name", session.get("track", {}).get("name", "Unknown"))
    track_name = session.get("track", {}).get("name", "Unknown")
    winner = results[0]
    runner_up = results[1]

    photo_finish_database.append({
        "year": current_year,
        "race_number": race_number if race_number is not None else "?",
        "race_name": race_name,
        "track": track_name,
        "winner": winner.get("driver", "Unknown"),
        "runner_up": runner_up.get("driver", "Unknown"),
        "margin": margin,
        "note": session.get("photo_finish_note", "")
    })


def get_top_stat_driver(stat_name):
    best_driver = None
    best_value = -1
    for driver_name, stats in season_stats.items():
        value = stats.get(stat_name, 0)
        if value > best_value:
            best_driver = driver_name
            best_value = value
    return best_driver, best_value


def choose_development_series_champions():
    eligible = [p for p in prospects if p.get("skill", 0) >= 70]
    if not eligible:
        return "N/A", "N/A"

    oreilly_pool = sorted(eligible, key=lambda p: (p.get("skill", 0), -p.get("age", 99)), reverse=True)[:8]
    oreilly_champion = random.choice(oreilly_pool)["name"] if oreilly_pool else "N/A"

    truck_eligible = [p for p in eligible if p.get("age", 99) <= 22 and p.get("name") != oreilly_champion]
    if not truck_eligible:
        truck_eligible = [p for p in eligible if p.get("name") != oreilly_champion]
    truck_pool = sorted(truck_eligible, key=lambda p: (p.get("skill", 0), -p.get("age", 99)), reverse=True)[:8]
    truck_champion = random.choice(truck_pool)["name"] if truck_pool else "N/A"

    return oreilly_champion, truck_champion


def build_season_recap(year):
    standings_list = standings_history.get(year, [])
    races = race_winner_history.get(year, [])

    champion_entry = standings_list[0] if standings_list else None
    champion = champion_entry["driver"] if champion_entry else "No Champion"
    champion_team = champion_entry.get("team", "Unknown") if champion_entry else "Unknown"
    champion_points = champion_entry.get("points", 0) if champion_entry else 0

    most_wins_entry = max(standings_list, key=lambda e: e.get("wins", 0), default=None)
    most_top5_entry = max(standings_list, key=lambda e: e.get("top5", 0), default=None)
    most_top10_entry = max(standings_list, key=lambda e: e.get("top10", 0), default=None)

    race_wins = {}
    poles = {}
    for race in races:
        if not race:
            continue
        winner = race.get("winner")
        pole = race.get("pole")
        if winner and winner != "N/A":
            race_wins[winner] = race_wins.get(winner, 0) + 1
        if pole and pole != "N/A":
            poles[pole] = poles.get(pole, 0) + 1

    most_poles_driver = max(poles, key=poles.get) if poles else "N/A"
    most_poles_count = poles.get(most_poles_driver, 0) if poles else 0

    top_three = standings_list[:3]
    completed_races = sum(1 for race in races if race)
    chase_drivers = [entry["driver"] for entry in standings_list if entry.get("made_chase")]
    oreilly_champion, truck_champion = choose_development_series_champions()
    rookie_entries = [entry for entry in standings_list if is_rookie_driver(entry.get("driver", ""), year)]
    rookie_of_year_entry = rookie_entries[0] if rookie_entries else None

    recap = {
        "year": year,
        "champion": champion,
        "champion_team": champion_team,
        "champion_points": champion_points,
        "most_wins_driver": most_wins_entry["driver"] if most_wins_entry else "N/A",
        "most_wins": most_wins_entry.get("wins", 0) if most_wins_entry else 0,
        "most_top5_driver": most_top5_entry["driver"] if most_top5_entry else "N/A",
        "most_top5": most_top5_entry.get("top5", 0) if most_top5_entry else 0,
        "most_top10_driver": most_top10_entry["driver"] if most_top10_entry else "N/A",
        "most_top10": most_top10_entry.get("top10", 0) if most_top10_entry else 0,
        "most_poles_driver": most_poles_driver,
        "most_poles": most_poles_count,
        "completed_races": completed_races,
        "top_three": top_three,
        "chase_drivers": chase_drivers,
        "oreilly_series_champion": oreilly_champion,
        "truck_series_champion": truck_champion,
        "rookie_of_year": rookie_of_year_entry.get("driver") if rookie_of_year_entry else "N/A",
        "rookie_of_year_points": rookie_of_year_entry.get("points", 0) if rookie_of_year_entry else 0,
        "schedule_changes": schedule_change_history.get(year, []),
    }
    return recap


def print_season_recap(year):
    recap = season_recap_history.get(year)
    if not recap:
        print(f"\nNo season recap found for {year}.")
        return

    print(f"\n=== {year} SEASON RECAP ===")
    print(f"- Champion: {format_driver_with_number(recap['champion'])} ({recap['champion_team']}) - {recap['champion_points']} points")
    print(f"- Most wins: {format_driver_with_number(recap['most_wins_driver'])} with {recap['most_wins']} wins")
    print(f"- Most poles: {format_driver_with_number(recap['most_poles_driver'])} with {recap['most_poles']} poles")
    print(f"- Most top 5s: {format_driver_with_number(recap['most_top5_driver'])} with {recap['most_top5']}")
    print(f"- Most top 10s: {format_driver_with_number(recap['most_top10_driver'])} with {recap['most_top10']}")
    if recap.get('rookie_of_year') and recap.get('rookie_of_year') != 'N/A':
        print(f"- Rookie of the Year: {format_driver_name(recap.get('rookie_of_year'))} - {recap.get('rookie_of_year_points', 0)} points")
    print(f"- National Series Champion: {recap.get('oreilly_series_champion', 'N/A')}")
    print(f"- Truck Series Champion: {recap.get('truck_series_champion', 'N/A')}")
    print()
    print("- Schedule changes for next season:")
    for change in recap.get("schedule_changes", []):
        print(f"  • {change}")
    manufacturer_changes = manufacturer_change_history.get(year, [])
    if manufacturer_changes:
        print("- Manufacturer / competition changes:")
        for change in manufacturer_changes:
            print(f"  • {change}")
    if recap.get('chase_drivers'):
        print(f"\n- Chase field: {', '.join(format_driver_with_number(driver) for driver in recap['chase_drivers'])}")
    print()
    if recap.get('top_three'):
        podium = []
        for entry in recap['top_three']:
            podium.append(f"{entry['position']}. {format_driver_with_number(entry['driver'])} ({entry['points']} pts)")
        print(f"- Final top 3: {'; '.join(podium)}\n\n")


def format_manufacturer_news_item(text):
    """Make manufacturer/ownership notes easier to scan in offseason recaps."""
    clean_text = str(text).strip()
    if not clean_text:
        return []

    # Older saves/events may have one giant sentence such as:
    # "Chevrolet leaves NASCAR after 2028; Hendrick switches from Chevrolet to Ford; ..."
    # Split that into a headline plus indented team-switch bullets.
    if " leaves NASCAR after " in clean_text and ";" in clean_text:
        parts = [part.strip().strip(".") for part in clean_text.split(";") if part.strip()]
        if not parts:
            return []

        formatted = [f"  • {parts[0]}"]
        for part in parts[1:]:
            # Shorten "switches from Chevrolet to Ford" to "switches to Ford"
            match = re.search(r"^(.*?) switches from .*? to (.*?)$", part)
            if match:
                formatted.append(f"      • {match.group(1)} switches to {match.group(2)}")
            else:
                formatted.append(f"      • {part}")
        return formatted

    match = re.search(r"^(.*?) switches from .*? to (.*?)\.?$", clean_text)
    if match:
        return [f"  • {match.group(1)} switches to {match.group(2)}"]

    return [f"  • {clean_text}"]


def print_silly_season_events(events, title):
    print(title)
    if not events:
        print("- No major silly season moves were recorded.")
        return

    manufacturer_news = []
    retirements = []
    free_agents_list = []
    major_signings = []
    promotions = []
    minor_signings = []
    charter_news = []
    competition_news = []
    schedule_news = []
    contract_extensions = []
    other_news = []

    for event in events:
        category = event.get("category", "other")
        text = event.get("text", "")
        if not text:
            continue

        lower_text = text.lower()

        if category == "manufacturer":
            manufacturer_news.append(text)
        elif category in ("retirement", "prospect_retirement"):
            retirements.append(text)
        elif category == "free_agent":
            free_agents_list.append(text)
        elif category in ("signing", "move"):
            if "promotes prospect" in lower_text or " loans " in lower_text:
                promotions.append(text)
            elif "part-time" in lower_text:
                minor_signings.append(text)
            else:
                major_signings.append(text)
        elif category == "charter":
            charter_news.append(text)
        elif category in ("championship", "competition"):
            competition_news.append(text)
        elif category == "schedule":
            schedule_news.append(text)
        elif category == "extension":
            contract_extensions.append(text)
        else:
            other_news.append(text)

    printed_any = False

    def print_section(label, items):
        nonlocal printed_any
        if not items:
            return
        print(f"\n--- {label} ---")
        for item in items:
            if item:
                print(f"  • {item}")
                printed_any = True

    # Put the biggest NASCAR-business news first, then sort driver movement by
    # importance so the recap reads more like an offseason news article.
    if manufacturer_news:
        print("\n--- Manufacturer / Ownership News ---")
        for item in manufacturer_news:
            for line in format_manufacturer_news_item(item):
                print(line)
                printed_any = True
                
    print_section("Charter Market", charter_news)
    print_section("Championship / Competition Notes", competition_news)
    print_section("Schedule Changes", schedule_news)
    print_section("Retirements", retirements)
    print_section("Free Agents", free_agents_list)
    print_section("Major Signings", major_signings)
    print_section("Driver Promotions", promotions)
    print_section("Minor Signings", minor_signings)
    print_section("Other Offseason Notes", other_news)
    print_section("Contract Extensions", contract_extensions)

    if not printed_any:
        print("- No major silly season moves were recorded.")

def print_silly_season_recap(year):
    events = silly_season_history.get(year, [])
    print_silly_season_events(events, f"\n=== {year} OFFSEASON MOVES ===")

def graduate_prospects_to_free_agents_age_25():
    """Move older unsigned prospects into the free-agent market at age 25+.

    25 is the same cutoff should_return_driver_to_prospects() already
    enforces (a driver who loses a Cup ride can only return to the
    prospect pool if under 25) -- this was previously `> 25`, which kept
    exactly-25-year-olds (and, combined with this function only running
    once per offseason, any older driver present before the first
    offseason ever ran) classified as prospects indefinitely.
    """
    graduated = []
    driver_names = {driver.get("name") for driver in drivers}

    for prospect in list(prospects):
        if prospect.get("age", 0) >= 25:
            prospects.remove(prospect)
            prospect["contract_years"] = 0
            prospect["former_prospect"] = True
            if prospect.get("name") not in driver_names:
                drivers.append(prospect)
                driver_names.add(prospect.get("name"))
                ensure_driver_records(prospect.get("name"))
            if prospect.get("name") not in free_agents:
                free_agents.append(prospect.get("name"))
            graduated.append(prospect)

    return graduated


def retire_unsigned_prospects_age_30():
    """Legacy safety net for old saves with age-30 prospects still in the prospect pool."""
    retired_prospects = []
    for prospect in list(prospects):
        if prospect.get("age", 0) >= 30:
            prospects.remove(prospect)
            retired_prospects.append(prospect)
            record_offseason_event(
                "prospect_retirement",
                f"{prospect.get('name', 'Unknown Prospect')} has retired after going unsigned."
            )
    return retired_prospects


def get_top_free_agent_names(limit=8):
    """Return the highest-value free agents who should remain in the market longer."""
    driver_lookup = {driver.get("name"): driver for driver in drivers}
    ranked = sorted(
        [driver_lookup[name] for name in dict.fromkeys(free_agents) if name in driver_lookup],
        key=lambda driver: (
            driver.get("skill", 70),
            driver.get("consistency", 70),
            -driver.get("age", 99)
        ),
        reverse=True
    )
    return {driver.get("name") for driver in ranked[:limit]}


def retire_driver_from_free_agent_market(driver, announce_if_notable=True):
    """Remove an unsigned driver from the active market and preserve their history."""
    driver_name = driver.get("name")
    if not driver_name:
        return

    if driver_name in free_agents:
        free_agents.remove(driver_name)
    free_agent_unsigned_years.pop(driver_name, None)
    remove_driver_from_all_teams(driver_name)

    stats_snapshot = career_stats.get(driver_name, {}).copy()
    add_retired_driver_record(driver, "Unsigned retirement")

    if driver in drivers:
        drivers.remove(driver)
    standings.pop(driver_name, None)
    season_stats.pop(driver_name, None)
    career_stats.pop(driver_name, None)

    if announce_if_notable and stats_snapshot.get("wins", 0) > 0:
        record_offseason_event("retirement", f"{driver_name} has retired after going unsigned.")


def retire_old_unsigned_free_agents():
    """Cull older free agents who are not top market options or have gone unsigned for years.

    Rule:
    - Driver must be over 30.
    - Then retire if they are not one of the top free agents OR have been unsigned
      for multiple years.
    - Only former Cup winners are announced in the offseason recap.
    """
    driver_lookup = {driver.get("name"): driver for driver in drivers}
    active_roster_names = {
        seat.get("driver")
        for team_data in teams
        for seat in team_data.get("seats", [])
        if seat.get("driver")
    }

    # Keep the counter only for real, currently unsigned free agents.
    valid_free_agents = [
        name for name in dict.fromkeys(free_agents)
        if name in driver_lookup and name not in active_roster_names
    ]
    free_agents[:] = valid_free_agents

    for name in list(free_agent_unsigned_years.keys()):
        if name not in free_agents:
            free_agent_unsigned_years.pop(name, None)

    for name in free_agents:
        free_agent_unsigned_years[name] = free_agent_unsigned_years.get(name, 0) + 1

    top_free_agents = get_top_free_agent_names(limit=8)
    retired = []
    for name in list(free_agents):
        driver = driver_lookup.get(name)
        if not driver or driver.get("is_player"):
            continue
        if driver.get("age", 0) <= 30:
            continue

        unsigned_years = free_agent_unsigned_years.get(name, 0)
        is_top_free_agent = name in top_free_agents
        if (not is_top_free_agent) or unsigned_years >= 3:
            retired.append(driver)

    for driver in retired:
        retire_driver_from_free_agent_market(driver, announce_if_notable=True)

    return retired


def advance_to_next_year():
		global current_year
		current_year += 1
		
def save_completed_season_history():
		global standings_history, race_winner_history, driver_yearly_stats
		# A driver who started races this season belongs in that season's
		# permanent history even if they're no longer on an active roster by
		# the time this runs (e.g. a career-ending injury mid-season, or any
		# other reason they left the roster) -- they genuinely raced and
		# earned those points/stats. Previously also required
		# `driver in get_active_driver_names()`, which incorrectly excluded
		# exactly this case from standings_history AND driver_yearly_stats
		# (both built in this same loop), silently erasing their entire
		# season from history.
		final_standings = sort_standings_items(
		[(driver, points) for driver, points in standings.items() if season_stats.get(driver, {}).get("starts", 0) > 0]
		)
		standings_history[current_year] = []
		for position, (driver, points) in enumerate(final_standings, start=1):
				stats = season_stats.get(driver, {
					"wins": 0,
					"top5": 0,
					"top10": 0,
					"starts": 0,
                    "laps_led": 0,
                    "finish_total": 0
				})
				team_name = get_driver_team_name(driver)
				car_number = get_driver_number(driver)
				regular_entry = next((entry for entry in regular_season_standings if entry.get("driver") == driver), None)
				standings_history[current_year].append({
					"position": position,
					"driver": driver,
					"number": car_number,
					"team": team_name,
					"points": points,
					"wins": stats["wins"],
					"top5": stats["top5"],
					"top10": stats["top10"],
					"starts": stats["starts"],
                    "laps_led": stats.get("laps_led", 0),
                    "dnqs": stats.get("dnqs", 0),
                    "finish_total": stats.get("finish_total", 0),
                    "avg_finish": get_avg_finish_from_stats(stats),
                    "rookie": is_rookie_driver(driver, current_year),
					"made_chase": driver in chase_field,
					"regular_season_position": regular_entry.get("position") if regular_entry else None,
					"regular_season_points": regular_entry.get("points") if regular_entry else None
				})
				#ADD STATS TO EACH DRIVER's YEAR-BY-YEAR HISTORY
				if driver not in driver_yearly_stats:
						driver_yearly_stats[driver] = {}
				driver_yearly_stats[driver][current_year] = {
					"team": team_name,
					"number": car_number,
					"points": points,
					"wins": stats["wins"],
					"top5": stats["top5"],
					"top10": stats["top10"],
					"starts": stats["starts"],
                    "laps_led": stats.get("laps_led", 0),
                    "dnqs": stats.get("dnqs", 0),
                    "finish_total": stats.get("finish_total", 0),
                    "avg_finish": get_avg_finish_from_stats(stats),
                    "rookie": is_rookie_driver(driver, current_year),
					"standings_position": position,
					"made_chase": driver in chase_field,
					"regular_season_position": regular_entry.get("position") if regular_entry else None,
					"regular_season_points": regular_entry.get("points") if regular_entry else None
				}
		race_winner_history[current_year] = [
			race.copy() if race else None
			for race in race_history
			]
						
		record_team_history_from_completed_season(current_year)
		update_seat_prestige_from_completed_season()
		apply_offseason_schedule_changes(current_year)
		season_recap_history[current_year] = build_season_recap(current_year)

def reset_race_history():
		global race_history
		race_history = [None] * len(schedule)
		

def reset_chase_state():
    global chase_active, chase_field, regular_season_standings, chase_eliminated_drivers
    chase_active = False
    chase_field = []
    regular_season_standings = []
    chase_eliminated_drivers = set()


def get_chase_eligible_driver_names():
    # The real 2026 format takes the top 16 in regular-season points.
    # In-game, part-time/open cars can score points, so this keeps the Chase
    # focused on full-time chartered drivers.
    if 'get_full_time_driver_names' in globals():
        names = get_full_time_driver_names()
        if names:
            return names
    return get_active_driver_names()


def apply_chase_reset():
    global chase_active, chase_field, regular_season_standings
    if chase_active:
        return

    eligible_names = get_chase_eligible_driver_names()
    sorted_regular = sort_standings_items(
        [(driver, points) for driver, points in standings.items() if driver in eligible_names]
    )

    regular_season_standings = []
    for position, (driver, points) in enumerate(sorted_regular, start=1):
        regular_season_standings.append({
            "position": position,
            "driver": driver,
            "points": points,
            "team": get_driver_team_name(driver),
            "number": get_driver_number(driver)
        })

    chase_field = [driver for driver, points in sorted_regular[:CHASE_FIELD_SIZE]]
    for seed, driver in enumerate(chase_field, start=1):
        standings[driver] = CHASE_SEED_POINTS[seed - 1]

    chase_active = True

    print("\n=== THE CHASE FIELD IS SET ===")
    print("The top 16 drivers in regular-season points have qualified for the 10-race Chase.\n")
    for seed, driver in enumerate(chase_field, start=1):
        regular_entry = regular_season_standings[seed - 1]
        print(f"{seed}. #{regular_entry['number']} {driver} - {CHASE_SEED_POINTS[seed - 1]} pts")


def get_chase_label(driver):
    if not chase_active:
        return ""
    if driver in chase_field:
        return " | CHASE"
    return ""

#DRIVER DATABASE
drivers = [{'name': 'Kyle Larson',
  'age': 33,
  'skill': 97,
  'consistency': 75,
  'aggression': 92,
  'intermediate': 99,
  'short_track': 97,
  'superspeedway': 81,
  'road_course': 94,
  'manufacturer': 'Chevrolet'},
 {'name': 'Denny Hamlin',
  'age': 46,
  'skill': 96,
  'consistency': 94,
  'aggression': 85,
  'intermediate': 95,
  'short_track': 97,
  'superspeedway': 91,
  'road_course': 88,
  'manufacturer': 'Toyota'},
 {'name': 'Ryan Blaney',
  'age': 32,
  'skill': 94,
  'consistency': 90,
  'aggression': 82,
  'intermediate': 92,
  'short_track': 86,
  'superspeedway': 99,
  'road_course': 84,
  'manufacturer': 'Ford'},
 {'name': 'Christopher Bell',
  'age': 31,
  'skill': 95,
  'consistency': 88,
  'aggression': 88,
  'intermediate': 93,
  'short_track': 99,
  'superspeedway': 79,
  'road_course': 90,
  'manufacturer': 'Toyota'},
 {'name': 'Tyler Reddick',
  'age': 30,
  'skill': 95,
  'consistency': 87,
  'aggression': 94,
  'intermediate': 96,
  'short_track': 90,
  'superspeedway': 82,
  'road_course': 97,
  'manufacturer': 'Toyota'},
 {'name': 'William Byron',
  'age': 28,
  'skill': 94,
  'consistency': 91,
  'aggression': 80,
  'intermediate': 96,
  'short_track': 88,
  'superspeedway': 89,
  'road_course': 87,
  'manufacturer': 'Chevrolet'},
 {'name': 'Chase Elliott',
  'age': 30,
  'skill': 93,
  'consistency': 92,
  'aggression': 75,
  'intermediate': 91,
  'short_track': 87,
  'superspeedway': 85,
  'road_course': 99,
  'manufacturer': 'Chevrolet'},
 {'name': 'Joey Logano',
  'age': 36,
  'skill': 94,
  'consistency': 85,
  'aggression': 95,
  'intermediate': 89,
  'short_track': 90,
  'superspeedway': 98,
  'road_course': 80,
  'manufacturer': 'Ford'},
 {'name': 'Ross Chastain',
  'age': 33,
  'skill': 95,
  'consistency': 84,
  'aggression': 99,
  'intermediate': 90,
  'short_track': 84,
  'superspeedway': 93,
  'road_course': 87,
  'manufacturer': 'Chevrolet'},
 {'name': 'Brad Keselowski',
  'age': 41,
  'skill': 90,
  'consistency': 91,
  'aggression': 72,
  'intermediate': 88,
  'short_track': 87,
  'superspeedway': 97,
  'road_course': 81,
  'manufacturer': 'Ford'},
 {'name': 'Chris Buescher',
  'age': 33,
  'skill': 89,
  'consistency': 93,
  'aggression': 70,
  'intermediate': 90,
  'short_track': 91,
  'superspeedway': 84,
  'road_course': 92,
  'manufacturer': 'Ford'},
 {'name': 'Bubba Wallace',
  'age': 32,
  'skill': 91,
  'consistency': 81,
  'aggression': 90,
  'intermediate': 86,
  'short_track': 88,
  'superspeedway': 95,
  'road_course': 74,
  'manufacturer': 'Toyota'},
 {'name': 'Chase Briscoe',
  'age': 31,
  'skill': 93,
  'consistency': 83,
  'aggression': 90,
  'intermediate': 84,
  'short_track': 92,
  'superspeedway': 78,
  'road_course': 91,
  'manufacturer': 'Toyota'},
 {'name': 'Alex Bowman',
  'age': 32,
  'skill': 86,
  'consistency': 82,
  'aggression': 74,
  'intermediate': 88,
  'short_track': 80,
  'superspeedway': 83,
  'road_course': 79,
  'manufacturer': 'Chevrolet'},
 {'name': 'Ty Gibbs',
  'age': 23,
  'skill': 89,
  'consistency': 76,
  'aggression': 92,
  'intermediate': 88,
  'short_track': 94,
  'superspeedway': 76,
  'road_course': 86,
  'manufacturer': 'Toyota'},
 {'name': 'Daniel Suarez',
  'age': 34,
  'skill': 84,
  'consistency': 78,
  'aggression': 84,
  'intermediate': 82,
  'short_track': 76,
  'superspeedway': 83,
  'road_course': 89,
  'manufacturer': 'Chevrolet'},
 {'name': 'Austin Cindric',
  'age': 27,
  'skill': 85,
  'consistency': 80,
  'aggression': 79,
  'intermediate': 78,
  'short_track': 73,
  'superspeedway': 92,
  'road_course': 86,
  'manufacturer': 'Ford'},
 {'name': 'Austin Hill',
  'age': 31,
  'skill': 77,
  'consistency': 86,
  'aggression': 83,
  'intermediate': 86,
  'short_track': 82,
  'superspeedway': 97,
  'road_course': 76,
  'manufacturer': 'Chevrolet',
  'contract_years': 1},
 {'name': 'Connor Zilisch',
  'age': 19,
  'skill': 93,
  'consistency': 76,
  'aggression': 84,
  'intermediate': 91,
  'short_track': 92,
  'superspeedway': 72,
  'road_course': 110,
  'manufacturer': 'Chevrolet'},
 {'name': 'Noah Gragson',
  'age': 27,
  'skill': 82,
  'consistency': 70,
  'aggression': 96,
  'intermediate': 77,
  'short_track': 84,
  'superspeedway': 83,
  'road_course': 71,
  'manufacturer': 'Ford'},
 {'name': 'Carson Hocevar',
  'age': 22,
  'skill': 93,
  'consistency': 73,
  'aggression': 98,
  'intermediate': 92,
  'short_track': 91,
  'superspeedway': 94,
  'road_course': 74,
  'manufacturer': 'Chevrolet'},
 {'name': 'Josh Berry',
  'age': 35,
  'skill': 76,
  'consistency': 71,
  'aggression': 76,
  'intermediate': 78,
  'short_track': 86,
  'superspeedway': 85,
  'road_course': 77,
  'manufacturer': 'Ford'},
 {'name': 'Ricky Stenhouse Jr.',
  'age': 38,
  'skill': 85,
  'consistency': 69,
  'aggression': 97,
  'intermediate': 72,
  'short_track': 89,
  'superspeedway': 96,
  'road_course': 65,
  'manufacturer': 'Chevrolet'},
 {'name': 'Austin Dillon',
  'age': 35,
  'skill': 79,
  'consistency': 75,
  'aggression': 80,
  'intermediate': 80,
  'short_track': 83,
  'superspeedway': 92,
  'road_course': 76,
  'manufacturer': 'Chevrolet'},
 {'name': 'Todd Gilliland',
  'age': 25,
  'skill': 80,
  'consistency': 76,
  'aggression': 73,
  'intermediate': 78,
  'short_track': 79,
  'superspeedway': 83,
  'road_course': 78,
  'manufacturer': 'Ford'},
 {'name': 'Zane Smith',
  'age': 26,
  'skill': 81,
  'consistency': 72,
  'aggression': 88,
  'intermediate': 82,
  'short_track': 84,
  'superspeedway': 78,
  'road_course': 79,
  'manufacturer': 'Ford'},
 {'name': 'John Hunter Nemechek',
  'age': 28,
  'skill': 82,
  'consistency': 74,
  'aggression': 87,
  'intermediate': 75,
  'short_track': 85,
  'superspeedway': 87,
  'road_course': 77,
  'manufacturer': 'Toyota'},
 {'name': 'Erik Jones',
  'age': 29,
  'skill': 84,
  'consistency': 83,
  'aggression': 78,
  'intermediate': 84,
  'short_track': 81,
  'superspeedway': 79,
  'road_course': 81,
  'manufacturer': 'Toyota'},
 {'name': 'Cole Custer',
  'age': 28,
  'skill': 79,
  'consistency': 77,
  'aggression': 72,
  'intermediate': 78,
  'short_track': 83,
  'superspeedway': 83,
  'road_course': 74,
  'manufacturer': 'Chevrolet'},
 {'name': 'Ryan Preece',
  'age': 35,
  'skill': 87,
  'consistency': 79,
  'aggression': 86,
  'intermediate': 82,
  'short_track': 96,
  'superspeedway': 81,
  'road_course': 79,
  'manufacturer': 'Ford'},
 {'name': 'A.J. Allmendinger',
  'age': 44,
  'skill': 86,
  'consistency': 80,
  'aggression': 74,
  'intermediate': 73,
  'short_track': 85,
  'superspeedway': 77,
  'road_course': 115,
  'manufacturer': 'Chevrolet'},
 {'name': 'Ty Dillon',
  'age': 33,
  'skill': 72,
  'consistency': 73,
  'aggression': 65,
  'intermediate': 75,
  'short_track': 76,
  'superspeedway': 89,
  'road_course': 76,
  'manufacturer': 'Chevrolet'},
 {'name': 'Riley Herbst',
  'age': 26,
  'skill': 74,
  'consistency': 67,
  'aggression': 82,
  'intermediate': 76,
  'short_track': 79,
  'superspeedway': 87,
  'road_course': 80,
  'manufacturer': 'Toyota'},
 {'name': 'Cody Ware',
  'age': 30,
  'skill': 68,
  'consistency': 65,
  'aggression': 71,
  'intermediate': 75,
  'short_track': 76,
  'superspeedway': 90,
  'road_course': 70,
  'manufacturer': 'Chevrolet'},
 {'name': 'Shane van Gisbergen',
  'age': 36,
  'skill': 85,
  'consistency': 79,
  'aggression': 89,
  'intermediate': 80,
  'short_track': 74,
  'superspeedway': 75,
  'road_course': 130,
  'manufacturer': 'Chevrolet'},
 {'name': 'Michael McDowell',
  'age': 41,
  'skill': 83,
  'consistency': 88,
  'aggression': 68,
  'intermediate': 78,
  'short_track': 79,
  'superspeedway': 92,
  'road_course': 95,
  'manufacturer': 'Chevrolet'},
 {'name': 'Chandler Smith',
  'age': 23,
  'skill': 83,
  'consistency': 79,
  'aggression': 90,
  'intermediate': 86,
  'short_track': 88,
  'superspeedway': 80,
  'road_course': 81,
  'manufacturer': 'Ford',
  'contract_years': 1},
 {'name': 'J.J. Yeley',
  'age': 49,
  'skill': 64,
  'consistency': 72,
  'aggression': 58,
  'intermediate': 62,
  'short_track': 66,
  'superspeedway': 69,
  'road_course': 60,
  'manufacturer': 'Chevrolet'},
 {'name': 'Casey Mears',
  'age': 48,
  'skill': 66,
  'consistency': 74,
  'aggression': 55,
  'intermediate': 66,
  'short_track': 63,
  'superspeedway': 73,
  'road_course': 64,
  'manufacturer': 'Chevrolet'},
 {'name': 'Timmy Hill',
  'age': 33,
  'skill': 61,
  'consistency': 70,
  'aggression': 54,
  'intermediate': 60,
  'short_track': 62,
  'superspeedway': 66,
  'road_course': 58,
  'manufacturer': 'Toyota'},
 {'name': 'Corey Heim',
  'age': 23,
  'skill': 88,
  'consistency': 80,
  'aggression': 84,
  'intermediate': 82,
  'short_track': 86,
  'superspeedway': 75,
  'road_course': 87,
  'manufacturer': 'Toyota',
  'contract_years': 1},
 {'name': 'Daniel Dye',
  'age': 22,
  'skill': 68,
  'consistency': 78,
  'aggression': 81,
  'intermediate': 80,
  'short_track': 79,
  'superspeedway': 78,
  'road_course': 75,
  'manufacturer': 'Chevrolet',
  'contract_years': 1},
 {'name': 'Jimmie Johnson',
  'age': 50,
  'skill': 74,
  'consistency': 76,
  'aggression': 62,
  'intermediate': 78,
  'short_track': 75,
  'superspeedway': 72,
  'road_course': 70,
  'manufacturer': 'Toyota'}]
#GIVE EVERY EXISTING DRIVER RANDOM CONTRACT LENGTH
# Most real Cup drivers already have more than 10 previous Cup starts, so they
# should not all show as rookies when a new save begins. Younger/new full-time
# entries can be listed here as 2026 rookie candidates.
INITIAL_ROOKIE_CANDIDATES = {"Connor Zilisch", "Austin Hill"}
for driver in drivers:
	driver["contract_years"] = random.randint(1, 4)
	driver["cup_veteran"] = driver.get("name") not in INITIAL_ROOKIE_CANDIDATES
	
free_agents = []
# Tracks how many completed offseasons each driver has remained unsigned.
# Drivers are counted only while they are actually in the free_agents list.
free_agent_unsigned_years = {}
prospects = [{'name': 'Jesse Love',
  'age': 21,
  'skill': 86,
  'consistency': 72,
  'aggression': 82,
  'intermediate': 84,
  'short_track': 84,
  'superspeedway': 91,
  'road_course': 82,
  'manufacturer': 'Ford',
  'contract_years': 1,
  'team': 'Wood Brothers Racing'},
 {'name': 'Sam Mayer',
  'age': 24,
  'skill': 80,
  'consistency': 77,
  'aggression': 79,
  'intermediate': 81,
  'short_track': 78,
  'superspeedway': 76,
  'road_course': 84,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'HAAS Factory Team'},
 {'name': 'Sheldon Creed',
  'age': 28,
  'skill': 72,
  'consistency': 81,
  'aggression': 88,
  'intermediate': 87,
  'short_track': 86,
  'superspeedway': 80,
  'road_course': 79,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'HAAS Factory Team'},
 {'name': 'Carson Kvapil',
  'age': 22,
  'skill': 78,
  'consistency': 75,
  'aggression': 86,
  'intermediate': 83,
  'short_track': 89,
  'superspeedway': 76,
  'road_course': 82,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Justin Allgaier',
  'age': 40,
  'skill': 75,
  'consistency': 91,
  'aggression': 79,
  'intermediate': 92,
  'short_track': 89,
  'superspeedway': 74,
  'road_course': 88,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Sammy Smith',
  'age': 22,
  'skill': 75,
  'consistency': 73,
  'aggression': 91,
  'intermediate': 84,
  'short_track': 87,
  'superspeedway': 75,
  'road_course': 80,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Corey Day',
  'age': 20,
  'skill': 83,
  'consistency': 70,
  'aggression': 94,
  'intermediate': 82,
  'short_track': 91,
  'superspeedway': 72,
  'road_course': 76,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'Hendrick Motorsports'},
 {'name': 'William Sawalich',
  'age': 19,
  'skill': 71,
  'consistency': 72,
  'aggression': 84,
  'intermediate': 79,
  'short_track': 78,
  'superspeedway': 71,
  'road_course': 81,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'Joe Gibbs Racing'},
 {'name': 'Brent Crews',
  'age': 17,
  'skill': 82,
  'consistency': 67,
  'aggression': 88,
  'intermediate': 77,
  'short_track': 87,
  'superspeedway': 68,
  'road_course': 80,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'Joe Gibbs Racing'},
 {'name': 'Harrison Burton',
  'age': 25,
  'skill': 75,
  'consistency': 78,
  'aggression': 74,
  'intermediate': 81,
  'short_track': 79,
  'superspeedway': 84,
  'road_course': 77,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'Legacy Motor Club'},
 {'name': 'Nick Sanchez',
  'age': 24,
  'skill': 74,
  'consistency': 78,
  'aggression': 87,
  'intermediate': 84,
  'short_track': 83,
  'superspeedway': 80,
  'road_course': 82,
  'manufacturer': 'Ford',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Dean Thompson',
  'age': 24,
  'skill': 68,
  'consistency': 75,
  'aggression': 83,
  'intermediate': 80,
  'short_track': 82,
  'superspeedway': 76,
  'road_course': 78,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Jeb Burton',
  'age': 33,
  'skill': 66,
  'consistency': 80,
  'aggression': 78,
  'intermediate': 77,
  'short_track': 78,
  'superspeedway': 88,
  'road_course': 73,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Blaine Perkins',
  'age': 25,
  'skill': 63,
  'consistency': 72,
  'aggression': 86,
  'intermediate': 76,
  'short_track': 78,
  'superspeedway': 82,
  'road_course': 72,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Rajah Caruth',
  'age': 23,
  'skill': 79,
  'consistency': 77,
  'aggression': 89,
  'intermediate': 87,
  'short_track': 84,
  'superspeedway': 81,
  'road_course': 79,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'Hendrick Motorsports'},
 {'name': 'Taylor Gray',
  'age': 20,
  'skill': 81,
  'consistency': 74,
  'aggression': 85,
  'intermediate': 82,
  'short_track': 86,
  'superspeedway': 73,
  'road_course': 84,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'Joe Gibbs Racing'},
 {'name': 'Luke Baldwin',
  'age': 19,
  'skill': 62,
  'consistency': 62,
  'aggression': 77,
  'intermediate': 69,
  'short_track': 77,
  'superspeedway': 70,
  'road_course': 72,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Cole Butcher',
  'age': 29,
  'skill': 68,
  'consistency': 82,
  'aggression': 77,
  'intermediate': 80,
  'short_track': 85,
  'superspeedway': 72,
  'road_course': 76,
  'manufacturer': 'Ford',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Toni Breidinger',
  'age': 26,
  'skill': 61,
  'consistency': 70,
  'aggression': 74,
  'intermediate': 72,
  'short_track': 70,
  'superspeedway': 76,
  'road_course': 71,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Kaden Honeycutt',
  'age': 22,
  'skill': 81,
  'consistency': 79,
  'aggression': 88,
  'intermediate': 86,
  'short_track': 85,
  'superspeedway': 80,
  'road_course': 82,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Brenden Queen',
  'age': 28,
  'skill': 73,
  'consistency': 81,
  'aggression': 86,
  'intermediate': 82,
  'short_track': 89,
  'superspeedway': 74,
  'road_course': 75,
  'manufacturer': 'RAM',
  'contract_years': 1,
  'team': 'Kaulig Racing'},
 {'name': 'Jake Garcia',
  'age': 21,
  'skill': 65,
  'consistency': 76,
  'aggression': 76,
  'intermediate': 76,
  'short_track': 74,
  'superspeedway': 71,
  'road_course': 68,
  'manufacturer': 'Ford',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Mini Tyrrell',
  'age': 21,
  'skill': 65,
  'consistency': 67,
  'aggression': 86,
  'intermediate': 70,
  'short_track': 78,
  'superspeedway': 71,
  'road_course': 72,
  'manufacturer': 'RAM',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Tanner Gray',
  'age': 27,
  'skill': 72,
  'consistency': 78,
  'aggression': 80,
  'intermediate': 81,
  'short_track': 80,
  'superspeedway': 76,
  'road_course': 75,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Justin Haley',
  'age': 27,
  'skill': 76,
  'consistency': 81,
  'aggression': 77,
  'intermediate': 80,
  'short_track': 78,
  'superspeedway': 92,
  'road_course': 76,
  'manufacturer': 'RAM',
  'contract_years': 1,
  'team': 'Kaulig Racing'},
 {'name': 'Gio Ruggiero',
  'age': 19,
  'skill': 68,
  'consistency': 74,
  'aggression': 86,
  'intermediate': 82,
  'short_track': 84,
  'superspeedway': 83,
  'road_course': 80,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Tyler Ankrum',
  'age': 25,
  'skill': 64,
  'consistency': 83,
  'aggression': 77,
  'intermediate': 84,
  'short_track': 80,
  'superspeedway': 79,
  'road_course': 76,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Daniel Hemric',
  'age': 35,
  'skill': 75,
  'consistency': 86,
  'aggression': 76,
  'intermediate': 84,
  'short_track': 83,
  'superspeedway': 78,
  'road_course': 79,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Dawson Sutton',
  'age': 19,
  'skill': 64,
  'consistency': 68,
  'aggression': 82,
  'intermediate': 74,
  'short_track': 78,
  'superspeedway': 71,
  'road_course': 73,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Layne Riggs',
  'age': 23,
  'skill': 81,
  'consistency': 78,
  'aggression': 89,
  'intermediate': 86,
  'short_track': 87,
  'superspeedway': 79,
  'road_course': 77,
  'manufacturer': 'Ford',
  'contract_years': 1,
  'team': 'Front Row Motorsports'},
 {'name': 'Andres Perez de Lara',
  'age': 21,
  'skill': 65,
  'consistency': 63,
  'aggression': 79,
  'intermediate': 71,
  'short_track': 68,
  'superspeedway': 68,
  'road_course': 74,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Leland Honeyman',
  'age': 21,
  'skill': 69,
  'consistency': 72,
  'aggression': 80,
  'intermediate': 76,
  'short_track': 77,
  'superspeedway': 75,
  'road_course': 74,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Ty Majeski',
  'age': 31,
  'skill': 75,
  'consistency': 88,
  'aggression': 80,
  'intermediate': 87,
  'short_track': 92,
  'superspeedway': 76,
  'road_course': 77,
  'manufacturer': 'Ford',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Christian Eckes',
  'age': 25,
  'skill': 75,
  'consistency': 75,
  'aggression': 87,
  'intermediate': 88,
  'short_track': 87,
  'superspeedway': 81,
  'road_course': 79,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Ben Rhodes',
  'age': 29,
  'skill': 73,
  'consistency': 87,
  'aggression': 79,
  'intermediate': 85,
  'short_track': 83,
  'superspeedway': 84,
  'road_course': 77,
  'manufacturer': 'Ford',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Jake Bollman',
  'age': 19,
  'skill': 67,
  'consistency': 78,
  'aggression': 84,
  'intermediate': 73,
  'short_track': 81,
  'superspeedway': 72,
  'road_course': 69,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Thomas Annunziata',
  'age': 21,
  'skill': 69,
  'consistency': 72,
  'aggression': 87,
  'intermediate': 80,
  'short_track': 77,
  'superspeedway': 69,
  'road_course': 88,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Isabella Robusto',
  'age': 25,
  'skill': 66,
  'consistency': 77,
  'aggression': 80,
  'intermediate': 71,
  'short_track': 84,
  'superspeedway': 75,
  'road_course': 68,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Carson Brown',
  'age': 18,
  'skill': 65,
  'consistency': 75,
  'aggression': 82,
  'intermediate': 74,
  'short_track': 82,
  'superspeedway': 79,
  'road_course': 72,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Tristan McKee',
  'age': 16,
  'skill': 68,
  'consistency': 77,
  'aggression': 92,
  'intermediate': 76,
  'short_track': 81,
  'superspeedway': 70,
  'road_course': 87,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'Spire Motorsports'},
 {'name': 'Lanie Buice',
  'age': 20,
  'skill': 60,
  'consistency': 69,
  'aggression': 75,
  'intermediate': 76,
  'short_track': 71,
  'superspeedway': 68,
  'road_course': 65,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Max Reaves',
  'age': 16,
  'skill': 65,
  'consistency': 74,
  'aggression': 83,
  'intermediate': 72,
  'short_track': 82,
  'superspeedway': 74,
  'road_course': 81,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'Joe Gibbs Racing'},
 {'name': 'Caden Kvapil',
  'age': 20,
  'skill': 62,
  'consistency': 74,
  'aggression': 87,
  'intermediate': 73,
  'short_track': 84,
  'superspeedway': 75,
  'road_course': 74,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Kole Raz',
  'age': 23,
  'skill': 61,
  'consistency': 74,
  'aggression': 77,
  'intermediate': 68,
  'short_track': 68,
  'superspeedway': 76,
  'road_course': 74,
  'manufacturer': 'Ford',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Treyten Lapcevich',
  'age': 22,
  'skill': 64,
  'consistency': 81,
  'aggression': 76,
  'intermediate': 72,
  'short_track': 69,
  'superspeedway': 73,
  'road_course': 86,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Natalie Decker',
  'age': 29,
  'skill': 58,
  'consistency': 63,
  'aggression': 75,
  'intermediate': 64,
  'short_track': 61,
  'superspeedway': 70,
  'road_course': 57,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Brexton Busch',
  'age': 11,
  'skill': 61,
  'consistency': 63,
  'aggression': 92,
  'intermediate': 56,
  'short_track': 67,
  'superspeedway': 66,
  'road_course': 65,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'Richard Childress Racing'},
 {'name': 'Keelan Harvick',
  'age': 14,
  'skill': 65,
  'consistency': 74,
  'aggression': 85,
  'intermediate': 65,
  'short_track': 76,
  'superspeedway': 66,
  'road_course': 84,
  'manufacturer': 'Toyota',
  'contract_years': 1,
  'team': 'None'},
 {'name': 'Owen Larson',
  'age': 12,
  'skill': 62,
  'consistency': 68,
  'aggression': 85,
  'intermediate': 55,
  'short_track': 58,
  'superspeedway': 52,
  'road_course': 61,
  'manufacturer': 'Chevrolet',
  'contract_years': 1,
  'team': 'None'}]

standings = {}
for driver in drivers:
    standings[driver["name"]] = 0

season_stats = {}
career_stats = {}

# Real-life NASCAR Cup Series career totals entering the 2026 season.
# These are used only to seed career totals at the start of a new save. They do
# not affect 2026 season stats, ratings, contracts, or race performance.
# Fields used by the game: starts, wins, top5, top10, laps_led, dnqs, championships.
PRE_2026_CUP_CAREER_STATS = {
    "Kyle Larson": {"starts": 402, "wins": 32, "top5": 134, "top10": 204, "laps_led": 10362, "dnqs": 0, "championships": 2},
    
    "Denny Hamlin": {"starts": 721, "wins": 60, "top5": 248, "top10": 376, "laps_led": 16319, "dnqs": 0, "championships": 0},
    
    "Ryan Blaney": {"starts": 378, "wins": 17, "top5": 96, "top10": 168, "laps_led": 5122, "dnqs": 3, "championships": 1},
    
    "Christopher Bell": {"starts": 216, "wins": 13, "top5": 59, "top10": 107, "laps_led": 2717, "dnqs": 0, "championships": 0},
    
    "Tyler Reddick": {"starts": 218, "wins": 8, "top5": 45, "top10": 92, "laps_led": 1812, "dnqs": 0, "championships": 0},
    
    "William Byron": {"starts": 288, "wins": 16, "top5": 65, "top10": 120, "laps_led": 4308, "dnqs": 0, "championships": 0},
    
    "Chase Elliott": {"starts": 358, "wins": 21, "top5": 115, "top10": 190, "laps_led": 5980, "dnqs": 0, "championships": 1},
    
    "Joey Logano": {"starts": 615, "wins": 37, "top5": 174, "top10": 300, "laps_led": 9471, "dnqs": 2, "championships": 3},
    
    "Ross Chastain": {"starts": 259, "wins": 6, "top5": 38, "top10": 70, "laps_led": 1801, "dnqs": 0, "championships": 0},
    
    "Brad Keselowski": {"starts": 593, "wins": 36, "top5": 161, "top10": 276, "laps_led": 9788, "dnqs": 3, "championships": 1},
    
    "Chris Buescher": {"starts": 365, "wins": 5, "top5": 30, "top10": 86, "laps_led": 861, "dnqs": 0, "championships": 0},
    
    "Bubba Wallace": {"starts": 291, "wins": 3, "top5": 28, "top10": 60, "laps_led": 1048, "dnqs": 0, "championships": 0},
    
    "Chase Briscoe": {"starts": 180, "wins": 5, "top5": 28, "top10": 49, "laps_led": 1409, "dnqs": 0, "championships": 0},
    
    "Alex Bowman": {"starts": 361, "wins": 8, "top5": 46, "top10": 112, "laps_led": 1533, "dnqs": 1, "championships": 0},
    
    "Ty Gibbs": {"starts": 123, "wins": 0, "top5": 17, "top10": 33, "laps_led": 835, "dnqs": 0, "championships": 0},
    
    "Daniel Suarez": {"starts": 323, "wins": 2, "top5": 24, "top10": 75, "laps_led": 907, "dnqs": 1, "championships": 0},
    
    "Austin Cindric": {"starts": 151, "wins": 3, "top5": 12, "top10": 27, "laps_led": 708, "dnqs": 0, "championships": 0},
    
    "Austin Hill": {"starts": 15, "wins": 0, "top5": 0, "top10": 1, "laps_led": 1, "dnqs": 1, "championships": 0},
    
    "Connor Zilisch": {"starts": 3, "wins": 0, "top5": 0, "top10": 0, "laps_led": 0, "dnqs": 0, "championships": 0},
    
    "Noah Gragson": {"starts": 111, "wins": 0, "top5": 3, "top10": 11, "laps_led": 22, "dnqs": 1, "championships": 0},
    
    "Carson Hocevar": {"starts": 81, "wins": 0, "top5": 3, "top10": 15, "laps_led": 238, "dnqs": 0, "championships": 0},
    
    "Josh Berry": {"starts": 84, "wins": 1, "top5": 6, "top10": 15, "laps_led": 316, "dnqs": 0, "championships": 0},
    
    "Ricky Stenhouse Jr.": {"starts": 472, "wins": 4, "top5": 26, "top10": 63, "laps_led": 597, "dnqs": 1, "championships": 0},
    
    "Austin Dillon": {"starts": 440, "wins": 5, "top5": 25, "top10": 80, "laps_led": 800, "dnqs": 0, "championships": 0},
    
    "Todd Gilliland": {"starts": 144, "wins": 0, "top5": 2, "top10": 15, "laps_led": 164, "dnqs": 0, "championships": 0},
    
    "Zane Smith": {"starts": 81, "wins": 0, "top5": 3, "top10": 10, "laps_led": 31, "dnqs": 0, "championships": 0},
    
    "John Hunter Nemechek": {"starts": 113, "wins": 0, "top5": 2, "top10": 15, "laps_led": 74, "dnqs": 0, "championships": 0},
    
    "Erik Jones": {"starts": 325, "wins": 3, "top5": 42, "top10": 95, "laps_led": 838, "dnqs": 0, "championships": 0},
    
    "Cole Custer": {"starts": 153, "wins": 1, "top5": 4, "top10": 15, "laps_led": 39, "dnqs": 0, "championships": 0},
    
    "Ryan Preece": {"starts": 223, "wins": 0, "top5": 7, "top10": 30, "laps_led": 309, "dnqs": 0, "championships": 0},
    
    "A.J. Allmendinger": {"starts": 470, "wins": 3, "top5": 21, "top10": 78, "laps_led": 900, "dnqs": 0, "championships": 0},
    
    "Ty Dillon": {"starts": 281, "wins": 0, "top5": 2, "top10": 8, "laps_led": 106, "dnqs": 1, "championships": 0},
    
    "Riley Herbst": {"starts": 44, "wins": 0, "top5": 0, "top10": 2, "laps_led": 12, "dnqs": 0, "championships": 0},
    
    "Cody Ware": {"starts": 142, "wins": 0, "top5": 1, "top10": 2, "laps_led": 41, "dnqs": 1, "championships": 0},
    
    "Shane van Gisbergen": {"starts": 50, "wins": 6, "top5": 7, "top10": 11, "laps_led": 371, "dnqs": 0, "championships": 0},
    
    "Michael McDowell": {"starts": 537, "wins": 2, "top5": 14, "top10": 50, "laps_led": 630, "dnqs": 24, "championships": 0},
    
    "Jesse Love": {"starts": 5, "wins": 0, "top5": 0, "top10": 0, "laps_led": 0, "dnqs": 0, "championships": 0},
    
    "Corey Heim": {"starts": 7, "wins": 0, "top5": 0, "top10": 1, "laps_led": 0, "dnqs": 0, "championships": 0},
    
    "Sheldon Creed": {"starts": 1, "wins": 0, "top5": 0, "top10": 0, "laps_led": 0, "dnqs": 0, "championships": 0},
    
    "Justin Allgaier": {"starts": 83, "wins": 0, "top5": 0, "top10": 2, "laps_led": 17, "dnqs": 1, "championships": 0},
    
    "Harrison Burton": {"starts": 109, "wins": 1, "top5": 2, "top10": 6, "laps_led": 73, "dnqs": 0, "championships": 0},
    
    "Justin Haley": {"starts": 180, "wins": 1, "top5": 6, "top10": 18, "laps_led": 123, "dnqs": 0, "championships": 0},
    
    "Jeb Burton": {"starts": 34, "wins": 0, "top5": 0, "top10": 0, "laps_led": 0, "dnqs": 9, "championships": 0},
    
    "Daniel Hemric": {"starts": 83, "wins": 0, "top5": 1, "top10": 7, "laps_led": 37, "dnqs": 0, "championships": 0},
    
    "Chandler Smith": {"starts": 2, "wins": 0, "top5": 0, "top10": 0, "laps_led": 0, "dnqs": 2, "championships": 0},
    
    "Ben Rhodes": {"starts": 1, "wins": 0, "top5": 0, "top10": 0, "laps_led": 0, "dnqs": 0, "championships": 0},
    
    "Jimmie Johnson": {"starts": 700, "wins": 83, "top5": 233, "top10": 375, "laps_led": 18941, "dnqs": 0, "championships": 7},
    
    "Casey Mears": {"starts": 494, "wins": 1, "top5": 13, "top10": 51, "laps_led": 484, "dnqs": 11, "championships": 0},
    
    "Timmy Hill": {"starts": 144, "wins": 0, "top5": 0, "top10": 0, "laps_led": 1, "dnqs": 12, "championships": 0},
    
    "J.J. Yeley": {"starts": 396, "wins": 0, "top5": 2, "top10": 9, "laps_led": 90, "dnqs": 36, "championships": 0},
}


def get_pre_2026_cup_stats(driver_name):
    """Return a copy of seeded real-life Cup stats entering 2026."""
    default_stats = {"wins": 0, "top5": 0, "top10": 0, "starts": 0, "laps_led": 0, "dnqs": 0, "championships": 0, "finish_total": 0, "avg_finish_starts": 0}
    seeded = PRE_2026_CUP_CAREER_STATS.get(driver_name, {})
    merged = default_stats.copy()
    merged.update(seeded)
    return merged

retired_drivers_history = []

def build_retired_driver_record(driver, reason="Retired"):
    driver_name = driver.get("name") if isinstance(driver, dict) else str(driver)
    stats_snapshot = career_stats.get(driver_name, {}).copy()
    record = {
        "name": driver_name,
        "stats": stats_snapshot,
        "reason": reason,
    }
    if isinstance(driver, dict):
        for key in ["age", "birth_year", "manufacturer", "contract_years", "cup_veteran"]:
            if key in driver:
                record[key] = driver.get(key)
        if record.get("birth_year") is None and isinstance(record.get("age"), int):
            record["birth_year"] = current_year - record["age"]
    return record

def add_retired_driver_record(driver, reason="Retired"):
    driver_name = driver.get("name") if isinstance(driver, dict) else str(driver)
    if not driver_name:
        return
    if not any(retired.get("name") == driver_name for retired in retired_drivers_history):
        retired_drivers_history.append(build_retired_driver_record(driver, reason))

driver_injuries = {}
injury_history = []
driver_suspensions = {}
suspension_history = []
suspension_news = []
recovery_news = []
injury_substitute_drivers = set()
# Maps relief/substitute drivers to the car number and team they subbed for
# so standings/history displays do not show them as #?? Free Agent.
injury_substitute_assignments = {}
# Maps injured drivers to their assigned substitute for the full injury.
# This prevents a team from using a different relief driver every race.
active_injury_substitutes = {}


def record_injury_substitute_for_history(injured_driver, substitute_name, car_number=None, team_name=None):
    """Attach the chosen relief driver to the matching injury-history record.

    The substitute is usually selected the next race after the injury happens, so
    the original injury record is updated once the team chooses its replacement.
    """
    if not injured_driver or not substitute_name:
        return
    for injury in reversed(injury_history):
        if injury.get("driver") == injured_driver and injury.get("substitute") in [None, "", "TBD"]:
            injury["substitute"] = substitute_name
            if car_number is not None:
                injury["substitute_number"] = car_number
            if team_name:
                injury["substitute_team"] = team_name
            return


def ordinal(value):
    try:
        number = int(value)
    except (TypeError, ValueError):
        return str(value)
    if 10 <= number % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(number % 10, "th")
    return f"{number}{suffix}"



ALL_TIME_WINS_BASELINE = {
    "Richard Petty": 200,
    "David Pearson": 105,
    "Jeff Gordon": 93,
    "Bobby Allison": 85,
    "Darrell Waltrip": 84,
    "Jimmie Johnson": 83,
    "Cale Yarborough": 83,
    "Dale Earnhardt": 76,
    "Kyle Busch": 63,
    "Denny Hamlin": 60,
    "Kevin Harvick": 60,
    "Rusty Wallace": 55,
    "Lee Petty": 54,
    "Ned Jarrett": 50,
    "Junior Johnson": 50,
    "Tony Stewart": 49,
    "Herb Thomas": 48,
    "Buck Baker": 46,
    "Bill Elliott": 44,
    "Mark Martin": 40,
    "Tim Flock": 39,
    "Matt Kenseth": 39,
    "Joey Logano": 37,
    "Bobby Isaac": 37,
    "Brad Keselowski": 36,
}


def get_all_time_win_total(driver_name, override_wins=None):
    if override_wins and driver_name in override_wins:
        return override_wins[driver_name]

    totals = [ALL_TIME_WINS_BASELINE.get(driver_name, 0)]

    if driver_name in career_stats:
        totals.append(career_stats.get(driver_name, {}).get("wins", 0))

    for retired in retired_drivers_history:
        if retired.get("name") == driver_name:
            totals.append(retired.get("stats", {}).get("wins", 0))

    return max(totals)


def get_all_time_wins_leaderboard(limit=None, override_wins=None):
    names = set(ALL_TIME_WINS_BASELINE.keys())
    names.update(career_stats.keys())
    names.update(retired.get("name") for retired in retired_drivers_history if retired.get("name"))

    rows = []
    for name in names:
        wins = get_all_time_win_total(name, override_wins=override_wins)
        if wins <= 0:
            continue
        rows.append({"driver": name, "wins": wins})

    rows.sort(key=lambda row: (-row["wins"], row["driver"]))
    for index, row in enumerate(rows, start=1):
        row["rank"] = index
    return rows[:limit] if limit else rows


def get_all_time_rank(driver_name, override_wins=None):
    for row in get_all_time_wins_leaderboard(limit=None, override_wins=override_wins):
        if row["driver"] == driver_name:
            return row["rank"]
    return None


def build_all_time_win_milestone_storyline(driver_name, career_wins):
    """Return an all-time wins recap only when the winner truly passes someone.

    Ties are intentionally ignored here. The race recap should not say a driver
    "surpassed" or "moved past" another driver unless the new win total is
    strictly greater than the old driver's total.
    """
    if career_wins <= 0:
        return ""

    previous_wins = max(0, career_wins - 1)
    before_board = get_all_time_wins_leaderboard(limit=None, override_wins={driver_name: previous_wins})
    after_board = get_all_time_wins_leaderboard(limit=None)

    after_row = next((row for row in after_board if row["driver"] == driver_name), None)
    if not after_row or after_row["rank"] > 25:
        return ""

    before_row = next((row for row in before_board if row["driver"] == driver_name), None)
    before_rank = before_row["rank"] if before_row else None
    after_rank = after_row["rank"]

    # Already top-25 and did not improve rank = no all-time leaderboard storyline.
    if before_rank is not None and before_rank <= 25 and after_rank >= before_rank:
        return ""

    passed_candidates = [
        row for row in before_board
        if row["driver"] != driver_name
        and row.get("rank", 999) >= after_rank
        and previous_wins <= row.get("wins", 0) < career_wins
    ]

    if not passed_candidates:
        return ""

    old_driver = sorted(passed_candidates, key=lambda row: (row.get("rank", 999), -row.get("wins", 0)))[0]["driver"]
    return (
        f"{format_driver_with_number(driver_name)} surpasses {old_driver} for "
        f"{ordinal(after_rank)} on the all-time wins leaderboard with his {ordinal(career_wins)} career win!"
    )


def most_wins_history_lookup():
    print("\n=== Most Wins in NASCAR History ===")
    leaderboard = get_all_time_wins_leaderboard(limit=25)
    for row in leaderboard:
        active_text = " (ACTIVE)" if get_driver_data(row["driver"]) else ""
        print(f"{row['rank']:>2}. {row['driver']:<25} {row['wins']:>3} wins{active_text}")


def transfer_history_lookup():
    years = sorted(set(charter_transfer_history.keys()) | set(manufacturer_change_history.keys()))
    if not years:
        print("\nNo charter transfers or manufacturer changes have been recorded yet.")
        return

    print("\n=== Transfer History ===")
    for year in years:
        print(f"\n--- {year} ---")
        charter_notes = charter_transfer_history.get(year, [])
        manufacturer_notes = manufacturer_change_history.get(year, [])

        if charter_notes:
            print("Charter Transfers:")
            for note in charter_notes:
                clean_note = str(note).strip()
                if clean_note:
                    print(f"  • {clean_note}")

        if manufacturer_notes:
            print("Manufacturer Changes:")
            for note in manufacturer_notes:
                clean_note = str(note).strip()
                if clean_note:
                    for line in format_manufacturer_news_item(clean_note):
                        print(line)


def get_avg_finish_from_stats(stats):
    """Return average finish for a stat dictionary, or None with no tracked finishes.

    Season stats use starts as the denominator. Career stats may include pre-2026
    starts without exact finishing-position totals, so they can use
    avg_finish_starts to avoid mixing simulated finishes with pre-save starts.
    """
    starts = stats.get("avg_finish_starts", stats.get("starts", 0))
    if starts <= 0:
        return None
    finish_total = stats.get("finish_total", 0)
    if finish_total <= 0:
        return None
    return finish_total / starts


def format_avg_finish(stats):
    avg = get_avg_finish_from_stats(stats)
    return f"{avg:.1f}" if avg is not None else "--"


def get_standings_sort_value(driver_name, points=None):
    """Sort standings by points, wins, average finish, top 5s, then top 10s."""
    stats = season_stats.get(driver_name, {})
    if points is None:
        points = standings.get(driver_name, 0)
    avg = get_avg_finish_from_stats(stats)
    # Lower average finish is better. Drivers without starts should fall behind.
    avg_sort = avg if avg is not None else 999.0
    return (-points, -stats.get("wins", 0), avg_sort, -stats.get("top5", 0), -stats.get("top10", 0), driver_name)


def sort_standings_items(items):
    """Sort (driver, points) pairs using NASCAR-style tiebreakers."""
    return sorted(items, key=lambda item: get_standings_sort_value(item[0], item[1]))

for driver in drivers:
    season_stats[driver["name"]] = {
    	"wins": 0,
    	"top5": 0,
    	"top10": 0,
    	"starts": 0,
        "laps_led": 0,
        "dnqs": 0,
        "finish_total": 0
    }
    career_stats[driver["name"]] = get_pre_2026_cup_stats(driver["name"])
    career_stats[driver["name"]]["pre_2026_seeded"] = True

teams = [
    {
        "name": "Hendrick Motorsports",
        "manufacturer": "Chevrolet",
        "driver_owner": None,
        "car_rating": 95,
        "seats": [
        	{
        		"number": 5,
        		"driver": "Kyle Larson",
        		"prestige": 99,
        		"charter": True
        	},
        	{
        		"number": 9,
        		"driver": "Chase Elliott",
        		"prestige": 98,
        		"charter": True
        	},
        	{
        		"number": 24,
        		"driver": "William Byron",
        		"prestige": 96,
        		"charter": True
        	},
        	{
        		"number": 48,
        		"driver": "Alex Bowman",
        		"prestige": 91,
        		"charter": True
        	}
        ]
    },
    {
        "name": "Joe Gibbs Racing",
        "manufacturer": "Toyota",
        "driver_owner": "Ty Gibbs",
        "car_rating": 96,
        "seats": [
        	{
        		"number": 11,
        		"driver": "Denny Hamlin",
        		"prestige": 99,
        		"charter": True
        	},
        	{
        		"number": 19,
        		"driver": "Chase Briscoe",
        		"prestige": 95,
        		"charter": True
        	},
        	{
        		"number": 20,
        		"driver": "Christopher Bell",
        		"prestige": 97,
        		"charter": True
        	},
        	{
        		"number": 54,
        		"driver": "Ty Gibbs",
        		"prestige": 90,
        		"charter": True
        	}
        ]
    },
    {
        "name": "Team Penske",
        "manufacturer": "Ford",
        "driver_owner": "Austin Cindric",
        "car_rating": 94,
        "seats": [
        	{
        		"number": 2,
        		"driver": "Austin Cindric",
        		"prestige": 94,
        		"charter": True
        	},
        	{
        		"number": 12,
        		"driver": "Ryan Blaney",
        		"prestige": 99,
        		"charter": True
        	},
        	{
        		"number": 22,
        		"driver": "Joey Logano",
        		"prestige": 98,
        		"charter": True
        	}
        ]
    },
    {
        "name": "23XI Racing",
        "manufacturer": "Toyota",
        "driver_owner": None,
        "car_rating": 95,
        "seats": [
        	{
        		"number": 23,
        		"driver": "Bubba Wallace",
        		"prestige": 92,
        		"charter": True
        	},
        	{
        		"number": 35,
        		"driver": "Riley Herbst",
        		"prestige": 87,
        		"charter": True
        	},
        	{
        		"number": 45,
        		"driver": "Tyler Reddick",
        		"prestige": 96,
        		"charter": True
        	},
        	{
        		"number": 67,
        		"driver": "Corey Heim",
        		"prestige": 70,
        		"charter": False,
        		"chartered": False,
        		"entry_status": "open",
        		"open_full_time": False,
        		"planned_part_time_open": True
        	}
        ]
    },
    {
        "name": "Trackhouse Racing",
        "manufacturer": "Chevrolet",
        "driver_owner": None,
        "car_rating": 86,
        "seats": [
        	{
        		"number": 1,
        		"driver": "Ross Chastain",
        		"prestige": 92,
        		"charter": True
        	},
        	{
        		"number": 88,
        		"driver": "Connor Zilisch",
        		"prestige": 91,
        		"charter": True
        	},
        	{
        		"number": 97,
        		"driver": "Shane van Gisbergen",
        		"prestige": 87,
        		"charter": True
        	}
        ]
    },
    {
        "name": "RFK Racing",
        "manufacturer": "Ford",
        "driver_owner": "Brad Keselowski",
        "car_rating": 89,
        "seats": [
        	{
        		"number": 6,
        		"driver": "Brad Keselowski",
        		"prestige": 92,
        		"charter": True
        	},
        	{
        		"number": 17,
        		"driver": "Chris Buescher",
        		"prestige": 88,
        		"charter": True
        	},
        	{
        		"number": 60,
        		"driver": "Ryan Preece",
        		"prestige": 86,
        		"charter": True
        	}
        ]
    },
    {
        "name": "Richard Childress Racing",
        "manufacturer": "Chevrolet",
        "driver_owner": "Austin Dillon",
        "car_rating": 86,
        "seats": [
        	{
        		"number": 3,
        		"driver": "Austin Dillon",
        		"prestige": 97,
        		"charter": True
        	},
        	{
        		"number": 33,
        		"driver": "Austin Hill",
        		"prestige": 84,
        		"charter": True
        	}
        ]
    },
    {
        "name": "Front Row Motorsports",
        "manufacturer": "Ford",
        "driver_owner": None,
        "car_rating": 80,
        "seats": [
        	{
        		"number": 4,
        		"driver": "Noah Gragson",
        		"prestige": 79,
        		"charter": True
        	},
        	{
        		"number": 34,
        		"driver": "Todd Gilliland",
        		"prestige": 82,
        		"charter": True
        	},
        	{
        		"number": 38,
        		"driver": "Zane Smith",
        		"prestige": 77,
        		"charter": True
        	},
        	{
        		"number": 36,
        		"driver": "Chandler Smith",
        		"prestige": 60,
        		"charter": False,
        		"chartered": False,
        		"entry_status": "open",
        		"open_full_time": False,
        		"planned_part_time_open": True
        	}
        ]
    },
    {
        "name": "Legacy Motor Club",
        "manufacturer": "Toyota",
        "driver_owner": None,
        "car_rating": 82,
        "seats": [
        	{
        		"number": 42,
        		"driver": "John Hunter Nemechek",
        		"prestige": 79,
        		"charter": True
        	},
        	{
        		"number": 43,
        		"driver": "Erik Jones",
        		"prestige": 86,
        		"charter": True
        	},
        	{
        		"number": 84,
        		"driver": "Jimmie Johnson",
        		"prestige": 65,
        		"charter": False,
        		"chartered": False,
        		"entry_status": "open",
        		"open_full_time": False,
        		"planned_part_time_open": True
        	}
        ]
    },
    {
        "name": "Kaulig Racing",
        "manufacturer": "RAM",
        "driver_owner": None,
        "car_rating": 81,
        "seats": [
        	{
        		"number": 10,
        		"driver": "Ty Dillon",
        		"prestige": 74,
        		"charter": True
        	},
        	{
        		"number": 16,
        		"driver": "A.J. Allmendinger",
        		"prestige": 79,
        		"charter": True
        	}
        ]
    },
    {
        "name": "Wood Brothers Racing",
        "manufacturer": "Ford",
        "driver_owner": None, 
        "car_rating": 84,
        "seats": [
        	{
        		"number": 21,
        		"driver": "Josh Berry",
        		"prestige": 87,
        		"charter": True
        	}
        ]
    },
    {
        "name": "Hyak Motorsports",
        "manufacturer": "Chevrolet",
        "driver_owner": None,
        "car_rating": 78,
        "seats": [
        	{
        		"number": 47,
        		"driver": "Ricky Stenhouse Jr.",
        		"prestige": 76,
        		"charter": True
        	}
        ]
    },
    {
        "name": "Rick Ware Racing",
        "manufacturer": "Chevrolet",
        "driver_owner": "Cody Ware",
        "car_rating": 72,
        "seats": [
        	{
        		"number": 51,
        		"driver": "Cody Ware",
        		"prestige": 69,
        		"charter": True
        	}
        ]
    },
    {
        "name": "HAAS Factory Team",
        "manufacturer": "Chevrolet",
        "driver_owner": "Cole Custer",
        "contract_years": 3,
        "car_rating": 79,
        "seats": [
        	{
        		"number": 41,
        		"driver": "Cole Custer",
        		"prestige": 73,
        		"charter": True
        	}
        ]
    },
    {
        "name": "Spire Motorsports",
        "manufacturer": "Chevrolet",
        "driver_owner": None,
        "contract_years": 3,
        "car_rating": 92,
        "seats": [
        	{
        		"number": 7,
        		"driver": "Daniel Suarez",
        		"prestige": 75,
        		"charter": True
        	},
        	{
        		"number": 71,
        		"driver": "Michael McDowell",
        		"prestige": 72,
        		"charter": True
        	},
        	{
        		"number": 77,
        		"driver": "Carson Hocevar",
        		"prestige": 81,
        		"charter": True
        	}
        ]
    }
    ,
    {
        "name": "NY Racing",
        "short_name": "NY",
        "manufacturer": "Chevrolet",
        "driver_owner": None,
        "car_rating": 61,
        "seats": [{
            "number": 44,
            "driver": "J.J. Yeley",
            "prestige": 51,
            "charter": False,
            "chartered": False,
            "entry_status": "open",
            "open_full_time": False,
            "single_car_open_team": True,
            "planned_part_time_open": True
        }]
    },
    {
        "name": "Beard Motorsports",
        "short_name": "Beard",
        "manufacturer": "Chevrolet",
        "driver_owner": None,
        "car_rating": 66,
        "seats": [{
            "number": 62,
            "driver": "Casey Mears",
            "prestige": 56,
            "charter": False,
            "chartered": False,
            "entry_status": "open",
            "open_full_time": False,
            "single_car_open_team": True,
            "planned_part_time_open": True
        }]
    },
    {
        "name": "MBM Motorsports",
        "short_name": "MBM",
        "manufacturer": "Toyota",
        "driver_owner": None,
        "car_rating": 58,
        "can_buy_charter": False,
        "seats": [{
            "number": 66,
            "driver": "Timmy Hill",
            "prestige": 48,
            "charter": False,
            "chartered": False,
            "entry_status": "open",
            "open_full_time": False,
            "single_car_open_team": True,
            "planned_part_time_open": True
        }]
    },
    {
        "name": "Live Fast Motorsports",
        "short_name": "McLeod",
        "manufacturer": "Chevrolet",
        "driver_owner": None,
        "car_rating": 62,
        "seats": [{
            "number": 78,
            "driver": "Daniel Dye",
            "prestige": 52,
            "charter": False,
            "chartered": False,
            "entry_status": "open",
            "open_full_time": False,
            "single_car_open_team": True,
            "planned_part_time_open": True
        }]
    }

]

#CHARTER / OPEN / INACTIVE CAR SYSTEM
#======================================================
# Seat entry_status meanings:
# - "chartered": full-time Cup car, signs drivers, races every week
# - "open": unchartered part-time car, can race occasionally, has a signed part-time driver
# - "inactive": does not race and does not sign drivers until it buys a charter

EXTRA_CAR_NUMBERS = {
    "Hendrick Motorsports": 25,
    "Joe Gibbs Racing": 18,
    "Team Penske": 32,
    "23XI Racing": 67,
    "Trackhouse Racing": 87,
    "RFK Racing": 99,
    "Richard Childress Racing": 8,
    "Front Row Motorsports": 36, 
    "Legacy Motor Club": 84,
    "Kaulig Racing": 14,
    "Wood Brothers Racing": 28,
    "Hyak Motorsports": 37,
    "Rick Ware Racing": 52,
    "HAAS Factory Team": "00",
    "Spire Motorsports": "07"
}


# 2026 real-world-style part-time/open program baseline.
# Only these already-active organizations start with a planned part-time open car.
PART_TIME_OPEN_CAR_TEAMS_2026 = {
    # At game start, only these active Cup organizations have planned part-time open cars.
    # Other teams may still gain full-time open cars later through the charter market.
    "Front Row Motorsports",
    "23XI Racing",
    "Legacy Motor Club",
}

# A few non-chartered organizations can still attempt part-time open entries.
# These teams do not have charters, but they can occasionally enter races and
# build toward becoming serious charter buyers later.
PART_TIME_OPEN_INACTIVE_ONLY_TEAMS = {
    # These independent teams start the game as part-time open programs.
    "NY Racing",
    "Beard Motorsports",
    "MBM Motorsports",
    "Live Fast Motorsports",
}

INACTIVE_ONLY_TEAMS = [
    {"name": "JR Motorsports", "manufacturer": "Chevrolet", "car_rating": 79, "number": 8},
    {"name": "TRICON Garage", "manufacturer": "Toyota", "car_rating": 77, "number": 15},
    {"name": "McAnally-Hilgemann Racing", "manufacturer": "Chevrolet", "car_rating": 70, "number": 81},
    {"name": "Sam Hunt Racing", "manufacturer": "Toyota", "car_rating": 71, "number": 26},
    {"name": "Kevin Harvick Inc.", "manufacturer": "Chevrolet", "car_rating": 77, "number": 29},
    {"name": "Big Machine Racing", "manufacturer": "Chevrolet", "car_rating": 70, "number": 98},
    {"name": "Nitro Motorsports", "manufacturer": "Toyota", "car_rating": 72, "number": 70},
    {"name": "Red Bull Racing", "manufacturer": "Chevrolet", "car_rating": 79, "number": 83},
    {"name": "Viking Motorsports", "manufacturer": "Chevrolet", "car_rating": 69, "number": 96},
    {"name": "Chip Ganassi Racing", "manufacturer": "Chevrolet", "car_rating": 79, "number": 40},
]

TEAM_SHORT_NAMES = {
    "Trackhouse Racing": "Trackhouse",
    "Team Penske": "Penske",
    "Richard Childress Racing": "Childress",
    "Front Row Motorsports": "Front Row",
    "Hendrick Motorsports": "Hendrick",
    "RFK Racing": "RFK",
    "Spire Motorsports": "Spire",
    "Kaulig Racing": "Kaulig",
    "Joe Gibbs Racing": "Gibbs",
    "Wood Brothers Racing": "Wood",
    "23XI Racing": "23XI",
    "HAAS Factory Team": "HAAS",
    "Legacy Motor Club": "Legacy",
    "Hyak Motorsports": "Hyak",
    "Rick Ware Racing": "Ware",
    "JR Motorsports": "Earnhardt",
    "Alpha Prime Racing": "Alpha Prime",
    "TRICON Garage": "TRICON",
    "McAnally-Hilgemann Racing": "McAnally",
    "Sam Hunt Racing": "Hunt",
    "Kevin Harvick Inc.": "Harvick",
    "RSS Racing": "Sieg",
    "Big Machine Racing": "Borchetta",
    "MBM Motorsports": "MBM",
    "Nitro Motorsports": "Nitro",
    "Red Bull Racing": "Red Bull",
    "Viking Motorsports": "Viking",
    "Chip Ganassi Racing": "Ganassi",
    "NY Racing": "NY",
    "Beard Motorsports": "Beard",
    "Live Fast Motorsports": "McLeod",
}

def get_team_short_name(team_data):
    if not team_data:
        return "Team"
    if team_data.get("short_name"):
        return team_data.get("short_name")
    name = team_data.get("name", "Team")
    if name in TEAM_SHORT_NAMES:
        return TEAM_SHORT_NAMES[name]
    if team_data.get("founder"):
        return str(team_data.get("founder")).split()[-1]
    return name.replace(" Racing", "").replace(" Motorsports", "")

def ensure_team_short_names():
    for team_data in teams:
        if not team_data.get("short_name"):
            team_data["short_name"] = get_team_short_name(team_data)


def get_seat_status(seat):
    if seat.get("entry_status"):
        return seat["entry_status"]
    if seat.get("charter") or seat.get("chartered"):
        return "chartered"
    return "open"


def get_view_team_seat_status_label(seat):
    """Return the user-facing status label used by View Teams.

    Chartered cars stay labeled CHARTERED, full-time open cars stay labeled
    OPEN, and part-time open cars are labeled OPEN - PT so the user can see
    every active entry type without confusing part-time cars for full-time ones.
    """
    status = get_seat_status(seat)
    if status == "chartered":
        return "CHARTERED"
    if status == "open":
        return "OPEN" if seat.get("open_full_time", False) else "OPEN - PT"
    return str(status).upper()


def set_seat_status(seat, status):
    seat["entry_status"] = status
    seat["charter"] = status == "chartered"
    seat["chartered"] = status == "chartered"
    #No drivers for inactive seats, open seats can sign drivers
    if status == "inactive":
        seat["driver"] = ""


def is_chartered_seat(seat):
    return get_seat_status(seat) == "chartered"


def is_open_seat(seat):
    return get_seat_status(seat) == "open"


def is_inactive_seat(seat):
    return get_seat_status(seat) == "inactive"


def get_charter_count(team_data):
    return sum(1 for seat in team_data["seats"] if is_chartered_seat(seat))


def get_full_time_seats(team_data):
    return [seat for seat in team_data["seats"] if is_chartered_seat(seat)]

def get_full_time_open_seats(team_data):
    return [seat for seat in team_data.get("seats", []) if is_open_seat(seat) and seat.get("open_full_time", False)]


def get_team_full_time_car_count(team_data):
    """Count cars that represent a real full-time Cup operation.

    Chartered cars are full-time by definition. Full-time open cars also count
    here, while part-time open cars do not. This is used for team-development
    balance so a true single-car operation has a much harder path to becoming
    elite than a multi-car organization.
    """
    return len(get_full_time_seats(team_data)) + len(get_full_time_open_seats(team_data))


def is_single_car_team(team_data):
    return get_team_full_time_car_count(team_data) <= 1


def get_team_recent_performance_flags(team_data):
    """Summarize the team's just-completed season for rating development.

    Single-car teams should be able to improve when they genuinely overachieve,
    but they should not randomly become elite just from year-to-year variance.
    """
    full_time_seats = get_full_time_seats(team_data) + get_full_time_open_seats(team_data)
    driver_names = [seat.get("driver") for seat in full_time_seats if seat.get("driver")]
    wins = 0
    best_rank = 99
    top16_points_finish = False
    champion = False

    if standings:
        ordered = sort_standings_items([(driver, points) for driver, points in standings.items()]) if 'sort_standings_items' in globals() else sorted(standings.items(), key=lambda item: item[1], reverse=True)
        rank_by_driver = {driver: index for index, (driver, points) in enumerate(ordered, start=1)}
    else:
        rank_by_driver = {}

    for driver_name in driver_names:
        stats = season_stats.get(driver_name, {}) if 'season_stats' in globals() else {}
        wins += stats.get("wins", 0)
        rank = rank_by_driver.get(driver_name, 99)
        best_rank = min(best_rank, rank)
        if rank <= 16:
            top16_points_finish = True
        if rank == 1:
            champion = True

    return {
        "wins": wins,
        "best_rank": best_rank,
        "top16_points_finish": top16_points_finish,
        "champion": champion,
        "overachieved": wins > 0 or best_rank <= 12,
    }


def get_single_car_team_rating_cap(team_data):
    """Return the soft ceiling for one-car teams.

    A one-car team can become solid, and a championship-level miracle can push
    it into the high 80s, but it should not drift into Hendrick/Gibbs/Penske
    territory just because of random offseason rating changes.
    """
    flags = get_team_recent_performance_flags(team_data)
    if flags.get("champion"):
        return 90
    if flags.get("wins", 0) >= 2 or flags.get("top16_points_finish"):
        return 88
    if flags.get("overachieved"):
        return 86
    return 84


def get_multi_car_team_rating_cap(team_data):
    full_time_count = get_team_full_time_car_count(team_data)
    flags = get_team_recent_performance_flags(team_data)
    if full_time_count >= 3:
        return 99
    if flags.get("champion"):
        return 95
    if flags.get("wins", 0) >= 2 or flags.get("top16_points_finish"):
        return 92
    return 90


def get_team_rating_development_target(team_data):
    """Return the long-term rating neighborhood this team should drift toward.

    This prevents long saves from polarizing into only superteams and backmarkers.
    The target still rewards multi-car organizations and recent success, but most
    teams now naturally settle into a midpack band unless they keep performing.
    """
    full_time_count = get_team_full_time_car_count(team_data)
    flags = get_team_recent_performance_flags(team_data)

    if full_time_count <= 1:
        target = 75
    elif full_time_count == 2:
        target = 79
    else:
        target = 82

    if flags.get("champion"):
        target += 8
    elif flags.get("wins", 0) >= 2:
        target += 5
    elif flags.get("top16_points_finish"):
        target += 3
    elif flags.get("overachieved"):
        target += 1

    if flags.get("best_rank", 99) >= 28 and flags.get("wins", 0) == 0:
        target -= 2

    return max(68, min(92, target))


def apply_offseason_team_rating_change(team_data, team_rating_variance):
    """Apply AI offseason car-rating drift with long-save parity balance.

    The old system let random gains/losses compound for decades, creating a field
    split between elite teams and weak teams with too few average midpack teams.
    This version keeps year-to-year volatility, but adds gentle mean reversion:
    overperforming teams can stay elite, underfunded teams can still struggle,
    and ordinary teams are pulled back toward a realistic middle over time.
    """
    if 'is_user_team_data' in globals() and is_user_team_data(team_data):
        return team_data.get("car_rating", 75)

    old_rating = int(team_data.get("car_rating", 75))
    full_time_count = get_team_full_time_car_count(team_data)
    flags = get_team_recent_performance_flags(team_data)
    target = get_team_rating_development_target(team_data)

    if full_time_count <= 1:
        if team_rating_variance >= 7:
            delta = random.choice([-4, -3, -2, -1, -1, 0, 0, 1])
        else:
            delta = random.choice([-2, -1, -1, 0, 0, 0, 0, 1])
        if flags.get("overachieved"):
            delta += random.choice([0, 0, 1])
        if old_rating >= 82 and delta > 0 and random.randint(1, 100) > 25:
            delta = 0
        cap = get_single_car_team_rating_cap(team_data)
        floor = 62
    elif full_time_count == 2:
        delta = random.randint(-team_rating_variance, max(1, team_rating_variance - 1))
        if old_rating >= 90 and delta > 0 and random.randint(1, 100) > 35:
            delta = 0
        cap = get_multi_car_team_rating_cap(team_data)
        floor = 66
    else:
        delta = random.randint(-team_rating_variance, team_rating_variance + 1)
        cap = 96 if not flags.get("champion") else 99
        floor = 70

    # Gentle long-term compression toward the team's realistic development tier.
    # This is intentionally small so one season does not erase a rebuild or dynasty.
    if old_rating >= target + 8:
        delta -= random.choice([0, 1, 1, 2])
    elif old_rating >= target + 5:
        delta -= random.choice([0, 0, 1])
    elif old_rating <= target - 8:
        delta += random.choice([1, 1, 2, 3])
    elif old_rating <= target - 5:
        delta += random.choice([0, 1, 1])

    team_data["car_rating"] = max(floor, min(cap, old_rating + delta))
    return team_data["car_rating"]

def enforce_single_car_team_rating_caps():
    """Final safety clamp for rating changes made by other offseason systems.

    Manufacturer switches, new-car-generation volatility, charter transfers, and
    other business events can also touch car_rating. This pass keeps one-car
    teams from bypassing the new slower-growth rules through those paths.
    """
    changed = 0
    for team_data in teams:
        if team_data.get("closed"):
            continue
        if 'is_user_team_data' in globals() and is_user_team_data(team_data):
            continue
        full_time_count = get_team_full_time_car_count(team_data)
        if full_time_count <= 1:
            cap = get_single_car_team_rating_cap(team_data)
            old_rating = team_data.get("car_rating", 75)
            if old_rating > cap:
                team_data["car_rating"] = cap
                changed += 1
        elif full_time_count == 2:
            cap = get_multi_car_team_rating_cap(team_data)
            old_rating = team_data.get("car_rating", 75)
            if old_rating > cap:
                team_data["car_rating"] = cap
                changed += 1
    return changed


def enforce_team_rating_parity_balance():
    """Keep long-running saves from losing the midpack.

    After normal offseason changes and caps, this pass looks at the whole active
    Cup field. If too few teams are in the 72-86 midpack range, it nudges extreme
    ratings back toward that range. Recent champions and multi-win teams are
    mostly protected so elite runs can still happen. The user team is excluded.
    """
    active = []
    for team_data in teams:
        if team_data.get("closed"):
            continue
        if get_team_full_time_car_count(team_data) <= 0:
            continue
        if 'is_user_team_data' in globals() and is_user_team_data(team_data):
            continue
        active.append(team_data)

    if len(active) < 8:
        return 0

    midpack = [team_data for team_data in active if 72 <= int(team_data.get("car_rating", 75)) <= 86]
    desired_midpack = max(6, int(len(active) * 0.45))
    changed = 0

    for team_data in active:
        rating = int(team_data.get("car_rating", 75))
        flags = get_team_recent_performance_flags(team_data)

        # Raise the weakest teams slightly so the back of the field does not get
        # permanently buried for decades.
        if rating < 68:
            team_data["car_rating"] = min(70, rating + random.choice([1, 1, 2]))
            changed += 1
            continue

        # When the series is short on true midpack teams, push near-misses into
        # the middle before touching genuine elite teams.
        if len(midpack) < desired_midpack and 69 <= rating <= 71:
            team_data["car_rating"] = 72
            midpack.append(team_data)
            changed += 1
            continue

        if len(midpack) < desired_midpack and 87 <= rating <= 90 and not flags.get("top16_points_finish"):
            team_data["car_rating"] = 86
            midpack.append(team_data)
            changed += 1
            continue

        # Only pull down excess high-end ratings when the field is short on
        # midpack teams, and do not punish teams that just earned elite status.
        if len(midpack) < desired_midpack and rating > 90:
            if flags.get("champion") or flags.get("wins", 0) >= 3:
                continue
            if get_team_full_time_car_count(team_data) >= 3 and rating <= 94 and flags.get("top16_points_finish"):
                continue
            team_data["car_rating"] = max(86, rating - random.choice([1, 1, 2]))
            if team_data["car_rating"] <= 86:
                midpack.append(team_data)
            changed += 1

    return changed


def get_race_eligible_seats(team_data):
    return [seat for seat in team_data["seats"] if is_chartered_seat(seat) or is_open_seat(seat)]


def is_daytona_500_track(track):
    race_name = str(track.get("race_name", "")).lower()
    track_name = str(track.get("name", "")).lower()
    return race_name == "daytona 500" or (track_name == "daytona" and "500" in race_name)


def should_seat_enter_race(seat, track):
    if is_chartered_seat(seat):
        return True
    if is_open_seat(seat):
        # The Daytona 500 is the biggest entry-list race of the year. Every
        # active part-time open car that plans to compete that season attempts
        # Daytona qualifying, but select_starting_field() still caps starters
        # at MAX_RACE_FIELD_SIZE.
        if is_daytona_500_track(track):
            return True

        # Some former charter cars may keep running full-time as open entries
        # while the team tries to buy a new charter. They still score like open
        # cars, but they attempt every race.
        if seat.get("open_full_time"):
            return True
        track_type = track.get("type", "")
        chance = 30 if track_type == "superspeedway" else 8
        if seat.get("single_car_open_team") or seat.get("planned_part_time_open"):
            chance += 30 if track_type == "superspeedway" else 15
        return random.randint(1, 100) <= chance
    return False


OPEN_SEAT_CAR_RATING_PENALTY = 14
FULL_TIME_OPEN_SEAT_CAR_RATING_PENALTY = 7


def get_effective_car_rating(team_data, seat):
    """Return the race-weekend strength of a specific car.

    Open entries use the same organization resources, but they should not run like
    a full chartered teammate.  They are treated as lower-prep, part-time cars
    and are capped below the parent team's chartered car rating.
    """
    team_rating = team_data.get("car_rating", 75)
    seat_prestige = seat.get("prestige", team_rating)

    if is_open_seat(seat):
        if seat.get("open_full_time", False):
            # Full-time open cars still lack charter security/resources, but the
            # penalty should be lighter than a true part-time open entry.
            open_rating = team_rating - FULL_TIME_OPEN_SEAT_CAR_RATING_PENALTY
        else:
            open_rating = min(team_rating - OPEN_SEAT_CAR_RATING_PENALTY, seat_prestige)
        return max(45, min(99, open_rating))

    if is_inactive_seat(seat):
        return max(40, min(99, seat_prestige))

    return max(50, min(99, team_rating))

#IF TEAM's NUMBER IS TAKEN THEY WILL TAKE A NEW ONE
def get_all_used_car_numbers(exclude_team=None, include_inactive=False):
    used_numbers = set()
    for other_team in teams:
        if exclude_team is not None and other_team is exclude_team:
            continue
        for other_seat in other_team.get("seats", []):
            if not include_inactive and is_inactive_seat(other_seat):
                continue
            used_numbers.add(str(other_seat.get("number")))
    return used_numbers


def get_available_extra_number(team_data):
    preferred_number = EXTRA_CAR_NUMBERS.get(team_data["name"])

    used_by_this_team = {str(seat.get("number")) for seat in team_data["seats"]}
    used_by_other_teams = get_all_used_car_numbers(exclude_team=team_data)
    used_numbers = used_by_this_team | used_by_other_teams

    if preferred_number is not None and str(preferred_number) not in used_numbers:
        return preferred_number

    # Prefer normal-looking Cup numbers first.
    for number in range(9, 49):
        if str(number) not in used_numbers:
            return number
    for number in range(50, 99):
        if str(number) not in used_numbers:
            return number
    # Fall back to 100+ if the normal extra-car range fills up in long saves.
    for number in range(100, 200):
        if str(number) not in used_numbers:
            return number

    return max(
        [int(seat.get("number")) for team in teams for seat in team.get("seats", []) if str(seat.get("number")).isdigit()] + [0]
    ) + 1


def get_available_new_team_number(preferred_number):
    used_numbers = get_all_used_car_numbers()

    if preferred_number is not None and str(preferred_number) not in used_numbers:
        return preferred_number

    for number in range(60, 100):
        if str(number) not in used_numbers:
            return number

    for number in range(100, 200):
        if str(number) not in used_numbers:
            return number

    return max([int(number) for number in used_numbers if str(number).isdigit()] + [0]) + 1


MAX_TEAM_CARS = 4
DEFAULT_CHARTER_LIMIT = 3
MERGED_TEAM_CHARTER_LIMIT = 4
FOUR_CHARTER_EXEMPT_TEAMS = {"Hendrick Motorsports", "Joe Gibbs Racing"}


def get_team_charter_limit(team_data):
    """Return the max charters this team may hold.

    Most teams are capped at three charters. Hendrick Motorsports and Joe Gibbs
    Racing may hold four until they sell a charter. Merged teams may also keep
    up to four inherited charters so a merger can preserve combined assets, but
    they lose that grandfathered allowance if they later sell a charter. Teams
    can still operate a fourth car as a full-time open entry.
    """
    if not team_data:
        return DEFAULT_CHARTER_LIMIT
    if team_data.get("name") in FOUR_CHARTER_EXEMPT_TEAMS and not team_data.get("lost_four_charter_exemption", False):
        return 4
    if team_data.get("merged_team_four_charter_grandfathered") and not team_data.get("lost_four_charter_exemption", False):
        return MERGED_TEAM_CHARTER_LIMIT
    return DEFAULT_CHARTER_LIMIT


def mark_four_charter_exemption_lost(team_data):
    if not team_data:
        return
    if team_data.get("name") in FOUR_CHARTER_EXEMPT_TEAMS or team_data.get("merged_team_four_charter_grandfathered"):
        team_data["lost_four_charter_exemption"] = True
        team_data["merged_team_four_charter_grandfathered"] = False


def enforce_team_charter_limit(team_data):
    """Convert excess charters into full-time open cars instead of deleting them.

    This preserves the rule that teams can keep a fourth full-time car, but only
    the allowed number of those cars may be chartered.
    """
    chartered = [seat for seat in team_data.get("seats", []) if is_chartered_seat(seat)]
    limit = get_team_charter_limit(team_data)
    if len(chartered) <= limit:
        return
    chartered.sort(
        key=lambda seat: (
            seat.get("prestige", team_data.get("car_rating", 75)),
            standings.get(seat.get("driver", ""), 0),
            get_driver_rating_for_roster(seat.get("driver", "")) if "get_driver_rating_for_roster" in globals() else 0
        ),
        reverse=True
    )
    for seat in chartered[limit:]:
        set_seat_status(seat, "open")
        seat["open_full_time"] = True
        seat["charter_market_open"] = True
        seat["prestige"] = max(45, min(seat.get("prestige", team_data.get("car_rating", 75)), team_data.get("car_rating", 75) - FULL_TIME_OPEN_SEAT_CAR_RATING_PENALTY))


def trim_team_to_four_cars(team_data):
    """Hard cap each organization at four total car entries.

    Chartered cars are protected first. If a team accidentally ends up with a
    fifth extra/open/inactive entry after a charter purchase, the extra entry is
    removed instead of letting the organization expand beyond four cars.
    """
    enforce_team_charter_limit(team_data)
    seats = team_data.get("seats", [])
    if len(seats) <= MAX_TEAM_CARS:
        return

    def removal_priority(seat):
        # Remove inactive cars first, then empty part-time open cars, then other
        # open cars. Chartered cars are only removed if a corrupt save has more
        # than four chartered cars.
        if is_inactive_seat(seat):
            return 0
        if is_open_seat(seat) and not seat.get("driver"):
            return 1
        if is_open_seat(seat) and not seat.get("open_full_time", False):
            return 2
        if is_open_seat(seat):
            return 3
        return 99

    while len(seats) > MAX_TEAM_CARS:
        removable = sorted(range(len(seats)), key=lambda i: removal_priority(seats[i]))
        remove_index = removable[0]
        # If the only remaining choice is a chartered car, pick the lowest
        # prestige charter to keep the save valid instead of exceeding four cars.
        if removal_priority(seats[remove_index]) == 99:
            remove_index = min(
                range(len(seats)),
                key=lambda i: (seats[i].get("prestige", team_data.get("car_rating", 75)), standings.get(seats[i].get("driver", ""), 0))
            )
        removed = seats.pop(remove_index)
        removed_driver = removed.get("driver", "")
        if removed_driver:
            move_driver_to_free_agent_or_prospect(removed_driver, team_data.get("name", ""), reason="roster_trim")


def trim_all_teams_to_four_cars():
    for team_data in teams:
        trim_team_to_four_cars(team_data)


def initialize_extra_cars():
    existing_team_names = {team_data["name"] for team_data in teams}

    for team_data in teams:
        for seat in team_data["seats"]:
            if "entry_status" not in seat:
                set_seat_status(seat, "chartered" if seat.get("charter", seat.get("chartered", True)) else "open")

        enforce_team_charter_limit(team_data)
        trim_team_to_four_cars(team_data)

        has_extra_car = any(not is_chartered_seat(seat) for seat in team_data["seats"])
        # Only create an extra car if the team has room. If a three-car team buys
        # a charter for its fourth/open car, it should stay at four total cars —
        # no new fifth part-time car gets created.
        if not has_extra_car and len(team_data["seats"]) < MAX_TEAM_CARS:
            extra_status = "open" if team_data.get("name") in PART_TIME_OPEN_CAR_TEAMS_2026 else "inactive"
            team_data["seats"].append({
                "number": get_available_extra_number(team_data),
                "driver": "",
                "prestige": max(45, team_data.get("car_rating", 75) - 10),
                "charter": False,
                "chartered": False,
                "entry_status": extra_status,
                "open_full_time": False,
                "planned_part_time_open": extra_status == "open"
            })
        else:
            # Existing extra cars should not all become part-time by default.
            # Keep only the intended 2026 open programs open unless a later
            # charter-market event deliberately changed the seat.
            for seat in team_data["seats"]:
                if is_open_seat(seat) and not seat.get("open_full_time") and team_data.get("name") in PART_TIME_OPEN_CAR_TEAMS_2026:
                    seat["planned_part_time_open"] = True
                if is_open_seat(seat) and not seat.get("open_full_time") and team_data.get("name") not in PART_TIME_OPEN_CAR_TEAMS_2026:
                    if not (seat.get("planned_part_time_open") or seat.get("single_car_open_team") or seat.get("charter_market_open")):
                        set_seat_status(seat, "inactive")

        trim_team_to_four_cars(team_data)

    for team_info in INACTIVE_ONLY_TEAMS:
        if team_info["name"] in existing_team_names:
            continue
        teams.append({
            "name": team_info["name"],
            "short_name": TEAM_SHORT_NAMES.get(team_info["name"], team_info["name"].replace(" Racing", "")),
            "manufacturer": team_info["manufacturer"],
            "car_rating": team_info["car_rating"],
            "can_buy_charter": team_info.get("can_buy_charter", True),
            "seats": [{
                "number": get_available_new_team_number(team_info["number"]),
                "driver": "",
                "prestige": max(45, team_info["car_rating"] - 10),
                "charter": False,
                "chartered": False,
                "entry_status": "inactive",
                "open_full_time": False,
                "single_car_open_team": False,
                "planned_part_time_open": False
            }]
        })

    for team_data in teams:
        if team_data.get("name") in PART_TIME_OPEN_CAR_TEAMS_2026 or team_data.get("name") in PART_TIME_OPEN_INACTIVE_ONLY_TEAMS:
            for seat in team_data.get("seats", []):
                if is_open_seat(seat) and not seat.get("open_full_time", False):
                    seat["planned_part_time_open"] = True

    ensure_team_short_names()
    trim_all_teams_to_four_cars()

def get_team_season_points(team_data):
    total = 0
    for seat in get_full_time_seats(team_data):
        total += standings.get(seat.get("driver", ""), 0)
    return total


def get_charter_sale_candidate(exclude_teams=None):
    exclude_teams = set(exclude_teams or [])
    sellers = []
    for team_data in teams:
        if is_user_team_data(team_data):
            continue
        if team_data.get("name") in exclude_teams:
            continue
        chartered_seats = get_full_time_seats(team_data)
        sellable_chartered_seats = [seat for seat in chartered_seats if not is_pending_announced_retirement_seat(team_data, seat)]
        if not sellable_chartered_seats:
            continue
        if any(get_driver_data(seat.get("driver", "")) and get_driver_data(seat.get("driver", "")).get("is_player") for seat in chartered_seats):
            continue

        team_points = get_team_season_points(team_data)
        avg_points = team_points / max(1, len(chartered_seats))
        score = (100 - team_data.get("car_rating", 75)) + max(0, 120 - avg_points)
        if len(chartered_seats) == 1:
            score *= 0.35
        score += random.randint(-20, 20)
        sellers.append({"team": team_data, "score": score})

    if not sellers:
        return None, None

    sellers.sort(key=lambda item: item["score"], reverse=True)
    seller_team = random.choice(sellers[:min(4, len(sellers))])["team"]
    seller_seats = [
        seat for seat in get_full_time_seats(seller_team)
        if not is_pending_announced_retirement_seat(seller_team, seat)
    ]
    if not seller_seats:
        return None, None

    # Sell the least-prestigious chartered car first.
    # This keeps iconic / flagship cars with the team when possible.
    # Example: Richard Childress Racing should sell the lower-prestige charter
    # before selling the #3 if the #3 has higher prestige.
    seller_seats.sort(
        key=lambda seat: (
            seat.get("prestige", seller_team.get("car_rating", 75)),
            standings.get(seat.get("driver", ""), 0)
        )
    )
    return seller_team, seller_seats[0]


def get_charter_buyer_candidate(seller_team):
    buyers = []
    for team_data in teams:
        if team_data == seller_team or is_user_team_data(team_data):
            continue
        if get_charter_count(team_data) >= get_team_charter_limit(team_data):
            continue
        if team_data.get("can_buy_charter") is False:
            continue

        waiting_seats = [seat for seat in team_data["seats"] if is_open_seat(seat) or is_inactive_seat(seat)]
        if not waiting_seats:
            continue

        waiting_seats.sort(key=lambda seat: 0 if is_open_seat(seat) else 1)
        best_waiting_seat = waiting_seats[0]
        score = team_data.get("car_rating", 75)
        score += 18 if is_open_seat(best_waiting_seat) else 8
        if get_charter_count(team_data) == 0:
            score += 12
        score += random.randint(-15, 15)
        buyers.append({"team": team_data, "seat": best_waiting_seat, "score": score})

    if not buyers:
        return None, None

    buyers.sort(key=lambda item: item["score"], reverse=True)
    buyer = random.choice(buyers[:min(5, len(buyers))])
    return buyer["team"], buyer["seat"]



def get_active_driver_owner_candidate():
    """Pick a plausible active driver who might start an owner-driver team."""
    candidates = []
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if not is_full_time_seat(seat):
                continue
            driver_name = seat.get("driver", "")
            driver = get_driver_data(driver_name)
            if not driver or driver.get("is_player"):
                continue
            # A declared driver-owner is locked to his current organization.
            # He may retire normally, but he cannot start a second team even if
            # roster cleanup temporarily places him in another seat.
            if is_declared_driver_owner_anywhere(driver_name) or is_driver_owner_for_team(driver_name, team_data):
                continue
            # Established veterans and stars are the most believable owner-driver
            # candidates. Younger elite drivers can still appear rarely.
            score = driver.get("skill", 75) + max(0, driver.get("age", 30) - 28) * 2
            if driver.get("age", 30) >= 34:
                score += 12
            if driver.get("skill", 75) >= 90:
                score += 10
            if driver.get("contract_years", 2) <= 1:
                score += 8
            if score < 96:
                continue
            candidates.append({"team": team_data, "seat": seat, "driver": driver, "score": score + random.randint(-10, 10)})
    if not candidates:
        return None
    candidates.sort(key=lambda item: item["score"], reverse=True)
    return random.choice(candidates[:min(5, len(candidates))])


def get_unique_owner_team_name(driver_name):
    base_last_name = driver_name.split()[-1]
    options = [f"{driver_name} Racing", f"{base_last_name} Motorsports", f"{driver_name} Motorsports"]
    existing_names = {team_data.get("name") for team_data in teams}
    for option in options:
        if option not in existing_names:
            return option
    suffix = 2
    while f"{driver_name} Racing {suffix}" in existing_names:
        suffix += 1
    return f"{driver_name} Racing {suffix}"


def get_driver_last_name(driver_name):
    return str(driver_name).split()[-1].replace(".", "")

def get_driver_best_win_number(driver_name):
    number_wins = {}
    for year, races in race_winner_history.items():
        for race in races:
            if not race or race.get("winner") != driver_name:
                continue
            num = race.get("winner_number")
            if num in [None, "", "?"]:
                winner_result = next((r for r in race.get("results", []) if r.get("driver") == driver_name), {})
                num = winner_result.get("number")
            if num not in [None, "", "?"]:
                number_wins[str(num)] = number_wins.get(str(num), 0) + 1
    if number_wins:
        best = max(number_wins, key=number_wins.get)
        if best not in get_all_used_car_numbers():
            return best
    return None

def maybe_retired_driver_starts_team():
    if random.randint(1, 100) > 3:
        return False
    candidates = []
    for retired in retired_drivers_history:
        name = retired.get("name")
        stats = retired.get("stats", {})
        if not name or stats.get("wins", 0) < 5:
            continue
        # Do not let a driver who is still declared as a driver-owner for any
        # organization create another team through the retired-driver path.
        if is_declared_driver_owner_anywhere(name):
            continue
        if any(team_data.get("founder") == name or team_data.get("name", "").startswith(name) for team_data in teams):
            continue
        candidates.append(retired)
    if not candidates:
        return False
    retired = random.choice(candidates)
    founder = retired.get("name")
    seller_team, seller_seat = get_charter_sale_candidate()
    if not seller_team or not seller_seat:
        return False
    mark_four_charter_exemption_lost(seller_team)

    sold_number = seller_seat.get("number", "?")
    replaced_driver = seller_seat.get("driver", "")
    preferred_number = get_driver_best_win_number(founder) or sold_number
    new_number = get_available_new_team_number(preferred_number)
    if replaced_driver:
        move_driver_to_free_agent_or_prospect(replaced_driver, seller_team.get("name", ""), reason="charter_sale")
    seller_seat["driver"] = ""
    seller_seat["prestige"] = max(45, seller_team.get("car_rating", 75) - OPEN_SEAT_CAR_RATING_PENALTY)
    seller_seat["open_full_time"] = random.randint(1, 100) <= 35
    seller_seat["charter_market_open"] = True
    set_seat_status(seller_seat, "open")
    last_name = get_driver_last_name(founder)
    team_name = get_unique_owner_team_name(founder)
    new_team = {
        "name": team_name,
        "short_name": last_name,
        "founder": founder,
        "manufacturer": retired.get("manufacturer", random.choice(["Chevrolet", "Ford", "Toyota"])),
        "car_rating": random.randint(68, 82),
        "retired_driver_owned_team": True,
        "seats": [{
            "number": new_number,
            "driver": "",
            "prestige": random.randint(62, 82),
            "charter": True,
            "chartered": True,
            "entry_status": "chartered",
        }]
    }
    teams.append(new_team)
    trim_all_teams_to_four_cars()
    normalize_rosters()
    note = f"Retired star {founder} starts {team_name}, using #{new_number} after purchasing a charter from {seller_team['name']}."
    if replaced_driver:
        note += f" {replaced_driver} becomes a free agent."
    record_offseason_event("charter", note)
    charter_transfer_history.setdefault(current_year, []).append(note)
    return True


def maybe_active_driver_starts_team():
    """Rare offseason storyline: an active driver starts an owner-driver team.

    The driver purchases a charter from an existing team, keeps their car number,
    and moves into a new one-car chartered organization.
    """
    if random.randint(1, 100) > 4:
        return False

    candidate = get_active_driver_owner_candidate()
    if not candidate:
        return False

    driver_name = candidate["driver"]["name"]
    old_team = candidate["team"]
    old_seat = candidate["seat"]
    carried_number = old_seat.get("number")

    seller_team, seller_seat = get_charter_sale_candidate(exclude_teams={old_team.get("name")})
    if not seller_team or not seller_seat:
        return False

    mark_four_charter_exemption_lost(seller_team)

    sold_number = seller_seat.get("number", "?")
    replaced_driver = seller_seat.get("driver", "")
    keep_open_full_time = random.randint(1, 100) <= 45

    # Free the driver's old ride but do not duplicate the number. The driver
    # brings their current number to the new organization. If the old team has
    # an open/inactive extra car number, promote that number into the vacated
    # chartered seat instead of generating a random number.
    old_seat["driver"] = ""
    replacement_number = get_old_team_replacement_number_for_owner_departure(old_team, old_seat)
    old_seat["number"] = replacement_number if replacement_number is not None else get_available_extra_number(old_team)

    seller_extra_seats = [seat for seat in seller_team.get("seats", []) if seat is not seller_seat and not is_chartered_seat(seat)]
    parked_note = ""
    if seller_extra_seats:
        seller_extra_seats.sort(key=lambda seat: 0 if is_open_seat(seat) else 1)
        old_extra = seller_extra_seats[0]
        parked_note = f" and parks its former #{old_extra.get('number')} extra entry"
        set_seat_status(old_extra, "inactive")

    if not keep_open_full_time:
        if replaced_driver:
            move_driver_to_free_agent_or_prospect(replaced_driver, seller_team.get("name", ""), reason="charter_sale")
        seller_seat["driver"] = ""
    seller_seat["prestige"] = max(45, seller_team.get("car_rating", 75) - OPEN_SEAT_CAR_RATING_PENALTY)
    seller_seat["open_full_time"] = keep_open_full_time
    seller_seat["charter_market_open"] = True
    set_seat_status(seller_seat, "open")

    new_team_name = get_unique_owner_team_name(driver_name)
    new_team_rating = max(70, min(90, old_team.get("car_rating", 75) - random.randint(2, 8)))
    new_team = {
        "name": new_team_name,
        "short_name": get_driver_last_name(driver_name),
        "founder": driver_name,
        "manufacturer": old_team.get("manufacturer", candidate["driver"].get("manufacturer", "Chevrolet")),
        "car_rating": new_team_rating,
        "owner_driver_team": True,
        "seats": [{
            "number": carried_number,
            "driver": driver_name,
            "prestige": max(60, min(92, old_seat.get("prestige", new_team_rating))),
            "charter": True,
            "chartered": True,
            "entry_status": "chartered",
        }]
    }
    teams.append(new_team)
    trim_all_teams_to_four_cars()
    normalize_rosters()

    note = (
        f"\n{driver_name} starts {new_team_name}, buys a charter from {seller_team['name']}, "
        f"and takes the #{carried_number} with him as an owner-driver. "
        f"{seller_team['name']} keeps #{sold_number} as a {'full-time' if seller_seat.get('open_full_time') else 'part-time'} open car{parked_note}.\n"
    )
    if replaced_driver and not keep_open_full_time:
        note += f" {replaced_driver} becomes a free agent after the sale."
    elif replaced_driver and keep_open_full_time:
        note += f" {replaced_driver} stays in the #{sold_number} as a full-time open entry."
    record_offseason_event("charter", note)
    charter_transfer_history.setdefault(current_year, []).append(note)
    return True



def get_charter_buyer_candidate_for_closure(seller_team, preferred_manufacturer=None, used_buyer_teams=None):
    """Find a buyer for a closing team's extra charter, preferring same manufacturer."""
    used_buyer_teams = used_buyer_teams or set()
    buyer_options = []
    for team_data in teams:
        if team_data == seller_team or is_user_team_data(team_data):
            continue
        if team_data.get("name") in used_buyer_teams:
            continue
        if get_charter_count(team_data) >= get_team_charter_limit(team_data):
            continue
        waiting_seats = [seat for seat in team_data.get("seats", []) if is_open_seat(seat) or is_inactive_seat(seat)]
        if not waiting_seats:
            continue
        waiting_seats.sort(key=lambda seat: 0 if is_open_seat(seat) else 1)
        seat = waiting_seats[0]
        score = team_data.get("car_rating", 75)
        if preferred_manufacturer and team_data.get("manufacturer") == preferred_manufacturer:
            score += 35
        if is_open_seat(seat):
            score += 12
        if get_charter_count(team_data) == 0:
            score += 8
        score += random.randint(-8, 8)
        buyer_options.append({"team": team_data, "seat": seat, "score": score})
    if not buyer_options:
        return None, None
    buyer_options.sort(key=lambda item: item["score"], reverse=True)
    return buyer_options[0]["team"], buyer_options[0]["seat"]


def maybe_seller_closes_after_charter_sale(seller_team):
    """Small chance a charter seller shuts down and sells remaining charters.

    Struggling teams that have already sold one charter sometimes close entirely.
    Remaining charters are offered first to buyers from the same manufacturer,
    which keeps manufacturer pipelines more realistic.
    """
    if not seller_team or is_user_team_data(seller_team):
        return False

    remaining_charters = [seat for seat in seller_team.get("seats", []) if is_chartered_seat(seat)]
    if not remaining_charters:
        return False

    team_points = sum(standings.get(seat.get("driver", ""), 0) for seat in remaining_charters)
    avg_points = team_points / max(1, len(remaining_charters))
    close_chance = 3
    if avg_points < 60:
        close_chance += 8
    elif avg_points < 100:
        close_chance += 5
    if seller_team.get("car_rating", 75) <= 74:
        close_chance += 5
    if len(remaining_charters) == 1:
        close_chance += 4

    if random.randint(1, 100) > min(close_chance, 18):
        return False

    mark_four_charter_exemption_lost(seller_team)

    old_manufacturer = seller_team.get("manufacturer")
    used_buyers = set()
    sold_notes = []

    for seat in list(remaining_charters):
        buyer_team, buyer_seat = get_charter_buyer_candidate_for_closure(
            seller_team,
            preferred_manufacturer=old_manufacturer,
            used_buyer_teams=used_buyers
        )
        if not buyer_team or not buyer_seat:
            break

        sold_number = seat.get("number", "?")
        buyer_old_number = buyer_seat.get("number", "?")
        displaced_driver = seat.get("driver", "")

        if displaced_driver and displaced_driver not in free_agents:
            destination = move_driver_to_free_agent_or_prospect(displaced_driver, seller_team.get("name", ""), reason="team_closure")
            record_offseason_event("free_agent", f"{displaced_driver} becomes a free agent after {seller_team['name']} closes.")

        # When a team closes, the charter identity follows the sold car number.
        # Example: if the #16 charter is sold, the buyer fields the #16 instead
        # of converting one of its own open/inactive numbers into a new charter.
        set_seat_status(buyer_seat, "chartered")
        enforce_team_charter_limit(buyer_team)
        buyer_seat["number"] = sold_number

        # Park the seller's old seat after the number has moved to the buyer so
        # the closing organization does not keep racing a duplicate entry.
        set_seat_status(seat, "inactive")
        seat["driver"] = ""
        seat["number"] = buyer_old_number
        seat["open_full_time"] = False
        used_buyers.add(buyer_team.get("name"))

        note = (
            f"{seller_team['name']} closes its Cup operation and sells the #{sold_number} charter "
            f"to {buyer_team['name']}, which keeps the #{sold_number} car number."
        )
        sold_notes.append(note)
        record_offseason_event("charter", note)
        charter_transfer_history.setdefault(current_year, []).append(note)

    if sold_notes:
        for seat in seller_team.get("seats", []):
            if not is_chartered_seat(seat):
                set_seat_status(seat, "inactive")
                seat["driver"] = ""
                seat["open_full_time"] = False
        normalize_rosters()
        return True
    return False



def close_zero_charter_team(team_data, reason="lost its final charter"):
    """Close a team that no longer owns any charters.

    This is separate from full charter-sale closures because a zero-charter team
    has nothing left to sell. It simply parks every remaining open/inactive car
    and releases any drivers still attached to those entries.
    """
    if not team_data or is_user_team_data(team_data) or team_data.get("closed"):
        return False
    if get_charter_count(team_data) > 0:
        return False

    team_name = team_data.get("name", "Unknown Team")
    displaced_drivers = []
    active_numbers = []
    for seat in team_data.get("seats", []):
        if is_chartered_seat(seat):
            continue
        if not is_inactive_seat(seat):
            active_numbers.append(str(seat.get("number", "?")))
        driver_name = seat.get("driver", "")
        if driver_name:
            displaced_drivers.append(driver_name)
            move_driver_to_free_agent_or_prospect(driver_name, team_name, reason="zero_charter_team_closure")
        seat["driver"] = ""
        seat["open_full_time"] = False
        seat["charter_market_open"] = False
        seat.pop("planned_part_time_open", None)
        seat.pop("single_car_open_team", None)
        set_seat_status(seat, "inactive")

    team_data["closed"] = True
    team_data["closed_reason"] = reason

    if active_numbers:
        car_text = ", ".join(f"#{number}" for number in active_numbers)
        note = f"{team_name} shuts down its remaining {car_text} open car{'s' if len(active_numbers) != 1 else ''} after {reason}."
    else:
        note = f"{team_name} shuts down after {reason}."
    record_offseason_event("charter", note)
    charter_transfer_history.setdefault(current_year, []).append(note)

    for driver_name in displaced_drivers:
        record_offseason_event("free_agent", f"{driver_name} becomes a free agent after {team_name} shuts down.")
    return True


def maybe_zero_charter_teams_close():
    """Give teams without charters a higher end-of-season closure chance."""
    closed_any = False
    for team_data in list(teams):
        if not team_data or is_user_team_data(team_data) or team_data.get("closed"):
            continue
        if get_charter_count(team_data) > 0:
            continue
        active_open_seats = [
            seat for seat in team_data.get("seats", [])
            if not is_inactive_seat(seat) and not is_chartered_seat(seat)
        ]
        if not active_open_seats:
            continue

        # Zero-charter teams are fragile, especially if they are not full-time,
        # have low ratings, or have just lost their last charter. Keep the chance
        # below certainty so some independents can survive long-term.
        close_chance = 18
        if not any(seat.get("open_full_time") for seat in active_open_seats):
            close_chance += 12
        if team_data.get("car_rating", 75) <= 70:
            close_chance += 10
        elif team_data.get("car_rating", 75) <= 76:
            close_chance += 5
        if any(seat.get("charter_market_open") for seat in active_open_seats):
            close_chance += 8
        if len(active_open_seats) == 1:
            close_chance += 4

        if random.randint(1, 100) <= min(close_chance, 45):
            if close_zero_charter_team(team_data, reason="running without a charter"):
                closed_any = True

    if closed_any:
        normalize_rosters()
    return closed_any

def count_manufacturer_charters(manufacturer):
    return sum(
        1
        for team_data in teams
        if team_data.get("manufacturer") == manufacturer
        for seat in team_data.get("seats", [])
        if is_chartered_seat(seat)
    )


def process_manufacturers_with_zero_charters():
    """Officially remove any manufacturer that has lost all charters."""
    active_manufacturers = {
        team_data.get("manufacturer")
        for team_data in teams
        if team_data.get("manufacturer")
    }
    for manufacturer in sorted(active_manufacturers):
        if manufacturer in manufacturers_left_nascar:
            continue
        if count_manufacturer_charters(manufacturer) > 0:
            continue

        affected_teams = [
            team_data for team_data in teams
            if team_data.get("manufacturer") == manufacturer and not is_user_team_data(team_data)
        ]
        if not affected_teams:
            continue

        manufacturers_left_nascar.append(manufacturer)
        headline = f"{manufacturer} leaves NASCAR after {current_year} after losing its final charter"
        record_offseason_event("manufacturer", headline)
        manufacturer_change_history.setdefault(current_year, []).append(headline)

        for team_data in affected_teams:
            if is_extra_manufacturer_factory_team(team_data):
                close_factory_team_after_manufacturer_exit(team_data, manufacturer)
                continue

            new_manufacturer = choose_replacement_manufacturer_for_departing_team(team_data, manufacturer)
            if not new_manufacturer:
                continue
            old_manufacturer = team_data.get("manufacturer", manufacturer)
            team_data["manufacturer"] = new_manufacturer
            for seat in team_data.get("seats", []):
                driver = get_driver_data(seat.get("driver", ""))
                if driver:
                    driver["manufacturer"] = new_manufacturer
            if any(not is_inactive_seat(seat) for seat in team_data.get("seats", [])):
                note = f"{team_data['name']} switches from {old_manufacturer} to {new_manufacturer}"
                record_offseason_event("manufacturer", note)
                manufacturer_change_history.setdefault(current_year, []).append(note)


def run_charter_market():
    initialize_extra_cars()

    # Team mergers are part of the charter-market/ownership phase. This call was
    # previously missing, so merger logic existed but almost never ran.
    if maybe_merge_struggling_teams():
        trim_all_teams_to_four_cars()
        process_manufacturers_with_zero_charters()
        normalize_rosters()
        return

    if maybe_active_driver_starts_team():
        return

    if random.randint(1, 100) > 45:
        print("\nNo charters changed hands this offseason.\n")
        return

    seller_team, seller_seat = get_charter_sale_candidate()
    buyer_team, buyer_seat = get_charter_buyer_candidate(seller_team)

    if not seller_team or not seller_seat or not buyer_team or not buyer_seat:
        print("\nNo charter transfer market formed this offseason.")
        return

    mark_four_charter_exemption_lost(seller_team)

    sold_number = seller_seat.get("number", "?")
    bought_number = buyer_seat.get("number", "?")
    replaced_driver = seller_seat.get("driver", "")

    # After selling a charter, the seller's old car can now have three outcomes:
    # 1) remain a full-time open car, 2) drop to a part-time open car, or
    # 3) shut down entirely. Older versions only allowed the first two, which
    # left too many zero-charter teams lingering forever as open entries.
    seller_post_sale_roll = random.randint(1, 100)
    if seller_post_sale_roll <= 38:
        seller_post_sale_status = "full_time_open"
    elif seller_post_sale_roll <= 78:
        seller_post_sale_status = "part_time_open"
    else:
        seller_post_sale_status = "shutdown"
    keep_open_full_time = seller_post_sale_status == "full_time_open"
    seller_shuts_sold_car = seller_post_sale_status == "shutdown"

    # The seller keeps the car number attached to the team as its open entry.
    # Example: if the #51 charter is sold while the team also has a #52 open car,
    # the #51 becomes the open car and the old #52 extra entry is parked/inactive.
    old_seller_extra_number = None
    seller_extra_seats = [
        seat for seat in seller_team.get("seats", [])
        if seat is not seller_seat and not is_chartered_seat(seat)
    ]
    if seller_extra_seats:
        seller_extra_seats.sort(key=lambda seat: 0 if is_open_seat(seat) else 1)
        seller_extra_seat = seller_extra_seats[0]
        old_seller_extra_number = seller_extra_seat.get("number")
        set_seat_status(seller_extra_seat, "inactive")

    if seller_shuts_sold_car:
        if replaced_driver:
            move_driver_to_free_agent_or_prospect(replaced_driver, seller_team.get("name", ""), reason="charter_sale_shutdown")
        seller_seat["driver"] = ""
        seller_seat["number"] = sold_number
        seller_seat["open_full_time"] = False
        seller_seat["charter_market_open"] = False
        seller_seat.pop("planned_part_time_open", None)
        seller_seat.pop("single_car_open_team", None)
        set_seat_status(seller_seat, "inactive")
    else:
        if not keep_open_full_time:
            if replaced_driver:
                move_driver_to_free_agent_or_prospect(replaced_driver, seller_team.get("name", ""), reason="charter_sale")
            seller_seat["driver"] = ""
        seller_seat["number"] = sold_number
        seller_seat["prestige"] = max(45, min(seller_seat.get("prestige", seller_team.get("car_rating", 75)), seller_team.get("car_rating", 75) - OPEN_SEAT_CAR_RATING_PENALTY))
        seller_seat["open_full_time"] = keep_open_full_time
        seller_seat["charter_market_open"] = True
        set_seat_status(seller_seat, "open")

    set_seat_status(buyer_seat, "chartered")
    enforce_team_charter_limit(buyer_team)
    active_numbers = get_all_used_car_numbers(exclude_team=buyer_team)
    buyer_team_numbers = {str(seat.get("number")) for seat in buyer_team.get("seats", []) if seat is not buyer_seat and not is_inactive_seat(seat)}
    if str(buyer_seat.get("number")) in active_numbers or str(buyer_seat.get("number")) in buyer_team_numbers:
        buyer_seat["number"] = get_available_extra_number(buyer_team)

    if seller_shuts_sold_car:
        seller_number_note = f"{seller_team['name']} shuts down the #{sold_number} car after selling its charter"
    else:
        seller_open_status = "full-time open car" if seller_seat.get("open_full_time") else "part-time car"
        seller_number_note = f"{seller_team['name']} keeps the #{sold_number} as a {seller_open_status}"

    charter_note = (
        f"CHARTER SALE: {buyer_team['name']} buys a charter for the #{bought_number} car. "
        f"{seller_number_note}."
    )
    record_offseason_event("charter", charter_note)
    charter_transfer_history.setdefault(current_year, []).append(charter_note)
    if replaced_driver and seller_shuts_sold_car:
        record_offseason_event("free_agent", f"{replaced_driver} becomes a free agent after {seller_team['name']} shuts down the #{sold_number} car following its charter sale.")
    elif replaced_driver and not keep_open_full_time:
        record_offseason_event("free_agent", f"{replaced_driver} becomes a free agent after the #{sold_number} charter sale.")
    elif replaced_driver and keep_open_full_time:
        record_offseason_event("charter", f"{replaced_driver} stays with the #{sold_number} as it continues as a full-time open car.")

    trim_all_teams_to_four_cars()
    maybe_seller_closes_after_charter_sale(seller_team)
    maybe_zero_charter_teams_close()
    process_manufacturers_with_zero_charters()
    normalize_rosters()


initialize_extra_cars()



def create_team():          # Function for user to create a custom team
    team = {}

    team_name = input("Enter your team name: ")
    team["number"] = input("Enter your team's car number: ")
    driver_name = input("Enter your driver's name: ")

    team["team_name"] = team_name
    team["driver"] = driver_name
    team["budget"] = 500000
    team["car_rating"] = 70
    
    drivers.append({
    	"name": driver_name,
    	"age": 25,
    	"skill": 65,
    	"consistency": 71,
    	"aggression": 72,
    	"intermediate": 75,
    	"short_track": 75,
    	"superspeedway": 75,
    	"road_course": 75,
    	"contract_years": 3,
    	"sponsor": "Local Sponsor",
    	"is_player": True
    })

    teams.append({
        "name": team_name,
        "manufacturer": "Chevrolet",
        "player_team": True,
        "contract_years": 3,
        "car_rating": 70,
        "seats": [{
        	"number": int(team["number"]),
        	"driver": driver_name,
        	"prestige": 60,
        	# The user team now begins as a full-time open team.
        	# It attempts every race, but it does not own a charter until the
        	# player buys one from the Upgrade Team menu.
        	"chartered": False,
            "charter": False,
            "entry_status": "open",
            "open_full_time": True,
            "player_team": True
        }]
    })

    initialize_extra_cars()

    return team




def format_driver_with_number(driver_name):
    number = get_driver_number(driver_name) if 'get_driver_number' in globals() else "??"
    if number == "??":
        return driver_name
    return f"#{number} {driver_name}"


def get_recent_race_result(offset=1):
    """Return a saved race result from the current season, counting backward."""
    if 'current_race' not in globals():
        return None
    race_index = current_race - offset
    if race_index < 0 or race_index >= len(race_history):
        return None
    return race_history[race_index]


def get_current_winning_streak():
    """Return (driver, streak length) if someone has won at least two straight races."""
    if 'current_race' not in globals() or current_race <= 1:
        return None, 0
    streak_driver = None
    streak = 0
    for race_index in range(current_race - 1, -1, -1):
        race = race_history[race_index]
        if not race:
            break
        winner = race.get("winner")
        if not streak_driver:
            streak_driver = winner
            streak = 1
        elif winner == streak_driver:
            streak += 1
        else:
            break
    if streak >= 2:
        return streak_driver, streak
    return None, 0


def get_news_eligible_driver_names():
    """Drivers eligible to appear in NASCAR News headlines."""
    if 'get_full_time_driver_names' in globals():
        names = get_full_time_driver_names()
        if names:
            return names
    return get_active_driver_names() if 'get_active_driver_names' in globals() else {driver.get("name") for driver in drivers}


def story_mentions_open_driver(story):
    if not story:
        return False
    open_names = get_open_driver_names() if 'get_open_driver_names' in globals() else (get_part_time_driver_names() if 'get_part_time_driver_names' in globals() else set())
    return any(name and name in story for name in open_names)


def get_news_sorted_standings():
    require_start = ('current_race' in globals() and current_race > 0)
    news_eligible_names = get_news_eligible_driver_names()
    if 'get_current_sorted_standings' in globals():
        entries = get_current_sorted_standings(eligible_only=False, require_start=require_start)
        entries = [entry for entry in entries if entry.get("driver") in news_eligible_names]
        if entries:
            return entries
    entries = []
    active_names = news_eligible_names
    for driver_name, points in standings.items():
        if driver_name not in active_names:
            continue
        entries.append({
            "driver": driver_name,
            "points": points,
            "team": get_driver_team_name(driver_name) if 'get_driver_team_name' in globals() else "Unknown",
            "number": get_driver_number(driver_name) if 'get_driver_number' in globals() else "??",
            "starts": season_stats.get(driver_name, {}).get("starts", 0),
        })
    entries.sort(key=lambda entry: get_standings_sort_value(entry["driver"], entry["points"]))
    for position, entry in enumerate(entries, start=1):
        entry["position"] = position
    return entries


def build_points_battle_news(sorted_standings):
    if sorted_standings and all(entry.get("points", 0) == 0 for entry in sorted_standings):
        return "The points picture is still wide open as teams look for an early-season breakthrough."

    close_battles = []
    for i in range(len(sorted_standings) - 1):
        first = sorted_standings[i]
        second = sorted_standings[i + 1]
        gap = first["points"] - second["points"]
        if gap <= 18:
            place = i + 1
            if place == 1:
                position_text = "the points lead"
            else:
                position_text = f"{place}{get_ordinal_suffix(place)} in points"
            close_battles.append(
                f"{first['driver']} and {second['driver']} are locked in a tight battle for {position_text}, only {gap} points apart."
            )
    if close_battles:
        return random.choice(close_battles)
    if len(sorted_standings) >= 3:
        leader = sorted_standings[0]
        second = sorted_standings[1]
        third = sorted_standings[2]
        return f"{leader['driver']} enters the week leading {second['driver']} by {leader['points'] - second['points']} points and {third['driver']} by {leader['points'] - third['points']} points."
    return "The points picture is still taking shape early in the season."


def get_ordinal_suffix(number):
    if 10 <= number % 100 <= 20:
        return "th"
    return {1: "st", 2: "nd", 3: "rd"}.get(number % 10, "th")


def build_social_media_news():
    last_race = get_recent_race_result(1)
    if last_race and last_race.get("results") and len(last_race["results"]) >= 12:
        candidates = last_race["results"][:18]
        driver_a = random.choice(candidates)["driver"]
        driver_b = random.choice([r for r in candidates if r.get("driver") != driver_a])["driver"]
        race_name = last_race.get("race_name", last_race.get("track", "last week's race"))
        return f"{driver_a} criticized {driver_b} this week after a dust-up at {race_name}."
    active_names = list(get_news_eligible_driver_names())
    if len(active_names) >= 2:
        driver_a, driver_b = random.sample(active_names, 2)
        return f"{driver_a} and {driver_b} traded comments with reporters this week as garage-area tensions continue to build."
    return "Garage-area tempers are quiet this week, but several teams are watching each other closely."


def build_retirement_news():
    older_drivers = []
    active_names = get_news_eligible_driver_names()
    for driver in drivers:
        if driver.get("name") in active_names and driver.get("age", 0) >= 39:
            older_drivers.append(driver)
    if older_drivers:
        driver = random.choice(older_drivers)
        return f"{driver['name']} is reportedly considering retirement after this season, though the veteran has not made a final decision."
    return "Several veteran drivers are weighing their long-term futures as silly season rumors begin to build."


def build_winning_streak_news():
    streak_driver, streak = get_current_winning_streak()
    if streak_driver and 'current_race' in globals() and current_race < len(schedule):
        next_race = get_race_display_name(schedule[current_race]) if 'get_race_display_name' in globals() else schedule[current_race].get("name", "this week's race")
        return f"{streak_driver}'s team looks to extend their winning streak this week to {streak + 1} races at {next_race}."
    recent = get_recent_race_result(1)
    if recent:
        return f"{recent.get('winner', 'The latest winner')} looks to carry momentum into the next race after winning the {recent.get('race_name', recent.get('track', 'last week'))}."
    return "Every team enters the new season looking for early momentum before the points picture settles in."


def build_chase_bubble_news(sorted_standings):
    if 'current_race' in globals() and current_race == 0:
        return "The Chase battle has not started yet, but teams know every point from Daytona forward could matter."
    if chase_active:
        chase_entries = [entry for entry in sorted_standings if entry.get("driver") in chase_field]
        if len(chase_entries) >= 2:
            leader = chase_entries[0]
            second = chase_entries[1]
            return f"The Chase battle is tightening as {leader['driver']} leads {second['driver']} by {leader['points'] - second['points']} points among championship contenders."
        return "The Chase field is set, and every playoff mistake could reshape the championship fight."
    if 'current_race' in globals() and current_race < REGULAR_SEASON_RACES and len(sorted_standings) >= CHASE_FIELD_SIZE + 1:
        fifteenth = sorted_standings[14]
        sixteenth = sorted_standings[15]
        seventeenth = sorted_standings[16]
        gap = sixteenth["points"] - seventeenth["points"]
        return f"{fifteenth['driver']} and {sixteenth['driver']} currently hold the final Chase spots over {seventeenth['driver']} by {gap} points."
    return "The Chase picture remains fluid as teams try to position themselves for the postseason."


def build_upcoming_race_news():
    if 'current_race' not in globals() or current_race >= len(schedule):
        return "The regular season is complete, and teams are already turning their attention toward the offseason."
    race = schedule[current_race]
    race_name = get_race_display_name(race) if 'get_race_display_name' in globals() else race.get("name", "the next race")
    track_type = race.get("type", "")
    if track_type == "superspeedway":
        return f"The garage is bracing for chaos in the {race_name}, pack racing could make for a surprise winner."
    if track_type == "road_course":
        road_aces = sorted(drivers, key=lambda d: d.get("road_course", 0), reverse=True)[:5]
        if road_aces:
            pick = random.choice(road_aces)
            return f"Road-course specialists are gearing up for the {race_name}, with {pick['name']} viewed as one of the drivers to beat."
    if track_type == "short_track":
        return f"Short-track tempers could flare in the {race_name}, especially among drivers fighting around the Chase cutline."
    return f"Teams are preparing for the {race_name}, a race that could reward long-run speed and clean execution."


def get_news_all_manufacturers():
    makes = set()
    for team_data in teams:
        make = team_data.get("manufacturer")
        if make:
            makes.add(make)
    for driver in drivers:
        make = driver.get("manufacturer")
        if make:
            makes.add(make)
    for prospect in prospects:
        make = prospect.get("manufacturer")
        if make:
            makes.add(make)
    if 'AVAILABLE_NEW_MANUFACTURERS' in globals():
        for make in AVAILABLE_NEW_MANUFACTURERS:
            makes.add(make)
    return sorted(makes)


def get_news_active_team_list(require_chartered=True):
    team_list = []
    for team_data in teams:
        visible_seats = [seat for seat in team_data.get("seats", []) if not is_inactive_seat(seat)] if 'is_inactive_seat' in globals() else team_data.get("seats", [])
        chartered_seats = [seat for seat in team_data.get("seats", []) if is_chartered_seat(seat)] if 'is_chartered_seat' in globals() else [seat for seat in team_data.get("seats", []) if seat.get("charter", True)]
        if require_chartered and not chartered_seats:
            continue
        if not visible_seats:
            continue
        team_list.append(team_data)
    return team_list


def get_news_struggling_drivers(sorted_standings, limit=12):
    if not sorted_standings:
        return []
    active_names = get_news_eligible_driver_names()
    candidates = []
    for entry in sorted_standings:
        name = entry.get("driver")
        starts = season_stats.get(name, {}).get("starts", entry.get("starts", 0))
        if name in active_names and starts > 0:
            driver_data = get_driver_data(name) if 'get_driver_data' in globals() else None
            if driver_data and driver_data.get("is_player"):
                continue
            candidates.append(entry)
    return candidates[-limit:]


def build_manufacturer_switch_rumor_news():
    team_list = get_news_active_team_list(require_chartered=True)
    if not team_list:
        return None
    team_data = random.choice(team_list)
    current_make = team_data.get("manufacturer", "Unknown")
    possible_makes = [make for make in get_news_all_manufacturers() if make != current_make]
    if not possible_makes:
        return None
    new_make = random.choice(possible_makes)
    return f"{team_data['name']} is considering switching manufacturers to {new_make} next year, according to garage rumors."


def build_prospect_interest_news():
    if not prospects:
        return None
    strong_prospects = sorted(
        prospects,
        key=lambda p: (p.get("skill", 0), p.get("consistency", 0), -p.get("age", 99)),
        reverse=True
    )[:18]
    if not strong_prospects:
        return None
    prospect = random.choice(strong_prospects)
    series_name = "Truck Series" if prospect.get("age", 99) <= 22 and random.randint(1, 100) <= 65 else "National Series"
    development_team = get_prospect_interest_label(prospect)
    if development_team == "Cup":
        return f"{prospect['name']} is making waves in the {series_name}, drawing interest from Cup teams."
    return f"{prospect['name']} is making waves in the {series_name}, drawing interest from {development_team}."


def build_hot_seat_news(sorted_standings):
    struggling = get_news_struggling_drivers(sorted_standings)
    if struggling:
        entry = random.choice(struggling)
        return f"{entry['driver']} is on the hot seat after a disappointing run of results."
    return None


def build_contract_interest_news():
    candidates = []
    active_names = get_news_eligible_driver_names()
    for driver in drivers:
        name = driver.get("name")
        if name not in active_names:
            continue
        if driver.get("contract_years", 99) == 1:
            current_team = get_driver_team_name(name) if 'get_driver_team_name' in globals() else "Unknown"
            if current_team and current_team != "Free Agent" and current_team != "Unknown":
                candidates.append((driver, current_team))
    if not candidates:
        return None
    driver, current_team = random.choice(candidates)
    other_teams = [team_data["name"] for team_data in get_news_active_team_list(require_chartered=True) if team_data.get("name") != current_team]
    if not other_teams:
        return None
    interest_team = random.choice(other_teams)
    return f"{driver['name']}, in the tense negotiations with {current_team}, drawing interest from other teams including {interest_team}."


def build_pit_crew_swap_news():
    candidate_teams = []
    for team_data in get_news_active_team_list(require_chartered=True):
        active_seats = [seat for seat in team_data.get("seats", []) if not is_inactive_seat(seat)] if 'is_inactive_seat' in globals() else team_data.get("seats", [])
        if len(active_seats) >= 2:
            candidate_teams.append((team_data, active_seats))
    if not candidate_teams:
        return None
    team_data, seats = random.choice(candidate_teams)
    seat_a, seat_b = random.sample(seats, 2)
    return f"{team_data['name']} is swapping pit crews for the #{seat_a.get('number', '?')} and #{seat_b.get('number', '?')} teams after a series of costly errors last week."


def build_new_crew_chief_news(sorted_standings):
    struggling = get_news_struggling_drivers(sorted_standings)
    if struggling:
        entry = random.choice(struggling)
        return f"{entry['driver']} has a new crew chief this week; we’ll see if results improve."
    return None


def build_charter_seller_news(sorted_standings):
    team_candidates = []
    for team_data in get_news_active_team_list(require_chartered=True):
        chartered_seats = [seat for seat in team_data.get("seats", []) if is_chartered_seat(seat)] if 'is_chartered_seat' in globals() else team_data.get("seats", [])
        if not chartered_seats:
            continue
        team_points = sum(standings.get(seat.get("driver", ""), 0) for seat in chartered_seats)
        avg_points = team_points / max(1, len(chartered_seats))
        score = (100 - team_data.get("car_rating", 75)) + max(0, 120 - avg_points) + random.randint(-15, 15)
        if len(chartered_seats) == 1:
            score *= 0.5
        team_candidates.append((score, team_data))
    if not team_candidates:
        return None
    team_candidates.sort(key=lambda item: item[0], reverse=True)
    team_data = random.choice(team_candidates[:min(5, len(team_candidates))])[1]
    return f"{team_data['name']} could be a seller in this offseason's' charter market if results do not improve."


def build_inactive_team_charter_news():
    inactive_candidates = []
    for team_data in teams:
        seats = team_data.get("seats", [])
        if seats and all(is_inactive_seat(seat) for seat in seats):
            inactive_candidates.append(team_data)
    if inactive_candidates:
        team_data = random.choice(inactive_candidates)
        return f"{team_data['name']} is rumored to be interested in purchasing a charter and entering the Cup Series."
    return None


def build_additional_realistic_news(sorted_standings):
    options = []
    recent = get_recent_race_result(1)
    if recent and recent.get("results"):
        results = recent["results"]
        winner = recent.get("winner") or results[0].get("driver")
        race_name = recent.get("race_name", recent.get("track", "last week"))
        options.append(f"{winner} remains the talk of the garage after last week's win in the {race_name}.")
        options.append(f"Teams are still breaking down late-race strategy from the {race_name}.")
        if len(results) >= 30:
            rebound_driver = random.choice(results[-12:]).get("driver")
            options.append(f"{rebound_driver} is looking to rebound this week after a frustrating finish in the {race_name}.")
        top_ten = results[:10]
        if top_ten:
            surprise = random.choice(top_ten).get("driver")
            options.append(f"{surprise}'s strong run last week has rival teams paying closer attention.")
            options.append(f"{surprise} is earning more respect in the garage after another competitive run.")
        if len(results) >= 2:
            runner_up = results[1].get("driver")
            options.append(f"{runner_up} says the team is close to breaking through after coming up short in the {race_name}.")
    if sorted_standings and len(sorted_standings) >= 10:
        climber = random.choice(sorted_standings[:10])
        options.append(f"{climber['driver']} is quietly building one of the most consistent seasons in the garage.")
        bubble_pick = random.choice(sorted_standings[8:min(18, len(sorted_standings))])
        options.append(f"{bubble_pick['driver']} is trying to protect every point as the Chase picture tightens.")
        if len(sorted_standings) >= 20:
            midpack_pick = random.choice(sorted_standings[12:20])
            options.append(f"{midpack_pick['driver']}'s team is searching for more speed before the summer stretch.")
    if 'current_race' in globals() and current_race < len(schedule):
        race = schedule[current_race]
        race_name = get_race_display_name(race) if 'get_race_display_name' in globals() else race.get("name", "this week")
        if race.get("type") == "road_course":
            eligible = get_news_eligible_driver_names()
            road_pool = [driver for driver in drivers if driver.get("name") in eligible]
            road_pick = random.choice(sorted(road_pool or drivers, key=lambda d: d.get("road_course", 0), reverse=True)[:8])
            options.append(f"Road course specialist {road_pick['name']} could be a spoiler in the {race_name}.")
            options.append(f"Several teams are bringing road-course-specific setup packages to the {race_name}.")
        elif race.get("type") == "superspeedway":
            options.append(f"Several underdog teams believe the {race_name} could be their best chance to steal a win this season.")
            options.append(f"Spotters are expected to play a major role as teams prepare for pack racing in the {race_name}.")
        elif race.get("type") == "short_track":
            options.append(f"Brake wear and track position are major garage talking points heading into the {race_name}.")
            options.append(f"Several drivers expect tempers to flare under the lights at the {race_name}.")
        else:
            options.append(f"Clean air and pit-road execution are expected to decide the {race_name}.")
            options.append(f"Teams with strong intermediate-track programs are circling the {race_name} as a statement opportunity.")

    active_teams = get_news_active_team_list(require_chartered=True) if 'get_news_active_team_list' in globals() else teams
    if active_teams:
        team_data = random.choice(active_teams)
        options.append(f"{team_data['name']} is rumored to be evaluating pit crew changes after recent results.")
        options.append(f"{team_data['name']} engineers are optimistic about a new setup direction.")
        if team_data.get("car_rating", 75) >= 88:
            options.append(f"{team_data['name']} continues to set the benchmark in weekly preparation.")
        elif team_data.get("car_rating", 75) <= 76:
            options.append(f"{team_data['name']} is searching for long-run speed as pressure builds inside the shop.")

    high_skill_low_team = []
    for driver in drivers:
        name = driver.get("name")
        if not name or name not in get_news_eligible_driver_names():
            continue
        team_name = get_driver_team_name(name) if 'get_driver_team_name' in globals() else ""
        team_data = next((team for team in teams if team.get("name") == team_name), None)
        if team_data and driver.get("skill", 70) >= 86 and team_data.get("car_rating", 75) <= 80:
            high_skill_low_team.append((driver, team_data))
    if high_skill_low_team:
        driver, team_data = random.choice(high_skill_low_team)
        options.append(f"Garage insiders believe {driver['name']} could draw interest from stronger teams if {team_data['name']} cannot improve.")

    if driver_injuries:
        injured_name = random.choice(list(driver_injuries.keys()))
        info = driver_injuries[injured_name]
        options.append(f"{format_driver_with_number(injured_name)} remains sidelined with {info.get('races_left', 0)} race{'s' if info.get('races_left', 0) != 1 else ''} left before a possible return.")

    if not options:
        return None
    return random.choice(options)




def build_rookie_of_year_battle_news(sorted_standings):
    rookie_entries = [entry for entry in sorted_standings if is_rookie_driver(entry.get("driver"))]
    if len(rookie_entries) >= 2:
        leader = rookie_entries[0]
        challenger = rookie_entries[1]
        gap = leader.get("points", 0) - challenger.get("points", 0)
        if gap <= 25:
            return f"{format_driver_name(leader['driver'])} leads {format_driver_name(challenger['driver'])} by {gap} points in a tight Rookie of the Year battle."
        return f"{format_driver_name(leader['driver'])} is beginning to separate from the rookie class in the Rookie of the Year standings."
    if len(rookie_entries) == 1:
        rookie = rookie_entries[0]
        return f"{format_driver_name(rookie['driver'])} is carrying the rookie banner this season and continues to gain Cup Series experience."
    rookie_prospects = [p for p in prospects if p.get("skill", 0) >= 82]
    if rookie_prospects:
        prospect = random.choice(rookie_prospects[:min(8, len(rookie_prospects))])
        return f"Cup teams are already watching {prospect['name']} as a future Rookie of the Year contender."
    return None

def generate_weekly_nascar_news():
    sorted_standings = get_news_sorted_standings()
    story_builders = [
        lambda: build_points_battle_news(sorted_standings),
        build_social_media_news,
        build_retirement_news,
        build_winning_streak_news,
        lambda: build_chase_bubble_news(sorted_standings),
        lambda: build_rookie_of_year_battle_news(sorted_standings),
        build_upcoming_race_news,
        build_manufacturer_switch_rumor_news,
        build_prospect_interest_news,
        lambda: build_hot_seat_news(sorted_standings),
        build_contract_interest_news,
        build_pit_crew_swap_news,
        lambda: build_new_crew_chief_news(sorted_standings),
        lambda: build_charter_seller_news(sorted_standings),
        build_inactive_team_charter_news,
        build_injury_recovery_news,
        build_suspension_news,
        lambda: build_additional_realistic_news(sorted_standings),
    ]
    random.shuffle(story_builders)
    stories = []
    seen = set()
    for builder in story_builders:
        try:
            story = builder()
        except Exception:
            continue
        if story and story not in seen and not story_mentions_open_driver(story):
            stories.append(story)
            seen.add(story)
        if len(stories) >= random.choice([2, 3]):
            break
    while len(stories) < 2:
        fallback = build_upcoming_race_news()
        if fallback in seen or story_mentions_open_driver(fallback):
            fallback = "Rumors are picking up in the garage as teams evaluate their speed, drivers, and long-term plans."
        stories.append(fallback)
        seen.add(fallback)
    return stories[:3]


def view_nascar_news():
    global nascar_news_cache
    race_index = current_race if 'current_race' in globals() else 0
    if (
        nascar_news_cache.get("year") != current_year
        or nascar_news_cache.get("race_index") != race_index
        or not nascar_news_cache.get("stories")
    ):
        nascar_news_cache = {
            "year": current_year,
            "race_index": race_index,
            "stories": generate_weekly_nascar_news()
        }

    if race_index < len(schedule):
        race_name = get_race_display_name(schedule[race_index]) if 'get_race_display_name' in globals() else schedule[race_index].get("name", "Next Race")
        print(f"\n=== NASCAR News | {current_year} Race Week {race_index + 1}: {race_name} ===")
    else:
        print(f"\n=== NASCAR News | {current_year} Offseason ===")

    for i, story in enumerate(nascar_news_cache.get("stories", []), start=1):
        print(f"- {story}")

def menu():                 # Function for main menu
    print(f"\n=== NASCAR TEAM MANAGER | {current_year} ===")
    print(f"--------------------------------------------")
    if 'current_race' in globals() and current_race < len(schedule):
        next_race = schedule[current_race]
        print(f"Next Race: Race #{current_race + 1} - {get_race_display_name(next_race)}\n")
    elif 'current_race' in globals():
        print(f"{current_year} Season Complete \n")
    print("1. View Teams, Drivers, Ratings")
    print("2. Upgrade Team")
    print("3. Race weekend")
    print("4. View standings")
    print("5. View schedule")
    print("6. View history")
    print("7. NASCAR News")
    print("8. Skip Ahead")
    print("9. Exit")




def sort_car_number_value(number):
    """Sort car numbers numerically for roster-style displays.

    Handles normal integers plus string numbers like "00" or "07".
    Non-numeric values are placed after numeric car numbers.
    """
    raw = str(number).replace("#", "").strip()
    if raw.isdigit():
        return int(raw)
    return 999


def get_team_view_rating(team_data, visible_seats=None):
    """Return the numeric rating used to sort teams in the View Teams menu."""
    raw_team_rating = team_data.get("car_rating", None)
    try:
        return float(raw_team_rating)
    except (TypeError, ValueError):
        pass

    if visible_seats is None:
        visible_seats = [
            seat for seat in team_data.get("seats", [])
            if (get_seat_status(seat) if 'get_seat_status' in globals() else ("chartered" if seat.get("charter") else "open")) != "inactive"
        ]

    driver_ratings = []
    for seat in visible_seats:
        driver_name = seat.get("driver", "")
        if not driver_name:
            continue
        driver_data = get_driver_data(driver_name) if 'get_driver_data' in globals() else next((d for d in drivers if d["name"] == driver_name), None)
        if not driver_data:
            continue
        try:
            driver_ratings.append(float(driver_data.get("skill", 0)))
        except (TypeError, ValueError):
            continue

    if driver_ratings:
        return sum(driver_ratings) / len(driver_ratings)

    return 0.0


def view_teams():        # Function shows team info
    print("\n=== NASCAR CUP SERIES TEAMS ===")

    visible_team_rows = []
    for team_data in teams:
        visible_seats = [
            seat for seat in team_data.get("seats", [])
            if (get_seat_status(seat) if 'get_seat_status' in globals() else ("chartered" if seat.get("charter") else "open")) != "inactive"
        ]

        # Hide teams that only have inactive cars. These teams can still exist in the
        # charter-transfer system, but they should not clutter the View Teams menu.
        if not visible_seats:
            continue

        visible_seats = sorted(visible_seats, key=lambda seat: sort_car_number_value(seat.get("number", "?")))
        visible_team_rows.append({
            "team": team_data,
            "visible_seats": visible_seats,
            "rating": get_team_view_rating(team_data, visible_seats)
        })

    # Show the strongest teams first, then work down to the weakest teams.
    visible_team_rows.sort(key=lambda row: (-row["rating"], row["team"].get("name", "")))

    for row in visible_team_rows:
        team_data = row["team"]
        visible_seats = row["visible_seats"]

        print(f"\n{team_data['name']} | {team_data.get('manufacturer', 'Unknown')} | {team_data.get('car_rating', 'N/A')}")
        print(f"--------------------------------------------")
        for seat in visible_seats:
            car_number = seat.get("number", "?")
            driver_name = seat.get("driver", "")
            status = get_view_team_seat_status_label(seat) if 'get_view_team_seat_status_label' in globals() else ("CHARTERED" if seat.get("charter") else ("OPEN" if seat.get("open_full_time", False) else "OPEN - PT"))
            if not driver_name:
                print(f"#{car_number} {status} CAR ")
                continue
            driver_data = get_driver_data(driver_name) if 'get_driver_data' in globals() else next((d for d in drivers if d["name"] == driver_name), None)
            if driver_data:
                print(
                    f"#{car_number} {driver_name} | "
                    f"({driver_data.get('skill', 'N/A')}) | "
                    f"Age: {driver_data.get('age', 'N/A')} | {status} "
                )
            else:
                print(f"#{car_number} {driver_name} | {status} | Driver data missing \n")


def get_current_driver_display_names(include_free_agents=True):
    names = set()
    for team_data in teams:
        for seat in team_data.get("seats", []):
            driver_name = seat.get("driver", "")
            if driver_name:
                names.add(driver_name)
    if include_free_agents:
        for driver_name in free_agents:
            if driver_name:
                names.add(driver_name)
    for driver in drivers:
        if driver.get("name") in standings or driver.get("name") in career_stats:
            names.add(driver.get("name"))
    return sorted(names)


def view_drivers():
    print("\n=== NASCAR CUP SERIES DRIVERS ===\n")
    driver_names = get_current_driver_display_names(include_free_agents=True)
    if not driver_names:
        print("No drivers found.")
        return

    driver_rows = []
    for driver_name in driver_names:
        driver_data = get_driver_data(driver_name)
        if not driver_data:
            continue
        team_name = get_driver_team_name(driver_name)
        car_number = get_driver_number(driver_name)
        if team_name == "Free Agent":
            car_number = "--"
        driver_rows.append({
            "name": driver_name,
            "number": car_number,
            "team": team_name,
            "rating": driver_data.get("skill", "N/A"),
            "age": driver_data.get("age", "N/A"),
            "wins": career_stats.get(driver_name, {}).get("wins", 0)
        })

    driver_rows.sort(key=lambda row: (str(row["team"] == "Free Agent"), str(row["team"]), str(row["number"]), row["name"]))
    for row in driver_rows:
        number_text = f"#{row['number']}" if row["number"] != "--" else "--"
        print(
            f"{number_text:<5} {row['name']:<25} | "
            f"{row['rating']} OVR | {row['team']:<28} | "
            f"Career Wins: {row['wins']:<2} | Age {row['age']}\n"
        )


def view_prospects():
    print("\n=== PROSPECTS ===\n")
    if not prospects:
        print("No prospects are currently available.")
        return

    visible_prospects = [p for p in prospects if p.get("age", 99) >= 17]
    if not visible_prospects:
        print("No prospects age 17 or older are currently available.")
        return

    prospect_rows = sorted(
        visible_prospects,
        key=lambda p: (p.get("skill", 0), p.get("age", 99), p.get("name", "")),
        reverse=True
    )

    for index, prospect in enumerate(prospect_rows, start=1):
        print(
            f"{index:>2}. {prospect.get('name', 'Unknown'):<25} | "
            f"{prospect.get('skill', 'N/A')} OVR | "
            f"Age {prospect.get('age', 'N/A')} | "
            f"Team: {prospect.get('team', 'None')} | "
            f"INT {prospect.get('intermediate', 'N/A')} / "
            f"ST {prospect.get('short_track', 'N/A')} / "
            f"SS {prospect.get('superspeedway', 'N/A')} / "
            f"RC {prospect.get('road_course', 'N/A')}\n"
        )


def view_free_agents():
    print("\n=== FREE AGENTS ===\n")
    if not free_agents:
        print("No free agents are currently available.")
        return

    seen = set()
    free_agent_rows = []
    for driver_name in free_agents:
        if not driver_name or driver_name in seen:
            continue
        seen.add(driver_name)
        driver_data = get_driver_data(driver_name)
        if not driver_data:
            continue
        free_agent_rows.append({
            "name": driver_name,
            "rating": driver_data.get("skill", "N/A"),
            "age": driver_data.get("age", "N/A"),
            "manufacturer": driver_data.get("manufacturer", "N/A"),
            "wins": career_stats.get(driver_name, {}).get("wins", 0),
            "starts": career_stats.get(driver_name, {}).get("starts", 0),
        })

    if not free_agent_rows:
        print("No free agent driver records were found.")
        return

    free_agent_rows.sort(key=lambda row: (row["rating"] if isinstance(row["rating"], int) else -1, row["wins"], row["name"]), reverse=True)
    for index, row in enumerate(free_agent_rows, start=1):
        print(
            f"{index:>2}. {row['name']:<25} | "
            f"{row['rating']} OVR | "
            f"Age {row['age']} | "
            f"{row['manufacturer']} | "
            f"Career Wins: {row['wins']} | Starts: {row['starts']} \n"
        )


def print_driver_full_ratings(driver_name):
    driver_data = get_driver_data(driver_name)
    if not driver_data:
        print("\nDriver data not found.")
        return
    print(f"\n=== Ratings: {driver_data['name']} ===")
    print(f"Team: {get_driver_team_name(driver_name)}")
    print(f"Number: #{get_driver_number(driver_name) if get_driver_team_name(driver_name) != 'Free Agent' else '--'}")
    print(f"Age: {driver_data.get('age', 'N/A')}")
    print(f"Overall Skill: {driver_data.get('skill', 'N/A')}")
    print(f"Consistency: {driver_data.get('consistency', 'N/A')}")
    print(f"Aggression: {driver_data.get('aggression', 'N/A')}")
    print(f"Intermediate: {driver_data.get('intermediate', 'N/A')}")
    print(f"Short Track: {driver_data.get('short_track', 'N/A')}")
    print(f"Superspeedway: {driver_data.get('superspeedway', 'N/A')}")
    print(f"Road Course: {driver_data.get('road_course', 'N/A')}")
    print(f"Manufacturer: {driver_data.get('manufacturer', 'N/A')}")
    print(f"Contract: {driver_data.get('contract_years', 'N/A')} year(s)")


def view_track_type_ratings(rating_key, title):
    print(f"\n=== Drivers Sorted by {title} Rating ===")
    rows = []
    for driver_name in get_current_driver_display_names(include_free_agents=True):
        driver_data = get_driver_data(driver_name)
        if not driver_data:
            continue
        rows.append((driver_data.get(rating_key, 0), driver_name, get_driver_number(driver_name), get_driver_team_name(driver_name)))
    rows.sort(reverse=True, key=lambda item: item[0])
    for position, (rating, driver_name, car_number, team_name) in enumerate(rows, start=1):
        number_text = f"#{car_number}" if team_name != "Free Agent" else "--"
        print(f"{position:>2}. {number_text:<5} {driver_name:<25} | {rating:<3} | {team_name}")


def view_ratings():
    query = input("\nType a driver name or track type (overall, intermediate, short track, superspeedway, road course): ").strip().lower()
    if not query:
        return

    rating_aliases = {
        "overall": ("skill", "Overall"),
        "skill": ("skill", "Overall"),
        "intermediate": ("intermediate", "Intermediate"),
        "short": ("short_track", "Short Track"),
        "short track": ("short_track", "Short Track"),
        "short_track": ("short_track", "Short Track"),
        "superspeedway": ("superspeedway", "Superspeedway"),
        "plate": ("superspeedway", "Superspeedway"),
        "road": ("road_course", "Road Course"),
        "road course": ("road_course", "Road Course"),
        "road_course": ("road_course", "Road Course"),
    }

    if query in rating_aliases:
        rating_key, title = rating_aliases[query]
        view_track_type_ratings(rating_key, title)
        return

    matches = []
    for driver_name in get_current_driver_display_names(include_free_agents=True):
        if query in driver_name.lower():
            matches.append(driver_name)

    if not matches:
        print("\nNo matching driver or track type found.")
        return

    if len(matches) > 1:
        print("\nMultiple drivers found:")
        for index, driver_name in enumerate(matches, start=1):
            print(f"{index}. {driver_name}")
        try:
            selected = int(input("Choose driver number: "))
            driver_name = matches[selected - 1]
        except (ValueError, IndexError):
            print("Invalid selection.")
            return
    else:
        driver_name = matches[0]

    print_driver_full_ratings(driver_name)


def view_teams_drivers_ratings_menu():
    while True:
        print("\n=== View Teams, Drivers, Ratings ===")
        print("1. View Teams")
        print("2. View Drivers")
        print("3. View Ratings")
        print("4. View Prospects")
        print("5. View Free Agents")
        print("6. Back")

        choice = input("Choose an option: ")
        if choice == "1":
            view_teams()
        elif choice == "2":
            view_drivers()
        elif choice == "3":
            view_ratings()
        elif choice == "4":
            view_prospects()
        elif choice == "5":
            view_free_agents()
        elif choice == "6":
            break
        else:
            print("Invalid option.")

USER_CHARTER_PURCHASE_COST = 50000000


def get_user_team_data(team):
    """Return the user's team record from the global teams list."""
    for team_data in teams:
        if team_data.get("name") == team.get("team_name"):
            return team_data
    return None


def get_user_primary_seat(team):
    """Return the user's main car/seat from the global teams list."""
    team_data = get_user_team_data(team)
    if not team_data:
        return None, None

    preferred_number = str(team.get("number", ""))
    for seat in team_data.get("seats", []):
        if str(seat.get("number", "")) == preferred_number and seat.get("driver") == team.get("driver"):
            return team_data, seat

    for seat in team_data.get("seats", []):
        if seat.get("driver") == team.get("driver"):
            return team_data, seat

    return team_data, team_data.get("seats", [None])[0] if team_data.get("seats") else None


def is_user_team_data(team_data):
    """Return True for the player-created organization.

    Offseason automation must never buy/sell charters for, close, switch
    manufacturers for, or change drivers on the user's team.
    """
    if not team_data:
        return False
    if team_data.get("player_team") or team_data.get("is_player"):
        return True
    for seat in team_data.get("seats", []):
        if seat.get("player_team"):
            return True
        driver = get_driver_data(seat.get("driver", "")) if 'get_driver_data' in globals() else None
        if driver and driver.get("is_player"):
            return True
    return False


def buy_user_charter(team):
    """Allow the player to buy a charter for their open team."""
    team_data, seat = get_user_primary_seat(team)
    if not team_data or not seat:
        print("Could not find your team car.")
        return

    if is_chartered_seat(seat):
        print("Your team already owns a charter.")
        return

    if team["budget"] < USER_CHARTER_PURCHASE_COST:
        print(f"Not enough money! Buying a charter costs ${USER_CHARTER_PURCHASE_COST:,}.")
        return

    team["budget"] -= USER_CHARTER_PURCHASE_COST
    set_seat_status(seat, "chartered")
    seat["open_full_time"] = False
    seat["player_team"] = True
    seat["prestige"] = max(seat.get("prestige", 60), team_data.get("car_rating", team.get("car_rating", 70)))

    print(f"Charter purchased! #{seat.get('number')} is now a chartered full-time car.")
    print(f"Remaining budget: ${team['budget']:,}")


def upgrade_shop(team):     # Function for user upgrading their team
    print("\n=== UPGRADE TEAM ===")
    print(f"Budget: ${team['budget']:,}")
    print(f"Current Car Rating: {team['car_rating']}")

    team_data, user_seat = get_user_primary_seat(team)
    charter_status = "Chartered" if user_seat and is_chartered_seat(user_seat) else "Open"
    print(f"Team Status: {charter_status}")

    print("1. Engine upgrade (+3 Rating) - $2,750,000")
    print("2. Aero upgrade (+1 Rating) - $1,000,000")
    print("3. Build new headquarters (+10 Rating) - $9,000,000")
    print(f"4. Buy a Charter - ${USER_CHARTER_PURCHASE_COST:,}")
    print("5. Exit upgrade shop.")

    choice = input("Choose an upgrade: ")

    upgrade_cost = 0
    upgrade_amount = 0

    if choice == "1":
        upgrade_cost = 2750000
        upgrade_amount = 3
    elif choice == "2":
        upgrade_cost = 1000000
        upgrade_amount = 1
    elif choice == "3":
        upgrade_cost = 9000000
        upgrade_amount = 10
    elif choice == "4":
        buy_user_charter(team)
        return
    elif choice == "5":
        print("Leaving upgrade shop...")
        return
    else:
        print("Invalid option.")
        return

    if team["budget"] < upgrade_cost:
        print("Not enough money!")
        return

    team["budget"] -= upgrade_cost
    team["car_rating"] = min(99, team["car_rating"] + upgrade_amount)

    # Keep the custom team inside the full teams list synced with the user team dictionary.
    for team_data in teams:
        if team_data["name"] == team["team_name"]:
            team_data["car_rating"] = team["car_rating"]
            break

    print(f"Upgrade complete! New car rating: {team['car_rating']}")


def get_active_cup_team_names():
    return [team_data.get("name") for team_data in teams if team_data.get("name") and get_full_time_seats(team_data)]


def assign_generated_prospect_team(prospect):
    """Give generated fictional prospects a real Cup team association.

    The generated prospect keeps a manufacturer field for older logic, but the
    team field is now the main development pipeline.  Higher-rated prospects
    are more likely to be attached to stronger organizations, while lower-rated
    prospects usually land with smaller teams that need development depth.
    """
    active_teams = [team_data for team_data in teams if team_data.get("name") and get_full_time_seats(team_data)]
    if not active_teams:
        prospect["team"] = "None"
        return prospect

    skill = prospect.get("skill", 70)
    preferred_make = prospect.get("manufacturer")
    matching_teams = [team_data for team_data in active_teams if team_data.get("manufacturer") == preferred_make]
    pool = matching_teams if matching_teams else active_teams

    if skill >= 82:
        sorted_pool = sorted(pool, key=lambda team_data: team_data.get("car_rating", 75), reverse=True)
        candidates = sorted_pool[:min(6, len(sorted_pool))]
    elif skill >= 76:
        sorted_pool = sorted(pool, key=lambda team_data: abs(team_data.get("car_rating", 75) - 82))
        candidates = sorted_pool[:min(8, len(sorted_pool))]
    else:
        sorted_pool = sorted(pool, key=lambda team_data: team_data.get("car_rating", 75))
        candidates = sorted_pool[:min(8, len(sorted_pool))]

    chosen_team = random.choice(candidates) if candidates else random.choice(active_teams)
    prospect["team"] = chosen_team.get("name", "None")
    prospect["manufacturer"] = chosen_team.get("manufacturer", prospect.get("manufacturer", "Chevrolet"))
    return prospect


def generate_prospects(): #FUNCTION TO GENERATE NEW PROSPECTS INTO POOL
    first_names = ["Aaron", "Adam", "Adrian", "Aidan", "A.J.", "Alex", "Andrew", "Anthony", "Ashton", "Austin", "Bailey", "Barrett", "Ben", "Billy", "Blake", "Blaine", "Brad", "Brandon", "Brendan", "Brett", "Brian", "Brock", "Bryce", "Caleb", "Cam", "Camden", "Carl", "Carson", "Casey", "Charlie", "Chris", "Chandler", "Clint", "Colin", "Connor", "Corey", "Dustin", "Daniel", "David", "Damon", "Derek", "Devin", "Dominic", "Drake", "Drew", "Dylan", "Eddie", "Eli", "Eric", "Ethan", "Evan", "Frank", "Fletcher", "Gabriel", "Gavin", "George", "Grant", "Greg", "Harrison", "Hayden", "Henry", "Hunter", "Ian", "Isaac", "Isaiah", "Jack", "Jacob", "James", "Jared", "Jason", "Jaden", "Jeremiah", "Jeremy", "Jesse", "Joey", "John", "Jordan", "Joseph", "Joshua", "Julian", "Justin", "Kaden", "Keith", "Kevin", "Kyle", "Kurt", "Landon", "Layne", "Leo", "Leonard", "Liam", "Logan", "Lucas", "Luke", "Mark", "Martin", "Mason", "Matt", "Michael", "Mike", "Miles", "Mitch", "Morgan", "Nathan", "Nick", "Noah", "Oliver", "Owen", "Patrick", "Parker", "P.J.", "Peter", "Phillip", "Quinn", "Reed", "Ricky", "Ross", "Robby", "Ryan", "Sam", "Scott", "Sean", "Sebastian", "Shane", "Spencer", "Stephon", "Steven", "Tanner", "Taylor", "Thomas", "Tim", "Tony", "Travis", "Trevor", "Tyler", "Victor", "Vincent", "Will", "William", "Wes", "Xavier", "Zach", "Zane"]
    last_names = ["Abbott", "Akins", "Allen", "Aitken", "Allison", "Alston", "Amos", "Anthony", "Archer", "Atkins", "Avila", "Ayers", "Balmer", "Banda", "Banks", "Barber", "Barker", "Barr", "Bass", "Bates", "Battle", "Beach", "Beasley", "Benjamin", "Benton", "Berkley", "Bergman", "Best", "Bird", "Blevins", "Bolton", "Bond", "Booker", "Boone", "Bowers", "Bowen", "Boyle", "Branch", "Bray", "Bridges", "Briggs", "Britt", "Brock", "Bronson", "Bruce", "Bryson", "Buck", "Bullock", "Burch", "Burton", "Bush", "Byrd", "Cain", "Calder", "Callahan", "Cameron", "Cannon", "Cantrell", "Canton", "Carden", "Carey", "Case", "Casey", "Cash", "Casta", "Castro", "Chambers", "Chan", "Chapman", "Charles", "Chastain", "Cherry", "Christian", "Church", "Clay", "Clayton", "Clements", "Cleff", "Cline", "Cobb", "Cochran", "Coffey", "Combs", "Conley", "Conner", "Conrad", "Conway", "Cooke", "Cope", "Collins", "Cortez", "Costello", "Cotton", "Cowan", "Craft", "Crane", "Cross", "Crouch", "Cullen", "Curry", "Dahl", "Dalton", "Daugherty", "Dawson", "Day", "Delgado", "Dennis", "Dillon", "Dodge", "Dominguez", "Donald", "Donovan", "Dorsey", "Dotson", "Downs", "Drake", "Dudley", "Duke", "Dunlap", "Dunn", "Durham", "Dyer", "Eaton", "Elliott", "English", "Espinoza", "Estes", "Ewing", "Falk", "Farley", "Farr", "Faulk", "Filmore", "Finch", "Finley", "Fleming", "Fletcher", "Foley", "Forbes", "Foreman", "Fowler", "Franco", "French", "Frost", "Fry", "Fuentes", "Gaines", "Gallagher", "Gallegos", "Galloway", "Gant", "Garner", "Gay", "Gilmore", "Glass", "Glenn", "Golden", "Gould", "Graves", "Gregory", "Gresham", "Guerra", "Guerrero", "Guthrie", "Guy", "Hale", "Hammond", "Hampton", "Hancock", "Haney", "Hardin", "Hardy", "Harmon", "Harrell", "Harrington", "Hatcher", "Hatfield", "Hayden", "Head", "Heath", "Hensley", "Herman", "Hall", "Hester", "Hobbs", "Holder", "Holland", "Holloway", "Hood", "Hooper", "Horne", "House", "Houston", "Howell", "Hubbard", "Hudson", "Hurley", "Iker", "Irwin", "Jarvis", "Jefferson", "Jimenez", "Joe", "Joyce", "Kane", "Kaufman", "Keller", "Kemp", "Kent", "Kerr", "Key", "Kidd", "Klein", "Knowles", "Knox", "Kramer", "Lamb", "Lambert", "Lancaster", "Lane", "Lang", "Larsen", "Leach", "Leblanc", "Leonard", "Lester", "Levine", "Lindsey", "Lively", "Lloyd", "Logan", "Love", "Lowe", "Lucas", "Luna", "Lutz", "Macias", "Mack", "Madden", "Malone", "Mann", "Manning", "Marks", "Marquez", "Marsh", "Marston", "Matthews", "Maxwell", "Meadows", "Melton", "Mercer", "Merritt", "Michael", "Middleton", "Miles", "Moon", "Moran", "Moreno", "Moses", "Moss", "Moyer", "Mullins", "Nash", "Navarro", "Neal", "Nixon", "Noble", "Norris", "Norton", "Nunez", "Ochoa", "Odell", "O'Neill", "Osborne", "Owen", "Padilla", "Palmer", "Pena", "Phelps", "Pittman", "Pollard", "Poole", "Pope", "Pratt", "Preston", "Pruitt", "Quinn", "Raines", "Randall", "Rank", "Ratliff", "Riddle", "Roach", "Robles", "Rocha", "Rollins", "Roman", "Rosales", "Rosario", "Rowe", "Roy", "Rubio", "Rush", "Salazar", "Salinas", "Sampson", "Sanford", "Santana", "Santiago", "Saunders", "Savage", "Sawyer", "Sellers", "Serrano", "Sexton", "Shaffer", "Sharp", "Shepherd", "Sherman", "Short", "Silva", "Singleton", "Skinner", "Slater", "Solis", "Sosa", "Sparks", "Stark", "Stokes", "Strong", "Summers", "Sweeney", "Tanner", "Tate", "Terrell", "Terry", "Thornton", "Tillman", "Tobin", "Todd", "Travis", "Trent", "Tucker", "Underwood", "Urbina", "Valdez", "Valencia", "Vance", "Vaughn", "Velasquez", "Velez", "Villarreal", "Vinson", "Vogel", "Wade", "Waller", "Walton", "Ware", "Warner", "Warren", "Waters", "Weeks", "Whitley", "Wiggins", "Wilcox", "Wilkerson", "Winters", "Wolf", "Womack", "Wong", "Wooten", "Yates", "York", "Zamora", "Zimmer"
    ]
    active_manufacturers = get_known_manufacturers() if 'get_known_manufacturers' in globals() else ["Chevrolet", "Ford", "Toyota"]
    if not active_manufacturers:
        active_manufacturers = ["Chevrolet", "Ford", "Toyota"]
    manufacturer = random.choice(active_manufacturers)
    elite_roll = random.randint(1, 100)
    if elite_roll <= 5:
        skill = random.randint(80, 86)
    elif elite_roll <= 25:
        skill = random.randint(75, 81)
    else:
        skill = random.randint(68, 76)
    prospect = {
        "name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "age": random.randint(18, 22),
        "skill": skill,
        "consistency": random.randint(65, 95),
        "aggression": random.randint(65, 95),
        "intermediate": skill + random.randint(-5, 10),
        "short_track": skill + random.randint(-5, 10),
        "superspeedway": skill + random.randint(-5, 10),
        "road_course": skill + random.randint(-15, 20),
        "manufacturer": manufacturer,
        "team": "None",
        "contract_years": random.randint(1, 3)
    }
    assign_generated_prospect_team(prospect)
    return prospect
    
    
    
#HELPER FUNCTIONS FOR RACE WEEKEND
#=====================================
def get_driver_data(driver_name):
    return next((d for d in drivers if d["name"] == driver_name), None)


def ensure_driver_records(driver_name):
    if driver_name not in standings:
        standings[driver_name] = 0
    if driver_name not in season_stats:
        season_stats[driver_name] = {"wins": 0, "top5": 0, "top10": 0, "starts": 0, "laps_led": 0, "dnqs": 0, "finish_total": 0}
    else:
        season_stats[driver_name].setdefault("laps_led", 0)
        season_stats[driver_name].setdefault("dnqs", 0)
        season_stats[driver_name].setdefault("finish_total", 0)
    if driver_name not in career_stats:
        career_stats[driver_name] = get_pre_2026_cup_stats(driver_name)
        career_stats[driver_name].setdefault("avg_finish_starts", 0)
        if driver_name in PRE_2026_CUP_CAREER_STATS:
            career_stats[driver_name]["pre_2026_seeded"] = True
    else:
        career_stats[driver_name].setdefault("laps_led", 0)
        career_stats[driver_name].setdefault("dnqs", 0)
        career_stats[driver_name].setdefault("championships", 0)
        career_stats[driver_name].setdefault("finish_total", 0)
        career_stats[driver_name].setdefault("avg_finish_starts", 0)




def is_full_time_seat(seat):
    """Full-time seats are chartered cars plus open cars explicitly marked full-time."""
    return is_chartered_seat(seat) or (is_open_seat(seat) and seat.get("open_full_time", False))


def get_open_driver_names():
    open_names = set()
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if is_open_seat(seat) and seat.get("driver"):
                open_names.add(seat["driver"])
    return open_names


def is_full_time_open_driver(driver_name):
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if seat.get("driver") == driver_name and is_open_seat(seat) and seat.get("open_full_time", False):
                return True
    return False


def is_part_time_open_driver(driver_name):
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if seat.get("driver") == driver_name and is_open_seat(seat) and not seat.get("open_full_time", False):
                return True
    return False


def is_result_part_time_open(result):
    return result.get("entry_status") == "open" and not result.get("open_full_time", False)


def get_previous_cup_season_starts(driver_name, before_year=None):
    if before_year is None:
        before_year = current_year
    yearly = driver_yearly_stats.get(driver_name, {})
    starts = []
    for year, stats in yearly.items():
        if year < before_year:
            starts.append(stats.get("starts", 0))
    return starts


def is_rookie_driver(driver_name, year=None):
    """Cup rookie: full-time driver with no previous Cup season over 10 starts."""
    if year is None:
        year = current_year
    if driver_name not in get_full_time_driver_names():
        return False
    driver_data = get_driver_data(driver_name) if 'get_driver_data' in globals() else None
    if driver_data and driver_data.get("cup_veteran"):
        return False
    previous_starts = get_previous_cup_season_starts(driver_name, year)
    return all(starts <= 10 for starts in previous_starts)


def get_rookie_performance_penalty(driver_name, track_type="intermediate"):
    """Hidden race-weekend penalty for Cup rookies.

    This does not change the driver's displayed ratings.  It only makes rookies
    slightly underperform those ratings while they adjust to full-time Cup racing.
    """
    if not is_rookie_driver(driver_name):
        return 0

    if track_type == "road_course":
        base_penalty = random.randint(5, 13)
    elif track_type == "short_track":
        base_penalty = random.randint(5, 12)
    elif track_type == "superspeedway":
        # Drafting can produce surprise runs, so rookies are penalized a bit less here.
        base_penalty = random.randint(3, 9)
    else:
        base_penalty = random.randint(4, 11)

    driver_data = get_driver_data(driver_name) if 'get_driver_data' in globals() else None
    if driver_data:
        # More talented rookies still underperform, but not as severely.
        skill = driver_data.get("skill", 75)
        consistency = driver_data.get("consistency", 75)
        if skill >= 88:
            base_penalty -= 2
        if consistency >= 82:
            base_penalty -= 1
        if consistency <= 70:
            base_penalty += 2

    return max(1, base_penalty)


def format_driver_name(driver_name, include_rookie=True):
    if include_rookie and is_rookie_driver(driver_name):
        return f"{driver_name} (R)"
    return driver_name


def format_driver_with_number(driver_name, include_rookie=True):
    """Return driver name with current car number for articles/recaps.

    This keeps ratings/stat screens flexible while making narrative text read like
    NASCAR coverage: #5 Kyle Larson, #20 Christopher Bell, etc.
    """
    if not driver_name or driver_name == "N/A":
        return driver_name
    number = get_driver_number(driver_name) if 'get_driver_number' in globals() else "??"
    name = format_driver_name(driver_name, include_rookie=include_rookie)
    if number == "??" or number is None:
        return name
    return f"#{number} {name}"


def get_seat_number_text(seat):
    if not seat:
        return "#?"
    return f"#{seat.get('number', '?')}"



def did_driver_actually_drive_seat_last_season(driver_name, team_data=None, seat=None, season_year=None):
    """Return True only when the named driver actually started races for this exact team/car.

    Offseason recaps should say "replacing X" only when X really drove that
    car in the season that just ended. This avoids confusing notes caused by
    intermediate offseason roster churn, charter transfers, or temporary seat
    assignments where a driver occupied a seat object but never raced it.
    """
    if not driver_name:
        return False
    year = season_year if season_year is not None else current_year
    yearly = driver_yearly_stats.get(driver_name, {}) if 'driver_yearly_stats' in globals() else {}
    stats = yearly.get(year, {})
    if not stats or stats.get("starts", 0) <= 0:
        return False

    expected_team = team_data.get("name") if team_data else None
    expected_number = str(seat.get("number")) if seat else None

    if expected_team and stats.get("team") != expected_team:
        return False
    if expected_number and str(stats.get("number")) != expected_number:
        return False
    return True


def get_verified_replaced_driver_for_seat(replaced_driver, team_data=None, seat=None, season_year=None):
    """Return replaced_driver only if he actually drove this seat last season."""
    if did_driver_actually_drive_seat_last_season(replaced_driver, team_data, seat, season_year):
        return replaced_driver
    return None

def build_offseason_seat_move_text(team_data, driver_name, seat, action, replaced_driver=None, old_team_name=None):
    """Build readable silly-season move text with the exact car involved.

    Examples:
    - Hendrick Motorsports promotes prospect Corey Day, replacing Alex Bowman in the #48 car.
    - Trackhouse Racing signs displaced veteran Alex Bowman to drive the #91 car.
    - Front Row Motorsports signs Chandler Smith from Kaulig Racing, replacing Noah Gragson in the #4 car.
    """
    team_name = team_data.get("name", "Unknown Team") if team_data else "Unknown Team"
    car_text = get_seat_number_text(seat)
    if old_team_name:
        base = f"{team_name} {action} {driver_name} from {old_team_name}"
    else:
        base = f"{team_name} {action} {driver_name}"
    verified_replaced_driver = get_verified_replaced_driver_for_seat(replaced_driver, team_data, seat)
    if verified_replaced_driver:
        return f"{base}, replacing {verified_replaced_driver} in the {car_text} car."
    return f"{base} to drive the {car_text} car."


def add_driver_numbers_to_text(text):
    """Add car numbers to driver mentions in offseason recap text.

    The original offseason event strings are intentionally simple. This formatter
    improves readability in the recap by turning known active driver mentions into
    '#number Driver Name'. Free agents without a current number are left unchanged.
    """
    if not text:
        return text

    known_names = set()
    for driver in drivers:
        name = driver.get("name")
        if name:
            known_names.add(name)
    for name in free_agents:
        if name:
            known_names.add(name)

    formatted_text = text
    for driver_name in sorted(known_names, key=len, reverse=True):
        numbered_name = format_driver_with_number(driver_name)
        if numbered_name == driver_name:
            continue

        pattern = re.compile(r"(?<![#\w])" + re.escape(driver_name) + r"(?![\w])")

        def add_number_if_missing(match):
            # Some race-recap notes are already built with format_driver_with_number(),
            # then passed through this helper again. Without this guard, text like
            # "#77 Carson Hocevar" becomes "#77 #77 Carson Hocevar".
            prefix = formatted_text[max(0, match.start() - 8):match.start()]
            if re.search(r"#\d+\s+$", prefix):
                return match.group(0)
            return numbered_name

        formatted_text = pattern.sub(add_number_if_missing, formatted_text)
    return formatted_text


def get_current_rookie_standings(require_start=True):
    sorted_standings = get_current_sorted_standings(eligible_only=False, require_start=require_start) if 'get_current_sorted_standings' in globals() else []
    return [entry for entry in sorted_standings if is_rookie_driver(entry.get("driver"))]


def get_rookie_of_race(session):
    for result in session.get("race_results", []):
        if is_rookie_driver(result.get("driver")):
            return result
    return None


# INJURY / ENTRY LIST HELPERS
MAX_RACE_FIELD_SIZE = 40


def is_driver_injured(driver_name):
    injury = driver_injuries.get(driver_name)
    return bool(injury and injury.get("races_left", 0) > 0)


def get_injury_description(driver_name):
    injury = driver_injuries.get(driver_name, {})
    races_left = injury.get("races_left", 0)
    if races_left <= 0:
        return ""
    return f"OUT - injury ({races_left} race{'s' if races_left != 1 else ''} remaining)"

def is_driver_suspended(driver_name):
    suspension = driver_suspensions.get(driver_name)
    return bool(suspension and suspension.get("races_left", 0) > 0)

def get_suspension_description(driver_name):
    suspension = driver_suspensions.get(driver_name, {})
    races_left = suspension.get("races_left", 0)
    if races_left <= 0:
        return ""
    return f"OUT - suspension ({races_left} race{'s' if races_left != 1 else ''} remaining)"

def get_driver_team_for_incident(driver_name, result_entry=None):
    """Return the best team label available for incident/suspension comparisons.

    Race-result entries capture the team at the time of the race, which is more
    reliable than current roster lookup once lineups have changed.
    """
    if result_entry and result_entry.get("team"):
        return str(result_entry.get("team"))
    if driver_name and 'get_driver_team_name' in globals():
        team_name = get_driver_team_name(driver_name)
        if team_name and team_name != "Free Agent":
            return str(team_name)
    return ""


def are_teammates_for_incident(driver_one, driver_two, result_one=None, result_two=None):
    """True when two drivers represented the same team in this race.

    This is used to keep the game from generating unrealistic disciplinary
    suspensions for teammate-on-teammate contact.
    """
    if not driver_one or not driver_two or driver_one == driver_two:
        return False
    team_one = get_driver_team_for_incident(driver_one, result_one).strip()
    team_two = get_driver_team_for_incident(driver_two, result_two).strip()
    return bool(team_one and team_two and team_one == team_two)


def record_suspension(driver_name, races, reason, race_name, number=None, team=None, victim=None, victim_team=None):
    if not driver_name or races <= 0:
        return
    # Safety guard: wrecking/contact suspensions should never be issued for
    # contact with a teammate. The selection logic also filters this, but this
    # prevents future callers from accidentally recording one.
    if victim and reason == "Wrecking another driver" and are_teammates_for_incident(
        driver_name, victim, {"team": team} if team else None, {"team": victim_team} if victim_team else None
    ):
        return
    driver_suspensions[driver_name] = {
        "races_left": races,
        "reason": reason,
        "race": race_name,
        "year": current_year,
        "number": number if number not in [None, ""] else get_driver_number(driver_name),
        "team": team or get_driver_team_name(driver_name),
        "victim": victim,
        "victim_team": victim_team,
    }
    suspension_history.append({
        "year": current_year,
        "race": race_name,
        "driver": driver_name,
        "number": number if number not in [None, ""] else get_driver_number(driver_name),
        "team": team or get_driver_team_name(driver_name),
        "races": races,
        "reason": reason,
        "victim": victim,
        "victim_team": victim_team,
    })
    victim_text = f" after contact with {format_driver_with_number(victim)}" if victim else ""
    note = f"{format_driver_with_number(driver_name)} was suspended {races} race{'s' if races != 1 else ''}{victim_text} following {race_name}."
    suspension_news.append(note)
    return note

def maybe_process_race_suspensions(session):
    new_suspensions = []
    race_name = get_race_display_name(session.get("track", {}))
    results = session.get("race_results", [])
    crash_results = [r for r in results if "Crash" in str(r.get("status", "")) or "Spin" in str(r.get("status", ""))]

    # Crash-related suspensions should be rare, but visible over a long save.
    # The old 5-in-1000 roll made them so rare that 20-season tests could show
    # almost none, while off-track suspensions were more common. Tie the chance
    # to races with crash/spin trouble and make it higher than off-track incidents.
    if len(results) >= 2 and crash_results:
        wreck_suspension_chance = 26
        if len(crash_results) >= 5:
            wreck_suspension_chance += 8
        if session.get("track", {}).get("type") == "superspeedway":
            wreck_suspension_chance += 4

        if random.randint(1, 1000) <= wreck_suspension_chance:
            victim_result = random.choice(crash_results)
            victim = victim_result.get("driver")
            candidates = [
                r for r in results
                if r.get("driver") != victim
                and not are_teammates_for_incident(r.get("driver"), victim, r, victim_result)
                and not str(r.get("status", "")).startswith("DNF")
            ]
            if not candidates:
                candidates = [
                    r for r in results
                    if r.get("driver") != victim
                    and not are_teammates_for_incident(r.get("driver"), victim, r, victim_result)
                ]

            def suspension_offender_score(result):
                driver_data = get_driver_data(result.get("driver")) if 'get_driver_data' in globals() else None
                aggression = driver_data.get("aggression", 75) if driver_data else 75
                score = aggression + random.randint(-18, 18)
                # Drivers who spun or were involved but continued are plausible
                # candidates for avoidable-contact penalties.
                if "Spin" in str(result.get("status", "")):
                    score += 10
                if result.get("finish_laps_down", 0) > 0:
                    score += 2
                return score

            if candidates:
                offender = max(candidates, key=suspension_offender_score)
                races = random.choice([1, 1, 1, 2])
                note = record_suspension(
                    offender.get("driver"), races, "Wrecking another driver", race_name,
                    offender.get("number"), offender.get("team"), victim, victim_result.get("team")
                )
                if note:
                    session.setdefault("incidents", []).append({"type": "Suspension", "driver": offender.get("driver"), "text": note})
                    new_suspensions.append(offender.get("driver"))

    # Off-track suspensions should be possible, but rarer than penalties for
    # intentionally wrecking another driver.
    if len(results) >= 1 and random.randint(1, 1000) <= 4:
        offender = random.choice(results)
        races = random.choice([3, 4, 5, 6])
        note = record_suspension(offender.get("driver"), races, "Off-track incident", race_name, offender.get("number"), offender.get("team"))
        if note:
            session.setdefault("incidents", []).append({"type": "Suspension", "driver": offender.get("driver"), "text": note})
            new_suspensions.append(offender.get("driver"))
    session["new_suspensions"] = new_suspensions
    return new_suspensions

def advance_suspensions_after_race(new_suspensions=None):
    new_suspensions = set(new_suspensions or [])
    cleared = []
    for driver_name in list(driver_suspensions.keys()):
        if driver_name in new_suspensions:
            continue
        driver_suspensions[driver_name]["races_left"] -= 1
        if driver_suspensions[driver_name].get("races_left", 0) <= 0:
            cleared.append(driver_name)
            driver_suspensions.pop(driver_name, None)
    for driver_name in cleared:
        suspension_news.append(f"{format_driver_with_number(driver_name)} has completed his suspension and is eligible to return.")
    return cleared

def build_suspension_news():
    if suspension_news:
        return suspension_news.pop(0)
    active = [(name, info) for name, info in driver_suspensions.items() if info.get("races_left", 0) > 0]
    if active:
        name, info = random.choice(active)
        return f"Garage reaction continues after {format_driver_with_number(name)} was suspended for {info.get('reason', 'an incident')}."
    return None


def get_regular_seat_driver_names():
    names = set()
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if seat.get("driver"):
                names.add(seat["driver"])
    return names


def get_retired_driver_names():
    return {item.get("name") for item in retired_drivers_history if item.get("name")}




def release_temporary_injury_substitutes_to_free_agents():
    """Return temporary injury substitutes to the normal free-agent pool.

    Injury relief drivers can come from prospects, free agents, or unsigned
    existing drivers. If they are not actually assigned to a team seat after the
    season, they should not become hidden drivers who are absent from both team
    rosters and the View Free Agents list.
    """
    if not injury_substitute_drivers:
        return []

    regular_seat_names = get_regular_seat_driver_names()
    retired_names = get_retired_driver_names()
    released = []

    for driver_name in list(injury_substitute_drivers):
        if not driver_name:
            continue
        if driver_name in retired_names:
            continue
        if is_driver_injured(driver_name):
            # This can only happen if the injured driver was used as the rare
            # placeholder fallback. Do not add an injured unavailable driver to
            # free agency.
            continue
        if driver_name in regular_seat_names:
            # Open-car drivers and any substitute who later earned a seat should
            # remain with that team instead of being duplicated as a free agent.
            continue

        driver_data = get_driver_data(driver_name)
        if not driver_data:
            continue

        ensure_driver_records(driver_name)
        driver_data["contract_years"] = 0
        if driver_name not in free_agents:
            move_driver_to_free_agent_or_prospect(driver_name, get_driver_team_name(driver_name), reason="injury_sub_released")
            released.append(driver_name)

    return released

def choose_best_existing_injury_substitute(team_data, injured_driver, already_used_drivers):
    """Return an already-existing driver for injury relief.

    This intentionally never creates a new newly generated driver.  If the
    injured team's own open-car driver and team prospects are unavailable, the
    game falls back to other existing prospects, free agents, and unsigned
    existing drivers already in the save.
    """
    unavailable = set(already_used_drivers)
    unavailable.add(injured_driver)
    unavailable.update(name for name, info in active_injury_substitutes.items() if info.get("substitute"))
    unavailable.update(info.get("substitute") for info in active_injury_substitutes.values() if info.get("substitute"))
    unavailable.update(get_retired_driver_names())

    regular_seat_names = get_regular_seat_driver_names()

    available_free_agents = [
        get_driver_data(name) for name in free_agents
        if get_driver_data(name)
        and is_driver_eligible_for_cup_relief(get_driver_data(name))
        and name not in unavailable
        and name not in regular_seat_names
        and not is_driver_injured(name)
        and not is_driver_suspended(name)
    ]
    if available_free_agents:
        driver = max(available_free_agents, key=lambda d: (d.get("skill", 0), d.get("consistency", 0), -d.get("age", 99)))
        if driver["name"] in free_agents:
            free_agents.remove(driver["name"])
        return driver["name"], "free_agent"

    unsigned_existing_drivers = [
        driver for driver in drivers
        if driver.get("name")
        and driver.get("name") not in unavailable
        and driver.get("name") not in regular_seat_names
        and driver.get("name") not in free_agents
        and not driver.get("is_player")
        and is_driver_eligible_for_cup_relief(driver)
        and not is_driver_injured(driver.get("name"))
        and not is_driver_suspended(driver.get("name"))
    ]
    if unsigned_existing_drivers:
        driver = max(unsigned_existing_drivers, key=lambda d: (d.get("skill", 0), d.get("consistency", 0), -d.get("age", 99)))
        return driver["name"], "unsigned_existing_driver"

    # Only after free agents/unsigned existing drivers are exhausted should the
    # game borrow another existing prospect. This prevents relief situations
    # from effectively creating/generating a surprise prospect call-up before
    # available free agents are used.
    any_existing_prospect = [
        prospect for prospect in prospects
        if prospect.get("name") not in unavailable
        and is_driver_eligible_for_cup_relief(prospect)
        and not is_driver_injured(prospect.get("name"))
        and not is_driver_suspended(prospect.get("name"))
    ]
    if any_existing_prospect:
        prospect = max(any_existing_prospect, key=lambda p: (p.get("skill", 0), p.get("consistency", 0), -p.get("age", 99)))
        prospects.remove(prospect)
        if prospect.get("name") not in [driver.get("name") for driver in drivers]:
            drivers.append(prospect)
        return prospect["name"], "available_prospect"

    return None, None

def find_replacement_driver_for_injured_seat(team_data, seat, already_used_drivers):
    """Choose or reuse the replacement for an injured full-time driver.

    Once a substitute is selected for an injury, that same substitute remains
    assigned until the injured driver is cleared. This keeps a team from using
    a different relief driver each week for the same injury.

    Preference order for a new assignment:
    1. The same team's open-car driver, if available and healthy.
    2. The same team's best associated prospect.
    3. A healthy free agent.
    4. Another existing prospect or unsigned existing driver already in the save.

    This function never creates new substitute drivers.
    """
    injured_driver = seat.get("driver", "")
    car_number = seat.get("number", "?")
    team_name = team_data.get("name", "Unknown")

    existing_assignment = active_injury_substitutes.get(injured_driver)
    if existing_assignment:
        assigned_driver = existing_assignment.get("substitute")
        assigned_data = get_driver_data(assigned_driver)
        if assigned_driver and assigned_data and is_driver_eligible_for_cup_relief(assigned_data) and assigned_driver not in already_used_drivers and not is_driver_injured(assigned_driver) and not is_driver_suspended(assigned_driver):
            ensure_driver_records(assigned_driver)
            return assigned_driver, f"{assigned_driver} continues substituting for injured {injured_driver} in the #{car_number} car."

    def assign_substitute(substitute_name, source, note):
        ensure_driver_records(substitute_name)
        active_injury_substitutes[injured_driver] = {
            "substitute": substitute_name,
            "team": team_name,
            "number": car_number,
            "source": source,
            "assigned_year": current_year,
            "replacement_for": injured_driver,
        }
        injury_substitute_drivers.add(substitute_name)
        injury_substitute_assignments[substitute_name] = {
            "number": car_number,
            "team": team_name,
            "replacement_for": injured_driver,
        }
        record_injury_substitute_for_history(injured_driver, substitute_name, car_number, team_name)
        return substitute_name, note

    for candidate_seat in team_data.get("seats", []):
        if candidate_seat is seat:
            continue
        if not is_open_seat(candidate_seat):
            continue
        candidate = candidate_seat.get("driver", "")
        candidate_data = get_driver_data(candidate)
        if candidate and candidate_data and is_driver_eligible_for_cup_relief(candidate_data) and candidate not in already_used_drivers and not is_driver_injured(candidate) and not is_driver_suspended(candidate):
            return assign_substitute(
                candidate,
                "open_car_driver",
                f"{candidate} substitutes for injured {injured_driver} in the #{car_number} car."
            )

    team_prospects = [
        prospect for prospect in prospects
        if prospect_team_matches(prospect, team_data)
        and is_driver_eligible_for_cup_relief(prospect)
        and prospect.get("name") not in already_used_drivers
        and not is_driver_injured(prospect.get("name"))
        and not is_driver_suspended(prospect.get("name"))
    ]
    if team_prospects:
        prospect = max(team_prospects, key=lambda p: (p.get("skill", 0), p.get("consistency", 0)))
        prospects.remove(prospect)
        if prospect.get("name") not in [driver.get("name") for driver in drivers]:
            drivers.append(prospect)
        return assign_substitute(
            prospect["name"],
            "team_prospect",
            f"Prospect {prospect['name']} substitutes for injured {injured_driver} in the #{car_number} car."
        )

    available_free_agents = [
        get_driver_data(name) for name in free_agents
        if get_driver_data(name) and is_driver_eligible_for_cup_relief(get_driver_data(name)) and name not in already_used_drivers and not is_driver_injured(name)
        and not is_driver_suspended(name)
    ]
    if available_free_agents:
        driver = max(available_free_agents, key=lambda d: (d.get("skill", 0), d.get("consistency", 0)))
        if driver["name"] in free_agents:
            free_agents.remove(driver["name"])
        return assign_substitute(
            driver["name"],
            "free_agent",
            f"Free agent {driver['name']} substitutes for injured {injured_driver} in the #{car_number} car."
        )

    existing_name, existing_source = choose_best_existing_injury_substitute(team_data, injured_driver, already_used_drivers)
    if existing_name:
        source_label = "Prospect" if "prospect" in existing_source else "Existing driver"
        return assign_substitute(
            existing_name,
            existing_source,
            f"{source_label} {existing_name} substitutes for injured {injured_driver} in the #{car_number} car."
        )

    # This should be extremely rare because prospects/free agents/unsigned drivers
    # are normally available. If it ever happens, keep the original driver listed
    # so the car is not deleted, but do not create a new driver.
    return assign_substitute(
        injured_driver,
        "injured_driver_placeholder",
        f"No healthy existing substitute was available for injured {injured_driver}; the #{car_number} car remains entered under the injured driver's listing."
    )


def build_race_entry_list(session):
    """Build and cache the race entry list before qualifying.

    This is also used by Race Info. It determines which open cars attempt the
    race, handles injury substitutes, and prevents substitute drivers from also
    entering their open car in the same race.
    """
    if session.get("entry_list"):
        return session["entry_list"]

    track = session["track"]
    entries = []
    already_used_drivers = set()
    substitute_drivers = set()
    replacement_notes = []

    ordered_team_seats = []
    for team_data in teams:
        for seat in team_data.get("seats", []):
            driver_name = seat.get("driver", "")
            if driver_name and is_driver_injured(driver_name):
                priority = 0
            elif is_chartered_seat(seat) or seat.get("open_full_time"):
                priority = 1
            else:
                priority = 2
            ordered_team_seats.append((priority, team_data, seat))
    ordered_team_seats.sort(key=lambda item: item[0])

    for _, team_data, seat in ordered_team_seats:
        if not should_seat_enter_race(seat, track):
            continue

        original_driver = seat.get("driver", "")
        if not original_driver and (is_open_seat(seat) or is_chartered_seat(seat)):
            # Chartered seats normally never go blank mid-season (silly
            # season always finds a new driver before a seat would sit
            # empty), but a career-ending injury with literally no eligible
            # free agent/prospect available anywhere at that exact moment
            # is a real, if rare, edge case -- without this, that seat
            # would silently never race again. sign_driver_to_open_seat
            # works fine for a blank chartered seat too; it just looks for
            # any eligible driver, same as it does for open seats.
            original_driver = sign_driver_to_open_seat(team_data, seat, already_used_drivers)

        if not original_driver:
            continue

        # If this open-car driver has already been used as an injury substitute,
        # do not also enter the open car.
        if is_open_seat(seat) and original_driver in substitute_drivers:
            continue

        entry_driver = original_driver
        replacement_for = ""
        if is_driver_injured(original_driver) or is_driver_suspended(original_driver):
            if is_driver_suspended(original_driver) and not is_driver_injured(original_driver):
                entry_driver, note = find_replacement_driver_for_injured_seat(team_data, seat, already_used_drivers)
                note = note.replace("injured", "suspended")
            else:
                entry_driver, note = find_replacement_driver_for_injured_seat(team_data, seat, already_used_drivers)
            if not entry_driver:
                continue
            replacement_for = original_driver
            substitute_drivers.add(entry_driver)
            replacement_notes.append(note)

        driver_data = get_driver_data(entry_driver)
        if not driver_data:
            continue

        already_used_drivers.add(entry_driver)
        entries.append({
            "number": seat.get("number", "?"),
            "driver": entry_driver,
            "team": team_data.get("name", "Unknown"),
            "seat": seat,
            "team_data": team_data,
            "entry_status": get_seat_status(seat),
            "open_full_time": seat.get("open_full_time", False),
            "replacement_for": replacement_for,
            "injury_substitute": bool(replacement_for),
        })

    # Daytona should be the one race where every planned part-time open program
    # attempts qualifying. Other races can still have healthy open-car lists, but
    # they should not match the Daytona 500's full open-entry turnout.
    if not is_daytona_500_track(track):
        planned_part_time_open_seats = sum(
            1
            for team_data in teams
            for seat in team_data.get("seats", [])
            if is_open_seat(seat) and not seat.get("open_full_time", False)
        )
        max_part_time_open_entries = max(0, min(planned_part_time_open_seats - 1, 5))
        part_time_open_entries = [
            entry for entry in entries
            if entry.get("entry_status") == "open" and not entry.get("open_full_time", False)
        ]
        if len(part_time_open_entries) > max_part_time_open_entries:
            entries_to_park = set(random.sample(
                range(len(part_time_open_entries)),
                len(part_time_open_entries) - max_part_time_open_entries
            ))
            parked_entry_ids = {id(entry) for index, entry in enumerate(part_time_open_entries) if index in entries_to_park}
            entries = [entry for entry in entries if id(entry) not in parked_entry_ids]

    session["entry_list"] = entries
    session["replacement_notes"] = replacement_notes
    return entries


def select_starting_field(session, all_qualifying_results):
    """Guarantee chartered cars, then fill to 40 with fastest open entries."""
    chartered = [q for q in all_qualifying_results if q.get("entry_status") == "chartered"]
    open_entries = [q for q in all_qualifying_results if q.get("entry_status") != "chartered"]

    # All chartered cars are guaranteed. Normally this is 36. If a long save ever
    # gets above 40 chartered cars, the charter guarantee wins over the field cap.
    open_slots = max(0, MAX_RACE_FIELD_SIZE - len(chartered))
    starters = chartered + open_entries[:open_slots]
    dnqs = open_entries[open_slots:]
    starters.sort(key=lambda x: x["qualifying_speed"], reverse=True)
    return starters, dnqs


def record_dnq_stats(session):
    if session.get("dnq_stats_recorded"):
        return
    for result in session.get("dnq_results", []):
        # Missing a race because of injury is not a DNQ for the injured driver.
        # If a relief entry fails to qualify, count the DNQ only for the substitute
        # who actually attempted the race, never for the injured regular driver.
        driver_name = result.get("driver")
        if not driver_name or is_driver_injured(driver_name):
            result["status"] = "Injury" if driver_name else "DNQ"
            continue
        ensure_driver_records(driver_name)
        season_stats[driver_name]["dnqs"] = season_stats[driver_name].get("dnqs", 0) + 1
        career_stats[driver_name]["dnqs"] = career_stats[driver_name].get("dnqs", 0) + 1
        result["status"] = "DNQ"
    session["dnq_stats_recorded"] = True


def apply_injury_rating_impact(driver_name, severe=False):
    driver_data = get_driver_data(driver_name)
    if not driver_data:
        return 0
    loss = random.randint(2, 5) if severe else random.randint(1, 3)
    for key in ["skill", "consistency", "intermediate", "short_track", "superspeedway", "road_course"]:
        if key in driver_data:
            driver_data[key] = max(40, driver_data[key] - loss)
    if "aggression" in driver_data:
        driver_data["aggression"] = max(40, driver_data["aggression"] - max(1, loss // 2))
    return loss


def find_permanent_replacement_for_retired_driver(team_data, seat):
    """Find a new full-time driver for a seat vacated by a career-ending
    injury, since that seat is permanently open (not a week-to-week
    substitute situation the way a temporary injury is). Uses the same
    candidate priority as find_replacement_driver_for_injured_seat
    (teammate's open car -> team prospect -> free agent), simplified since
    there's no already_used_drivers/weekly-entry-list context here -- this
    runs once, immediately, at the moment of the injury."""
    car_number = seat.get("number", "?")
    team_name = team_data.get("name", "Unknown")

    for candidate_seat in team_data.get("seats", []):
        if candidate_seat is seat:
            continue
        if not is_open_seat(candidate_seat):
            continue
        candidate = candidate_seat.get("driver", "")
        candidate_data = get_driver_data(candidate)
        if candidate and candidate_data and is_driver_eligible_for_cup_relief(candidate_data) \
                and not is_driver_injured(candidate) and not is_driver_suspended(candidate):
            return candidate, "open_car_driver"

    team_prospects = [
        prospect for prospect in prospects
        if prospect_team_matches(prospect, team_data)
        and is_driver_eligible_for_cup_relief(prospect)
        and not is_driver_injured(prospect.get("name"))
        and not is_driver_suspended(prospect.get("name"))
    ]
    if team_prospects:
        prospect = max(team_prospects, key=lambda p: (p.get("skill", 0), p.get("consistency", 0)))
        prospects.remove(prospect)
        if prospect.get("name") not in [driver.get("name") for driver in drivers]:
            drivers.append(prospect)
        return prospect["name"], "team_prospect"

    available_free_agents = [
        get_driver_data(name) for name in free_agents
        if get_driver_data(name) and is_driver_eligible_for_cup_relief(get_driver_data(name))
        and not is_driver_injured(name) and not is_driver_suspended(name)
    ]
    if available_free_agents:
        chosen = max(available_free_agents, key=lambda d: (d.get("skill", 0), d.get("consistency", 0)))
        if chosen["name"] in free_agents:
            free_agents.remove(chosen["name"])
        return chosen["name"], "free_agent"

    # Last resort: a career-ending injury permanently vacates this seat (no
    # "wait for next race weekend" the way a temporary injury can), so unlike
    # find_replacement_driver_for_injured_seat's "leave the injured driver
    # listed" fallback (not available here -- they're retired), widen the
    # search to ANY eligible prospect league-wide rather than only ones
    # affiliated with this team. This should be rare (an empty chartered
    # seat with zero free agents AND zero team-matched prospects available
    # at the exact moment of the injury), but leaving the seat silently
    # empty forever is worse than a less narratively-ideal emergency signing.
    any_eligible_prospect = [
        prospect for prospect in prospects
        if is_driver_eligible_for_cup_relief(prospect)
        and not is_driver_injured(prospect.get("name"))
        and not is_driver_suspended(prospect.get("name"))
    ]
    if any_eligible_prospect:
        prospect = max(any_eligible_prospect, key=lambda p: (p.get("skill", 0), p.get("consistency", 0)))
        prospects.remove(prospect)
        if prospect.get("name") not in [driver.get("name") for driver in drivers]:
            drivers.append(prospect)
        return prospect["name"], "any_prospect"

    return None, None


def retire_driver_due_to_career_ending_injury(driver_name):
    driver_data = get_driver_data(driver_name)
    if not driver_data:
        return
    stats_snapshot = career_stats.get(driver_name, {}).copy()
    # Capture team/number before remove_driver_from_all_teams() wipes the
    # seat, so this season's standings can still show who they were
    # actually racing for, instead of falling back to "Free Agent" / "??"
    # for a driver who raced most of the season on a real team.
    last_team = get_driver_team_name(driver_name)
    last_number = get_driver_number(driver_name)
    record = build_retired_driver_record(driver_data, "Career-ending injury")
    if last_team and last_team != "Free Agent":
        record["last_team"] = last_team
        record["last_number"] = last_number
    if not any(retired.get("name") == driver_name for retired in retired_drivers_history):
        retired_drivers_history.append(record)

    # Find a permanent replacement BEFORE clearing the seat below, while we
    # still know which team/seat this driver occupied. Unlike a temporary
    # injury (where a week-to-week sub fills in via
    # find_replacement_driver_for_injured_seat during race-weekend entry
    # building), a career-ending injury vacates the seat for good right
    # now, so the replacement needs to be found and seated immediately --
    # nothing in the normal race-weekend flow ever connects an empty seat
    # back to "this is who got hurt and why it's open."
    team_data, seat = find_team_and_seat(driver_name)
    if team_data and seat:
        replacement_name, source = find_permanent_replacement_for_retired_driver(team_data, seat)
        if replacement_name:
            ensure_driver_records(replacement_name)
            seat["driver"] = replacement_name
            record_injury_substitute_for_history(driver_name, replacement_name, last_number, last_team)

    remove_driver_from_all_teams(driver_name)
    if driver_name in free_agents:
        free_agents.remove(driver_name)
    driver_injuries.pop(driver_name, None)
    active_injury_substitutes.pop(driver_name, None)
    if driver_data in drivers:
        drivers.remove(driver_data)


def maybe_process_race_injuries(session):
    """Small chance that crash DNFs produce injuries for future races."""
    new_injuries = []
    track_type = session.get("track", {}).get("type", "intermediate")
    crash_results = [
        result for result in session.get("race_results", [])
        if "Crash" in result.get("status", "") or "Flip" in result.get("status", "")
    ]
    if not crash_results:
        session["new_injuries"] = []
        return []

    for result in crash_results:
        driver_name = result.get("driver")
        if not driver_name or is_driver_injured(driver_name):
            continue
        base_chance = 4
        if "Flip" in result.get("status", ""):
            base_chance += 1
        if track_type == "superspeedway":
            base_chance += 3
        elif track_type == "short_track":
            base_chance += 2
        if random.randint(1, 1000) > base_chance:
            continue

        career_ending = random.randint(1, 100) <= (3 if "Flip" in result.get("status", "") else 2)
        if career_ending:
            injury_text = f"{format_driver_with_number(driver_name)} suffered a career-ending injury after a crash at {get_race_display_name(session['track'])}."
            session.setdefault("incidents", []).append({"type": "Injury", "driver": driver_name, "text": injury_text})
            injury_history.append({"year": current_year, "race": get_race_display_name(session["track"]), "driver": driver_name, "number": result.get("number"), "team": result.get("team"), "races_missed": "Career", "career_ending": True, "substitute": "TBD"})
            retire_driver_due_to_career_ending_injury(driver_name)
            new_injuries.append(driver_name)
            continue

        races_missed = random.choices([1, 2, 3, 4, 5, 6], weights=[42, 24, 15, 9, 6, 4])[0]
        severe = races_missed >= 4
        rating_loss = apply_injury_rating_impact(driver_name, severe=severe)
        driver_injuries[driver_name] = {
            "races_left": races_missed,
            "original_race": get_race_display_name(session["track"]),
            "year": current_year,
            "rating_loss": rating_loss,
        }
        injury_history.append({"year": current_year, "race": get_race_display_name(session["track"]), "driver": driver_name, "number": result.get("number"), "team": result.get("team"), "races_missed": races_missed, "career_ending": False, "substitute": "TBD"})
        injury_text = f"{driver_name} was injured in a crash and is expected to miss {races_missed} race{'s' if races_missed != 1 else ''}."
        session.setdefault("incidents", []).append({"type": "Injury", "driver": driver_name, "text": injury_text})
        new_injuries.append(driver_name)

    session["new_injuries"] = new_injuries
    return new_injuries


def advance_injury_recovery_after_race(new_injuries=None):
    new_injuries = set(new_injuries or [])
    recovered = []
    for driver_name in list(driver_injuries.keys()):
        if driver_name in new_injuries:
            continue
        driver_injuries[driver_name]["races_left"] -= 1
        if driver_injuries[driver_name].get("races_left", 0) <= 0:
            recovered.append(driver_name)
            driver_injuries.pop(driver_name, None)
            assignment = active_injury_substitutes.pop(driver_name, None)
            if assignment:
                substitute_name = assignment.get("substitute")
                # Keep the substitute in standings/history for the season, but stop treating
                # them as the active replacement once the injured driver returns.
                if substitute_name:
                    recovery_news.append(f"{format_driver_with_number(substitute_name)} has completed relief duty in the #{assignment.get('number', '??')} car after {format_driver_with_number(driver_name)} was cleared to return.")
    for driver_name in recovered:
        recovery_news.append(f"{format_driver_with_number(driver_name)} has been cleared to return after recovering from injury.")
    return recovered


def build_injury_recovery_news():
    if recovery_news and random.randint(1, 100) <= 65:
        return random.choice(recovery_news[-6:])
    active = [name for name, info in driver_injuries.items() if info.get("races_left", 0) > 0]
    if active:
        driver_name = random.choice(active)
        info = driver_injuries[driver_name]
        return f"{format_driver_with_number(driver_name)} continues to recover from injuries suffered at {info.get('original_race', 'a recent race')} and is expected to miss {info.get('races_left', 0)} more race{'s' if info.get('races_left', 0) != 1 else ''}."
    recent = [item for item in injury_history[-10:] if not item.get("career_ending")]
    if recent and random.randint(1, 100) <= 20:
        item = random.choice(recent)
        return f"Garage sources say {format_driver_with_number(item['driver'])} is still dealing with the effects of an injury from {item.get('race', 'a recent race')}."
    return None


def print_race_info(session):
    print(f"\nTrack: {get_race_display_name(session['track'])}")
    print(f"Type: {session['track']['type']}")
    print(f"Laps: {session['track'].get('laps', 'N/A')}")
    print(f"Qualifying complete: {'Yes' if session['qualifying_done'] else 'No'}")
    print(f"Race complete: {'Yes' if session['race_done'] else 'No'}")
    entries = build_race_entry_list(session)
    entries = sorted(entries, key=lambda entry: sort_car_number_value(entry.get("number", "?")))
    print(f"\nEntry List ({len(entries)} cars entered; max {MAX_RACE_FIELD_SIZE} starters):")
    for entry in entries:
        repl = f" SUB for {entry['replacement_for']}" if entry.get("replacement_for") else ""
        status = entry.get("entry_status", "open").upper()
        print(f"- #{entry.get('number')} {format_driver_name(entry.get('driver'))} | {status}{repl}")
    if session.get("qualifying_done") and session.get("dnq_results"):
        print("\nDNQ:")
        for q in session["dnq_results"]:
            print(f"- #{q.get('number')} {format_driver_name(q.get('driver'))} | {q.get('team')}")

def get_stage_points(stage_results):
		stage_points = {}
		points_awarded = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
		for i, result in enumerate(stage_results[:10]):
				stage_points[result["driver"]] = points_awarded[i]
		return stage_points




def normalize_prospect_team_name(prospect):
    team_name = prospect.get("team", "None")
    if not team_name:
        return "None"
    return str(team_name)


def prospect_team_matches(prospect, team_data):
    prospect_team = normalize_prospect_team_name(prospect)
    if prospect_team.lower() == "none":
        return False
    return prospect_team.lower() == team_data.get("name", "").lower()


def get_prospect_affiliated_team(prospect):
    """Return the Cup team a prospect is tied to, if that team exists."""
    prospect_team = normalize_prospect_team_name(prospect)
    if prospect_team.lower() == "none":
        return None
    for team_data in teams:
        if team_data.get("name", "").lower() == prospect_team.lower():
            return team_data
    return None


def prospect_has_real_affiliated_team(prospect):
    return get_prospect_affiliated_team(prospect) is not None


def affiliated_team_has_realistic_cup_path(prospect):
    """Return True if the prospect's own team has a believable Cup opening.

    If the affiliated organization has an empty/weak/underperforming full-time
    seat, that organization should keep first claim. If it has no realistic
    room, the prospect can be loaned to a same-manufacturer team instead of
    being trapped in development or unrealistically poached outright.
    """
    affiliated_team = get_prospect_affiliated_team(prospect)
    if not affiliated_team or is_user_team_data(affiliated_team):
        return False
    driver_lookup = {driver.get("name"): driver for driver in drivers}
    prospect_skill = prospect.get("skill", 65)

    for seat in get_full_time_seats(affiliated_team):
        if is_offseason_seat_locked(affiliated_team, seat):
            continue
        current_name = seat.get("driver", "")
        if not current_name:
            return True
        if is_offseason_driver_locked(current_name):
            continue
        if is_driver_owner_for_team(current_name, affiliated_team):
            continue
        current_driver = driver_lookup.get(current_name)
        if not current_driver or current_driver.get("is_player"):
            continue
        skill_gap = prospect_skill - current_driver.get("skill", 70)
        underperforming = standings.get(current_name, 0) < 85
        if (current_driver.get("skill", 70) <= max(84, prospect_skill - 1) or underperforming or skill_gap >= 1):
            if can_replace_current_driver(current_driver, prospect, affiliated_team, seat, reason="prospect_promotion"):
                return True
    return False


def is_prospect_loan_candidate(prospect):
    """Top prospects blocked by their own team can be loaned within a make."""
    affiliated_team = get_verified_prospect_loaning_team(prospect)
    if not prospect or not affiliated_team:
        return False
    if prospect.get("skill", 0) < 84:
        return False
    if not can_driver_sign_cup_seat(prospect, allow_rare_under_21=False):
        return False
    if affiliated_team_has_realistic_cup_path(prospect):
        return False
    return True


def build_prospect_loan_text(loaning_team, receiving_team, prospect_name, seat, replaced_driver=None):
    car_number = seat.get("number", "?")
    if replaced_driver:
        return (
            f"{loaning_team.get('name', 'Unknown Team')} loans {prospect_name} to "
            f"{receiving_team.get('name', 'Unknown Team')} to replace {replaced_driver} in the #{car_number} car."
        )
    return (
        f"{loaning_team.get('name', 'Unknown Team')} loans {prospect_name} to "
        f"{receiving_team.get('name', 'Unknown Team')} to drive the #{car_number} car."
    )


def is_development_pipeline_driver(driver_data):
    """Return True for drivers still controlled by a prospect pipeline.

    A driver who has already been promoted to a regular Cup seat is no longer
    considered an active prospect, even if he originally came from prospects.
    """
    if not driver_data:
        return False
    if driver_data.get("cup_promoted") or driver_data.get("cup_promotion_year"):
        return False
    team_name = normalize_prospect_team_name(driver_data)
    if team_name.lower() == "none":
        return False
    return bool(driver_data.get("former_prospect") or driver_data.get("former_cup_driver") or driver_data.get("age", 99) <= 25)


def get_affiliated_prospect_priority_pool(team_data, min_skill=0, cup_only=True):
    """Return available prospects directly linked to this organization.

    This is used before open-seat and Cup-seat prospect searches so a team
    promotes from its own development pipeline first instead of skipping over
    its own prospect for another organization's prospect.
    """
    pool = []
    for prospect in prospects:
        if not prospect_team_matches(prospect, team_data):
            continue
        if prospect.get("skill", 0) < min_skill:
            continue
        if cup_only and not can_driver_sign_cup_seat(prospect, allow_rare_under_21=False):
            continue
        if is_offseason_driver_locked(prospect.get("name", "")):
            continue
        pool.append(prospect)
    return sorted(pool, key=lambda p: (p.get("skill", 0), p.get("consistency", 0), -p.get("age", 99)), reverse=True)


def get_prospect_team_fit_bonus(prospect, team_data):
    """Return the direct team-development fit bonus for a prospect.

    A named prospect team should matter more than manufacturer fit. Elite
    prospects should usually land with their own Cup organization when that
    organization has a realistic opening or a weak enough seat to replace.
    Prospects linked to another team can still sign elsewhere, but only when
    their own organization does not have an appropriate path.
    """
    if prospect_team_matches(prospect, team_data):
        # Affiliation should be the strongest signing signal. A team with a
        # named development prospect should overwhelmingly prefer that driver.
        return 260
    prospect_team = normalize_prospect_team_name(prospect)
    if prospect_team.lower() != "none":
        # Do not completely forbid cross-pipeline signings, but make them a
        # fallback instead of the normal outcome.
        return -90
    return 0


def get_prospect_interest_label(prospect):
    prospect_team = normalize_prospect_team_name(prospect)
    if prospect_team.lower() != "none":
        return prospect_team
    return "Cup"

#SIGNS FREE AGENTS FOR PART-TIME SEATS
def score_open_seat_candidate(driver_data, team_data, seat, candidate_type):
    skill = driver_data.get("skill", 65)
    age = driver_data.get("age", 25)
    score = skill

    # Open seats are fallback rides. Full-time open seats are more attractive
    # than part-time seats, but chartered rides are still handled separately
    # and remain the strongest option.
    if seat.get("open_full_time"):
        score += 10
    else:
        score -= 6

    if candidate_type == "prospect":
        score += get_prospect_team_fit_bonus(driver_data, team_data)
    elif driver_data.get("manufacturer") == team_data.get("manufacturer"):
        score += 8

    if candidate_type == "prospect":
        # Teams use open cars mostly for high-upside prospects, not random rookies.
        if skill >= 84:
            score += 18
        elif skill >= 80:
            score += 9
        if age <= 24:
            score += 6
        else:
            score -= 4
    else:
        # Older veterans near the end of their careers are realistic part-time
        # open-car candidates, while prime-age mid-pack free agents should prefer
        # chartered seats and be less likely to settle for a part-time program.
        if age >= 38:
            score += 14
        elif age >= 34:
            score += 7
        elif 27 <= age <= 33 and skill < 86:
            score -= 10
        if driver_data.get("former_prospect"):
            score += 4

    score += random.randint(-5, 5)
    return score


#SIGNS FREE AGENTS FOR PART-TIME / FULL-TIME OPEN SEATS
def sign_driver_to_open_seat(team_data, seat, already_used_drivers=None):
    if already_used_drivers is None:
        already_used_drivers = set()

    current_driver = seat.get("driver", "")
    if current_driver:
        ensure_driver_records(current_driver)
        already_used_drivers.add(current_driver)
        return current_driver

    active_names = get_active_driver_names()
    driver_lookup_table = {driver["name"]: driver for driver in drivers}
    candidates = []

    for name in list(dict.fromkeys(free_agents)):
        driver_data = driver_lookup_table.get(name)
        if not driver_data or name in active_names or name in already_used_drivers:
            continue
        # Part-time open seats are fallback rides. Do not park strong prime-age
        # drivers there; keep them available for full-time/chartered silly season
        # placement instead. Older veterans can still run occasional starts.
        if not seat.get("open_full_time"):
            if driver_data.get("age", 30) < 34:
                continue
            if driver_data.get("skill", 70) >= 84 and driver_data.get("age", 30) < 40:
                continue
            if driver_data.get("skill", 70) < 82:
                continue
        candidates.append({
            "type": "free_agent",
            "driver": driver_data,
            "score": score_open_seat_candidate(driver_data, team_data, seat, "free_agent")
        })

    affiliated_prospect_candidates = []
    for prospect in prospects:
        if prospect.get("name") in already_used_drivers:
            continue

        prospect_team = normalize_prospect_team_name(prospect) if 'normalize_prospect_team_name' in globals() else prospect.get("team", "None")
        linked_to_another_team = prospect_team.lower() != "none" and not prospect_team_matches(prospect, team_data)

        # Open seats should be a real path for elite prospects, not every prospect.
        if prospect.get("skill", 65) < (78 if seat.get("open_full_time") else 82):
            continue

        # A team's own prospects are considered first. Other teams should not
        # routinely poach named prospects into open cars, especially part-time
        # open cars. Very elite prospects can still rarely land elsewhere if
        # their own organization never has a path.
        if linked_to_another_team and prospect_has_real_affiliated_team(prospect):
            # Do not sign another organization's named prospect into an open car.
            # Their affiliated team gets first claim unless that team no longer exists.
            continue

        candidate = {
            "type": "prospect",
            "driver": prospect,
            "score": score_open_seat_candidate(prospect, team_data, seat, "prospect")
        }
        if prospect_team_matches(prospect, team_data):
            affiliated_prospect_candidates.append(candidate)
        candidates.append(candidate)

    if affiliated_prospect_candidates:
        candidates = affiliated_prospect_candidates

    if candidates:
        candidates.sort(key=lambda item: item["score"], reverse=True)
        chosen = candidates[0] if affiliated_prospect_candidates else random.choice(candidates[:min(3, len(candidates))])
        new_driver = chosen["driver"]

        if chosen["type"] == "prospect":
            mark_driver_as_cup_promoted(new_driver, team_data, seat)
            remove_promoted_driver_from_prospects(new_driver["name"])
            if new_driver["name"] not in driver_lookup_table:
                drivers.append(new_driver)
        else:
            free_agents[:] = [name for name in free_agents if name != new_driver["name"]]

        new_driver["contract_years"] = 1
        seat["driver"] = new_driver["name"]
        ensure_driver_records(new_driver["name"])
        already_used_drivers.add(new_driver["name"])
        return new_driver["name"]

    # Only full-time open cars and planned part-time programs should dip into
    # generic generated drivers. Ordinary one-off extras can remain unfilled if
    # no realistic prospect/veteran candidate exists, but scheduled part-time
    # programs such as Front Row #36, 23XI #67, NY, Beard, MBM, and Live Fast
    # need a driver so they can actually attempt races.
    if (
        not seat.get("open_full_time")
        and not seat.get("single_car_open_team")
        and not seat.get("planned_part_time_open")
    ):
        return None

    new_driver = generate_prospects()
    base_name = new_driver["name"]
    counter = 1
    existing_names = {driver["name"] for driver in drivers}

    while new_driver["name"] in existing_names or new_driver["name"] in already_used_drivers:
        counter += 1
        new_driver["name"] = f"{base_name} {counter}"

    new_driver["contract_years"] = 1
    drivers.append(new_driver)

    seat["driver"] = new_driver["name"]
    ensure_driver_records(new_driver["name"])
    already_used_drivers.add(new_driver["name"])

    return new_driver["name"]

def build_open_seat_signing_text(team_data, driver_name, seat):
    car_text = get_seat_number_text(seat) if 'get_seat_number_text' in globals() else f"#{seat.get('number', '?')}"
    seat_type = "full-time open" if seat.get("open_full_time", False) else "part-time"
    return f"{team_data.get('name', 'Unknown Team')} signs {format_driver_name(driver_name)} to drive the {seat_type} {car_text} car."


#HELPER FUNCTION FOR OPEN TEAMS
def sign_open_seat_drivers():
		already_used_drivers = get_active_driver_names()
		for team_data in teams:
				for seat in team_data["seats"]:
						if is_open_seat(seat) and not seat.get("driver"):
								signed_driver = sign_driver_to_open_seat(team_data, seat, already_used_drivers)
								if signed_driver and globals().get("is_offseason_running", False):
									record_offseason_event("signing", build_open_seat_signing_text(team_data, signed_driver, seat))


def score_chartered_seat_candidate(driver_data, team_data, candidate_type="free_agent"):
    """Score emergency/full-time candidates for an empty chartered car.

    This is a late-offseason safety net. Chartered cars should never be left
    blank when legitimate free agents or Cup-eligible prospects exist. It
    prefers proven free agents first, then strong prospects, and only generates
    a filler driver if the market has truly run dry.
    """
    if not driver_data:
        return -9999
    score = driver_data.get("skill", 65) * 3 + driver_data.get("consistency", 70)
    if driver_data.get("manufacturer") == team_data.get("manufacturer"):
        score += 18
    if candidate_type == "free_agent":
        score += 35
        score += career_stats.get(driver_data.get("name"), {}).get("wins", 0) * 3
        if 26 <= driver_data.get("age", 30) <= 38:
            score += 10
    else:
        score += get_prospect_team_fit_bonus(driver_data, team_data) if 'get_prospect_team_fit_bonus' in globals() else 0
        if driver_data.get("skill", 65) >= 84:
            score += 20
    score += random.randint(-4, 4)
    return score


def sign_driver_to_empty_chartered_seat(team_data, seat, already_used_drivers=None):
    """Fill a blank chartered seat from the real market before generating anyone.

    This final-offseason safety net must consider more than the explicit
    free_agents list. In long saves, a driver can be removed from a seat by
    cleanup/normalization before being put back into the free-agent list, which
    is what caused chartered cars to stay blank even when good unsigned drivers
    existed in drivers[]. The candidate pool is now:
    1) listed free agents,
    2) any unsigned normal Cup driver in drivers[],
    3) Cup-eligible prospects.
    """
    if already_used_drivers is None:
        already_used_drivers = set(get_active_driver_names())
    if not team_data or team_data.get("closed") or not seat or not is_chartered_seat(seat) or seat.get("driver"):
        return None
    if is_user_team_data(team_data) or seat_has_protected_driver_owner(seat, team_data):
        return None

    driver_lookup = {driver.get("name"): driver for driver in drivers}
    candidates = []
    candidate_names = set()

    def add_driver_candidate(driver_data, source_type="free_agent", listed_free_agent=False):
        if not driver_data:
            return
        driver_name = driver_data.get("name")
        if not driver_name or driver_name in candidate_names or driver_name in already_used_drivers:
            return
        if driver_data.get("is_player") or is_protected_driver_owner(driver_name):
            return
        if not can_driver_sign_cup_seat(driver_data, allow_rare_under_21=False):
            return
        candidate_names.add(driver_name)
        score = score_chartered_seat_candidate(driver_data, team_data, source_type)
        if not listed_free_agent:
            # Still usable, but drivers who are explicitly in the FA market should
            # be preferred over stale unsigned drivers recovered from drivers[].
            score -= 8
        candidates.append({
            "type": "free_agent",
            "driver": driver_data,
            "score": score
        })

    for name in dict.fromkeys(free_agents):
        add_driver_candidate(driver_lookup.get(name), "free_agent", listed_free_agent=True)

    # Long-save repair: include unsigned drivers who exist in drivers[] even if a
    # previous cleanup path failed to append them to free_agents.
    for driver_data in drivers:
        add_driver_candidate(driver_data, "free_agent", listed_free_agent=False)

    # Free agents/unsigned drivers get first priority. Only use prospects if the
    # regular market cannot cover the empty charter.
    if not candidates:
        for prospect in prospects:
            prospect_name = prospect.get("name")
            if not prospect_name or prospect_name in already_used_drivers:
                continue
            if not can_driver_sign_cup_seat(prospect, allow_rare_under_21=False):
                continue
            if prospect.get("skill", 65) < 74:
                continue
            candidates.append({
                "type": "prospect",
                "driver": prospect,
                "score": score_chartered_seat_candidate(prospect, team_data, "prospect")
            })

    if candidates:
        candidates.sort(key=lambda item: item["score"], reverse=True)
        chosen = candidates[0]
        driver_data = chosen["driver"]
        driver_name = driver_data.get("name")

        if chosen["type"] == "prospect":
            mark_driver_as_cup_promoted(driver_data, team_data, seat)
            remove_promoted_driver_from_prospects(driver_name)
            if driver_name not in driver_lookup:
                drivers.append(driver_data)
        else:
            free_agents[:] = [name for name in free_agents if name != driver_name]

        remove_driver_signing_event(driver_name)
        remove_prospect_affiliation_event(driver_name)
        remove_driver_from_part_time_seats(driver_name)
        seat["driver"] = driver_name
        driver_data["contract_years"] = max(1, random.randint(1, 3))
        ensure_driver_records(driver_name)
        already_used_drivers.add(driver_name)

        if globals().get("is_offseason_running", False):
            record_offseason_event(
                "signing",
                build_offseason_seat_move_text(team_data, driver_name, seat, "signs"),
                driver=driver_name,
                team=team_data.get("name"),
                number=str(seat.get("number")),
                event_type="empty_charter_filled",
            )
        return driver_name

    # True market-exhaustion fallback. This should be rare, but a chartered Cup
    # car should still not stay blank for a season.
    new_driver = generate_prospects()
    base_name = new_driver.get("name", "Generated Driver")
    existing_names = {driver.get("name") for driver in drivers} | already_used_drivers
    counter = 1
    while new_driver.get("name") in existing_names:
        counter += 1
        new_driver["name"] = f"{base_name} {counter}"
    new_driver["contract_years"] = 1
    new_driver["cup_veteran"] = False
    drivers.append(new_driver)
    seat["driver"] = new_driver["name"]
    ensure_driver_records(new_driver["name"])
    already_used_drivers.add(new_driver["name"])
    if globals().get("is_offseason_running", False):
        record_offseason_event(
            "signing",
            build_offseason_seat_move_text(team_data, new_driver["name"], seat, "signs"),
            driver=new_driver["name"],
            team=team_data.get("name"),
            number=str(seat.get("number")),
            event_type="empty_charter_generated_fallback",
        )
    return new_driver["name"]


def get_empty_chartered_seats(include_user_team=False):
    """Return active chartered seats that still need a signed driver."""
    empty = []
    for team_data in teams:
        if team_data.get("closed"):
            continue
        if is_user_team_data(team_data) and not include_user_team:
            continue
        for seat in team_data.get("seats", []):
            if is_chartered_seat(seat) and not seat.get("driver") and not seat_has_protected_driver_owner(seat, team_data):
                empty.append((team_data, seat))
    return empty


def ensure_all_chartered_cars_have_drivers(max_passes=4):
    """Final-offseason safety net for blank chartered cars.

    Some late cleanup functions can clear duplicate/invalid drivers after an
    earlier filler pass. This loops a few times and normalizes between passes so
    the offseason cannot end with an active AI chartered car blank.
    """
    filled = []
    for _ in range(max_passes):
        empty_seats = get_empty_chartered_seats()
        if not empty_seats:
            break
        already_used_drivers = set(get_active_driver_names())
        pass_filled = []
        for team_data, seat in empty_seats:
            signed_driver = sign_driver_to_empty_chartered_seat(team_data, seat, already_used_drivers)
            if signed_driver:
                pass_filled.append((team_data.get("name"), seat.get("number"), signed_driver))
                filled.append((team_data.get("name"), seat.get("number"), signed_driver))
        if not pass_filled:
            break
        normalize_rosters()
    return filled


def finalize_chartered_driver_coverage(before_snapshot=None):
    """Authoritative end-of-offseason charter coverage pass.

    This should run after scripted moves, talent-floor enforcement, roster
    reconciliation, and recap cleanup. It fills any chartered seat that those
    systems accidentally left blank and then records missing recap lines.
    """
    filled = ensure_all_chartered_cars_have_drivers()
    if before_snapshot is not None:
        ensure_full_time_roster_changes_logged(before_snapshot)
        cleanup_invalid_contract_extension_events()
        cleanup_redundant_offseason_events(before_snapshot)
        cleanup_invalid_contract_extension_events()
    return filled


def create_race_session(track, team):
    return {
        "track": track,
        "team": team,
        "qualifying_done": False,
        "race_done": False,
        "qualifying_results": [],
        "race_results": [],
        "incidents": [],
        "cautions": 0,
        "stage_1_results": [],
        "stage_2_results": [],
        "stage_points": {},
        "weather_note": "",
        "weather_type": "clear",
        "scheduled_laps": track.get("laps", 0),
        "race_laps": track.get("laps", 0),
        "most_laps_led": None,
        "lead_changes": 0,
        "overtime": False,
        "overtime_laps": 0,
        "decisive_pass_note": "",
        "last_caution_lap": None,
        "photo_finish_note": "",
        "entry_list": [],
        "dnq_results": [],
        "replacement_notes": [],
        "dnq_stats_recorded": False,
        "article": ""
    }


def run_qualifying(session):
    track = session["track"]
    track_type = track["type"]
    all_qualifying_results = []

    entries = build_race_entry_list(session)
    for entry in entries:
        driver_name = entry.get("driver", "")
        driver_data = get_driver_data(driver_name)
        if not driver_data:
            continue

        car_rating = get_effective_car_rating(entry["team_data"], entry["seat"])
        track_rating_weight = 0.55 if track_type == "road_course" else 0.25
        qualifying_variance = 16 if track_type == "road_course" else 20
        qualifying_speed = (
            car_rating
            + driver_data.get("skill", 75)
            + driver_data.get(track_type, 75) * track_rating_weight
            + random.randint(-qualifying_variance, qualifying_variance)
        )
        qualifying_speed -= get_rookie_performance_penalty(driver_name, track_type)
        all_qualifying_results.append({
            "number": entry.get("number", "?"),
            "driver": driver_name,
            "team": entry.get("team", "Unknown"),
            "qualifying_speed": qualifying_speed,
            "car_rating": car_rating,
            "entry_status": entry.get("entry_status", "open"),
            "open_full_time": entry.get("open_full_time", False),
            "replacement_for": entry.get("replacement_for", ""),
            "injury_substitute": entry.get("injury_substitute", False),
        })

    all_qualifying_results.sort(key=lambda x: x["qualifying_speed"], reverse=True)
    starters, dnqs = select_starting_field(session, all_qualifying_results)
    session["all_qualifying_results"] = all_qualifying_results
    session["qualifying_results"] = starters
    session["dnq_results"] = dnqs
    session["qualifying_done"] = True
    record_dnq_stats(session)

    print("\nQualifying Complete!")
    if dnqs:
        print(f"{len(dnqs)} open cars failed to qualify for the {MAX_RACE_FIELD_SIZE}-car field.")
    print(f"\n=== {track['name']} Starting Lineup - Top 10 ===")
    for i, qualifying_result in enumerate(session["qualifying_results"][:10], 1):
        print(f"{i}. #{qualifying_result['number']} {format_driver_name(qualifying_result['driver'])}")

def get_incident_profile(track_type):
    if track_type == "superspeedway":
        return {"big_one": 75, "wreck": 12, "mechanical": 5, "tire": 5, "spin": 8}
    if track_type == "short_track":
        return {"big_one": 10, "wreck": 10, "mechanical": 6, "tire": 6, "spin": 16}
    if track_type == "road_course":
        return {"big_one": 6, "wreck": 7, "mechanical": 6, "tire": 4, "spin": 14}
    return {"big_one": 3, "wreck": 8, "mechanical": 6, "tire": 5, "spin": 6}


def create_race_incidents(race_results, track_type, session=None):
    """Create race incidents with lap timing that matches final finishing order.

    Key realism rules:
    - DNFs from the same Big One / multi-car crash share the same lap.
    - Later-lap DNFs are scored ahead of earlier-lap DNFs.
    - Stage winners cannot be shown as crashing before the stage they won.
    - Superspeedways can have a Big One plus additional smaller crashes.
    """
    profile = get_incident_profile(track_type)
    incidents = []
    dnf_drivers = set()
    race_laps = session.get("race_laps", 0) if session else 0
    race_laps = max(1, race_laps or 1)

    def incident_lap(min_pct=0.01, max_pct=0.97):
        return max(1, min(race_laps, int(random.uniform(min_pct, max_pct) * race_laps)))

    def protect_stage_winner_lap(driver_name, lap):
        if not session or lap is None:
            return lap
        stage_1 = session.get("stage_1_results", [])
        stage_2 = session.get("stage_2_results", [])
        stage_1_name = stage_1[0].get("driver") if stage_1 else None
        stage_2_name = stage_2[0].get("driver") if stage_2 else None
        if driver_name == stage_2_name:
            return max(lap, int(race_laps * 0.68))
        if driver_name == stage_1_name:
            return max(lap, int(race_laps * 0.36))
        return lap

    def set_dnf(result, reason, lap, penalty=500):
        lap = protect_stage_winner_lap(result.get("driver"), lap)
        result["status"] = reason
        result["dnf_lap"] = lap
        result["performance"] -= penalty
        dnf_drivers.add(result.get("driver"))
        return lap

    def crash_text(drivers_out, lap):
        names = ", ".join(r.get("driver", "Unknown") for r in drivers_out[:3])
        if len(drivers_out) > 3:
            names += f" and {len(drivers_out) - 3} others"
        return names

    # Build major crash clusters first. These are shared-lap events, so the
    # result list will never show five cars from the same wreck with random,
    # contradictory DNF laps.
    available_for_crash = [r for r in race_results[6:] if r.get("driver") not in dnf_drivers]
    if len(race_results) >= 12 and random.randint(1, 100) <= profile["big_one"]:
        possible = race_results[8:]
        involved_count = min(len(possible), random.randint(6, 20 if track_type == "superspeedway" else 10))
        involved = random.sample(possible, involved_count)
        dnf_count = random.randint(2, min(7 if track_type == "superspeedway" else 4, involved_count))
        dnf_group = random.sample(involved, dnf_count)
        big_one_lap = incident_lap(0.25, 0.94)
        for result in involved:
            result["performance"] -= random.randint(20, 75)
            if result in dnf_group:
                set_dnf(result, "DNF - Crash", big_one_lap, penalty=520)
        incidents.append({
            "type": "Big One",
            "lap": big_one_lap,
            "drivers": [r.get("driver") for r in involved],
            "dnf_drivers": [r.get("driver") for r in dnf_group],
            "text": f"The Big One collected {involved_count} cars and knocked {dnf_count} drivers out of the race on lap {big_one_lap}."
        })
        available_for_crash = [r for r in available_for_crash if r.get("driver") not in dnf_drivers]

    # Add occasional smaller multi-car crashes, especially at Daytona/Talladega/Atlanta.
    if track_type == "superspeedway":
        multi_crash_attempts = random.randint(1, 3)
        multi_crash_chance = 58
    elif track_type == "short_track":
        multi_crash_attempts = random.randint(0, 2)
        multi_crash_chance = 28
    else:
        multi_crash_attempts = random.randint(0, 1)
        multi_crash_chance = 16

    used_multi_laps = {incident.get("lap") for incident in incidents if incident.get("lap")}
    for _ in range(multi_crash_attempts):
        available_for_crash = [r for r in race_results[8:] if r.get("driver") not in dnf_drivers]
        if len(available_for_crash) < 3 or random.randint(1, 100) > multi_crash_chance:
            continue
        involved_count = min(len(available_for_crash), random.randint(2, 6 if track_type == "superspeedway" else 4))
        involved = random.sample(available_for_crash, involved_count)
        dnf_count = random.randint(1, min(3, involved_count))
        dnf_group = random.sample(involved, dnf_count)
        crash_lap = incident_lap(0.20, 0.97)
        tries = 0
        while crash_lap in used_multi_laps and tries < 8:
            crash_lap = incident_lap(0.20, 0.97)
            tries += 1
        used_multi_laps.add(crash_lap)
        for result in involved:
            result["performance"] -= random.randint(15, 65)
            if result in dnf_group:
                set_dnf(result, "DNF - Crash", crash_lap, penalty=515)
        incidents.append({
            "type": "Multi-Car Crash",
            "lap": crash_lap,
            "drivers": [r.get("driver") for r in involved],
            "dnf_drivers": [r.get("driver") for r in dnf_group],
            "text": f"A {involved_count}-car crash on lap {crash_lap} ended the day for {crash_text(dnf_group, crash_lap)}."
        })

    for result in race_results:
        if result.get("driver") in dnf_drivers:
            continue
        driver_data = get_driver_data(result["driver"])
        aggression = driver_data.get("aggression", 75) if driver_data else 75
        consistency = driver_data.get("consistency", 75) if driver_data else 75

        wreck_chance = profile["wreck"] + max(0, aggression - 85) // 3 - max(0, consistency - 85) // 4
        mechanical_chance = profile["mechanical"] + max(0, 78 - result.get("car_rating", 75)) // 2
        tire_chance = profile["tire"]
        spin_chance = profile["spin"] + max(0, aggression - 90) // 2

        roll = random.randint(1, 100)
        if roll <= mechanical_chance:
            status = random.choice(["DNF - Engine", "DNF - Transmission", "DNF - Electrical"])
            lap = set_dnf(result, status, incident_lap(0.12, 0.985), penalty=505)
            incidents.append({"type": "Mechanical", "lap": lap, "text": f"{result['driver']} suffered a mechanical failure on lap {lap}."})
        elif roll <= mechanical_chance + tire_chance:
            if random.randint(1, 100) <= 35:
                lap = set_dnf(result, "DNF - Tire failure", incident_lap(0.20, 0.985), penalty=505)
                incidents.append({"type": "Tire", "lap": lap, "text": f"{result['driver']} had a tire failure on lap {lap}."})
            else:
                result["status"] = "Tire issue"
                result["incident_lap"] = incident_lap(0.20, 0.98)
                result["performance"] -= random.randint(25, 80)
                incidents.append({"type": "Tire", "lap": result.get("incident_lap"), "text": f"{result['driver']} had a costly tire problem on lap {result.get('incident_lap')}."})
        elif roll <= mechanical_chance + tire_chance + wreck_chance:
            lap = set_dnf(result, "DNF - Crash", incident_lap(0.22, 0.985), penalty=510)
            incidents.append({"type": "Crash", "lap": lap, "text": f"{result['driver']} crashed out of the race on lap {lap}."})
        elif roll <= mechanical_chance + tire_chance + wreck_chance + spin_chance:
            result["status"] = "Spin"
            result["incident_lap"] = incident_lap(0.12, 0.98)
            result["performance"] -= random.randint(15, 60)
            incidents.append({"type": "Spin", "lap": result.get("incident_lap"), "text": f"{result['driver']} spun and lost track position on lap {result.get('incident_lap')}."})

    add_flip_incident_once(race_results, incidents, dnf_drivers, track_type, session)
    score_dnf_results_by_lap(race_results)
    incidents.sort(key=lambda incident: (incident.get("lap") or 9999, incident.get("type", "")))
    return incidents


def score_dnf_results_by_lap(race_results):
    """Make DNF finishing order match NASCAR scoring logic.

    Cars that completed more laps should be scored higher. Cars out on the
    same lap keep some performance-based ordering so a multi-car crash still
    has a natural order within the group.
    """
    for result in race_results:
        status = str(result.get("status", ""))
        if not status.startswith("DNF"):
            continue
        dnf_lap = result.get("dnf_lap")
        if dnf_lap is None:
            dnf_lap = 1
            result["dnf_lap"] = dnf_lap
        original_performance = result.get("performance", 0)
        result["pre_dnf_performance"] = original_performance
        result["performance"] = -100000 + int(dnf_lap) * 100 + (original_performance / 1000.0)


def enforce_overtime_caution_timing(session):
    """Make overtime start from a believable late scheduled-distance caution.

    If a race goes into overtime, the caution that sends it to overtime should
    be inside the final couple laps of the scheduled distance. The race should
    not later report an overtime-period crash/spin/tire issue as the final
    caution, because that makes the recap read like overtime happened for no
    reason or ended under another unrelated yellow.
    """
    if not session or not session.get("overtime"):
        return

    scheduled_laps = max(1, int(session.get("scheduled_laps") or session.get("track", {}).get("laps", 1)))
    race_laps = max(scheduled_laps, int(session.get("race_laps", scheduled_laps)))
    trigger_lap = max(1, scheduled_laps - random.choice([1, 1, 1, 2, 2, 3, 4]))
    caution_types = {"Big One", "Crash", "Spin", "Tire", "Flip", "Multi-Car Crash"}
    incidents = session.get("incidents", [])

    caution_incidents = [incident for incident in incidents if incident.get("type") in caution_types]
    if not caution_incidents:
        incidents.append({
            "type": "Late Caution",
            "lap": trigger_lap,
            "text": f"A late caution on lap {trigger_lap} pushed the race into overtime."
        })
        session["incidents"] = incidents
        return

    # Pick the last caution-worthy incident as the overtime trigger and move it
    # to the final scheduled-distance laps. Any caution that had been generated
    # after that is moved before the trigger so the displayed final caution is
    # the overtime-causing yellow.
    trigger_incident = max(caution_incidents, key=lambda incident: incident.get("lap") or 0)
    old_trigger_lap = trigger_incident.get("lap")
    trigger_incident["lap"] = trigger_lap

    def move_result_lap(driver_name, old_lap, new_lap):
        if not driver_name:
            return
        for result in session.get("race_results", []):
            if result.get("driver") != driver_name:
                continue
            if result.get("dnf_lap") == old_lap or str(result.get("status", "")).startswith("DNF"):
                result["dnf_lap"] = new_lap
            if result.get("incident_lap") == old_lap:
                result["incident_lap"] = new_lap

    for driver_name in trigger_incident.get("dnf_drivers", []) or []:
        move_result_lap(driver_name, old_trigger_lap, trigger_lap)
    if trigger_incident.get("driver"):
        move_result_lap(trigger_incident.get("driver"), old_trigger_lap, trigger_lap)

    for incident in incidents:
        if incident is trigger_incident or incident.get("type") not in caution_types:
            continue
        lap = incident.get("lap")
        if lap and lap >= trigger_lap:
            new_lap = max(1, trigger_lap - random.randint(3, 18))
            old_lap = lap
            incident["lap"] = new_lap
            for driver_name in incident.get("dnf_drivers", []) or []:
                move_result_lap(driver_name, old_lap, new_lap)
            if incident.get("driver"):
                move_result_lap(incident.get("driver"), old_lap, new_lap)

    score_dnf_results_by_lap(session.get("race_results", []))
    incidents.sort(key=lambda incident: (incident.get("lap") or 9999, incident.get("type", "")))


#OVAL RACES CAN BE RAIN SHORTENED
#ROAD COURSE RACES CAN BE RAIN AFFECTED -- RC RATING MATTERS MORE
def determine_race_weather(track_type):
    if track_type == "road_course":
        if random.randint(1, 100) <= 22:
            return {
                "type": "rain_affected",
                "note": "The result of the race was affected by rain.",
                "variance_bonus": 12,
                "road_course_multiplier": 2.15,
            }
        return {"type": "clear", "note": "", "variance_bonus": 0, "road_course_multiplier": 1.35}

    rain_chance = 11 if track_type == "superspeedway" else 7
    if random.randint(1, 100) <= rain_chance:
        return {
            "type": "rain_shortened",
            "note": "The race was shortened by rain.",
            "variance_bonus": 34 if track_type == "superspeedway" else 22,
            "road_course_multiplier": 1.0,
        }

    return {"type": "clear", "note": "", "variance_bonus": 0, "road_course_multiplier": 1.0}


def add_flip_incident_once(race_results, incidents, dnf_drivers, track_type, session=None):
    flip_chance = 30 if track_type == "superspeedway" else 1
    if track_type == "road_course":
        flip_chance = 4

    if not race_results or random.randint(1, 100) > flip_chance:
        return

    crash_candidates = [
        result for result in race_results
        if "Crash" in result.get("status", "") or result.get("status", "") == "Spin"
    ]
    candidates = crash_candidates if crash_candidates else race_results[max(8, len(race_results) // 3):]
    if not candidates:
        candidates = race_results

    flipped = random.choice(candidates)
    roll_count = random.randint(1, 8 if track_type == "superspeedway" else 4)
    existing_lap = flipped.get("dnf_lap") or flipped.get("incident_lap")
    flipped["status"] = "DNF - Flip"
    if session:
        race_laps = max(1, session.get("race_laps", session.get("track", {}).get("laps", 1)))
        if existing_lap:
            flipped["dnf_lap"] = max(1, min(race_laps, int(existing_lap)))
        else:
            flipped["dnf_lap"] = max(1, min(race_laps, int(random.uniform(0.22, 0.97) * race_laps)))
    flipped["performance"] -= 500
    dnf_drivers.add(flipped["driver"])
    incidents.append({
        "type": "Flip",
        "driver": flipped["driver"],
        "rolls": roll_count,
        "lap": flipped.get("dnf_lap"),
        "text": f"{flipped['driver']} flipped, and rolled {roll_count} times on lap {flipped.get('dnf_lap', '?')}!"
    })


def assign_laps_led(session):
    results = session.get("race_results", [])
    if not results:
        session["most_laps_led"] = None
        return

    scheduled_laps = session["track"].get("laps", 0)
    race_laps = scheduled_laps
    if session.get("weather_type") == "rain_shortened":
        race_laps = max(1, int(scheduled_laps * random.uniform(0.52, 0.88)))
        session["overtime"] = False
        session["overtime_laps"] = 0
    else:
        track_type_for_ot = session["track"].get("type", "intermediate")
        ot_chance = 50 if track_type_for_ot == "superspeedway" else 12 if track_type_for_ot == "short_track" else 6 if track_type_for_ot == "intermediate" else 4
        if random.randint(1, 100) <= ot_chance:
            session["overtime"] = True
            session["overtime_laps"] = random.choice([2, 2, 3, 4, 5])
            race_laps += session["overtime_laps"]
        else:
            session["overtime"] = False
            session["overtime_laps"] = 0
    session["scheduled_laps"] = scheduled_laps
    session["race_laps"] = race_laps

    for result in results:
        result["laps_led"] = 0

    if race_laps <= 0:
        session["most_laps_led"] = results[0]
        return

    track_type = session["track"].get("type", "intermediate")
    field_size = len(results)
    stage_1_winner = session["stage_1_results"][0] if session.get("stage_1_results") else None
    stage_2_winner = session["stage_2_results"][0] if session.get("stage_2_results") else None
    winner = results[0]
    polesitter_name = session["qualifying_results"][0]["driver"] if session.get("qualifying_results") else None

    def find_result(driver_name):
        return next((r for r in results if r.get("driver") == driver_name), None)

    def add_laps(result, laps):
        if result and laps > 0:
            result["laps_led"] += laps
            return laps
        return 0

    def transfer_laps(from_result, to_result, laps):
        if not from_result or not to_result or from_result is to_result or laps <= 0:
            return 0
        movable = min(laps, max(0, from_result.get("laps_led", 0)))
        if movable <= 0:
            return 0
        from_result["laps_led"] -= movable
        to_result["laps_led"] = to_result.get("laps_led", 0) + movable
        return movable

    remaining_laps = race_laps

    # Mandatory leaders: race winner and both stage winners must lead at least one lap.
    # Give stage winners meaningful chunks first so laps led follows the simulated stages.
    mandatory = []
    for item in [stage_1_winner, stage_2_winner, winner]:
        if item and item not in mandatory:
            mandatory.append(item)

    for idx, leader in enumerate(mandatory):
        if remaining_laps <= 0:
            break
        if leader is winner:
            base_share = random.uniform(0.06, 0.24)
        elif track_type == "superspeedway":
            base_share = random.uniform(0.04, 0.08)
        elif track_type == "road_course":
            base_share = random.uniform(0.12, 0.5)
        else:
            base_share = random.uniform(0.08, 0.3)
        laps = max(1, min(remaining_laps, int(race_laps * base_share)))
        remaining_laps -= add_laps(leader, laps)

    # Polesitters and front-row starters are more likely to lead early laps.
    pole_result = find_result(polesitter_name) if polesitter_name else None
    if pole_result and remaining_laps > 0 and random.randint(1, 100) <= 75:
        pole_share = random.uniform(0.04, 0.15) if track_type != "road_course" else random.uniform(0.08, 0.24)
        laps = max(1, min(remaining_laps, int(race_laps * pole_share)))
        remaining_laps -= add_laps(pole_result, laps)

    # Build a leader pool weighted toward realistic contenders: top finishers,
    # stage top-10s, good starters, and high-rated drivers. Superspeedways spread
    # laps across more cars.
    stage_top10_names = set()
    stage_point_names = set(session.get("stage_points", {}).keys())
    for stage_key in ["stage_1_results", "stage_2_results"]:
        for stage_result in session.get(stage_key, [])[:10]:
            stage_top10_names.add(stage_result.get("driver"))

    weighted_pool = []
    for finish_position, result in enumerate(results, start=1):
        driver_data = get_driver_data(result["driver"])
        skill = driver_data.get("skill", 75) if driver_data else 75
        track_skill = driver_data.get(track_type, 75) if driver_data else 75
        start = result.get("start", finish_position)
        finish_bonus = max(0, field_size - finish_position + 1)
        start_bonus = max(0, field_size - start + 1)
        stage_points_earned = session.get("stage_points", {}).get(result.get("driver"), 0)
        stage_bonus = 32 + stage_points_earned * 3 if result.get("driver") in stage_top10_names else 0
        winner_bonus = 22 if finish_position == 1 else 0
        pole_bonus = 14 if result is pole_result else 0
        if track_type == "superspeedway":
            # Pack racing means more surprise leaders and less domination.
            weight = max(1, int(finish_bonus * 1.2 + start_bonus * 0.7 + stage_bonus + winner_bonus + pole_bonus + (track_skill - 70) * 0.4 + random.randint(0, 35)))
        elif track_type == "road_course":
            # Road-course laps are usually dominated by the actual contenders.
            weight = max(1, int(finish_bonus * 3.2 + start_bonus * 1.1 + stage_bonus + winner_bonus + pole_bonus + (track_skill - 70) * 1.1 + random.randint(0, 14)))
        else:
            weight = max(1, int(finish_bonus * 2.4 + start_bonus + stage_bonus + winner_bonus + pole_bonus + (skill - 70) + random.randint(0, 20)))
        weighted_pool.extend([result] * weight)

    if track_type == "superspeedway":
        target_leaders = random.randint(8, min(20, field_size))
        max_chunk = max(1, min(18, race_laps // 6))
    elif track_type == "road_course":
        target_leaders = random.randint(3, min(7, field_size))
        max_chunk = max(1, min(28, race_laps // 3))
    else:
        target_leaders = random.randint(4, min(12, field_size))
        max_chunk = max(1, min(35, race_laps // 4))

    leaders = list(mandatory)
    if pole_result and pole_result not in leaders:
        leaders.append(pole_result)
    while weighted_pool and len(leaders) < target_leaders:
        candidate = random.choice(weighted_pool)
        if candidate not in leaders:
            leaders.append(candidate)

    if not leaders:
        leaders = [winner]

    while remaining_laps > 0:
        leader = random.choice(leaders)
        chunk = random.randint(1, min(max_chunk, remaining_laps))
        remaining_laps -= add_laps(leader, chunk)

    # Reduce unrealistic domination by drivers who scored no stage points.
    # They can still lead because of strategy, cautions, or superspeedway shuffling,
    # but the largest lap-led totals should usually belong to drivers who ran up
    # front during the simulated stages.
    stage_point_results = [r for r in results if session.get("stage_points", {}).get(r.get("driver"), 0) > 0]
    protected_drivers = {winner.get("driver")}
    if pole_result:
        protected_drivers.add(pole_result.get("driver"))

    if track_type == "superspeedway":
        no_stage_cap = max(4, min(18, int(race_laps * 0.11)))
    elif track_type == "road_course":
        no_stage_cap = max(3, min(14, int(race_laps * 0.08)))
    else:
        no_stage_cap = max(4, min(20, int(race_laps * 0.10)))

    for result in results:
        driver_name = result.get("driver")
        if session.get("stage_points", {}).get(driver_name, 0) > 0:
            continue
        if driver_name in protected_drivers:
            continue
        if result.get("laps_led", 0) <= no_stage_cap:
            continue

        excess = result["laps_led"] - no_stage_cap
        result["laps_led"] = no_stage_cap
        if stage_point_results:
            while excess > 0:
                recipient = random.choice(stage_point_results[:min(len(stage_point_results), 12)])
                chunk = min(excess, random.randint(1, max(1, min(8, excess))))
                recipient["laps_led"] = recipient.get("laps_led", 0) + chunk
                excess -= chunk
        else:
            winner["laps_led"] = winner.get("laps_led", 0) + excess

    # Safety pass: race winner and stage winners must have at least one lap led.
    # If we need to give a lap, take it from the current biggest leader.
    for required_leader in mandatory:
        if required_leader and required_leader.get("laps_led", 0) <= 0:
            donor = max(results, key=lambda r: r.get("laps_led", 0))
            if donor is not required_leader and donor.get("laps_led", 0) > 1:
                donor["laps_led"] -= 1
            required_leader["laps_led"] = 1

    # Keep total exactly equal to the race distance if rounding/safety adjustments drift.
    total_led = sum(result.get("laps_led", 0) for result in results)
    if total_led != race_laps:
        adjustment = race_laps - total_led
        target = max(results, key=lambda r: r.get("laps_led", 0))
        target["laps_led"] = max(0, target.get("laps_led", 0) + adjustment)

    session["most_laps_led"] = max(results, key=lambda r: r.get("laps_led", 0))
    session["lead_changes"] = estimate_lead_changes(session)


def estimate_lead_changes(session):
    """Estimate a realistic lead-change total from the laps-led distribution."""
    results = session.get("race_results", [])
    leaders = [r for r in results if r.get("laps_led", 0) > 0]
    if not leaders:
        return 0

    track_type = session.get("track", {}).get("type", "intermediate")
    race_laps = max(1, session.get("race_laps", session.get("track", {}).get("laps", 1)))
    leader_count = len(leaders)

    if track_type == "superspeedway":
        base = random.randint(max(8, leader_count), max(14, leader_count * 3 + 8))
    elif track_type == "road_course":
        base = random.randint(max(1, leader_count - 1), max(3, leader_count * 2))
    elif track_type == "short_track":
        base = random.randint(max(3, leader_count), max(8, leader_count * 3))
    else:
        base = random.randint(max(2, leader_count - 1), max(6, leader_count * 2 + 4))

    # Races with many small lap-led chunks should have more lead changes;
    # domination races should have fewer.
    most_led = max(r.get("laps_led", 0) for r in leaders)
    domination_ratio = most_led / race_laps
    if domination_ratio >= 0.50:
        base = max(1, int(base * 0.55))
    elif domination_ratio <= 0.20:
        base = int(base * 1.20)

    if session.get("weather_type") == "rain_shortened":
        base = max(1, int(base * 0.75))
    if session.get("last_lap_pass_note"):
        base += 1

    return max(0, base)


def ensure_laps_for_last_lap_pass(session, winner, passed_driver):
    """Make laps-led totals match a last-lap pass storyline.

    If the second-place car was passed for the win, that driver had to be
    leading late in the race. This gives the passed driver at least one lap led
    without changing the total number of race laps led.
    """
    results = session.get("race_results", [])
    if not results or not winner or not passed_driver:
        return

    # The winner led the final lap, and the passed second-place driver led
    # at least the lap before the pass.
    required = [winner, passed_driver]
    for required_driver in required:
        if required_driver.get("laps_led", 0) > 0:
            continue

        donor = None
        donor_pool = [
            result for result in results
            if result not in required and result.get("laps_led", 0) > 1
        ]
        if donor_pool:
            donor = max(donor_pool, key=lambda r: r.get("laps_led", 0))
        elif winner is not required_driver and winner.get("laps_led", 0) > 1:
            donor = winner
        elif passed_driver is not required_driver and passed_driver.get("laps_led", 0) > 1:
            donor = passed_driver
        else:
            donor_pool = [result for result in results if result is not required_driver and result.get("laps_led", 0) > 1]
            if donor_pool:
                donor = max(donor_pool, key=lambda r: r.get("laps_led", 0))

        if donor:
            donor["laps_led"] -= 1
            required_driver["laps_led"] = 1

    race_laps = session.get("race_laps", session.get("track", {}).get("laps", 0))
    total_led = sum(result.get("laps_led", 0) for result in results)
    if race_laps and total_led != race_laps:
        adjustment = race_laps - total_led
        target = max(results, key=lambda r: r.get("laps_led", 0))
        target["laps_led"] = max(0, target.get("laps_led", 0) + adjustment)

    session["most_laps_led"] = max(results, key=lambda r: r.get("laps_led", 0))
    session["lead_changes"] = estimate_lead_changes(session)


def determine_last_lap_pass(session):
    """Create an occasional last-lap pass note after final order is known."""
    results = session.get("race_results", [])
    if len(results) < 2:
        session["last_lap_pass_note"] = ""
        return

    track_type = session["track"].get("type", "intermediate")
    chance = 50 if track_type == "superspeedway" else 4 if track_type == "short_track" else 4 if track_type == "intermediate" else 2
    margin_proxy = abs(results[0].get("performance", 0) - results[1].get("performance", 0))
    if margin_proxy < 5:
        chance += 2
    elif margin_proxy < 12:
        chance += 1

    if random.randint(1, 100) <= chance:
        winner = results[0]
        passed_driver = results[1]
        ensure_laps_for_last_lap_pass(session, winner, passed_driver)
        session["last_lap_pass_note"] = f"{winner['driver']} made a last-lap pass on {passed_driver['driver']} for the win!"
    else:
        session["last_lap_pass_note"] = ""

def ensure_final_key_leaders_have_laps(session):
    """After overtime/incidents reorder the race, make final winner and stage winners match lap-led logic."""
    results = session.get("race_results", [])
    if not results:
        return
    required = [results[0]]
    for key in ["stage_1_results", "stage_2_results"]:
        if session.get(key):
            driver_name = session[key][0].get("driver")
            match = next((r for r in results if r.get("driver") == driver_name), None)
            if match and match not in required:
                required.append(match)
    for required_result in required:
        if required_result.get("laps_led", 0) > 0:
            continue
        donor_pool = [r for r in results if r is not required_result and r.get("laps_led", 0) > 1]
        if donor_pool:
            donor = max(donor_pool, key=lambda r: r.get("laps_led", 0))
            donor["laps_led"] -= 1
        required_result["laps_led"] = 1
    race_laps = session.get("race_laps", session.get("track", {}).get("laps", 0))
    total_led = sum(r.get("laps_led", 0) for r in results)
    if race_laps and total_led != race_laps:
        target = max(results, key=lambda r: r.get("laps_led", 0))
        target["laps_led"] = max(0, target.get("laps_led", 0) + (race_laps - total_led))
    session["most_laps_led"] = max(results, key=lambda r: r.get("laps_led", 0))
    session["lead_changes"] = estimate_lead_changes(session)


def assign_finish_lap_details(session):
    """Add realistic running-status lap details after the final order is known."""
    results = session.get("race_results", [])
    if not results:
        return
    track_type = session.get("track", {}).get("type", "intermediate")
    race_laps = max(1, session.get("race_laps", session.get("track", {}).get("laps", 1)))
    field_size = len(results)

    if track_type == "short_track":
        start_lap_down_pos = random.randint(15, 22)
        max_laps_down = random.randint(4, 14)
    elif track_type == "superspeedway":
        start_lap_down_pos = random.randint(24, 33)
        max_laps_down = random.randint(1, 4)
    elif track_type == "road_course":
        start_lap_down_pos = random.randint(18, 27)
        max_laps_down = random.randint(1, 8)
    else:
        start_lap_down_pos = random.randint(19, 28)
        max_laps_down = random.randint(1, 7)

    for pos, result in enumerate(results, start=1):
        result.setdefault("laps_down", 0)
        result.setdefault("dnf_lap", None)
        if str(result.get("status", "")).startswith("DNF"):
            if not result.get("dnf_lap"):
                low = int(race_laps * 0.18)
                high = int(race_laps * 0.98)
                result["dnf_lap"] = max(1, min(race_laps, random.randint(max(1, low), max(1, high))))
            result["laps_completed"] = max(0, min(race_laps - 1, result["dnf_lap"] - 1))
            continue

        if pos < start_lap_down_pos:
            result["laps_completed"] = race_laps
            continue

        depth = (pos - start_lap_down_pos + 1) / max(1, field_size - start_lap_down_pos + 1)
        laps_down = max(1, int(round(depth * max_laps_down + random.choice([0, 0, 1]))))
        if track_type == "superspeedway" and random.randint(1, 100) <= 45:
            laps_down = 0
        if track_type == "short_track" and pos >= field_size - 5:
            laps_down = max(laps_down, random.randint(2, max_laps_down))
        result["laps_down"] = max(0, laps_down)
        result["laps_completed"] = max(0, race_laps - result["laps_down"])

    # Final scoring sanity pass: running cars must be ordered by laps completed.
    # If a driver is shown behind another running car, they cannot be credited
    # with more completed laps than the car directly ahead of them. This prevents
    # impossible lines like 23rd being -1 lap, 24th being on the lead lap, then
    # 25th being -1 lap again. DNFs are excluded because their order is handled
    # by DNF lap/scoring logic above.
    max_laps_down_so_far = 0
    for result in results:
        if str(result.get("status", "")).startswith("DNF"):
            continue
        current_laps_down = max(0, result.get("laps_down", 0))
        if current_laps_down < max_laps_down_so_far:
            current_laps_down = max_laps_down_so_far
            result["laps_down"] = current_laps_down
        else:
            max_laps_down_so_far = current_laps_down
        result["laps_completed"] = max(0, race_laps - current_laps_down)


def rebalance_laps_led_total(session, protected_minimums=None):
    """Keep laps-led totals equal to the race distance while preserving required minimums."""
    results = session.get("race_results", [])
    race_laps = max(1, session.get("race_laps", session.get("track", {}).get("laps", 1)))
    protected_minimums = protected_minimums or []
    protected_by_id = {id(result): minimum for result, minimum in protected_minimums if result}

    def get_floor(result):
        return protected_by_id.get(id(result), 0)

    # First enforce any required minimums, borrowing from the biggest safe donors.
    for protected_result, minimum_laps in protected_minimums:
        if not protected_result:
            continue
        current_laps = protected_result.get("laps_led", 0)
        if current_laps >= minimum_laps:
            continue
        needed = minimum_laps - current_laps
        donor_pool = sorted(
            [result for result in results if result is not protected_result],
            key=lambda result: result.get("laps_led", 0),
            reverse=True
        )
        for donor in donor_pool:
            movable = max(0, donor.get("laps_led", 0) - get_floor(donor))
            if movable <= 0:
                continue
            moved = min(needed, movable)
            donor["laps_led"] -= moved
            protected_result["laps_led"] = protected_result.get("laps_led", 0) + moved
            needed -= moved
            if needed <= 0:
                break
        if needed > 0:
            # Fallback for very small/odd lap distributions. The total correction below
            # will remove the extra laps from the largest non-protected donor if possible.
            protected_result["laps_led"] = protected_result.get("laps_led", 0) + needed

    total_led = sum(result.get("laps_led", 0) for result in results)
    difference = total_led - race_laps
    if difference > 0:
        donor_pool = sorted(results, key=lambda result: result.get("laps_led", 0), reverse=True)
        for donor in donor_pool:
            movable = max(0, donor.get("laps_led", 0) - get_floor(donor))
            if movable <= 0:
                continue
            removed = min(difference, movable)
            donor["laps_led"] -= removed
            difference -= removed
            if difference <= 0:
                break
    elif difference < 0 and results:
        unprotected = [result for result in results if id(result) not in protected_by_id]
        target_pool = unprotected or results
        target = max(target_pool, key=lambda result: result.get("laps_led", 0))
        target["laps_led"] = target.get("laps_led", 0) + abs(difference)

    session["most_laps_led"] = max(results, key=lambda result: result.get("laps_led", 0)) if results else None
    session["lead_changes"] = estimate_lead_changes(session) if results else 0


def ensure_laps_for_decisive_pass(session, winner, passed_driver, lead_lap):
    """Make a decisive-pass storyline mathematically match the laps-led column.

    If the recap says the winner took the lead on lap X and held it through the
    finish, that winner must be credited with every lap from X through the final
    lap. The passed driver also needs at least one lap led because they were the
    leader being passed.
    """
    if not winner:
        return
    race_laps = max(1, session.get("race_laps", session.get("track", {}).get("laps", 1)))
    lead_lap = max(1, min(race_laps, int(lead_lap)))
    winner_required_laps = max(1, race_laps - lead_lap + 1)
    protected_minimums = [(winner, winner_required_laps)]
    if passed_driver:
        protected_minimums.append((passed_driver, 1))
    rebalance_laps_led_total(session, protected_minimums)


def determine_decisive_pass_for_lead(session):
    """Add a non-last-lap decisive pass note when the finish was not a last-lap pass."""
    if session.get("last_lap_pass_note"):
        session["decisive_pass_note"] = ""
        return
    results = session.get("race_results", [])
    if len(results) < 3:
        session["decisive_pass_note"] = ""
        return
    winner = results[0]
    contenders = [
        result for result in results[1:12]
        if result.get("laps_led", 0) > 0 and not str(result.get("status", "")).startswith("DNF")
    ]
    if not contenders:
        session["decisive_pass_note"] = ""
        return
    passed_driver = random.choice(contenders[:min(5, len(contenders))])
    race_laps = max(1, session.get("race_laps", session.get("track", {}).get("laps", 1)))
    track_type = session.get("track", {}).get("type", "intermediate")

    if track_type == "superspeedway":
        # Superspeedway races usually come down to drafting runs and late
        # blocks, so the winning pass should almost always happen in the final
        # few laps. Keep the lap before the final lap when there is no explicit
        # last-lap-pass storyline, because true last-lap passes are handled by
        # determine_last_lap_pass().
        latest_allowed = max(1, race_laps - 1)
        if session.get("overtime"):
            earliest_allowed = max(1, race_laps - max(2, session.get("overtime_laps", 2) + 1))
            lead_lap = random.randint(earliest_allowed, latest_allowed)
        elif random.randint(1, 100) <= 92:
            lead_lap = random.randint(max(1, race_laps - 3), latest_allowed)
        else:
            lead_lap = random.randint(max(1, race_laps - 10), max(1, race_laps - 4))
    elif session.get("overtime"):
        lead_lap = max(1, race_laps - random.randint(1, max(1, session.get("overtime_laps", 2) + 1)))
    else:
        lead_lap = random.randint(max(2, int(race_laps * 0.62)), max(2, race_laps - 2))

    ensure_laps_for_decisive_pass(session, winner, passed_driver, lead_lap)

    session["decisive_pass_note"] = (
        f"{winner['driver']} passed {passed_driver['driver']} for the lead on lap {lead_lap}."
    )


def get_result_status_details(result):
    details = []
    if result.get("laps_led", 0) > 0:
        details.append(f"{result.get('laps_led', 0)} laps led")
    if result.get("status"):
        details.append(result["status"])
    if str(result.get("status", "")).startswith("DNF") and result.get("dnf_lap"):
        details.append(f"Lap {result['dnf_lap']}")
    elif result.get("laps_down", 0) > 0:
        lap_word = "lap" if result["laps_down"] == 1 else "laps"
        details.append(f"-{result['laps_down']} {lap_word}")
    return details


def run_race(session):
    if session["race_done"]:
        print("Race already complete!")
        return
    if not session["qualifying_done"]:
        run_qualifying(session)

    track = session["track"]
    track_type = track["type"]
    weather = determine_race_weather(track_type)
    session["weather_type"] = weather.get("type", "clear")
    session["weather_note"] = weather.get("note", "")
    race_results = []

    for start_position, result in enumerate(session["qualifying_results"], start=1):
        driver_data = get_driver_data(result["driver"])
        track_skill = driver_data.get(track_type, 75) if driver_data else 75
        consistency = driver_data.get("consistency", 75) if driver_data else 75
        aggression = driver_data.get("aggression", 75) if driver_data else 75
        if track_type == "superspeedway":
            #SUPERSPEEDWAYS MORE CHAOTIC
            race_performance = (
                result["qualifying_speed"] * 0.45
                + random.randint(-90 - weather.get("variance_bonus", 0), 90 + weather.get("variance_bonus", 0))
                + random.randint(-45, 45)
                + (track_skill - 85) * 0.45
                + (consistency - 80) * 0.20
                + (aggression - 80) * 0.30
                + (result.get("car_rating", 75) - 85) * 0.35
                + random.choice([-30, -20, -10, 0, 10, 20, 30])
            )
        elif track_type == "road_course":
            road_multiplier = weather.get("road_course_multiplier", 1.35)
            race_performance = (
                result["qualifying_speed"] * 0.82
                + random.randint(-18 - weather.get("variance_bonus", 0), 18 + weather.get("variance_bonus", 0))
                + (track_skill - 85) * road_multiplier
                + (driver_data.get("skill", 75) - 85) * 0.45
                + (consistency - 80) * 0.45
                + (aggression - 80) * 0.10
                + (result.get("car_rating", 75) - 85) * 0.75
            )
        else:
            race_performance = (
                result["qualifying_speed"]
                + random.randint(-25 - weather.get("variance_bonus", 0), 25 + weather.get("variance_bonus", 0))
                + (track_skill - 85)
                + (consistency - 80) * 0.35
                + (aggression - 80) * 0.15
                + (result.get("car_rating", 75) - 85)
            )
        race_performance -= get_rookie_performance_penalty(result["driver"], track_type)
        race_results.append({
            "number": result["number"],
            "driver": result["driver"],
            "team": result["team"],
            "performance": race_performance,
            "start": start_position,
            "status": "",
            "car_rating": result.get("car_rating", 75),
            "entry_status": result.get("entry_status", "chartered"),
            "open_full_time": result.get("open_full_time", False),
            "replacement_for": result.get("replacement_for", ""),
            "injury_substitute": result.get("injury_substitute", False)
        })
		# SIM STAGE 1 AND 2 BEFORE FINAL INCIDENTS AND RESULTS
    stage_variance = 70 if track_type == "superspeedway" else 20
    stage_1_results = sorted(race_results, key=lambda x: x["performance"] + random.randint(-stage_variance, stage_variance), reverse=True)
    stage_2_results = sorted(race_results, key=lambda x: x["performance"] + random.randint(-stage_variance, stage_variance), reverse=True)
    session["stage_1_results"] = stage_1_results
    session["stage_2_results"] = stage_2_results
    stage_1_points = get_stage_points(stage_1_results)
    stage_2_points = get_stage_points(stage_2_results)
    session["stage_points"] = {}
    for driver_name, points in stage_1_points.items():
    		session["stage_points"][driver_name] = session["stage_points"].get(driver_name, 0) + points
    for driver_name, points in stage_2_points.items():
    		session["stage_points"][driver_name] = session["stage_points"].get(driver_name, 0) + points
    
    session["race_results"] = race_results
    assign_laps_led(session)
    if session.get("overtime"):
        for result in race_results:
            result["performance"] += random.randint(-18, 22)
    session["incidents"] = create_race_incidents(race_results, track_type, session)
    enforce_overtime_caution_timing(session)
    record_flip_incidents_for_session(session)
    caution_types = {"Big One", "Crash", "Spin", "Tire", "Flip", "Multi-Car Crash", "Late Caution"}
    session["cautions"] = sum(1 for incident in session["incidents"] if incident.get("type") in caution_types)
    lap_incidents = [incident.get("lap") for incident in session["incidents"] if incident.get("type") in caution_types and incident.get("lap")]
    session["last_caution_lap"] = max(lap_incidents) if lap_incidents else None
    race_results.sort(key=lambda x: x["performance"], reverse=True)
    session["race_results"] = race_results
    ensure_final_key_leaders_have_laps(session)
    assign_finish_lap_details(session)
    determine_last_lap_pass(session)
    determine_decisive_pass_for_lead(session)
    maybe_generate_photo_finish(session)
    session["race_done"] = True

    points_system = [55, 35, 34, 33, 32, 31, 30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 1, 1, 1]
    prize_money = [250000, 150000, 140000, 130000, 120000, 110000, 100000, 95000, 90000, 85000, 80000, 75000, 72500, 70000, 67500, 65000, 62500, 60000, 57500, 55000, 52500, 50000, 47500, 45000, 42500, 40000, 37500, 35000, 32500, 30000, 27500, 25000, 22500, 20000, 17500, 15000, 12500, 10000, 7500, 5000]

    for position, result in enumerate(race_results, start=1):
        ensure_driver_records(result["driver"])
        finish_points = 0
        if position <= len(points_system):
        		finish_points = points_system[position - 1]
        stage_bonus = session["stage_points"].get(result["driver"], 0)
        if is_result_part_time_open(result) or result.get("injury_substitute", False):
            finish_points = 0
            stage_bonus = 0
        result["race_points"] = finish_points + stage_bonus
        if result.get("injury_substitute", False):
            injury_substitute_drivers.add(result["driver"])
            injury_substitute_assignments[result["driver"]] = {
                "number": result.get("number", "??"),
                "team": result.get("team", "Free Agent"),
                "replacement_for": result.get("replacement_for", "")
            }
        standings[result["driver"]] += finish_points + stage_bonus
        
        if session.get("team") and result["driver"] == session["team"]["driver"] and position <= len(prize_money):
            session["team"]["budget"] += prize_money[position - 1]
        season_stats[result["driver"]]["starts"] += 1
        career_stats[result["driver"]]["starts"] += 1
        season_stats[result["driver"]]["finish_total"] = season_stats[result["driver"]].get("finish_total", 0) + position
        career_stats[result["driver"]]["finish_total"] = career_stats[result["driver"]].get("finish_total", 0) + position
        career_stats[result["driver"]]["avg_finish_starts"] = career_stats[result["driver"]].get("avg_finish_starts", 0) + 1
        season_stats[result["driver"]]["laps_led"] = season_stats[result["driver"]].get("laps_led", 0) + result.get("laps_led", 0)
        career_stats[result["driver"]]["laps_led"] = career_stats[result["driver"]].get("laps_led", 0) + result.get("laps_led", 0)
        if position == 1:
            season_stats[result["driver"]]["wins"] += 1
            career_stats[result["driver"]]["wins"] += 1
        if position <= 5:
            season_stats[result["driver"]]["top5"] += 1
            career_stats[result["driver"]]["top5"] += 1
        if position <= 10:
            season_stats[result["driver"]]["top10"] += 1
            career_stats[result["driver"]]["top10"] += 1

    new_injuries = maybe_process_race_injuries(session)
    new_suspensions = maybe_process_race_suspensions(session)
    session["rookie_of_race"] = get_rookie_of_race(session)
    generate_race_article(session)
    advance_injury_recovery_after_race(new_injuries)
    advance_suspensions_after_race(new_suspensions)
    print(f"\n=== {track['name']} Top-10 Results ===")
    for i, result in enumerate(session["race_results"][:10], 1):
        detail_text = " | " + " | ".join(get_result_status_details(result)) if get_result_status_details(result) else ""
        print(f"{i}. #{result['number']} {format_driver_name(result['driver'])} | {result['team']}")
        print(f"Started: {result['start']} | +{result.get('race_points', 0)} pts{detail_text}")
    print("\n=== Race Recap ===")
    print(session["article"])



def get_current_sorted_standings(eligible_only=False, require_start=True):
    """Return current standings sorted by points after the most recent race."""
    if eligible_only:
        active_names = set(get_chase_eligible_driver_names())
    else:
        active_names = set(get_active_driver_names())

    entries = []
    for driver, points in standings.items():
        if driver not in active_names:
            continue
        if require_start and season_stats.get(driver, {}).get("starts", 0) <= 0:
            continue
        stats = season_stats.get(driver, {})
        entries.append({
            "driver": driver,
            "points": points,
            "team": get_driver_team_name(driver),
            "number": get_driver_number(driver),
            "starts": stats.get("starts", 0),
            "wins": stats.get("wins", 0),
            "top5": stats.get("top5", 0),
            "top10": stats.get("top10", 0),
            "avg_finish": get_avg_finish_from_stats(stats),
            "rookie": is_rookie_driver(driver),
        })
    entries.sort(key=lambda entry: get_standings_sort_value(entry["driver"], entry["points"]))
    for position, entry in enumerate(entries, start=1):
        entry["position"] = position
    return entries


def build_points_leader_update(sorted_standings):
    if len(sorted_standings) < 3:
        return ""
    leader = sorted_standings[0]
    second = sorted_standings[1]
    third = sorted_standings[2]
    second_gap = leader["points"] - second["points"]
    third_gap = leader["points"] - third["points"]
    return f"\n- {leader['driver']} now leads {second['driver']} by {second_gap} points and {third['driver']} by {third_gap} points."


def build_chase_bubble_update():
    bubble_standings = get_current_sorted_standings(eligible_only=True, require_start=True)
    if len(bubble_standings) < CHASE_FIELD_SIZE + 1:
        return ""
    fifteenth = bubble_standings[14]
    sixteenth = bubble_standings[15]
    seventeenth = bubble_standings[16]
    gap = sixteenth["points"] - seventeenth["points"]
    return f"\n- {fifteenth['driver']} and {sixteenth['driver']} hold the final Chase spots over {seventeenth['driver']} by {gap} points."


def build_chase_elimination_update(race_number):
    global chase_eliminated_drivers
    if not chase_active or not chase_field:
        return ""

    chase_standings = [entry for entry in get_current_sorted_standings(eligible_only=False, require_start=True) if entry["driver"] in chase_field]
    if len(chase_standings) < 2:
        return ""

    leader_points = chase_standings[0]["points"]
    races_left = max(0, len(schedule) - race_number)
    max_points_left = races_left * 75

    newly_eliminated = []
    for entry in chase_standings[1:]:
        driver = entry["driver"]
        if driver in chase_eliminated_drivers:
            continue
        if leader_points - entry["points"] > max_points_left:
            chase_eliminated_drivers.add(driver)
            newly_eliminated.append(driver)

    if not newly_eliminated:
        return ""
    if len(newly_eliminated) == 1:
        return f"{newly_eliminated[0]} has been mathematically eliminated from championship contention."
    if len(newly_eliminated) == 2:
        eliminated_text = f"{newly_eliminated[0]} and {newly_eliminated[1]}"
    else:
        eliminated_text = ", ".join(newly_eliminated[:-1]) + f", and {newly_eliminated[-1]}"
    return f"\n- {eliminated_text} have been mathematically eliminated from championship contention."


def build_final_championship_update(sorted_standings):
    if len(sorted_standings) < 2:
        return ""
    champion = sorted_standings[0]
    runner_up = sorted_standings[1]
    margin = champion["points"] - runner_up["points"]
    return f"{champion['driver']} wins the NASCAR Cup Series title by {margin} points over {runner_up['driver']}!"


def build_championship_storyline(session):
    """Create the standings paragraph shown in each race recap."""
    race_number = current_race + 1 if 'current_race' in globals() else 0
    sorted_standings = get_current_sorted_standings(eligible_only=False, require_start=True)
    if len(sorted_standings) < 2:
        return ""

    if race_number >= len(schedule):
        return build_final_championship_update(sorted_standings)

    updates = []
    points_update = build_points_leader_update(sorted_standings)
    if points_update:
        updates.append(points_update)

    if not chase_active and race_number <= REGULAR_SEASON_RACES:
        bubble_update = build_chase_bubble_update()
        if bubble_update:
            updates.append(bubble_update)
    elif chase_active:
        elimination_update = build_chase_elimination_update(race_number)
        if elimination_update:
            updates.append(elimination_update)

    return " ".join(updates)

def generate_race_article(session):
    results = session["race_results"]
    if not results:
        return

    winner = results[0]
    polesitter = session["qualifying_results"][0] if session["qualifying_results"] else None
    biggest_mover = max(results, key=lambda r: r["start"] - (results.index(r) + 1))
    dnf_results = [r for r in results if r["status"].startswith("DNF")]
    stage_1_winner = session["stage_1_results"][0] if session["stage_1_results"] else None
    stage_2_winner = session["stage_2_results"][0] if session["stage_2_results"] else None
    most_laps_led = session.get("most_laps_led")
    rookie_of_race = session.get("rookie_of_race") or get_rookie_of_race(session)
    session["rookie_of_race"] = rookie_of_race
    race_laps = session.get("race_laps", session["track"].get("laps", 0))
    scheduled_laps = session.get("scheduled_laps", session["track"].get("laps", 0))
    

    storylines = []
    if session.get("weather_note"):
        storylines.append(session["weather_note"])
    winner_name = winner["driver"]
    career_wins = career_stats.get(winner_name, {}).get("wins", 0)
    season_wins = season_stats.get(winner_name, {}).get("wins", 0)
    career_starts = career_stats.get(winner_name, {}).get("starts", 0)
    all_time_milestone = build_all_time_win_milestone_storyline(winner_name, career_wins)
    if all_time_milestone:
        storylines.append(all_time_milestone)
    elif career_wins == 1:
        storylines.append(
            f"{winner['team']}’s {format_driver_with_number(winner_name)} took his 1st career win "
            f"in his {ordinal(career_starts)} career start after starting {winner['start']}."
        )
    else:
        storylines.append(
            f"{format_driver_with_number(winner_name)} took his {ordinal(career_wins)} career win, "
            f"and {ordinal(season_wins)} of the season for {winner['team']} after starting {winner['start']}."
        )
    if polesitter:
        if polesitter["driver"] == winner["driver"]:
            storylines.append(f"{format_driver_with_number(polesitter['driver'])} backed up the pole with a race-winning performance.")
        else:
            storylines.append(f"{format_driver_with_number(polesitter['driver'])} started from pole.")
    if biggest_mover["start"] > results.index(biggest_mover) + 1:
        storylines.append(f"{format_driver_with_number(biggest_mover['driver'])} was the biggest mover, climbing from {biggest_mover['start']} to {results.index(biggest_mover) + 1}.")
    if session.get("last_lap_pass_note"):
        storylines.append(add_driver_numbers_to_text(session["last_lap_pass_note"]))
    elif session.get("decisive_pass_note"):
        storylines.append(add_driver_numbers_to_text(session["decisive_pass_note"]))
    if session.get("overtime"):
        storylines.append(random.choice([
            "The race went into overtime and shuffled the results.",
            "The race went into overtime and set up a memorable finish."
        ]))
    if session.get("photo_finish_note"):
        storylines.append(add_driver_numbers_to_text(session["photo_finish_note"]))
    if session["incidents"]:
        # Always show injuries, suspensions, and flips if they happen, plus the first other incident.
        injury_texts = [incident["text"] for incident in session["incidents"] if incident.get("type") == "Injury"]
        suspension_texts = [incident["text"] for incident in session["incidents"] if incident.get("type") == "Suspension"]
        flip_texts = [incident["text"] for incident in session["incidents"] if incident.get("type") == "Flip"]
        other_texts = [incident["text"] for incident in session["incidents"] if incident.get("type") not in ["Flip", "Injury", "Suspension"]]
        for text in injury_texts:
            storylines.append(add_driver_numbers_to_text(text))
        for text in suspension_texts:
            storylines.append(add_driver_numbers_to_text(text))
        for text in flip_texts:
            storylines.append(add_driver_numbers_to_text(text))
        if other_texts:
            storylines.append(add_driver_numbers_to_text(other_texts[0]))
    if stage_1_winner:
        storylines.append(f"{format_driver_with_number(stage_1_winner['driver'])} won Stage One.")
    if stage_2_winner:
        storylines.append(f"{format_driver_with_number(stage_2_winner['driver'])} won Stage Two.")
    if rookie_of_race:
        storylines.append(f"Rookie of the Race: {format_driver_with_number(rookie_of_race['driver'])} finished {results.index(rookie_of_race) + 1}.")
    storylines.append(f"The lead changed hands {session.get('lead_changes', 0)} times.")
    if most_laps_led:
        storylines.append(f"{format_driver_with_number(most_laps_led['driver'])} led the most laps with {most_laps_led.get('laps_led', 0)}.")
    if dnf_results:
        first_dnf = dnf_results[0]
        lap_text = f" on lap {first_dnf.get('dnf_lap')}" if first_dnf.get("dnf_lap") else ""
        dnf_reason = first_dnf.get("status", "DNF").replace("DNF - ", "").lower()
        storylines.append(f"{len(dnf_results)} drivers did not finish the race, including {format_driver_with_number(first_dnf['driver'])}, who was out{lap_text}.")
    if session["cautions"]:
        last_caution = session.get("last_caution_lap")
        last_text = f", the last on lap {last_caution}" if last_caution else ""
        storylines.append(f"The caution flag flew {session['cautions']} times{last_text}.")
    championship_update = build_championship_storyline(session)
    if championship_update:
        storylines.append(add_driver_numbers_to_text(championship_update))
    

    session["article"] = (
        f"{session['track']['name']} Race Report\n"
        f"Laps Completed: {race_laps} | {scheduled_laps}\n"
        f"Miles: {round(race_laps * session['track'].get('track_length', 0))}\n\n"
        f"Winner: {format_driver_with_number(winner['driver'])} - {winner['team']}\n"
        f"Polesitter: {format_driver_with_number(polesitter['driver']) if polesitter else 'N/A'}\n"
        f"Stage One Winner: {format_driver_with_number(stage_1_winner['driver']) if stage_1_winner else 'N/A'}\n"
        f"Stage Two Winner: {format_driver_with_number(stage_2_winner['driver']) if stage_2_winner else 'N/A'}\n"
        f"Cautions: {session['cautions']}\n"
        f"Lead Changes: {session.get('lead_changes', 0)}\n"
        f"DNFs: {len(dnf_results)}\n"
        f"Weather: {session.get('weather_note', 'Clear') if session.get('weather_note') else 'Clear'}\n\n"
        "Storylines:\n- " + "\n- ".join(storylines)
    )


def print_full_race_results(session):
    points_system = [55, 35, 34, 33, 32, 31, 30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 1, 1, 1]
    print(f"\n=== {session['track']['name']} Full Race Results ===")
    for pos, result in enumerate(session["race_results"], start=1):
        finish_points = points_system[pos - 1] if pos <= len(points_system) else 0
        stage_bonus = session["stage_points"].get(result["driver"], 0)
        if is_result_part_time_open(result):
            finish_points = 0
            stage_bonus = 0
        total_points = finish_points + stage_bonus
        details = get_result_status_details(result)
        detail_text = " | " + " | ".join(details) if details else ""
        print(
        	f"{pos}. #{str(result['number'])} "
        	f"{format_driver_name(result['driver'])} | {result['team']} \n" 
        	f"Started: {result['start']} | +{total_points} pts{detail_text} \n"
        	)
    print(f"\n=== Stage One Results ===")
    for i, result in enumerate(session["stage_1_results"][:10], 1):
    		points = 11 - i
    		print(f"{i}. #{result['number']} {format_driver_name(result['driver'])}")
    print(f"\n=== Stage Two Results ===")
    for i, result in enumerate(session["stage_2_results"][:10], 1):
    		points = 11 - i
    		print(f"{i}. #{result['number']} {format_driver_name(result['driver'])}")


def print_full_qualifying_results(session):
    print(f"\n=== {session['track']['name']} Full Qualifying Results ===")
    all_results = session.get("all_qualifying_results", session.get("qualifying_results", []))
    starter_names = {q.get("driver") for q in session.get("qualifying_results", [])}
    for i, q in enumerate(all_results, 1):
        dnq_text = " - DNQ" if q.get("driver") not in starter_names else ""
        print(f"{i}. #{str(q['number'])} {format_driver_name(q['driver'])} ({q['qualifying_speed']:.1f}){dnq_text}")


def build_saved_race_result(session, race_index):
    winner_entry = session["race_results"][0] if session["race_results"] else {}
    pole_entry = session["qualifying_results"][0] if session["qualifying_results"] else {}
    stage_1_entry = session["stage_1_results"][0] if session["stage_1_results"] else {}
    stage_2_entry = session["stage_2_results"][0] if session["stage_2_results"] else {}
    winner = winner_entry.get("driver", "N/A")
    pole = pole_entry.get("driver", "N/A")
    saved_results = []
    for position, result in enumerate(session.get("race_results", []), start=1):
        saved_results.append({
            "position": position,
            "number": result.get("number", "?"),
            "driver": result.get("driver", "N/A"),
            "team": result.get("team", "N/A"),
            "start": result.get("start", position),
            "status": result.get("status", ""),
            "laps_led": result.get("laps_led", 0),
            "race_points": result.get("race_points", 0),
            "entry_status": result.get("entry_status", "chartered"),
            "open_full_time": result.get("open_full_time", False),
            "rookie": is_rookie_driver(result.get("driver", "")),
        })
    return {
        "race_number": race_index + 1,
        "track": session["track"]["name"],
        "race_name": get_race_display_name(session["track"]),
        "track_length": session["track"].get("track_length", 0),
        "scheduled_laps": session.get("scheduled_laps", session["track"].get("laps", 0)),
        "race_laps": session.get("race_laps", session["track"].get("laps", 0)),
        "type": session["track"]["type"],
        "winner": winner,
        "winner_number": winner_entry.get("number", "?"),
        "first_time_winner": career_stats.get(winner, {}).get("wins", 0) == 1,
        "pole": pole,
        "pole_number": pole_entry.get("number", "?"),
        "stage_1_winner": stage_1_entry.get("driver", "N/A"),
        "stage_1_winner_number": stage_1_entry.get("number", "?"),
        "stage_2_winner": stage_2_entry.get("driver", "N/A"),
        "stage_2_winner_number": stage_2_entry.get("number", "?"),
        "weather_type": session.get("weather_type", "clear"),
        "weather_note": session.get("weather_note", ""),
        "most_laps_led_driver": session.get("most_laps_led", {}).get("driver") if session.get("most_laps_led") else "N/A",
        "most_laps_led": session.get("most_laps_led", {}).get("laps_led", 0) if session.get("most_laps_led") else 0,
        "rookie_of_race": session.get("rookie_of_race", {}).get("driver") if session.get("rookie_of_race") else "N/A",
        "lead_changes": session.get("lead_changes", 0),
        "last_lap_pass_note": session.get("last_lap_pass_note", ""),
        "photo_finish_note": session.get("photo_finish_note", ""),
        "incidents": [incident.get("text", "") for incident in session.get("incidents", [])],
        "article": session.get("article", ""),
        "dnq_results": [
            {"number": q.get("number", "?"), "driver": q.get("driver", "N/A"), "team": q.get("team", "N/A"), "status": "DNQ"}
            for q in session.get("dnq_results", [])
        ],
        "results": saved_results,
    }


def format_saved_winner(saved_result):
    if not saved_result:
        return "N/A"
    winner = saved_result.get("winner", "N/A")
    number = saved_result.get("winner_number")
    if (number is None or number == "?") and saved_result.get("results"):
        winner_entry = next((result for result in saved_result.get("results", []) if result.get("driver") == winner), None)
        if winner_entry:
            number = winner_entry.get("number", "?")
    if number is None or number == "?":
        return winner
    return f"#{number} {winner}"


def print_saved_race_result(saved_result):
    if not saved_result:
        print("\nNo saved result for that race.")
        return
    print(f"\n=== {saved_result.get('race_number', '?')}. {saved_result.get('track', 'Unknown')} Results ===")
    print(f"Winner: {format_saved_winner(saved_result)} | Pole: {saved_result.get('pole', 'N/A')}")
    print(f"Stage 1: {saved_result.get('stage_1_winner', 'N/A')} | Stage 2: {saved_result.get('stage_2_winner', 'N/A')}")
    if saved_result.get("weather_note"):
        print(saved_result["weather_note"])
    if saved_result.get("last_lap_pass_note"):
        print(saved_result["last_lap_pass_note"])
    if saved_result.get("photo_finish_note"):
        print(saved_result["photo_finish_note"])
    if saved_result.get("incidents"):
        print("Incidents:")
        for incident in saved_result["incidents"][:6]:
            if incident:
                print(f"- {incident}")
    print("\nFull Results:")
    for row in saved_result.get("results", []):
        status = f" | {row.get('status')}" if row.get("status") else ""
        laps_led = row.get("laps_led", 0)
        laps_led_text = f" | Led {laps_led} laps" if laps_led > 0 else ""
        print(
            f"{row.get('position')}. #{row.get('number')} {row.get('driver')} | "
            f"{row.get('team')} \nStarted {row.get('start')}{laps_led_text}{status}\n"
        )


def get_driver_career_race_wins(driver_name):
    wins = []
    for year in sorted(race_winner_history.keys()):
        for index, race in enumerate(race_winner_history.get(year, []), start=1):
            if race and race.get("winner") == driver_name:
                wins.append({
                    "year": year,
                    "race_number": race.get("race_number", index),
                    "track": race.get("track", schedule[index - 1]["name"] if index - 1 < len(schedule) else "Unknown"),
                    "race_name": race.get("race_name"),
                })
    return wins


def race_weekend_menu(team, current_race):
    if current_race >= len(schedule):
        print("\nSeason Complete!")
        return current_race

    session = create_race_session(schedule[current_race], team)
    while not session["race_done"]:
        print(f"\n=== {session['track']['name']} Race Weekend Menu ===")
        print("1. Race Info")
        print("2. Run Qualifying")
        print("3. Run Race")
        print("4. View Qualifying Results")
        print("5. Exit Weekend")
        choice = input("Choose an option: ")

        if choice == "1":
            print_race_info(session)
        elif choice == "2":
            if not session["qualifying_done"]:
                run_qualifying(session)
            else:
                print("Qualifying already complete!")
        elif choice == "3":
            run_race(session)
        elif choice == "4":
            if session["qualifying_done"]:
                print_full_qualifying_results(session)
            else:
                print("Qualifying has not been run yet.")
        elif choice == "5":
            print("Leaving race weekend. You can come back before running the race.")
            return current_race
        else:
            print("Invalid option.")

    while True:
        print("\n=== POST-RACE MENU ===")
        print("1. View Race Results")
        print("2. View Qualifying Results")
        print("3. View Race Summary")
        print("4. Continue")
        post_choice = input("Choose: ")
        if post_choice == "1":
            print_full_race_results(session)
        elif post_choice == "2":
            print_full_qualifying_results(session)
        elif post_choice == "3":
            print("\n" + session["article"])
        elif post_choice == "4":
            break
        else:
            print("Invalid option.")
    #SAVE WINNER / POLE TO PAST RACE DATABASE
    winner = session["race_results"][0]["driver"] if session["race_results"] else "N/A"
    pole = session["qualifying_results"][0]["driver"] if session["qualifying_results"] else "N/A"
    race_history[current_race] = build_saved_race_result(session, current_race)

    if current_race == REGULAR_SEASON_RACES - 1:
        apply_chase_reset()

    return current_race + 1


def simulate_race_without_menu(team, race_index, show_summary=True):
    """Run a full race weekend without user menu input.

    This is used by Skip Ahead. It still creates a normal race session, runs
    qualifying, runs the race, awards points/stats/money, saves race history,
    updates the Chase when needed, and advances current_race by one.
    """
    if race_index >= len(schedule):
        return race_index

    session = create_race_session(schedule[race_index], team)
    run_race(session)
    race_history[race_index] = build_saved_race_result(session, race_index)

    if race_index == REGULAR_SEASON_RACES - 1:
        apply_chase_reset()

    if show_summary and session.get("race_results"):
        winner = session["race_results"][0]
        race_name = get_race_display_name(schedule[race_index]) if 'get_race_display_name' in globals() else schedule[race_index].get("name", "Race")
        print(f"Race #{race_index + 1} - {race_name}: #{winner.get('number', '?')} {format_driver_name(winner.get('driver', 'N/A'))} wins.")

    return race_index + 1


def simulate_multiple_races(team, races_to_sim):
    """Simulate a block of races fully, stopping at season end."""
    global current_race

    if current_race >= len(schedule):
        print("\nThe season is already complete.")
        return

    target_race = min(len(schedule), current_race + max(0, races_to_sim))
    starting_race = current_race
    print(f"\nSimulating from Race #{starting_race + 1} through Race #{target_race}...")

    while current_race < target_race:
        current_race = simulate_race_without_menu(team, current_race, show_summary=True)

    races_completed = current_race - starting_race
    print(f"\nSkip Ahead complete. Simulated {races_completed} race{'s' if races_completed != 1 else ''}.")
    if current_race >= len(schedule):
        print("The season is complete. Choose Race Weekend from the main menu to enter the offseason.")
    else:
        next_race = get_race_display_name(schedule[current_race]) if 'get_race_display_name' in globals() else schedule[current_race].get("name", "Race")
        print(f"Next race: Race #{current_race + 1} - {next_race}")


def complete_current_season_and_offseason_without_menu(team):
    """Finish the current season, run offseason logic, and advance one year.

    This powers Skip Way Ahead. It uses the same race simulation, completed-season
    history save, silly-season/offseason logic, race-history reset, Chase reset,
    and year advance that the normal menus use, but without requiring menu input
    between seasons.
    """
    global current_race

    if current_race < len(schedule):
        simulate_multiple_races(team, len(schedule) - current_race)
    else:
        print("\nThe season is already complete. Running the offseason now...")

    save_completed_season_history()
    offseason()
    current_race = 0
    reset_race_history()
    reset_chase_state()
    advance_to_next_year()


def simulate_multiple_years(team, years_to_sim):
    """Simulate several complete seasons and offseasons without menu input."""
    global current_year

    years_to_sim = max(0, int(years_to_sim))
    if years_to_sim <= 0:
        print("\nNo years selected to simulate.")
        return

    starting_year = current_year
    print(f"\n=== SKIP WAY AHEAD: SIM {years_to_sim} YEAR{'S' if years_to_sim != 1 else ''} ===")
    print(f"Starting in {starting_year}. This will advance through the {starting_year + years_to_sim - 1} season and offseason.")

    for year_count in range(1, years_to_sim + 1):
        print(f"\n--- Simulating Year {year_count} of {years_to_sim}: {current_year} Season ---")
        complete_current_season_and_offseason_without_menu(team)
        print(f"--- Advanced to {current_year} ---")

    print(f"\nSkip Way Ahead complete. Advanced from {starting_year} to {current_year}.")
    if current_race < len(schedule):
        next_race = get_race_display_name(schedule[current_race]) if 'get_race_display_name' in globals() else schedule[current_race].get("name", "Race")
        print(f"Next race: {current_year} Race #{current_race + 1} - {next_race}")


def skip_way_ahead_menu(team):
    """Menu for simulating many full seasons and offseasons at once."""
    while True:
        print("\n=== SKIP WAY AHEAD ===")
        print(f"Current year: {current_year}")
        if current_race < len(schedule):
            next_race = get_race_display_name(schedule[current_race]) if 'get_race_display_name' in globals() else schedule[current_race].get("name", "Race")
            print(f"Current next race: Race #{current_race + 1} - {next_race}")
        else:
            print("Current next race: Season Complete")
        print("1. Sim 5 Years")
        print("2. Sim 10 Years")
        print("3. Sim 25 Years")
        print("4. Sim 50 Years")
        print("5. Sim 100 Years")
        print("6. Back")
        choice = input("Choose an option: ")

        if choice == "1":
            simulate_multiple_years(team, 5)
        elif choice == "2":
            simulate_multiple_years(team, 10)
        elif choice == "3":
            simulate_multiple_years(team, 25)
        elif choice == "4":
            simulate_multiple_years(team, 50)
        elif choice == "5":
            simulate_multiple_years(team, 100)
        elif choice == "6":
            return
        else:
            print("Invalid option.")


def skip_ahead_menu(team):
    """Menu for simulating ahead by several races while preserving full race logic."""
    while True:
        print("\n=== SKIP AHEAD ===")
        if current_race < len(schedule):
            next_race = get_race_display_name(schedule[current_race]) if 'get_race_display_name' in globals() else schedule[current_race].get("name", "Race")
            print(f"Current next race: Race #{current_race + 1} - {next_race}")
        else:
            print("Current next race: Season Complete")
        print("1. Sim 6 Races")
        print("2. Sim Half-Season")
        print("3. Sim to End of Season")
        print("4. Sim to Chase")
        print("5. Skip Way Ahead")
        print("6. Back")
        choice = input("Choose an option: ")

        if choice == "1":
            simulate_multiple_races(team, 6)
        elif choice == "2":
            simulate_multiple_races(team, max(1, len(schedule) // 2))
        elif choice == "3":
            simulate_multiple_races(team, len(schedule) - current_race)
        elif choice == "4":
            chase_start_index = REGULAR_SEASON_RACES
            if current_race >= chase_start_index:
                print("\nYou are already at or past Race #27, the start of the Chase.")
            else:
                simulate_multiple_races(team, chase_start_index - current_race)
        elif choice == "5":
            skip_way_ahead_menu(team)
        elif choice == "6":
            return
        else:
            print("Invalid option.")

#MISC. HELPERS
def get_active_driver_names():
		active_names = set()
		for team_data in teams:
				for seat in get_race_eligible_seats(team_data):
						if seat.get("driver"):
								active_names.add(seat["driver"])
		# Injury substitutes may not own a regular seat, but once they make a
		# relief start they should remain visible in the current standings with
		# zero points, similar to part-time/open entries.
		active_names.update(injury_substitute_drivers)
		active_names.update(injury_substitute_assignments.keys())
		return active_names


def get_full_time_driver_names():
    full_time_names = set()
    for team_data in teams:
        for seat in team_data.get("seats", []):
            if is_full_time_seat(seat) and seat.get("driver"):
                full_time_names.add(seat["driver"])
    return full_time_names


def get_part_time_driver_names():
    part_time_names = set()
    for team_data in teams:
        for seat in team_data["seats"]:
            if is_open_seat(seat) and not seat.get("open_full_time", False) and seat.get("driver"):
                part_time_names.add(seat["driver"])
    return part_time_names


def remove_driver_from_part_time_seats(driver_name):
    for team_data in teams:
        for seat in team_data["seats"]:
            if is_open_seat(seat) and seat.get("driver") == driver_name:
                seat["driver"] = ""

def get_driver_number(driver_name):
		for team_data in teams:
				for seat in team_data["seats"]:
						if seat.get("driver") == driver_name:
								return seat.get("number", "??")
		# Relief drivers do not permanently own the seat, but standings should show
		# the car number they actually substituted in.
		assignment = injury_substitute_assignments.get(driver_name, {})
		if assignment:
				return assignment.get("number", "??")
		# A driver retired mid-season (e.g. career-ending injury) still raced
		# under a real car number this season -- show that instead of "??".
		retired_record = next((r for r in retired_drivers_history if r.get("name") == driver_name), None)
		if retired_record and retired_record.get("last_number"):
				return retired_record["last_number"]
		return "??"
		
def get_driver_team_name(driver_name):
		for team_data in teams:
				for seat in team_data["seats"]:
						if seat.get("driver") == driver_name:
								return team_data["name"]
		# Relief drivers should appear with the team they substituted for rather
		# than as Free Agents in the standings.
		assignment = injury_substitute_assignments.get(driver_name, {})
		if assignment:
				return assignment.get("team", "Free Agent")
		# A driver retired mid-season (e.g. career-ending injury) still raced
		# for a real team this season -- show that instead of "Free Agent" so
		# this season's standings reflect who they were actually racing for.
		retired_record = next((r for r in retired_drivers_history if r.get("name") == driver_name), None)
		if retired_record and retired_record.get("last_team"):
				return retired_record["last_team"]
		return "Free Agent"
								

#HELPER FUNCTIONS FOR OFFSEASON
#======================================================
def contract_pressure(driver):
    if not driver:
        return 0
    base = 2
    if driver.get("contract_years", 0) <= 1:
        base += 15
    elif driver.get("contract_years", 0) == 2:
        base += 5
    if driver.get("skill", 75) >= 92:
        base += 5
    if driver.get("age", 30) >= 38:
        base += 5
    return base


def get_driver_rating_for_roster(driver_name):
    driver = get_driver_data(driver_name)
    if not driver:
        return -1
    return driver.get("skill", 70) + driver.get("consistency", 70) * 0.15

def record_open_driver_charter_promotion(team_data, driver_name, target_seat, old_open_seat, replaced_driver=None):
    """Log a team's own open-car driver moving into one of its chartered cars.

    This catches promotion chains such as 23XI losing Bubba Wallace from the #23
    and moving Corey Heim from the part-time #67 into the chartered #23. Roster
    normalization already made the swap, but the offseason recap also needs a
    readable note so the seat change is not invisible.
    """
    if not globals().get("is_offseason_running", False):
        return
    if not team_data or not driver_name or not target_seat or not old_open_seat:
        return
    old_number = old_open_seat.get("number", "?")
    target_number = target_seat.get("number", "?")
    remove_driver_signing_event(driver_name)
    remove_prospect_affiliation_event(driver_name)
    if replaced_driver:
        remove_contract_extension_event(replaced_driver)
        text = (
            f"{team_data.get('name', 'Unknown Team')} promotes {driver_name} "
            f"from the #{old_number} open car to replace {replaced_driver} in the #{target_number} car."
        )
    else:
        text = (
            f"{team_data.get('name', 'Unknown Team')} promotes {driver_name} "
            f"from the #{old_number} open car to the #{target_number} car."
        )
    record_offseason_event(
        "signing",
        text,
        driver=driver_name,
        team=team_data.get("name"),
        number=str(target_number),
        event_type="open_driver_charter_promotion",
    )


def enforce_best_drivers_in_chartered_seats():
    """Keep a team's strongest active driver out of an open car when chartered cars exist.

    During the offseason this also logs internal promotions, including a team's
    part-time/open driver taking over a chartered car after that seat opens up.
    """
    for team_data in teams:
        chartered_all = [seat for seat in team_data.get("seats", []) if is_chartered_seat(seat)]
        open_seats = [seat for seat in team_data.get("seats", []) if is_open_seat(seat) and seat.get("driver")]
        if not chartered_all or not open_seats:
            continue

        # First fill an empty chartered car with the team's best open driver.
        # This is the common case after another team signs away one of this
        # organization's chartered drivers.
        empty_charters = [seat for seat in chartered_all if not seat.get("driver") and not seat_has_protected_driver_owner(seat, team_data)]
        while empty_charters and open_seats:
            best_open = max(open_seats, key=lambda seat: get_driver_rating_for_roster(seat.get("driver", "")))
            target = max(empty_charters, key=lambda seat: seat.get("prestige", team_data.get("car_rating", 75)))
            promoted_driver = best_open.get("driver", "")
            target["driver"] = promoted_driver
            best_open["driver"] = ""
            record_open_driver_charter_promotion(team_data, promoted_driver, target, best_open)
            open_seats = [seat for seat in team_data.get("seats", []) if is_open_seat(seat) and seat.get("driver")]
            empty_charters = [seat for seat in chartered_all if not seat.get("driver") and not seat_has_protected_driver_owner(seat, team_data)]

        chartered = [seat for seat in chartered_all if seat.get("driver")]
        open_seats = [seat for seat in team_data.get("seats", []) if is_open_seat(seat) and seat.get("driver")]
        if not chartered or not open_seats:
            continue
        active_seats = chartered + open_seats
        best_seat = max(active_seats, key=lambda seat: get_driver_rating_for_roster(seat.get("driver", "")))
        if not is_open_seat(best_seat):
            continue
        movable_charters = [seat for seat in chartered if not seat_has_protected_driver_owner(seat, team_data)]
        if not movable_charters:
            continue
        target = min(movable_charters, key=lambda seat: get_driver_rating_for_roster(seat.get("driver", "")))
        promoted_driver = best_seat.get("driver", "")
        replaced_driver = target.get("driver", "")
        best_seat["driver"], target["driver"] = replaced_driver, promoted_driver
        best_seat["prestige"], target["prestige"] = target.get("prestige", team_data.get("car_rating", 75)), best_seat.get("prestige", team_data.get("car_rating", 75))
        record_open_driver_charter_promotion(team_data, promoted_driver, target, best_seat, replaced_driver=replaced_driver)


def normalize_rosters():
    initialize_extra_cars()
    trim_all_teams_to_four_cars()
    promote_driver_owner_to_declared_team_seat()

    driver_lookup = {driver["name"]: driver for driver in drivers}
    seen_drivers = set()

    for team_data in teams:
        # Hard cap: most teams may keep three charters; Hendrick and Gibbs may
        # keep four until they sell one. Excess charters become full-time open cars.
        enforce_team_charter_limit(team_data)

        # Active/open cars should never carry duplicate numbers. Inactive car numbers are released.
        seen_numbers = set()
        for seat in team_data["seats"]:
            if is_inactive_seat(seat):
                continue
            number_key = str(seat.get("number"))
            if number_key in seen_numbers:
                seat["number"] = get_available_extra_number(team_data)
                number_key = str(seat.get("number"))
            seen_numbers.add(number_key)

        for seat in team_data["seats"]:
            if is_inactive_seat(seat):
                seat["driver"] = ""
                continue

            driver_name = seat.get("driver", "")
            if not driver_name:
                continue

            if driver_name not in driver_lookup or driver_name in seen_drivers:
                seat["driver"] = ""
            else:
                seen_drivers.add(driver_name)
                ensure_driver_records(driver_name)
                if is_open_seat(seat) and not seat.get("open_full_time", False):
                    # Part-time open seats are year-to-year. Full-time open seats
                    # should honor normal contracts so young drivers do not churn
                    # every offseason simply because the car lacks a charter.
                    driver_lookup[driver_name]["contract_years"] = 1

    sign_open_seat_drivers()
    enforce_best_drivers_in_chartered_seats()

    active_roster_names = {
        seat.get("driver")
        for team_data in teams
        for seat in team_data["seats"]
        if seat.get("driver")
    }
    valid_driver_names = {driver["name"] for driver in drivers}
    free_agents[:] = list(dict.fromkeys([
        name for name in free_agents
        if name in valid_driver_names and name not in active_roster_names
    ]))

def remove_driver_from_all_teams(driver_name):
    for team_data in teams:
        if team_data.get("driver_owner") == driver_name:
            team_data["driver_owner"] = None
        for seat in team_data["seats"]:
            if seat.get("driver") == driver_name:
                seat["driver"] = ""
            if seat.get("driver_owner") == driver_name:
                seat["driver_owner"] = None


def validate_unique_drivers():
    normalize_rosters()


def find_team_and_seat(driver_name):
    for team_data in teams:
        for seat in team_data["seats"]:
            if seat.get("driver") == driver_name:
                return team_data, seat
    return None, None


def get_team_driver_owner_name(team_data):
    owner_name = team_data.get("driver_owner")
    if owner_name:
        return owner_name
    for seat in team_data.get("seats", []):
        owner_name = seat.get("driver_owner")
        if owner_name:
            return owner_name
    return None


def is_driver_owner_for_team(driver_name, team_data):
    if not driver_name or not team_data:
        return False
    return get_team_driver_owner_name(team_data) == driver_name


def is_declared_driver_owner_anywhere(driver_name):
    """True if the driver is listed as a driver-owner for any team.

    Driver-owners are allowed to retire, but they should never be candidates
    for starting another organization while they are still tied to a team.
    This catches both team-level and seat-level driver_owner declarations.
    """
    if not driver_name:
        return False
    return any(is_driver_owner_for_team(driver_name, team_data) for team_data in teams)


def is_protected_driver_owner(driver_name):
    team_data, seat = find_team_and_seat(driver_name)
    return bool(team_data and is_driver_owner_for_team(driver_name, team_data))


def seat_has_protected_driver_owner(seat, team_data):
    return bool(seat and team_data and is_driver_owner_for_team(seat.get("driver", ""), team_data))


def get_old_team_replacement_number_for_owner_departure(team_data, departing_seat):
    """Use the team's own open/inactive extra car number when a driver-owner takes a number away."""
    if not team_data or not departing_seat:
        return None

    chartered_numbers = {
        str(seat.get("number"))
        for seat in team_data.get("seats", [])
        if seat is not departing_seat and is_chartered_seat(seat)
    }
    extra_seats = [
        seat for seat in team_data.get("seats", [])
        if seat is not departing_seat and not is_chartered_seat(seat) and str(seat.get("number")) not in chartered_numbers
    ]
    if not extra_seats:
        return get_available_extra_number(team_data)

    extra_seats.sort(key=lambda seat: (0 if is_open_seat(seat) else 1, seat.get("prestige", 999)))
    chosen_extra = extra_seats[0]
    replacement_number = chosen_extra.get("number")
    chosen_extra["driver"] = ""
    set_seat_status(chosen_extra, "inactive")
    return replacement_number


def promote_driver_owner_to_declared_team_seat():
    """Keep declared driver-owners with their own organization and out of other seats."""
    for team_data in teams:
        owner_name = get_team_driver_owner_name(team_data)
        if not owner_name:
            continue

        owner_seat = None
        for seat in team_data.get("seats", []):
            if seat.get("driver") == owner_name:
                owner_seat = seat
                break
        if not owner_seat:
            full_time_seats = get_full_time_seats(team_data)
            if full_time_seats:
                owner_seat = full_time_seats[0]
                owner_seat["driver"] = owner_name

        for other_team in teams:
            if other_team is team_data:
                continue
            for other_seat in other_team.get("seats", []):
                if other_seat.get("driver") == owner_name:
                    other_seat["driver"] = ""



def lock_declared_driver_owner_seats():
    """Make declared driver-owner seats unavailable to offseason AI signing logic.

    Single-car driver-owner teams should not have the AI sign random drivers to
    their extra open/inactive entries. Those empty support entries stay reserved
    unless the team later grows through normal charter logic.
    """
    for team_data in teams:
        owner_name = get_team_driver_owner_name(team_data)
        if not owner_name:
            continue
        single_car_owner_team = get_charter_count(team_data) <= 1
        for seat in team_data.get("seats", []):
            if seat.get("driver") == owner_name:
                seat["driver_owner"] = owner_name
                lock_offseason_move(team_data, seat, owner_name)
            elif single_car_owner_team and is_full_time_seat(seat):
                lock_offseason_move(team_data, seat)


def maybe_driver_buys_team_stake():
    """Occasionally turn a long-tenured, accomplished team driver into a driver-owner."""
    candidates = []
    for team_data in teams:
        if is_user_team_data(team_data):
            continue
        if get_team_driver_owner_name(team_data):
            continue
        record = build_team_history_record(team_data.get("name", ""))
        for seat in get_full_time_seats(team_data):
            driver_name = seat.get("driver", "")
            driver = get_driver_data(driver_name)
            if not driver or driver.get("is_player") or is_protected_driver_owner(driver_name):
                continue
            info = record.get("drivers", {}).get(driver_name, {})
            years = info.get("years", set())
            years_with_team = len(years) if isinstance(years, set) else len(set(years))
            team_starts = info.get("starts", 0)
            team_wins = info.get("wins", 0)
            team_top5 = info.get("top5", 0)
            team_titles = info.get("championships", 0)
            career_wins = career_stats.get(driver_name, {}).get("wins", 0)
            if years_with_team < 5 and team_starts < 120:
                continue
            if team_wins < 3 and career_wins < 8 and team_titles < 1 and driver.get("skill", 75) < 88:
                continue
            score = years_with_team * 8 + team_wins * 6 + team_top5 * 0.5 + team_titles * 30 + max(0, driver.get("age", 30) - 30) * 2
            candidates.append({"team": team_data, "seat": seat, "driver": driver, "score": score + random.randint(-15, 15)})

    if not candidates:
        return False
    candidates.sort(key=lambda item: item["score"], reverse=True)
    chance = min(12, 2 + len(candidates))
    if random.randint(1, 100) > chance:
        return False
    chosen = random.choice(candidates[:min(4, len(candidates))])
    team_data = chosen["team"]
    seat = chosen["seat"]
    driver = chosen["driver"]
    team_data["driver_owner"] = driver["name"]
    seat["driver_owner"] = driver["name"]
    driver["contract_years"] = max(3, driver.get("contract_years", 1))
    lock_offseason_move(team_data, seat, driver["name"])
    record_offseason_event(
        "ownership",
        f"{driver['name']} buys a stake in {team_data['name']} and becomes locked into the #{seat.get('number', '?')} car as a driver-owner."
    )
    return True



MIN_CUP_DRIVER_AGE = 18
UNDER_21_ELITE_CUP_SKILL = 89
UNDER_21_NON_ELITE_CUP_SIGNING_CHANCE = 4


def is_elite_under_21_cup_candidate(driver_data):
    """Return True for rare teenage prospects who are Cup-ready early."""
    if not driver_data:
        return False
    skill = driver_data.get("skill", 0)
    consistency = driver_data.get("consistency", 70)
    return skill >= UNDER_21_ELITE_CUP_SKILL or (skill >= 87 and consistency >= 83)


def can_driver_sign_cup_seat(driver_data, allow_rare_under_21=True):
    """Age gate for new Cup signings/promotions.

    - No driver under 18 may be signed/promoted into a Cup Series seat.
    - Drivers 18-20 can reach Cup only if they are elite prospects, with a very
      small exception chance for non-elite drivers so the sim can still produce
      rare surprise promotions.
    - Drivers 21+ follow normal silly-season logic.
    """
    if not driver_data:
        return False
    age = driver_data.get("age", 99)
    if age < MIN_CUP_DRIVER_AGE:
        return False
    if age < 21 and not is_elite_under_21_cup_candidate(driver_data):
        if not allow_rare_under_21:
            return False
        return random.randint(1, 100) <= UNDER_21_NON_ELITE_CUP_SIGNING_CHANCE
    return True


def is_driver_eligible_for_cup_relief(driver_data):
    """Age gate for injury/suspension substitute drivers.

    Relief drivers are still Cup Series entries, so the normal age rules apply:
    - no substitute under 18;
    - 18-20 substitutes must be elite Cup-ready prospects/drivers.
    Temporary relief rides should not be the path for random under-21 drivers to
    bypass the normal silly-season age restrictions.
    """
    if not driver_data:
        return False
    age = driver_data.get("age", 99)
    if age < MIN_CUP_DRIVER_AGE:
        return False
    if age < 21 and not is_elite_under_21_cup_candidate(driver_data):
        return False
    return True


def can_prospect_switch_team_association(prospect):
    """Prospects younger than 18 cannot switch development affiliations yet."""
    return bool(prospect) and prospect.get("age", 99) >= MIN_CUP_DRIVER_AGE


def mark_driver_as_cup_promoted(driver_data, team_data=None, seat=None):
    """Permanently graduate a prospect-origin driver into the Cup driver pool.

    This prevents the same driver from being returned to prospects and then
    announced as a brand-new prospect promotion by another organization in a
    later offseason. The driver can still change teams normally as a Cup driver.
    """
    if not driver_data:
        return None
    driver_data["former_prospect"] = True
    driver_data["cup_promoted"] = True
    driver_data.setdefault("cup_promotion_year", current_year)
    if team_data:
        driver_data["cup_promotion_team"] = team_data.get("name", driver_data.get("cup_promotion_team", ""))
    if seat:
        driver_data["cup_promotion_number"] = str(seat.get("number", driver_data.get("cup_promotion_number", "")))
    # Once a driver graduates to Cup, his old development affiliation becomes
    # historical information instead of an active pipeline that can pull him
    # around in later offseasons.
    if driver_data.get("team") and str(driver_data.get("team")).lower() != "none":
        driver_data.setdefault("development_team", driver_data.get("team"))
    driver_data["team"] = "None"
    return driver_data


def remove_promoted_driver_from_prospects(driver_name):
    """Ensure a promoted Cup driver does not still have a stale prospect copy."""
    if not driver_name:
        return
    prospects[:] = [p for p in prospects if p.get("name") != driver_name]
    remove_prospect_affiliation_event(driver_name)

def promote_elite_prospects_to_chartered_seats():
    """Give elite prospects a real chance to replace weak Cup drivers.

    This runs before normal silly-season moves so top prospects do not sit in
    the development pool forever while low-performing Cup drivers keep rides.
    """
    global prospects
    if not prospects:
        return

    driver_lookup = {driver["name"]: driver for driver in drivers}
    elite_prospects = sorted(
        [p for p in prospects if p.get("skill", 65) >= 84 and can_driver_sign_cup_seat(p, allow_rare_under_21=False)],
        key=lambda p: (p.get("skill", 65), -p.get("age", 99)),
        reverse=True
    )

    for prospect in elite_prospects[:4]:
        if is_offseason_driver_locked(prospect.get("name", "")):
            continue
        if not can_driver_sign_cup_seat(prospect, allow_rare_under_21=False):
            continue
        possible_seats = []
        affiliated_possible_seats = []
        affiliated_team_name = normalize_prospect_team_name(prospect)

        for team_data in teams:
            if is_user_team_data(team_data):
                continue
            for seat in get_full_time_seats(team_data):
                if is_offseason_seat_locked(team_data, seat):
                    continue
                current_name = seat.get("driver", "")
                if is_offseason_driver_locked(current_name):
                    continue
                current_driver = driver_lookup.get(current_name)
                if not current_driver or current_driver.get("is_player"):
                    continue
                if is_driver_owner_for_team(current_name, team_data):
                    continue
                if not can_replace_current_driver(current_driver, prospect, team_data, seat, reason="prospect_promotion"):
                    continue

                current_skill = current_driver.get("skill", 70)
                prospect_skill = prospect.get("skill", 65)
                skill_gap = prospect_skill - current_skill
                poor_points = standings.get(current_name, 0) < 85
                weak_driver = current_skill <= 80 or (current_skill <= 83 and poor_points)
                affiliated_team = prospect_team_matches(prospect, team_data)

                # Affiliated elite prospects get a clearer path. A 23XI prospect
                # like Corey Heim should not jump to Rick Ware just because Rick
                # Ware has the weakest car in the field. If the linked team has
                # a sub-par or underperforming seat, evaluate that seat first.
                if affiliated_team:
                    realistic_affiliated_path = (
                        current_skill <= max(85, prospect_skill - 1)
                        or poor_points
                        or skill_gap >= 1
                    )
                    if not realistic_affiliated_path:
                        continue
                    score = 200 + skill_gap * 4 + team_data.get("car_rating", 75) / 3
                    if poor_points:
                        score += 12
                    if current_skill <= 80:
                        score += 10
                    score += random.randint(-4, 4)
                    affiliated_possible_seats.append({"team": team_data, "seat": seat, "current_driver": current_name, "score": score})
                    continue

                # Non-affiliated teams are fallback options only. They should
                # pursue a top prospect when the prospect's own team has no
                # practical path and the prospect is a huge upgrade over a weak
                # Cup driver. This keeps development pipelines sticky.
                loaning_team = None
                loan_move = False
                if affiliated_team_name.lower() != "none":
                    if prospect_has_real_affiliated_team(prospect):
                        affiliated_team = get_verified_prospect_loaning_team(prospect)
                        # A blocked top prospect can be loaned only by the team he
                        # is actually affiliated with at the start of this offseason.
                        # Prospects who just switched affiliations cannot be loaned
                        # until next offseason, preventing confusing JGR-loans-a-
                        # non-JGR-prospect style recap lines.
                        if not affiliated_team or not is_prospect_loan_candidate(prospect):
                            continue
                        if team_data.get("manufacturer") != affiliated_team.get("manufacturer"):
                            continue
                        if current_skill > 82 and skill_gap < 4 and not poor_points:
                            continue
                        loaning_team = affiliated_team
                        loan_move = True
                    elif current_skill > 76 and skill_gap < 8:
                        continue
                if not loan_move and not weak_driver and skill_gap < 7:
                    continue
                score = skill_gap * 4 + team_data.get("car_rating", 75) / 5
                if loan_move:
                    score += 115
                    if poor_points:
                        score += 12
                    if current_skill <= 80:
                        score += 8
                else:
                    score += get_prospect_team_fit_bonus(prospect, team_data)
                    if poor_points:
                        score += 8
                    if current_skill <= 76:
                        score += 6
                score += random.randint(-6, 6)
                possible_seats.append({"team": team_data, "seat": seat, "current_driver": current_name, "score": score, "loaning_team": loaning_team, "loan_move": loan_move})

        if affiliated_possible_seats:
            affiliated_possible_seats.sort(key=lambda item: item["score"], reverse=True)
            chosen = affiliated_possible_seats[0]
            # If the prospect's own organization has a real opening/weak seat,
            # take that path. This prevents elite development drivers from
            # repeatedly missing obvious affiliated-team opportunities.
        else:
            if not possible_seats:
                continue
            possible_seats.sort(key=lambda item: item["score"], reverse=True)
            chosen = possible_seats[0]
            if chosen.get("loan_move"):
                non_affiliated_chance = 78
            else:
                non_affiliated_chance = 18 if affiliated_team_name.lower() != "none" else 45
            if random.randint(1, 100) > non_affiliated_chance:
                continue

        team_data = chosen["team"]
        seat = chosen["seat"]
        replaced_driver = chosen["current_driver"]

        remove_prospect_affiliation_event(prospect["name"])
        seat["driver"] = prospect["name"]
        prospect["contract_years"] = random.randint(2, 4)
        if chosen.get("loan_move") and chosen.get("loaning_team"):
            prospect["loaned_from_team"] = chosen["loaning_team"].get("name", "")
            prospect["loaned_to_team"] = team_data.get("name", "")
        mark_driver_as_cup_promoted(prospect, team_data, seat)
        if prospect["name"] not in driver_lookup:
            drivers.append(prospect)
            driver_lookup[prospect["name"]] = prospect
        remove_promoted_driver_from_prospects(prospect["name"])

        lock_offseason_move(team_data, seat, prospect["name"])

        if replaced_driver:
            remove_driver_from_part_time_seats(replaced_driver)
            mark_displaced_full_time_driver(replaced_driver, team_data.get("name", ""))
            if chosen.get("loan_move") and chosen.get("loaning_team"):
                record_offseason_event("signing", build_prospect_loan_text(chosen["loaning_team"], team_data, prospect["name"], seat, replaced_driver=replaced_driver))
            else:
                record_offseason_event("signing", build_offseason_seat_move_text(team_data, prospect["name"], seat, "promotes prospect", replaced_driver=replaced_driver))
        else:
            if chosen.get("loan_move") and chosen.get("loaning_team"):
                record_offseason_event("signing", build_prospect_loan_text(chosen["loaning_team"], team_data, prospect["name"], seat))
            else:
                record_offseason_event("signing", build_offseason_seat_move_text(team_data, prospect["name"], seat, "promotes prospect"))
        ensure_driver_records(prospect["name"])


#SILLY SEASON
def is_young_talented_driver(driver_data):
    """Return True for young drivers who should only move up the grid."""
    if not driver_data:
        return False
    return driver_data.get("age", 30) <= 25 and driver_data.get("skill", 75) >= 82


def is_valid_young_talent_destination(driver_data, old_team, new_team):
    """Prevent unrealistic downgrades for elite young prospects.

    A young, high-skill driver should not leave a strong development home for a
    weaker/lateral seat. They can leave only for a clear equipment upgrade, with
    top-tier teams getting priority. This prevents moves such as Connor Zilisch
    leaving Trackhouse for Hyak while still allowing a Hendrick/JGR/Penske-type
    poach.
    """
    if not is_young_talented_driver(driver_data):
        return True
    old_rating = old_team.get("car_rating", 75) if old_team else 75
    new_rating = new_team.get("car_rating", 75) if new_team else 75
    rating_gain = new_rating - old_rating

    # Already in a competitive Cup seat: only a true powerhouse/top-tier ride
    # should pull them away. This blocks lateral/downgrade moves like
    # Trackhouse -> Hyak for a Connor Zilisch-type prospect.
    if old_rating >= 84:
        return new_rating >= 90 and rating_gain >= 5

    # If they are stuck in mid-pack equipment, require a clear step forward.
    if old_rating >= 80:
        return new_rating >= 88 and rating_gain >= 6

    # From weak equipment, a strong upper-midfield team is acceptable, but it
    # still has to be a real upgrade.
    return new_rating >= 85 and rating_gain >= 7


def young_driver_has_plausible_top_team_offer(driver_data, old_team):
    """Return True if a protected young driver has a realistic top-team offer.

    This lets elite young drivers leave for a genuine powerhouse upgrade, while
    preventing yearly lateral movement among mid-pack teams.
    """
    if not is_young_talented_driver(driver_data) or not old_team:
        return False
    old_rating = old_team.get("car_rating", 75)
    driver_skill = driver_data.get("skill", 75)
    for team_data in teams:
        if team_data is old_team or team_data.get("closed") or is_user_team_data(team_data):
            continue
        new_rating = team_data.get("car_rating", 75)
        if new_rating < 88:
            continue
        if not is_valid_young_talent_destination(driver_data, old_team, team_data):
            continue
        seats = [seat for seat in get_full_time_seats(team_data) if not is_offseason_seat_locked(team_data, seat)]
        if any(not seat.get("driver") for seat in seats):
            return True
        for seat in seats:
            current_name = seat.get("driver", "")
            current_driver = get_driver_data(current_name) if current_name else None
            if not current_driver or current_driver.get("is_player") or is_offseason_driver_locked(current_name):
                continue
            if is_driver_owner_for_team(current_name, team_data):
                continue
            if driver_skill - current_driver.get("skill", 70) >= 5 and new_rating - old_rating >= 5:
                return True
    return False


def get_driver_standings_rank(driver_name):
    """Return current season standings rank for a driver, or 99 if unranked."""
    if not driver_name or not standings:
        return 99
    ordered = sort_standings_items([(driver, points) for driver, points in standings.items()]) if 'sort_standings_items' in globals() else sorted(standings.items(), key=lambda item: item[1], reverse=True)
    for index, (name, points) in enumerate(ordered, start=1):
        if name == driver_name:
            return index
    return 99


def get_team_best_points_excluding(team_data, driver_name):
    """Return the best teammate points total for comparison."""
    if not team_data or not isinstance(team_data, dict) or "seats" not in team_data:
        return 0
    best = 0
    for seat in get_full_time_seats(team_data):
        name = seat.get("driver", "")
        if not name or name == driver_name:
            continue
        best = max(best, standings.get(name, 0))
    return best


def is_young_driver_underperforming_for_team(driver_data, team_data=None, seat=None):
    """Decide whether a young driver has performed poorly enough to lose stability protection.

    Young drivers should not bounce around after one normal development season.
    This only returns True for clearly poor performance relative to the team's
    equipment and teammates, with a meaningful starts sample.
    """
    if not driver_data:
        return False
    driver_name = driver_data.get("name", "")
    stats = season_stats.get(driver_name, {})
    starts = stats.get("starts", 0)
    if starts < 10:
        return False

    team_rating = team_data.get("car_rating", 75) if team_data else 75
    rank = get_driver_standings_rank(driver_name)
    avg_finish = get_avg_finish_from_stats(stats) if 'get_avg_finish_from_stats' in globals() else None
    top10 = stats.get("top10", 0)
    wins = stats.get("wins", 0)
    points = standings.get(driver_name, 0)
    best_teammate_points = get_team_best_points_excluding(team_data, driver_name)
    teammate_ratio = points / best_teammate_points if best_teammate_points > 0 else 1.0

    if wins > 0:
        return False
    if team_rating >= 90:
        return rank > 24 and (avg_finish is None or avg_finish >= 23) and teammate_ratio < 0.62
    if team_rating >= 86:
        return rank > 27 and (avg_finish is None or avg_finish >= 25) and teammate_ratio < 0.66
    if team_rating >= 82:
        return rank > 30 and (avg_finish is None or avg_finish >= 27) and teammate_ratio < 0.70
    if team_rating >= 78:
        return rank > 33 and (avg_finish is None or avg_finish >= 29) and top10 <= 1
    return rank > 35 and (avg_finish is None or avg_finish >= 31) and driver_data.get("skill", 70) < 78


def should_protect_young_driver_from_team_churn(driver_data, team_data=None, seat=None):
    """Young/rookie drivers keep their seats unless performance is genuinely poor.

    This protects above-average prospects and rookies from yearly team-hopping.
    They can still be moved by a real top-team poach through the dedicated move
    logic, or replaced by a massive upgrade through can_replace_current_driver().
    """
    if not driver_data:
        return False
    if driver_data.get("is_player"):
        return False
    age = driver_data.get("age", 99)
    skill = driver_data.get("skill", 70)
    name = driver_data.get("name", "")
    is_rookie = is_rookie_driver(name) if name else False
    former_prospect = driver_data.get("former_prospect") or driver_data.get("former_cup_driver")
    if not (is_rookie or former_prospect or age <= 25):
        return False
    if skill < 76 and not is_rookie:
        return False
    if is_young_driver_underperforming_for_team(driver_data, team_data, seat):
        return False
    return True

def get_replacement_gap_required_for_young_driver(current_driver, replacement_driver):
    """Return the minimum skill gap needed to replace a protected young driver.

    Young Cup drivers and rookies should usually get the full first contract to
    develop. They can still be replaced, but only when the new driver is a much
    better option rather than a small/lateral upgrade.
    """
    if not current_driver or not replacement_driver:
        return 0

    age = current_driver.get("age", 99)
    current_skill = current_driver.get("skill", 70)
    contract_years = current_driver.get("contract_years", 0)
    current_name = current_driver.get("name", "")
    is_current_rookie = is_rookie_driver(current_name) if current_name else False
    is_development_youngster = age <= 25 and current_skill >= 78
    is_young_cup_driver = age <= 26 and current_skill >= 80

    if not (is_current_rookie or is_development_youngster or is_young_cup_driver):
        return 0

    # First-contract rookies get the strongest protection. This allows true
    # can't-miss upgrades, but blocks one-year-and-done churn.
    if is_current_rookie and contract_years > 0:
        return 10 if current_skill >= 80 else 8

    if age <= 24 and current_skill >= 82:
        return 9
    if age <= 25 and current_skill >= 80:
        return 8
    if age <= 26 and current_skill >= 80:
        return 7
    if is_development_youngster:
        return 6
    return 0


def can_replace_current_driver(current_driver, replacement_driver, team_data=None, seat=None, reason="silly_season"):
    """Centralized offseason replacement gate.

    This protects rookies and young talented drivers from being discarded after
    one season unless the replacement is a major ratings upgrade. Driver-owners
    and user drivers remain protected by their existing rules.
    """
    if not current_driver or not replacement_driver:
        return True
    current_name = current_driver.get("name", "")
    if is_driver_announced_final_season(current_name):
        # A driver who publicly announced a final season must be allowed to
        # run that farewell year. They can only be removed by the dedicated
        # announced-successor execution after that final season ends.
        return False
    if current_driver.get("is_player"):
        return False
    if team_data and is_driver_owner_for_team(current_name, team_data):
        return False

    required_gap = get_replacement_gap_required_for_young_driver(current_driver, replacement_driver)
    if required_gap <= 0:
        return True

    skill_gap = replacement_driver.get("skill", 70) - current_driver.get("skill", 70)
    # If the young driver is not actually underperforming, require a truly
    # major upgrade rather than letting teams churn through prospects. Top
    # organizations can still land obvious stars, but lateral replacements are blocked.
    if should_protect_young_driver_from_team_churn(current_driver, team_data, seat):
        team_rating = team_data.get("car_rating", 75) if team_data else 75
        extra_gap = 2 if team_rating >= 86 else 1
        return skill_gap >= required_gap + extra_gap
    return skill_gap >= required_gap


def silly_season():
    global teams
    global drivers
    # Do not reset offseason locks here. offseason() owns the single lock reset
    # at the start of the offseason; clearing locks mid-offseason lets later
    # systems undo driver-owner, scripted, prospect, and charter-market moves.
    promote_driver_owner_to_declared_team_seat()
    lock_declared_driver_owner_seats()
    lock_pending_announced_retirement_moves()
    normalize_rosters()
    promote_elite_prospects_to_chartered_seats()
    place_displaced_full_time_drivers()
    normalize_rosters()
    reserved_drivers = set()
    driver_lookup = {driver["name"]: driver for driver in drivers}
    move_candidates = []

    for team_data in teams:
        if is_user_team_data(team_data):
            continue
        active_drivers = [seat["driver"] for seat in get_full_time_seats(team_data) if seat.get("driver")]
        if not active_drivers:
            continue

        teammate_points = [{"name": name, "points": standings.get(name, 0)} for name in active_drivers]
        teammate_points.sort(key=lambda d: d["points"], reverse=True)
        best_points = teammate_points[0]["points"] if teammate_points else 0

        for driver_stat in teammate_points:
            driver_name = driver_stat["name"]
            driver_data = driver_lookup.get(driver_name)
            if not driver_data or driver_data.get("is_player"):
                continue
            if is_driver_owner_for_team(driver_name, team_data):
                continue
            if is_driver_announced_final_season(driver_name):
                continue
            protected_young_driver = should_protect_young_driver_from_team_churn(driver_data, team_data, find_team_and_seat(driver_name)[1])
            has_top_offer = protected_young_driver and young_driver_has_plausible_top_team_offer(driver_data, team_data)
            if driver_data.get("contract_years", 0) > 1 and not has_top_offer:
                continue
            if protected_young_driver and not has_top_offer:
                # Stable young drivers do not voluntarily enter normal silly-season churn.
                continue

            driver_skill = driver_data.get("skill", 75)
            move_chance = contract_pressure(driver_data)
            if protected_young_driver and has_top_offer:
                # Only a true top-team poach should pull a protected young driver;
                # keep the chance limited so it does not happen every year.
                move_chance = min(move_chance, 9)

            # Elite drivers should usually stay with good teams, but stars stuck
            # in low-rated cars should actively look for better rides.
            team_rating = team_data.get("car_rating", 75)
            if driver_skill >= 90:
                if team_rating >= 88:
                    move_chance -= 20
                elif team_rating <= 80:
                    move_chance += 18
                elif team_rating <= 84:
                    move_chance += 10
                else:
                    move_chance -= 8
            elif driver_skill >= 86:
                if team_rating <= 80:
                    move_chance += 14
                elif team_rating <= 84:
                    move_chance += 7
                else:
                    move_chance -= 4

            if len(teammate_points) > 1 and best_points > 0:
                performance_ratio = driver_stat["points"] / best_points
                if performance_ratio < 0.70:
                    move_chance += 10
                if performance_ratio < 0.50:
                    move_chance += 15
                if performance_ratio >= 0.90 and driver_skill >= 86:
                    move_chance -= 8

            # Young stars should not leave stable seats unless a true upgrade
            # exists, so lower their general move pressure. The destination
            # filter below handles valid powerhouse poaches.
            if is_young_talented_driver(driver_data):
                if team_rating >= 85:
                    move_chance -= 12
                else:
                    move_chance -= 4

            # Drivers on strong teams should be less likely to leave laterally.
            if team_data.get("car_rating", 75) >= 90:
                move_chance -= 5

            if random.randint(1, 100) <= max(2, min(move_chance, 22)):
                move_candidates.append(driver_name)

    move_candidates = list(dict.fromkeys(move_candidates))
    max_moves = max(1, len(teams) // 14)
    move_candidates = random.sample(move_candidates, min(len(move_candidates), max_moves))

    for moving_driver in move_candidates:
        if moving_driver in reserved_drivers:
            continue
        moving_driver_data = driver_lookup.get(moving_driver)
        old_team, old_seat = find_team_and_seat(moving_driver)
        if not moving_driver_data or not old_team or not old_seat:
            continue
        if is_offseason_driver_locked(moving_driver):
            continue

        possible_teams = []
        for team_data in teams:
            if team_data == old_team or is_user_team_data(team_data):
                continue
            occupied_seats = [
                seat for seat in get_full_time_seats(team_data)
                if seat.get("driver") and not is_offseason_seat_locked(team_data, seat) and not is_offseason_driver_locked(seat.get("driver", ""))
            ]
            if not occupied_seats:
                if is_valid_young_talent_destination(moving_driver_data, old_team, team_data):
                    possible_teams.append((team_data, None))
                continue
            weakest_seat = min(occupied_seats, key=lambda s: standings.get(s.get("driver", ""), 0))
            weakest_driver = driver_lookup.get(weakest_seat.get("driver", ""))
            if not weakest_driver or weakest_driver.get("is_player"):
                continue
            if is_driver_owner_for_team(weakest_seat.get("driver", ""), team_data):
                continue
            rating_diff = team_data.get("car_rating", 75) - old_team.get("car_rating", 75)
            moving_skill = moving_driver_data.get("skill", 75)
            weakest_skill = weakest_driver.get("skill", 70)

            if not is_valid_young_talent_destination(moving_driver_data, old_team, team_data):
                continue

            # Avoid sideways/backward moves, but let strong drivers trapped on
            # weak teams force their way into better organizations over lesser
            # prospects or underperforming Cup drivers.
            old_rating = old_team.get("car_rating", 75)
            big_ride_upgrade = rating_diff >= 5
            if moving_skill >= 90:
                if big_ride_upgrade and moving_skill - weakest_skill >= 3:
                    possible_teams.append((team_data, weakest_seat))
                elif rating_diff >= 3 and moving_skill - weakest_skill >= 6:
                    possible_teams.append((team_data, weakest_seat))
            elif moving_skill >= 86:
                if old_rating <= 82 and rating_diff >= 4 and moving_skill - weakest_skill >= 3:
                    possible_teams.append((team_data, weakest_seat))
                elif rating_diff >= 0 and moving_skill - weakest_skill >= 5:
                    possible_teams.append((team_data, weakest_seat))
            elif moving_skill >= 82:
                if rating_diff >= -3 and moving_skill - weakest_skill >= 4:
                    possible_teams.append((team_data, weakest_seat))
            elif rating_diff <= 3 and moving_skill - weakest_skill >= 3:
                possible_teams.append((team_data, weakest_seat))

        if not possible_teams:
            continue

        scored_teams = []
        for team_data, target_seat in possible_teams:
            avg_prestige = sum(seat.get("prestige", 60) for seat in get_full_time_seats(team_data)) / max(1, len(get_full_time_seats(team_data)))
            score = team_data.get("car_rating", 75) + avg_prestige
            # Top drivers prioritize stronger equipment much more heavily.
            if moving_driver_data.get("skill", 75) >= 86:
                score += max(0, team_data.get("car_rating", 75) - old_team.get("car_rating", 75)) * 3
            if moving_driver_data.get("manufacturer") == team_data.get("manufacturer"):
                score += 10
            score += random.randint(-5, 5)
            scored_teams.append({"team": team_data, "seat": target_seat, "score": score})

        scored_teams.sort(key=lambda item: item["score"], reverse=True)
        chosen = scored_teams[0]
        new_team = chosen["team"]
        target_seat = chosen["seat"]

        if not is_valid_young_talent_destination(moving_driver_data, old_team, new_team):
            continue

        if target_seat is None:
            empty_seats = [seat for seat in get_full_time_seats(new_team) if not seat.get("driver") and not is_offseason_seat_locked(new_team, seat)]
            if not empty_seats:
                continue
            target_seat = empty_seats[0]
            weakest_driver_name = None
        else:
            weakest_driver_name = target_seat.get("driver")
            weakest_driver_data = driver_lookup.get(weakest_driver_name)
            if standings.get(weakest_driver_name, 0) > 70 or (weakest_driver_data and weakest_driver_data.get("skill", 70) >= 82):
                continue
            if weakest_driver_data and not can_replace_current_driver(weakest_driver_data, moving_driver_data, new_team, target_seat, reason="driver_move"):
                continue

        remove_driver_signing_event(moving_driver)
        old_seat["driver"] = ""
        target_seat["driver"] = moving_driver
        moving_driver_data["contract_years"] = random.randint(2, 5)
        if weakest_driver_name:
            mark_displaced_full_time_driver(weakest_driver_name, new_team.get("name", ""))
        lock_offseason_move(new_team, target_seat, moving_driver)
        reserved_drivers.add(moving_driver)
        record_offseason_event("move", build_offseason_seat_move_text(new_team, moving_driver, target_seat, "signs", replaced_driver=weakest_driver_name, old_team_name=old_team["name"]))

    normalize_rosters()
    place_displaced_full_time_drivers()

    # Run the development-pipeline correction before the generic empty-seat
    # filler so affiliated prospects are steered to their own organizations
    # before free agents/unaffiliated prospects are considered.
    enforce_prospect_affiliation_cup_destinations()

    for team_data in teams:
        if is_user_team_data(team_data):
            continue
        for seat in get_full_time_seats(team_data):
            if is_offseason_seat_locked(team_data, seat):
                continue
            owner_name = get_team_driver_owner_name(team_data)
            if owner_name and seat.get("driver") != owner_name and get_charter_count(team_data) <= 1:
                continue
            if seat.get("driver"):
                continue
            candidates = []
            full_time_names = get_full_time_driver_names()
            affiliated_development_free_agent_candidates = []
            for free_agent_name in list(dict.fromkeys(free_agents)):
                driver_data = driver_lookup.get(free_agent_name)
                if driver_data and free_agent_name not in reserved_drivers and free_agent_name not in full_time_names and not is_offseason_driver_locked(free_agent_name):
                    if not can_driver_sign_cup_seat(driver_data, allow_rare_under_21=True):
                        continue
                    linked_to_another_team = (
                        is_development_pipeline_driver(driver_data)
                        and normalize_prospect_team_name(driver_data).lower() != "none"
                        and not prospect_team_matches(driver_data, team_data)
                        and prospect_has_real_affiliated_team(driver_data)
                    )
                    if linked_to_another_team:
                        continue
                    score = driver_data.get("skill", 70)
                    if is_development_pipeline_driver(driver_data):
                        score += 12
                    if prospect_team_matches(driver_data, team_data):
                        score += 260
                    if free_agent_name in get_part_time_driver_names():
                        score += 18
                    if driver_data.get("manufacturer") == team_data.get("manufacturer"):
                        score += 5
                    candidate = {"type": "free_agent", "driver": driver_data, "score": score}
                    if is_development_pipeline_driver(driver_data) and prospect_team_matches(driver_data, team_data):
                        affiliated_development_free_agent_candidates.append(candidate)
                    candidates.append(candidate)
            affiliated_prospect_candidates = []
            for prospect in prospects:
                if is_offseason_driver_locked(prospect.get("name", "")):
                    continue
                if not can_driver_sign_cup_seat(prospect, allow_rare_under_21=True):
                    continue

                linked_to_another_team = (
                    normalize_prospect_team_name(prospect).lower() != "none"
                    and not prospect_team_matches(prospect, team_data)
                )
                if linked_to_another_team and prospect_has_real_affiliated_team(prospect):
                    # Empty Cup seats should be filled by the team's own pipeline,
                    # free agents, or unaffiliated prospects. Do not poach a named
                    # prospect from another active organization.
                    continue

                score = prospect.get("skill", 65) + 10
                score += get_prospect_team_fit_bonus(prospect, team_data)
                candidate = {"type": "prospect", "driver": prospect, "score": score}
                if prospect_team_matches(prospect, team_data):
                    affiliated_prospect_candidates.append(candidate)
                candidates.append(candidate)
            if affiliated_prospect_candidates:
                candidates = affiliated_prospect_candidates
            elif affiliated_development_free_agent_candidates:
                candidates = affiliated_development_free_agent_candidates
            if not candidates:
                continue
            candidates.sort(key=lambda c: c["score"], reverse=True)
            signing = candidates[0] if affiliated_prospect_candidates else random.choice(candidates[:min(2, len(candidates))])
            new_driver = signing["driver"]
            remove_driver_signing_event(new_driver["name"])
            remove_driver_from_part_time_seats(new_driver["name"])
            seat["driver"] = new_driver["name"]
            lock_offseason_move(team_data, seat, new_driver["name"])
            record_offseason_event("signing", build_offseason_seat_move_text(team_data, new_driver["name"], seat, "signs"))
            if signing["type"] == "prospect":
                if new_driver["name"] not in driver_lookup:
                    drivers.append(new_driver)
                    driver_lookup[new_driver["name"]] = new_driver
                prospects[:] = [p for p in prospects if p["name"] != new_driver["name"]]
            else:
                free_agents[:] = [name for name in free_agents if name != new_driver["name"]]
            ensure_driver_records(new_driver["name"])
            new_driver["contract_years"] = random.randint(2, 5)

    validate_unique_drivers()


#MAKES SURE GOOD DRIVERS GET SIGNED
# Also protects elite drivers who were pushed into an open/part-time seat.
def sign_elite_free_agents():
    global free_agents
    driver_lookup = {driver["name"]: driver for driver in drivers}
    full_time_names = get_full_time_driver_names()
    part_time_names = get_part_time_driver_names()

    # Treat elite/near-elite part-time drivers as market drivers too. This prevents stars from
    # getting stranded in open cars and then disappearing from the free-agent cleanup.
    for name in part_time_names:
        driver = driver_lookup.get(name)
        if driver and driver.get("skill", 70) >= 84 and name not in free_agents:
            free_agents.append(name)

    free_agents[:] = list(dict.fromkeys([
        name for name in free_agents
        if name in driver_lookup and name not in full_time_names and not is_protected_driver_owner(name)
    ]))

    free_agent_drivers = sorted(
        [driver_lookup[name] for name in free_agents if name in driver_lookup],
        key=lambda d: d.get("skill", 70),
        reverse=True
    )

    for free_agent in free_agent_drivers:
        if is_offseason_driver_locked(free_agent["name"]):
            continue
        if free_agent["name"] in get_full_time_driver_names():
            continue
        if not can_driver_sign_cup_seat(free_agent, allow_rare_under_21=True):
            continue
        if free_agent.get("skill", 70) < 84:
            continue

        possible_seats = []
        affiliated_possible_seats = []
        free_agent_team = normalize_prospect_team_name(free_agent) if 'normalize_prospect_team_name' in globals() else free_agent.get("team", "None")

        for team_data in teams:
            if is_user_team_data(team_data):
                continue
            affiliated_team = free_agent_team.lower() != "none" and free_agent_team.lower() == team_data.get("name", "").lower()
            linked_development_driver_elsewhere = (
                is_development_pipeline_driver(free_agent)
                and free_agent_team.lower() != "none"
                and not affiliated_team
                and prospect_has_real_affiliated_team(free_agent)
            )
            if linked_development_driver_elsewhere:
                continue
            for seat in get_full_time_seats(team_data):
                if is_offseason_seat_locked(team_data, seat):
                    continue
                current_driver_name = seat.get("driver")
                if is_offseason_driver_locked(current_driver_name):
                    continue
                if not current_driver_name:
                    option = {
                        "team": team_data,
                        "seat": seat,
                        "current_driver": None,
                        "score": 999 if affiliated_team else 125
                    }
                    if affiliated_team:
                        affiliated_possible_seats.append(option)
                    else:
                        possible_seats.append(option)
                    continue

                current_driver = driver_lookup.get(current_driver_name)
                if not current_driver or current_driver.get("is_player"):
                    continue
                if is_driver_owner_for_team(current_driver_name, team_data):
                    continue
                if not can_replace_current_driver(current_driver, free_agent, team_data, seat, reason="elite_free_agent"):
                    continue
                current_skill = current_driver.get("skill", 70)
                skill_gap = free_agent.get("skill", 70) - current_skill

                if affiliated_team:
                    # A team-linked elite prospect/free agent gets first crack at
                    # replacing that team's weakest/underperforming Cup driver.
                    if skill_gap < 1 and current_skill > 84:
                        continue
                    score = 220 + skill_gap * 4 + team_data.get("car_rating", 75) / 8
                    if standings.get(current_driver_name, 0) < 85:
                        score += 10
                    if current_skill <= 80:
                        score += 12
                    affiliated_possible_seats.append({
                        "team": team_data,
                        "seat": seat,
                        "current_driver": current_driver_name,
                        "score": score
                    })
                    continue

                current_is_weak = current_skill <= 80 or standings.get(current_driver_name, 0) < 85
                team_rating = team_data.get("car_rating", 75)
                free_agent_skill = free_agent.get("skill", 70)

                # Elite free agents should not sit out full seasons. Give true
                # stars a path into quality seats when they are a clear upgrade,
                # while still protecting driver-owners, the user team, and locked seats.
                required_gap = 1 if free_agent_skill >= 92 and team_rating >= 84 else 2 if free_agent_skill >= 90 else 4
                elite_quality_path = free_agent_skill >= 90 and team_rating >= 84 and skill_gap >= required_gap
                weak_seat_path = current_is_weak and skill_gap >= max(1, required_gap - 1)

                if free_agent_team.lower() != "none" and not (elite_quality_path or weak_seat_path):
                    continue

                if elite_quality_path or weak_seat_path:
                    score = skill_gap * 6 + team_rating / 3
                    if team_rating >= 88:
                        score += 18
                    elif team_rating >= 84:
                        score += 10
                    if free_agent.get("manufacturer") == team_data.get("manufacturer"):
                        score += 6
                    if free_agent_team.lower() != "none" and not affiliated_team:
                        score -= 20
                    if current_skill < 80:
                        score += 12
                    if standings.get(current_driver_name, 0) < 85:
                        score += 8
                    possible_seats.append({
                        "team": team_data,
                        "seat": seat,
                        "current_driver": current_driver_name,
                        "score": score
                    })

        # Last-resort quality-seat search for strong free agents. If a driver is
        # rated 84+ and still has no landing spot, let quality organizations
        # replace clearly weaker full-time drivers instead of leaving the strong
        # driver idle for a whole season.
        if not affiliated_possible_seats and not possible_seats and free_agent.get("skill", 70) >= 84:
            for team_data in teams:
                if is_user_team_data(team_data):
                    continue
                if (
                    is_development_pipeline_driver(free_agent)
                    and free_agent_team.lower() != "none"
                    and free_agent_team.lower() != team_data.get("name", "").lower()
                    and prospect_has_real_affiliated_team(free_agent)
                ):
                    continue
                team_rating = team_data.get("car_rating", 75)
                if team_rating < 80 and free_agent.get("skill", 70) < 88:
                    continue
                for seat in get_full_time_seats(team_data):
                    if is_offseason_seat_locked(team_data, seat):
                        continue
                    current_driver_name = seat.get("driver")
                    if not current_driver_name or is_offseason_driver_locked(current_driver_name):
                        continue
                    if is_driver_owner_for_team(current_driver_name, team_data):
                        continue
                    current_driver = driver_lookup.get(current_driver_name)
                    if not current_driver or current_driver.get("is_player"):
                        continue
                    if not can_replace_current_driver(current_driver, free_agent, team_data, seat, reason="elite_free_agent_last_resort"):
                        continue
                    current_skill = current_driver.get("skill", 70)
                    skill_gap = free_agent.get("skill", 70) - current_skill
                    required_gap = 1 if free_agent.get("skill", 70) >= 90 else 2 if free_agent.get("skill", 70) >= 87 else 3
                    underperforming = standings.get(current_driver_name, 0) < 90 or current_skill <= 80
                    if skill_gap < required_gap and not underperforming:
                        continue
                    if skill_gap < 1:
                        continue
                    score = team_rating * 1.4 + skill_gap * 12
                    if team_rating >= 88:
                        score += 30
                    elif team_rating >= 84:
                        score += 18
                    if free_agent.get("manufacturer") == team_data.get("manufacturer"):
                        score += 8
                    if underperforming:
                        score += 10
                    possible_seats.append({
                        "team": team_data,
                        "seat": seat,
                        "current_driver": current_driver_name,
                        "score": score
                    })

        if affiliated_possible_seats:
            affiliated_possible_seats.sort(key=lambda option: option["score"], reverse=True)
            chosen = affiliated_possible_seats[0]
        elif possible_seats:
            possible_seats.sort(key=lambda option: option["score"], reverse=True)
            chosen = possible_seats[0]
        else:
            continue
        team_data = chosen["team"]
        seat = chosen["seat"]
        replaced_driver = chosen["current_driver"]

        remove_driver_signing_event(free_agent["name"])
        remove_prospect_affiliation_event(free_agent["name"])
        remove_driver_from_part_time_seats(free_agent["name"])
        seat["driver"] = free_agent["name"]
        free_agent["contract_years"] = random.randint(2, 5)
        free_agents[:] = [name for name in free_agents if name != free_agent["name"]]

        lock_offseason_move(team_data, seat, free_agent["name"])

        if replaced_driver:
            mark_displaced_full_time_driver(replaced_driver, team_data.get("name", ""))
            record_offseason_event("signing", build_offseason_seat_move_text(team_data, free_agent["name"], seat, "signs", replaced_driver=replaced_driver))
        else:
            record_offseason_event("signing", build_offseason_seat_move_text(team_data, free_agent["name"], seat, "signs"))
        ensure_driver_records(free_agent["name"])

    normalize_rosters()



def enforce_prospect_affiliation_cup_destinations():
    """Final pipeline safety check for prospect-origin Cup signings.

    If a prospect or prospect-origin driver reaches a full-time Cup seat with a
    different team while their listed development organization still exists, try
    to move that driver back into the affiliated organization before the
    offseason recap is finalized. This catches edge cases from replacement-chain
    safety nets and keeps prospect pipelines believable.
    """
    driver_lookup = {driver.get("name"): driver for driver in drivers}

    for driver_name in list(get_full_time_driver_names()):
        driver_data = driver_lookup.get(driver_name)
        if not is_development_pipeline_driver(driver_data):
            continue
        affiliated_team = get_prospect_affiliated_team(driver_data)
        current_team, current_seat = find_team_and_seat(driver_name)
        if not affiliated_team or not current_team or current_team == affiliated_team:
            continue
        if (
            driver_data.get("loaned_from_team", "").lower() == affiliated_team.get("name", "").lower()
            and driver_data.get("loaned_to_team", "").lower() == current_team.get("name", "").lower()
            and current_team.get("manufacturer") == affiliated_team.get("manufacturer")
        ):
            continue
        if is_user_team_data(affiliated_team):
            continue
        if is_offseason_driver_locked(driver_name):
            # If the driver just signed elsewhere this offseason, unlock only for
            # this correction; the affiliated-team rule is stronger than the
            # generic movement lock.
            offseason_locked_drivers.discard(driver_name)

        candidate_seats = []
        for seat in get_full_time_seats(affiliated_team):
            # This is a final correction pass, so generic offseason seat locks do
            # not block a development-pipeline correction. Driver-owner and user
            # protections still apply below.
            current_affiliated_driver_name = seat.get("driver", "")
            if not current_affiliated_driver_name:
                candidate_seats.append({"seat": seat, "replaced": None, "score": 999})
                continue
            if current_affiliated_driver_name == driver_name:
                continue
            if is_driver_owner_for_team(current_affiliated_driver_name, affiliated_team):
                continue
            current_affiliated_driver = driver_lookup.get(current_affiliated_driver_name)
            if not current_affiliated_driver or current_affiliated_driver.get("is_player"):
                continue
            skill_gap = driver_data.get("skill", 70) - current_affiliated_driver.get("skill", 70)
            underperforming = standings.get(current_affiliated_driver_name, 0) < 90
            if skill_gap < -3 and not underperforming:
                continue
            if not can_replace_current_driver(current_affiliated_driver, driver_data, affiliated_team, seat, reason="prospect_affiliation_correction"):
                continue
            candidate_seats.append({
                "seat": seat,
                "replaced": current_affiliated_driver_name,
                "score": skill_gap * 10 + (20 if underperforming else 0) - current_affiliated_driver.get("skill", 70)
            })

        if not candidate_seats:
            # If the affiliated team has no realistic Cup path, do not let the
            # prospect-origin driver stay with an unrelated Cup team. Return him
            # to the development pool/free-agent path instead of creating an
            # unrealistic cross-pipeline signing.
            remove_driver_signing_event(driver_name)
            remove_prospect_affiliation_event(driver_name)
            if current_seat:
                current_seat["driver"] = ""
            move_driver_to_free_agent_or_prospect(driver_data, current_team.get("name", "") if current_team else "", reason="prospect_affiliation_blocked")
            continue

        candidate_seats.sort(key=lambda item: item["score"], reverse=True)
        chosen = candidate_seats[0]
        target_seat = chosen["seat"]
        replaced_driver = chosen["replaced"]

        remove_driver_signing_event(driver_name)
        remove_prospect_affiliation_event(driver_name)
        if current_seat:
            current_seat["driver"] = ""
        target_seat["driver"] = driver_name
        driver_data["contract_years"] = max(driver_data.get("contract_years", 1), random.randint(2, 4))

        if replaced_driver:
            move_driver_to_free_agent_or_prospect(replaced_driver, affiliated_team.get("name", ""), reason="prospect_affiliation_correction")
            remove_contract_extension_event(replaced_driver)
            record_offseason_event(
                "signing",
                build_offseason_seat_move_text(affiliated_team, driver_name, target_seat, "promotes prospect", replaced_driver=replaced_driver)
            )
        else:
            record_offseason_event("signing", build_offseason_seat_move_text(affiliated_team, driver_name, target_seat, "promotes prospect"))

        lock_offseason_move(affiliated_team, target_seat, driver_name)

    normalize_rosters()


def ensure_top_rated_drivers_are_full_time_cup_drivers(limit=25):
    """Final offseason talent-floor pass for active drivers and elite prospects.

    Earlier safety nets only ranked the active ``drivers`` list, so Cup-ready
    prospects such as Corey Heim/Corey Day/Brent Crews could stay in the
    development pool even while they were rated higher than much of the Cup
    field. This pass ranks active drivers and Cup-eligible prospects together,
    then forces the legal top-25-ish talent pool into full-time Cup seats when a
    clearly weaker, non-protected driver is occupying one.
    """
    global free_agents, prospects, drivers

    driver_lookup = {driver.get("name"): driver for driver in drivers if driver.get("name")}
    prospect_lookup = {prospect.get("name"): prospect for prospect in prospects if prospect.get("name")}

    # Build a unified talent pool: current Cup drivers/free agents plus legal
    # Cup-age prospects. Prospects under 18 and non-elite under-21 prospects are
    # still blocked by the normal age rules.
    talent_by_name = {}
    for driver in drivers:
        name = driver.get("name")
        if not name or driver.get("is_player") or is_protected_driver_owner(name):
            continue
        if not can_driver_sign_cup_seat(driver, allow_rare_under_21=False):
            continue
        talent_by_name[name] = driver

    for prospect in prospects:
        name = prospect.get("name")
        if not name or name in talent_by_name:
            continue
        if not can_driver_sign_cup_seat(prospect, allow_rare_under_21=False):
            continue
        talent_by_name[name] = prospect

    ranked_talent = sorted(
        talent_by_name.values(),
        key=lambda driver: (
            driver.get("skill", 70),
            driver.get("consistency", 70),
            -driver.get("age", 99)
        ),
        reverse=True
    )
    protected_top_names = {driver.get("name") for driver in ranked_talent[:limit] if driver.get("name")}

    def find_candidate_options(candidate, candidate_is_prospect):
        candidate_name = candidate.get("name")
        options = []
        affiliated_team = get_prospect_affiliated_team(candidate) if is_development_pipeline_driver(candidate) else None
        affiliated_name = affiliated_team.get("name") if affiliated_team else ""
        candidate_make = candidate.get("manufacturer", "")

        for team_data in teams:
            if is_user_team_data(team_data):
                continue

            team_name = team_data.get("name", "")
            team_make = team_data.get("manufacturer", "")

            # Development-pipeline drivers should prefer their own organization.
            # If that organization is blocked/full, same-manufacturer seats are
            # loan-style fallback options. Other teams remain a last-resort
            # safety net for truly top-25 talent so elite prospects do not sit out.
            team_fit = 0
            loan_move = False
            loaning_team = None
            if affiliated_team:
                if team_name.lower() == affiliated_name.lower():
                    team_fit += 240
                elif team_make == affiliated_team.get("manufacturer"):
                    team_fit += 115
                    loan_move = candidate_is_prospect
                    loaning_team = affiliated_team if candidate_is_prospect else None
                else:
                    team_fit -= 45
            elif candidate_make and candidate_make == team_make:
                team_fit += 25

            team_rating = team_data.get("car_rating", 75)
            for seat in get_full_time_seats(team_data):
                current_name = seat.get("driver", "")

                if not current_name:
                    score = 500 + team_fit + team_rating * 2
                    if is_chartered_seat(seat):
                        score += 30
                    options.append({
                        "team": team_data,
                        "seat": seat,
                        "replaced": None,
                        "score": score,
                        "loan_move": loan_move,
                        "loaning_team": loaning_team,
                    })
                    continue

                if current_name == candidate_name:
                    continue
                if current_name in protected_top_names:
                    continue
                if is_driver_owner_for_team(current_name, team_data):
                    continue

                current_driver = get_driver_data(current_name)
                if not current_driver or current_driver.get("is_player"):
                    continue

                skill_gap = candidate.get("skill", 70) - current_driver.get("skill", 70)
                if skill_gap < 0:
                    continue

                # Top-25 talent should not be blocked by generic silly-season
                # seat locks, but it still should not dump a young/rookie driver
                # unless the upgrade is substantial.
                if not can_replace_current_driver(current_driver, candidate, team_data, seat, reason="top_25_final_talent_floor"):
                    continue

                underperforming = standings.get(current_name, 0) < 100
                # Since current_name is already outside the protected top-25 set,
                # a legal top-25 candidate is a better long-term Cup option even
                # when the raw skill gap is only even/slight.
                clearly_weaker = True

                score = team_fit + team_rating * 2 + skill_gap * 22
                if is_chartered_seat(seat):
                    score += 30
                if current_driver.get("skill", 70) <= 80:
                    score += 20
                if underperforming:
                    score += 12
                if is_open_seat(seat) and seat.get("open_full_time"):
                    score -= 15
                score += random.randint(-3, 3)
                options.append({
                    "team": team_data,
                    "seat": seat,
                    "replaced": current_name,
                    "score": score,
                    "loan_move": loan_move,
                    "loaning_team": loaning_team,
                })

        options.sort(key=lambda item: item["score"], reverse=True)
        return options

    changed = False
    for candidate in ranked_talent[:limit]:
        candidate_name = candidate.get("name")
        if not candidate_name:
            continue
        if candidate_name in get_full_time_driver_names():
            if candidate_name in free_agents:
                free_agents.remove(candidate_name)
            continue
        if is_protected_driver_owner(candidate_name):
            continue
        if not can_driver_sign_cup_seat(candidate, allow_rare_under_21=False):
            continue

        candidate_is_prospect = candidate_name in prospect_lookup and candidate_name not in driver_lookup
        options = find_candidate_options(candidate, candidate_is_prospect)
        if not options:
            # Keep active high-rated drivers in free agency for normal menus, but
            # do not duplicate prospects into the free-agent list.
            if not candidate_is_prospect and candidate_name not in free_agents:
                free_agents.append(candidate_name)
            continue

        chosen = options[0]
        team_data = chosen["team"]
        seat = chosen["seat"]
        replaced_driver = chosen["replaced"]

        remove_driver_signing_event(candidate_name)
        remove_prospect_affiliation_event(candidate_name)
        remove_driver_from_part_time_seats(candidate_name)

        if candidate_is_prospect:
            mark_driver_as_cup_promoted(candidate, team_data, seat)
            remove_promoted_driver_from_prospects(candidate_name)
            drivers.append(candidate)
            driver_lookup[candidate_name] = candidate
        elif candidate_name not in driver_lookup:
            drivers.append(candidate)
            driver_lookup[candidate_name] = candidate

        if chosen.get("loan_move") and chosen.get("loaning_team"):
            candidate["loaned_from_team"] = chosen["loaning_team"].get("name", "")
            candidate["loaned_to_team"] = team_data.get("name", "")
        else:
            candidate.pop("loaned_from_team", None)
            candidate.pop("loaned_to_team", None)

        if candidate_name in free_agents:
            free_agents.remove(candidate_name)
        seat["driver"] = candidate_name
        candidate["contract_years"] = max(candidate.get("contract_years", 0), random.randint(2, 4))
        ensure_driver_records(candidate_name)

        if replaced_driver:
            move_driver_to_free_agent_or_prospect(replaced_driver, team_data.get("name", ""), reason="top_25_final_talent_floor")
            remove_contract_extension_event(replaced_driver)
            remove_driver_from_part_time_seats(replaced_driver)

        if chosen.get("loan_move") and chosen.get("loaning_team"):
            record_offseason_event(
                "signing",
                build_prospect_loan_text(chosen["loaning_team"], team_data, candidate_name, seat, replaced_driver=replaced_driver),
                driver=candidate_name,
                team=team_data.get("name"),
                number=str(seat.get("number")),
                event_type="top_25_final_talent_floor",
            )
        elif candidate_is_prospect:
            record_offseason_event(
                "signing",
                build_offseason_seat_move_text(team_data, candidate_name, seat, "promotes prospect", replaced_driver=replaced_driver),
                driver=candidate_name,
                team=team_data.get("name"),
                number=str(seat.get("number")),
                event_type="top_25_final_talent_floor",
            )
        else:
            record_offseason_event(
                "signing",
                build_offseason_seat_move_text(team_data, candidate_name, seat, "signs", replaced_driver=replaced_driver),
                driver=candidate_name,
                team=team_data.get("name"),
                number=str(seat.get("number")),
                event_type="top_25_final_talent_floor",
            )

        # Do not let old locks from earlier offseason phases strand the final
        # roster in an unrealistic state, but lock the completed move from this
        # point forward.
        offseason_locked_drivers.discard(candidate_name)
        lock_offseason_move(team_data, seat, candidate_name)
        changed = True

    if changed:
        normalize_rosters()





def run_final_offseason_roster_validation():
    """Single ordered roster safety pass after the main driver market.

    The old offseason flow ran several force-promote/sign/fill helpers multiple
    times after silly_season(), which meant late cleanup systems could fight each
    other and rewrite the roster. This helper keeps the needed safety nets, but
    runs each one once in a stable order.
    """
    promote_driver_owner_to_declared_team_seat()
    lock_declared_driver_owner_seats()
    lock_pending_announced_retirement_moves()
    normalize_rosters()
    place_displaced_full_time_drivers()
    place_displaced_full_time_drivers()
    sign_elite_free_agents()
    ensure_top_rated_drivers_are_full_time_cup_drivers()
    ensure_all_chartered_cars_have_drivers()
    ensure_part_time_open_cars_have_drivers()
    enforce_single_car_team_rating_caps()
    enforce_team_rating_parity_balance()
    refresh_prospect_team_affiliations()
    retire_old_unsigned_free_agents()
    normalize_rosters()


# MANUFACTURER / TEAM HISTORY OFFSEASON SYSTEM
#======================================================
AVAILABLE_NEW_MANUFACTURERS = [
    "Honda", "Nissan", "Subaru"
]
NEW_MANUFACTURER_TEAMS = [
    {"name": "Andretti Global", "manufacturer": "Honda", "car_rating": 75, "number": 27},
    {"name": "NISMO Racing", "manufacturer": "Nissan", "car_rating": 75, "number": 72},
    {"name": "Subaru Motorsports USA", "manufacturer": "Subaru", "car_rating": 75, "number": 90},
]
FACTORY_TEAM_MANUFACTURER_BY_NAME = {
    team["name"]: team["manufacturer"]
    for team in NEW_MANUFACTURER_TEAMS
}


def is_extra_manufacturer_factory_team(team_data):
    """Return True for factory-backed expansion teams tied to a specific make.

    Teams such as NISMO Racing, Andretti Global, and Subaru Motorsports USA
    represent the manufacturer itself. They should never randomly switch makes.
    If their manufacturer exits NASCAR, the team closes instead of becoming a
    partner team for another manufacturer.
    """
    return team_data.get("name") in FACTORY_TEAM_MANUFACTURER_BY_NAME


def get_factory_team_original_manufacturer(team_data):
    return FACTORY_TEAM_MANUFACTURER_BY_NAME.get(team_data.get("name"))


def close_factory_team_after_manufacturer_exit(team_data, departing_manufacturer):
    """Close a factory-backed team when its own manufacturer leaves NASCAR."""
    if not team_data or is_user_team_data(team_data):
        return None

    team_name = team_data.get("name", "Unknown Team")
    displaced_drivers = []
    for seat in team_data.get("seats", []):
        driver_name = seat.get("driver", "")
        if driver_name:
            displaced_drivers.append(driver_name)
            move_driver_to_free_agent_or_prospect(driver_name, team_name, reason="factory_team_closure")
        set_seat_status(seat, "inactive")
        seat["open_full_time"] = False
        seat["charter_market_open"] = False

    team_data["closed"] = True
    team_data["closed_reason"] = f"{departing_manufacturer} left NASCAR"

    note = f"{team_name} closes after {departing_manufacturer} leaves NASCAR."
    if displaced_drivers:
        note += f" {'; '.join(displaced_drivers)} become free agents."
    record_offseason_event("manufacturer", note)
    manufacturer_change_history.setdefault(current_year, []).append(note)
    charter_transfer_history.setdefault(current_year, []).append(note)
    return note

def get_known_manufacturers():
    return sorted({team_data.get("manufacturer", "Unknown") for team_data in teams if team_data.get("manufacturer")})


def record_team_history_from_completed_season(year):
    """Store team-level driver and results history after a completed season."""
    for entry in standings_history.get(year, []):
        team_name = entry.get("team", "Free Agent")
        if not team_name or team_name == "Free Agent":
            continue
        team_record = team_history.setdefault(team_name, {
            "drivers": {},
            "starts": 0,
            "wins": 0,
            "top5": 0,
            "top10": 0,
            "championships": 0,
        })
        team_record.setdefault("starts", 0)
        team_record.setdefault("wins", 0)
        team_record.setdefault("top5", 0)
        team_record.setdefault("top10", 0)
        team_record.setdefault("championships", 0)

        driver_name = entry.get("driver", "Unknown")
        driver_record = team_record["drivers"].setdefault(driver_name, {
            "numbers": set(),
            "years": set(),
            "starts": 0,
            "wins": 0,
            "top5": 0,
            "top10": 0,
            "championships": 0,
        })
        driver_record.setdefault("numbers", set())
        driver_record.setdefault("years", set())
        driver_record.setdefault("starts", 0)
        driver_record.setdefault("wins", 0)
        driver_record.setdefault("top5", 0)
        driver_record.setdefault("top10", 0)
        driver_record.setdefault("championships", 0)

        starts = entry.get("starts", 0)
        wins = entry.get("wins", 0)
        top5 = entry.get("top5", 0)
        top10 = entry.get("top10", 0)
        championships = 1 if entry.get("position") == 1 else 0

        driver_record["numbers"].add(str(entry.get("number", "?")))
        driver_record["years"].add(year)
        driver_record["starts"] += starts
        driver_record["wins"] += wins
        driver_record["top5"] += top5
        driver_record["top10"] += top10
        driver_record["championships"] += championships

        team_record["starts"] += starts
        team_record["wins"] += wins
        team_record["top5"] += top5
        team_record["top10"] += top10
        team_record["championships"] += championships


def build_team_history_record(team_name):
    """Return team history with driver-specific stats, rebuilding old saves if needed."""
    record = {
        "drivers": {},
        "starts": 0,
        "wins": 0,
        "top5": 0,
        "top10": 0,
        "championships": 0,
    }

    for year, entries in standings_history.items():
        for entry in entries:
            if entry.get("team") != team_name:
                continue
            driver_name = entry.get("driver", "Unknown")
            driver_record = record["drivers"].setdefault(driver_name, {
                "numbers": set(),
                "years": set(),
                "starts": 0,
                "wins": 0,
                "top5": 0,
                "top10": 0,
                "championships": 0,
            })
            starts = entry.get("starts", 0)
            wins = entry.get("wins", 0)
            top5 = entry.get("top5", 0)
            top10 = entry.get("top10", 0)
            championships = 1 if entry.get("position") == 1 else 0

            driver_record["numbers"].add(str(entry.get("number", "?")))
            driver_record["years"].add(year)
            driver_record["starts"] += starts
            driver_record["wins"] += wins
            driver_record["top5"] += top5
            driver_record["top10"] += top10
            driver_record["championships"] += championships

            record["starts"] += starts
            record["wins"] += wins
            record["top5"] += top5
            record["top10"] += top10
            record["championships"] += championships

    saved_record = team_history.get(team_name, {})
    if not record["drivers"] and saved_record:
        record = saved_record
        record.setdefault("drivers", {})
        record.setdefault("starts", 0)
        record.setdefault("wins", 0)
        record.setdefault("top5", 0)
        record.setdefault("top10", 0)
        record.setdefault("championships", 0)
        for driver_record in record.get("drivers", {}).values():
            driver_record.setdefault("numbers", set())
            driver_record.setdefault("years", set())
            driver_record.setdefault("starts", 0)
            driver_record.setdefault("wins", 0)
            driver_record.setdefault("top5", 0)
            driver_record.setdefault("top10", 0)
            driver_record.setdefault("championships", 0)

    return record


def get_team_merge_score(team_data):
    if is_user_team_data(team_data) or is_extra_manufacturer_factory_team(team_data):
        return -999
    full_time = get_full_time_seats(team_data)
    if not full_time:
        return -999
    avg_points = get_team_season_points(team_data) / max(1, len(full_time))
    return (82 - team_data.get("car_rating", 75)) + max(0, 120 - avg_points) / 4 + random.randint(-8, 8)

def make_merged_team_name(team_a, team_b):
    a = get_team_short_name(team_a)
    b = get_team_short_name(team_b)
    stronger_first = team_a if team_a.get("car_rating", 75) >= team_b.get("car_rating", 75) else team_b
    weaker_second = team_b if stronger_first is team_a else team_a
    first = get_team_short_name(stronger_first)
    second = get_team_short_name(weaker_second)
    if first == second:
        first = a
        second = b
    if first in ["Penske", "Hendrick", "Gibbs", "RFK", "23XI"] or stronger_first.get("car_rating", 75) >= weaker_second.get("car_rating", 75) + 8:
        return f"{first}-{second} Racing" if "Motorsports" not in second else f"{first}-{second}"
    return f"{first}-{second} Motorsports"

def maybe_merge_struggling_teams():
    if random.randint(1, 100) > 4:
        return False
    candidates = [team_data for team_data in teams if get_team_merge_score(team_data) > -999 and get_team_merge_score(team_data) >= 18]
    if len(candidates) < 2:
        return False
    candidates.sort(key=lambda team_data: get_team_merge_score(team_data), reverse=True)
    team_a, team_b = candidates[0], random.choice(candidates[1:min(6, len(candidates))])
    new_name = make_merged_team_name(team_a, team_b)
    old_names = (team_a.get("name", "Unknown"), team_b.get("name", "Unknown"))
    old_short_names = (get_team_short_name(team_a), get_team_short_name(team_b))
    stronger_team = team_a if team_a.get("car_rating", 75) >= team_b.get("car_rating", 75) else team_b
    weaker_team = team_b if stronger_team is team_a else team_a
    new_short_name = f"{get_team_short_name(stronger_team)}-{get_team_short_name(weaker_team)}"

    combined_seats = list(team_a.get("seats", [])) + list(team_b.get("seats", []))
    chartered = [seat for seat in combined_seats if is_chartered_seat(seat)]
    extras = [seat for seat in combined_seats if not is_chartered_seat(seat)]
    chartered.sort(key=lambda seat: (seat.get("prestige", 70), standings.get(seat.get("driver", ""), 0)), reverse=True)

    # Mergers are a special exception to the normal three-charter cap: the new
    # organization can preserve up to four inherited charters, matching the
    # merger design goal. If it later sells a charter, it loses that allowance.
    merge_charter_limit = min(MERGED_TEAM_CHARTER_LIMIT, MAX_TEAM_CARS)
    kept_charters = chartered[:merge_charter_limit]
    dropped_charters = chartered[merge_charter_limit:]
    kept_numbers = {str(seat.get("number")) for seat in kept_charters}

    kept_extras = []
    for seat in sorted(extras, key=lambda seat: 0 if is_open_seat(seat) else 1):
        if len(kept_charters) + len(kept_extras) >= MAX_TEAM_CARS:
            break
        if str(seat.get("number")) not in kept_numbers:
            kept_extras.append(seat)
            kept_numbers.add(str(seat.get("number")))

    kept_extra_ids = {id(seat) for seat in kept_extras}
    dropped_extras = [seat for seat in extras if id(seat) not in kept_extra_ids]
    for seat in dropped_charters + dropped_extras:
        driver_name = seat.get("driver", "")
        if driver_name and driver_name not in free_agents and not is_protected_driver_owner(driver_name):
            move_driver_to_free_agent_or_prospect(driver_name, team_b.get("name", ""), reason="team_merger")

    team_a["name"] = new_name
    team_a["short_name"] = new_short_name
    team_a["manufacturer"] = stronger_team.get("manufacturer")
    team_a["car_rating"] = max(55, min(92, int((team_a.get("car_rating", 75) + team_b.get("car_rating", 75)) / 2) + random.randint(-1, 3)))
    team_a["seats"] = kept_charters + kept_extras
    team_a["merged_from"] = list(old_names)
    team_a["merged_team_four_charter_grandfathered"] = get_charter_count(team_a) > DEFAULT_CHARTER_LIMIT
    team_a["lost_four_charter_exemption"] = False

    if team_b in teams:
        teams.remove(team_b)
    trim_team_to_four_cars(team_a)
    normalize_rosters()
    note = f"{old_names[0]} and {old_names[1]} merge to form {new_name}, keeping {get_charter_count(team_a)} charter{'s' if get_charter_count(team_a) != 1 else ''}."
    record_offseason_event("charter", note, event_type="team_merger", team=new_name, merged_from=list(old_names))
    charter_transfer_history.setdefault(current_year, []).append(note)
    return True



def choose_struggling_team_for_manufacturer_switch():
    candidates = []
    for team_data in teams:
        if is_user_team_data(team_data):
            continue
        if is_extra_manufacturer_factory_team(team_data):
            continue
        if not get_full_time_seats(team_data):
            continue
        if any(get_driver_data(seat.get("driver", "")) and get_driver_data(seat.get("driver", "")).get("is_player") for seat in get_full_time_seats(team_data)):
            continue
        avg_points = get_team_season_points(team_data) / max(1, len(get_full_time_seats(team_data)))
        score = (100 - team_data.get("car_rating", 75)) + max(0, 150 - avg_points) + random.randint(-20, 20)
        candidates.append({"team": team_data, "score": score})
    if not candidates:
        return None
    candidates.sort(key=lambda item: item["score"], reverse=True)
    return random.choice(candidates[:min(5, len(candidates))])["team"]


def maybe_switch_team_manufacturer():
    if random.randint(1, 100) > 18:
        return None
    team_data = choose_struggling_team_for_manufacturer_switch()
    if not team_data:
        return None
    old_manufacturer = team_data.get("manufacturer", "Unknown")
    choices = [m for m in get_known_manufacturers() if m != old_manufacturer and m not in manufacturers_left_nascar]
    # Give manufacturers that have joined in past years a path to add more teams.
    choices.extend([m for m in new_manufacturers_joined if m != old_manufacturer and m not in manufacturers_left_nascar])
    choices = list(dict.fromkeys(choices))
    if not choices:
        return None
    new_manufacturer = random.choice(choices)
    team_data["manufacturer"] = new_manufacturer
    # Small technical reset when switching brands.
    team_data["car_rating"] = max(68, min(99, team_data.get("car_rating", 75) + random.randint(-2, 3)))
    for seat in team_data.get("seats", []):
        driver = get_driver_data(seat.get("driver", ""))
        if driver:
            driver["manufacturer"] = new_manufacturer
    note = f"{team_data['name']} switches manufacturers from {old_manufacturer} to {new_manufacturer}."
    record_offseason_event("manufacturer", note)
    manufacturer_change_history.setdefault(current_year, []).append(note)
    charter_transfer_history.setdefault(current_year, []).append(note)
    return note


def get_new_manufacturer_team_template(manufacturer):
    matching = [dict(team) for team in NEW_MANUFACTURER_TEAMS if team.get("manufacturer") == manufacturer]
    if matching:
        return matching[0]
    return {"name": f"{manufacturer} Factory Team", "manufacturer": manufacturer, "car_rating": random.randint(76, 84), "number": random.randint(61, 99)}


def force_charter_sale_to_new_team(new_team):
    seller_team, seller_seat = get_charter_sale_candidate()
    if not seller_team or not seller_seat:
        return None
    sold_number = seller_seat.get("number", "?")
    replaced_driver = seller_seat.get("driver", "")
    keep_open_full_time = random.randint(1, 100) <= 45

    # Seller keeps the sold number as an open car, matching the existing charter-sale rule.
    seller_extra_seats = [seat for seat in seller_team.get("seats", []) if seat is not seller_seat and not is_chartered_seat(seat)]
    parked_note = ""
    if seller_extra_seats:
        seller_extra_seats.sort(key=lambda seat: 0 if is_open_seat(seat) else 1)
        old_extra = seller_extra_seats[0]
        parked_note = f" and parks its former #{old_extra.get('number')} extra entry"
        set_seat_status(old_extra, "inactive")
    if not keep_open_full_time:
        if replaced_driver:
            move_driver_to_free_agent_or_prospect(replaced_driver, seller_team.get("name", ""), reason="charter_sale")
        seller_seat["driver"] = ""
    seller_seat["prestige"] = max(45, seller_team.get("car_rating", 75) - OPEN_SEAT_CAR_RATING_PENALTY)
    seller_seat["open_full_time"] = keep_open_full_time
    seller_seat["charter_market_open"] = True
    set_seat_status(seller_seat, "open")

    new_team["seats"][0]["number"] = get_available_new_team_number(new_team["seats"][0].get("number"))
    set_seat_status(new_team["seats"][0], "chartered")
    teams.append(new_team)
    trim_all_teams_to_four_cars()
    normalize_rosters()
    note = (
        f"{new_team['manufacturer']} enters NASCAR with {new_team['name']}, purchasing a charter from {seller_team['name']}; "
        f"{seller_team['name']} keeps #{sold_number} as a {'full-time' if seller_seat.get('open_full_time') else 'part-time'} open car{parked_note}."
    )
    if replaced_driver and not keep_open_full_time:
        note += f" {replaced_driver} becomes a free agent."
    elif replaced_driver and keep_open_full_time:
        note += f" {replaced_driver} remains in the #{sold_number} as a full-time open entry."
    record_offseason_event("manufacturer", note)
    manufacturer_change_history.setdefault(current_year, []).append(note)
    return note


def maybe_new_manufacturer_enters():
    # Rare event: a new manufacturer arrives with one existing partner and one new chartered team.
    if random.randint(1, 100) > 5:
        return None
    current_makes = set(get_known_manufacturers()) | set(new_manufacturers_joined) | set(manufacturers_left_nascar)
    possible = [m for m in AVAILABLE_NEW_MANUFACTURERS if m not in current_makes]
    if not possible:
        return None
    manufacturer = random.choice(possible)
    existing_team = choose_struggling_team_for_manufacturer_switch()
    if existing_team:
        old_make = existing_team.get("manufacturer", "Unknown")
        existing_team["manufacturer"] = manufacturer
        for seat in existing_team.get("seats", []):
            driver = get_driver_data(seat.get("driver", ""))
            if driver:
                driver["manufacturer"] = manufacturer
        record_offseason_event("manufacturer", f"{manufacturer} joins NASCAR with {existing_team['name']} switching from {old_make}.")
    template = get_new_manufacturer_team_template(manufacturer)
    new_team = {
        "name": template["name"],
        "short_name": TEAM_SHORT_NAMES.get(template["name"], template["name"].replace(" Racing", "").replace(" Motorsports", "")),
        "manufacturer": manufacturer,
        "car_rating": template.get("car_rating", 80),
        "seats": [{
            "number": template.get("number", random.randint(61, 99)),
            "driver": "",
            "prestige": max(45, template.get("car_rating", 80) - 5),
            "charter": False,
            "chartered": False,
            "entry_status": "inactive",
        }]
    }
    if any(team_data.get("name") == new_team["name"] for team_data in teams):
        new_team["name"] = f"{manufacturer} Factory Team"
    new_manufacturers_joined.append(manufacturer)
    return force_charter_sale_to_new_team(new_team)



def get_active_manufacturer_counts():
    counts = {}
    for team_data in teams:
        manufacturer = team_data.get("manufacturer", "Unknown")
        if not manufacturer or manufacturer == "Unknown":
            continue
        if get_race_eligible_seats(team_data):
            counts[manufacturer] = counts.get(manufacturer, 0) + 1
    return counts


def choose_replacement_manufacturer_for_departing_team(team_data, departing_manufacturer):
    if is_extra_manufacturer_factory_team(team_data):
        return None
    choices = [m for m in get_known_manufacturers() if m != departing_manufacturer]
    choices = [m for m in choices if m not in manufacturers_left_nascar]
    if not choices:
        return None

    # Struggling teams are more likely to move to smaller brands, while strong
    # teams usually land with established manufacturers.
    if team_data.get("car_rating", 75) >= 88:
        weights = []
        counts = get_active_manufacturer_counts()
        for manufacturer in choices:
            weights.append(max(1, counts.get(manufacturer, 1) + 1))
        return random.choices(choices, weights=weights, k=1)[0]
    return random.choice(choices)


def maybe_manufacturer_leaves_nascar():
    """Rarely remove a manufacturer and reassign all of its active teams.

    This can only happen if at least four manufacturers are active, so the Cup
    Series never falls below three competing manufacturers.
    """
    if random.randint(1, 100) > 4:
        return None

    counts = get_active_manufacturer_counts()
    active_manufacturers = [manufacturer for manufacturer, count in counts.items() if count > 0]
    if len(active_manufacturers) <= 3:
        return None

    protected = []
    candidates = [manufacturer for manufacturer in active_manufacturers if manufacturer not in protected]
    if not candidates:
        return None

    # Smaller manufacturers are more likely to pull out, but any make can leave.
    weights = []
    for manufacturer in candidates:
        count = counts.get(manufacturer, 1)
        weights.append(max(1, 8 - count))
    departing_manufacturer = random.choices(candidates, weights=weights, k=1)[0]

    affected_teams = [team_data for team_data in teams if team_data.get("manufacturer") == departing_manufacturer]
    if not affected_teams:
        return None

    def team_has_active_program(team_data):
        # Inactive-only organizations may still exist in the team list, but they
        # should not clutter the offseason manufacturer-news recap.
        return any(not is_inactive_seat(seat) for seat in team_data.get("seats", []))

    manufacturers_left_nascar.append(departing_manufacturer)

    headline = f"{departing_manufacturer} leaves NASCAR after {current_year}"
    record_offseason_event("manufacturer", headline)
    manufacturer_change_history.setdefault(current_year, []).append(headline)

    notes = []
    for team_data in affected_teams:
        if is_extra_manufacturer_factory_team(team_data):
            closure_note = close_factory_team_after_manufacturer_exit(team_data, departing_manufacturer)
            if closure_note:
                notes.append(closure_note)
            continue

        old_manufacturer = team_data.get("manufacturer", departing_manufacturer)
        new_manufacturer = choose_replacement_manufacturer_for_departing_team(team_data, departing_manufacturer)
        if not new_manufacturer:
            continue

        team_data["manufacturer"] = new_manufacturer
        team_data["car_rating"] = max(68, min(99, team_data.get("car_rating", 75) + random.randint(-3, 4)))
        for seat in team_data.get("seats", []):
            driver = get_driver_data(seat.get("driver", ""))
            if driver:
                driver["manufacturer"] = new_manufacturer

        # Keep the actual manufacturer reassignment for every affected team, but
        # only include teams with an active Cup/open program in the news.
        if not team_has_active_program(team_data):
            continue

        note = f"{team_data['name']} switches from {old_manufacturer} to {new_manufacturer}"
        notes.append(note)
        record_offseason_event("manufacturer", note)
        manufacturer_change_history.setdefault(current_year, []).append(note)

    if not notes:
        return headline

    return headline + "; " + "; ".join(notes)



def maybe_introduce_new_car_generation():
    global current_car_generation, current_car_generation_start_year
    # Only allow a new generation after the current generation has been used
    # for at least 10 seasons. Once eligible, there is a small yearly chance.
    next_season = current_year + 1
    years_on_current_generation = next_season - current_car_generation_start_year
    if years_on_current_generation < 10:
        return False

    if random.randint(1, 100) <= 10:
        current_car_generation += 1
        current_car_generation_start_year = next_season
        new_car_generation_years.append(next_season)

        car_type_roll = random.randint(1, 6)
        note = f"NASCAR announces the new Gen-{current_car_generation} Cup car for {next_season}. "

        if car_type_roll == 1:
            note += f"The new Gen-{current_car_generation} car's hybrid engine brings increased horsepower and a major technology reset for teams. "
        elif car_type_roll == 2:
            body_style_roll = random.randint(1, 2)
            note += f"The new Gen-{current_car_generation} car features a radical new body design"
            if body_style_roll == 1:
                note += ", which harkens back to NASCAR's glory days. "
            else:
                note += " built to more closely resemble modern consumer cars. "
        elif car_type_roll == 3:
            note += f"The new Gen-{current_car_generation} car features cutting-edge safety improvements. "
        elif car_type_roll == 4:
            note += f"The new Gen-{current_car_generation} car is designed to reduce the effects of dirty air for cars in traffic. "
        elif car_type_roll == 5:
            note += f"The new Gen-{current_car_generation} car is designed to cut costs for teams. "
        else:
            note += f"The new Gen-{current_car_generation} car is designed to allow teams more freedom in building their fleet. "
        record_offseason_event("competition", note)
        return True
    return False

def maybe_generate_photo_finish(session):
    results = session.get("race_results", [])
    if len(results) < 2:
        session["photo_finish_note"] = ""
        return
    track_type = session.get("track", {}).get("type", "intermediate")
    base_chance = 12 if track_type == "superspeedway" else 2 if track_type in ["short_track", "intermediate"] else 1
    margin_proxy = abs(results[0].get("performance", 0) - results[1].get("performance", 0))
    if margin_proxy < 3:
        base_chance += 2
    elif margin_proxy < 8:
        base_chance += 1
    if random.randint(1, 100) <= base_chance:
        margin = random.choice([0.026, 0.024, 0.022, 0.019, 0.018, 0.017, 0.016, 0.015, 0.014, 0.013, 0.012, 0.011, 0.010, 0.009, 0.008, 0.007, 0.006, 0.026, 0.024, 0.022, 0.019, 0.018, 0.017, 0.016, 0.015, 0.014, 0.013, 0.012, 0.011, 0.010, 0.009, 0.008, 0.007, 0.006, 0.005, 0.004, 0.003, 0.002, 0.001])
        session["photo_finish_margin"] = margin
        session["photo_finish_note"] = f"Photo finish! {results[0]['driver']} beat {results[1]['driver']} to the line by {margin:.3f} seconds."
        record_photo_finish_for_session(session, margin)
    else:
        session["photo_finish_margin"] = None
        session["photo_finish_note"] = ""


def ensure_driver_available_for_scripted_cup_move(driver_name, manufacturer="Chevrolet"):
    """Make a scripted incoming driver available in the main Cup driver pool."""
    if not driver_name:
        return None
    driver_data = get_driver_data(driver_name)
    if driver_data:
        if driver_name in free_agents:
            free_agents.remove(driver_name)
        return driver_data

    for prospect in list(prospects):
        if prospect.get("name") == driver_name:
            prospects.remove(prospect)
            mark_driver_as_cup_promoted(prospect)
            prospect["contract_years"] = max(1, prospect.get("contract_years", 1))
            drivers.append(prospect)
            if driver_name in free_agents:
                free_agents.remove(driver_name)
            ensure_driver_records(driver_name)
            return prospect

    # Fallback for scripted names that are missing from both drivers[] and prospects[].
    new_driver = {
        "name": driver_name,
        "age": 23,
        "skill": 75,
        "consistency": 72,
        "aggression": 70,
        "intermediate": 74,
        "short_track": 74,
        "superspeedway": 72,
        "road_course": 72,
        "manufacturer": manufacturer,
        "contract_years": 1,
    }
    mark_driver_as_cup_promoted(new_driver)
    drivers.append(new_driver)
    if driver_name in free_agents:
        free_agents.remove(driver_name)
    ensure_driver_records(driver_name)
    return new_driver



def apply_scripted_charter_source_sale(move, buying_team_data, buying_seat):
    """Move a scripted charter from a seller to the buyer and keep seller open/PT.

    Used for fixed historical/story moves where the buyer must receive a
    specific charter source rather than simply flipping its open car to chartered.
    The selling team keeps the same car number as a normal part-time open entry,
    so it can continue entering races and signing part-time drivers in future
    seasons.
    """
    source_team_name = move.get("charter_source_team")
    source_number = str(move.get("charter_source_number", ""))
    if not source_team_name or not source_number:
        return None

    source_team = get_team_by_name(source_team_name)
    if not source_team or source_team.get("closed"):
        return None

    source_seat = next(
        (seat for seat in source_team.get("seats", []) if str(seat.get("number")) == source_number),
        None
    )
    if not source_seat:
        source_seat = {
            "number": int(source_number) if source_number.isdigit() else source_number,
            "driver": "",
            "prestige": max(45, min(75, source_team.get("car_rating", 65))),
        }
        source_team.setdefault("seats", []).append(source_seat)

    seller_was_chartered = is_chartered_seat(source_seat)
    seller_driver = source_seat.get("driver", "")

    # Buyer receives the charter and is no longer a part-time/open entry.
    set_seat_status(buying_seat, "chartered")
    buying_seat.pop("planned_part_time_open", None)
    buying_seat.pop("single_car_open_team", None)
    buying_seat.pop("charter_market_open", None)
    buying_seat["open_full_time"] = False

    # Seller remains alive as a regular part-time open team with the same car.
    set_seat_status(source_seat, "open")
    source_seat["open_full_time"] = False
    source_seat["planned_part_time_open"] = True
    source_seat["single_car_open_team"] = True
    source_seat["charter_market_open"] = True
    if seller_driver:
        source_seat["driver"] = seller_driver

    return {
        "source_team": source_team,
        "source_seat": source_seat,
        "seller_was_chartered": seller_was_chartered,
        "seller_driver": seller_driver,
    }

def apply_scripted_2026_to_2027_moves():
    """Force the two real-world style post-2026 development promotions.

    These moves happen only during the offseason after the 2026 season and before
    the 2027 season starts. They run before normal silly-season movement and lock
    the affected seats so the random offseason systems cannot immediately undo
    them.
    """
    if current_year != 2026:
        return []

    scripted_moves = [
        {
            "team": "23XI Racing",
            "number": "35",
            "driver": "Corey Heim",
            "default_replaced": "Riley Herbst",
            "manufacturer": "Toyota",
            "years": 5,
        },
        {
            "team": "Wood Brothers Racing",
            "number": "21",
            "driver": "Jesse Love",
            "default_replaced": "Josh Berry",
            "manufacturer": "Ford",
            "years": 5,
        },
        {
            "team": "Legacy Motor Club",
            "number": "84",
            "driver": "Riley Herbst",
            "default_replaced": "Jimmie Johnson",
            "manufacturer": "Toyota",
            "years": 2,
            "charter_purchase": True,
            "charter_source_team": "Rick Ware Racing",
            "charter_source_number": "51",
        },
        {
            "team": "Richard Childress Racing",
            "number": "33",
            "driver": "Noah Gragson",
            "default_replaced": "Austin Hill",
            "manufacturer": "Chevrolet",
            "years": 4,
        },
    ]

    completed = []
    for move in scripted_moves:
        team_data = get_team_by_name(move["team"])
        if not team_data or team_data.get("closed"):
            continue
        target_seat = next(
            (seat for seat in team_data.get("seats", []) if str(seat.get("number")) == str(move["number"])),
            None
        )
        if not target_seat:
            # The charter market can occasionally move or remove the target seat
            # before this scripted pass runs. These two post-2026 moves are meant
            # to be authoritative, so recreate the intended chartered car instead
            # of silently skipping the scripted signing.
            target_seat = {
                "number": int(move["number"]) if str(move["number"]).isdigit() else move["number"],
                "driver": move.get("default_replaced", ""),
                "prestige": max(75, min(96, team_data.get("car_rating", 85) - 4)),
                "charter": True,
                "chartered": True,
                "entry_status": "chartered",
            }
            team_data.setdefault("seats", []).append(target_seat)

        seat_was_chartered = is_chartered_seat(target_seat)

        incoming_name = move["driver"]
        incoming_driver = ensure_driver_available_for_scripted_cup_move(incoming_name, move.get("manufacturer", team_data.get("manufacturer", "Chevrolet")))
        if not incoming_driver:
            continue

        replaced_driver = target_seat.get("driver") or move.get("default_replaced")
        if replaced_driver == incoming_name:
            incoming_driver["contract_years"] = max(move.get("years", 3), incoming_driver.get("contract_years", 1))
            lock_offseason_move(team_data, target_seat, incoming_name)
            completed.append(incoming_name)
            continue

        if is_driver_announced_final_season(replaced_driver):
            # Do not let a normal scripted move contradict a just-announced
            # farewell season. The dedicated announced-successor path handles
            # this seat after the final season is complete.
            continue

        remove_driver_signing_event(incoming_name)
        remove_prospect_affiliation_event(incoming_name)
        remove_contract_extension_event(incoming_name)
        remove_driver_from_part_time_seats(incoming_name)
        remove_driver_from_all_teams(incoming_name)

        if replaced_driver:
            remove_contract_extension_event(replaced_driver)
            mark_displaced_full_time_driver(replaced_driver, team_data.get("name", ""))

        target_seat["driver"] = incoming_name
        scripted_source_sale = None
        if move.get("charter_purchase") and not seat_was_chartered:
            scripted_source_sale = apply_scripted_charter_source_sale(move, team_data, target_seat)
            if scripted_source_sale:
                source_team = scripted_source_sale.get("source_team")
                source_seat = scripted_source_sale.get("source_seat")
                record_offseason_event(
                    "charter",
                    f"{team_data.get('name')} buys a charter from {source_team.get('name')} for the #{target_seat.get('number')} car; {source_team.get('name')} keeps the #{source_seat.get('number')} as a part-time open car.",
                    team=team_data.get("name"),
                    number=str(target_seat.get("number")),
                    seller=source_team.get("name"),
                    seller_number=str(source_seat.get("number")),
                    event_type="scripted_charter_purchase",
                )
            else:
                set_seat_status(target_seat, "chartered")
                record_offseason_event(
                    "charter",
                    f"{team_data.get('name')} buys a charter for the #{target_seat.get('number')} car.",
                    team=team_data.get("name"),
                    number=str(target_seat.get("number")),
                    event_type="scripted_charter_purchase",
                )
        else:
            set_seat_status(target_seat, "chartered")
            target_seat.pop("planned_part_time_open", None)
            target_seat.pop("single_car_open_team", None)
            target_seat.pop("charter_market_open", None)
            target_seat["open_full_time"] = False
        incoming_driver["manufacturer"] = team_data.get("manufacturer", incoming_driver.get("manufacturer", move.get("manufacturer", "Chevrolet")))
        mark_driver_as_cup_promoted(incoming_driver, team_data, target_seat)
        remove_promoted_driver_from_prospects(incoming_name)
        incoming_driver["contract_years"] = move.get("years", 3)
        if incoming_name in free_agents:
            free_agents.remove(incoming_name)
        ensure_driver_records(incoming_name)
        lock_offseason_move(team_data, target_seat, incoming_name)

        record_offseason_event(
            "signing",
            build_offseason_seat_move_text(team_data, incoming_name, target_seat, "signs", replaced_driver=replaced_driver),
            driver=incoming_name,
            team=team_data.get("name"),
            number=str(target_seat.get("number")),
            event_type="scripted_2026_to_2027_move",
        )
        completed.append(incoming_name)

    return completed


def force_scripted_driver_into_cup_seat(team_name, number, driver_name, replaced_driver=None, manufacturer=None, years=2, event_type="scripted_move"):
    """Authoritative helper for scripted and locked future seat changes."""
    team_data = get_team_by_name(team_name)
    if not team_data or team_data.get("closed"):
        return False

    seat = next((s for s in team_data.get("seats", []) if str(s.get("number")) == str(number)), None)
    if not seat:
        seat = {
            "number": int(number) if str(number).isdigit() else number,
            "driver": replaced_driver or "",
            "prestige": max(70, min(96, team_data.get("car_rating", 80))),
            "charter": True,
            "chartered": True,
            "entry_status": "chartered",
        }
        team_data.setdefault("seats", []).append(seat)

    incoming_driver = ensure_driver_available_for_scripted_cup_move(driver_name, manufacturer or team_data.get("manufacturer", "Chevrolet"))
    if not incoming_driver:
        return False

    actual_replaced = seat.get("driver") or replaced_driver
    if event_type != "announced_successor_move" and is_driver_announced_final_season(actual_replaced):
        return False
    remove_driver_signing_event(driver_name)
    remove_prospect_affiliation_event(driver_name)
    remove_contract_extension_event(driver_name)
    remove_driver_from_part_time_seats(driver_name)
    remove_driver_from_all_teams(driver_name)

    if actual_replaced and actual_replaced != driver_name:
        remove_contract_extension_event(actual_replaced)
        # If the replaced driver was already retired by the same scripted path,
        # do not re-add him to free agency. Otherwise route him normally.
        if get_driver_data(actual_replaced):
            move_driver_to_free_agent_or_prospect(actual_replaced, team_data.get("name", ""), reason="replaced")

    seat["driver"] = driver_name
    set_seat_status(seat, "chartered")
    incoming_driver["manufacturer"] = team_data.get("manufacturer", incoming_driver.get("manufacturer", manufacturer or "Chevrolet"))
    mark_driver_as_cup_promoted(incoming_driver, team_data, seat)
    remove_promoted_driver_from_prospects(driver_name)
    incoming_driver["contract_years"] = years
    if driver_name in free_agents:
        free_agents.remove(driver_name)
    ensure_driver_records(driver_name)
    lock_offseason_move(team_data, seat, driver_name, actual_replaced)
    record_offseason_event(
        "signing",
        build_offseason_seat_move_text(team_data, driver_name, seat, "signs", replaced_driver=actual_replaced if actual_replaced != driver_name else None),
        driver=driver_name,
        team=team_data.get("name"),
        number=str(seat.get("number")),
        event_type=event_type,
    )
    return True


def retire_driver_for_scripted_move(driver_name, reason="Retired"):
    """Retire a driver cleanly without allowing random offseason code to re-sign them."""
    driver = get_driver_data(driver_name)
    if not driver:
        return False
    remove_contract_extension_event(driver_name)
    remove_driver_signing_event(driver_name)
    remove_driver_from_all_teams(driver_name)
    if driver in drivers:
        drivers.remove(driver)
    add_retired_driver_record(driver, reason)
    standings.pop(driver_name, None)
    season_stats.pop(driver_name, None)
    career_stats.pop(driver_name, None)
    if driver_name in free_agents:
        free_agents.remove(driver_name)
    return True


def apply_scripted_2027_to_2028_moves():
    """Denny Hamlin retires after 2027 and Brent Crews takes the JGR #11."""
    if current_year != 2027:
        return []
    completed = []
    if retire_driver_for_scripted_move("Denny Hamlin", "Retired after 2027"):
        record_offseason_event("retirement", "Denny Hamlin has retired.", driver="Denny Hamlin", event_type="scripted_2027_retirement")
        completed.append("Denny Hamlin retired")
    if force_scripted_driver_into_cup_seat(
        "Joe Gibbs Racing", "11", "Brent Crews", replaced_driver="Denny Hamlin", manufacturer="Toyota", years=3,
        event_type="scripted_2027_to_2028_move"
    ):
        completed.append("Brent Crews to JGR #11")
    return completed


def is_driver_already_in_pending_retirement(driver_name):
    return any(move.get("driver") == driver_name for move in pending_announced_retirement_moves)


def choose_successor_prospect_for_team(team_data, retiring_driver_name):
    """Pick a plausible prospect to be announced as a future replacement."""
    if not team_data:
        return None
    candidates = []
    for prospect in prospects:
        if prospect.get("age", 0) < 18:
            continue
        if prospect.get("name") == retiring_driver_name:
            continue
        if not can_driver_sign_cup_seat(prospect, allow_rare_under_21=True):
            continue
        score = prospect.get("skill", 65)
        if prospect_team_matches(prospect, team_data):
            score += 18
        elif prospect.get("manufacturer") == team_data.get("manufacturer"):
            score += 6
        else:
            score -= 8
        if prospect.get("skill", 65) >= 82:
            score += 8
        score += random.randint(-4, 4)
        candidates.append((score, prospect))
    if not candidates:
        return None
    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1]


def maybe_announce_future_retirement_and_successor():
    """Occasionally let older drivers announce a final season one year early.

    The announced driver is locked into their current seat for the coming season,
    and the selected prospect is stored in pending_announced_retirement_moves so
    that the replacement actually happens in the next offseason.
    """
    if random.randint(1, 100) > 18:
        return None

    candidates = []
    for driver in drivers:
        if driver.get("is_player"):
            continue
        name = driver.get("name")
        if not name or name == "Denny Hamlin" or is_driver_already_in_pending_retirement(name):
            continue
        if driver.get("age", 0) < 39:
            continue
        team_data, seat = find_team_and_seat(name)
        if not team_data or not seat or not is_full_time_seat(seat):
            continue
        if is_protected_driver_owner(name) and driver.get("age", 0) < 43:
            continue
        chance_score = driver.get("age", 0) + career_stats.get(name, {}).get("wins", 0) // 8
        candidates.append((chance_score, driver, team_data, seat))

    if not candidates:
        return None
    candidates.sort(key=lambda item: item[0], reverse=True)
    _, driver, team_data, seat = random.choice(candidates[:min(5, len(candidates))])
    successor = choose_successor_prospect_for_team(team_data, driver.get("name"))
    if not successor:
        return None

    final_season = current_year + 1
    replacement_season = current_year + 2
    driver["contract_years"] = max(driver.get("contract_years", 1), 1)
    driver["announced_final_season"] = final_season
    driver["announced_successor"] = successor.get("name")
    lock_offseason_move(team_data, seat, driver.get("name"), successor.get("name"))
    pending_announced_retirement_moves.append({
        "driver": driver.get("name"),
        "team": team_data.get("name"),
        "number": str(seat.get("number")),
        "successor": successor.get("name"),
        "retire_after_year": final_season,
        "replacement_year": replacement_season,
    })
    record_offseason_event(
        "retirement",
        f"{driver.get('name')} announces {final_season} will be his final season, {team_data.get('name')} announces {successor.get('name')} will drive the #{seat.get('number')} car in {replacement_season}.",
        driver=driver.get("name"),
        team=team_data.get("name"),
        number=str(seat.get("number")),
        successor=successor.get("name"),
        event_type="future_retirement_announcement",
    )
    return pending_announced_retirement_moves[-1]


def apply_pending_announced_retirement_moves():
    """Execute previously announced final-season retirement/successor moves."""
    if not pending_announced_retirement_moves:
        return []
    completed = []
    for move in list(pending_announced_retirement_moves):
        if move.get("retire_after_year") != current_year:
            continue
        driver_name = move.get("driver")
        successor_name = move.get("successor")
        team_name = move.get("team")
        number = move.get("number")
        if retire_driver_for_scripted_move(driver_name, "Retired after announced final season"):
            record_offseason_event("retirement", f"{driver_name} has retired after his announced final season.", driver=driver_name, event_type="announced_retirement_executed")
        if force_scripted_driver_into_cup_seat(
            team_name, number, successor_name, replaced_driver=driver_name,
            manufacturer=(get_team_by_name(team_name) or {}).get("manufacturer", "Chevrolet"), years=3,
            event_type="announced_successor_move"
        ):
            completed.append(f"{successor_name} to {team_name} #{number}")
        retired_driver_data = get_driver_data(driver_name)
        if retired_driver_data:
            retired_driver_data.pop("announced_final_season", None)
            retired_driver_data.pop("announced_successor", None)
        pending_announced_retirement_moves.remove(move)
    return completed

def offseason():
    global drivers
    global teams
    global current_offseason_events
    global is_offseason_running
    current_offseason_events = []
    is_offseason_running = True
    release_temporary_injury_substitutes_to_free_agents()
    reset_offseason_move_locks()
    promote_driver_owner_to_declared_team_seat()
    lock_declared_driver_owner_seats()
    print("\n=== OFFSEASON ===")
    print_season_recap(current_year)

    new_generation = maybe_introduce_new_car_generation()
    team_rating_variance = 7 if new_generation else 3
    for team_data in teams:
        apply_offseason_team_rating_change(team_data, team_rating_variance)

    enforce_single_car_team_rating_caps()
    enforce_team_rating_parity_balance()
		#DRIVER AGE-UP AND DEVELOPMENT
    for driver in drivers:
        driver["age"] += 1
        driver["contract_years"] = driver.get("contract_years", 1) - 1
        driver["skill"] += get_age_skill_change(driver)
        driver["skill"] = max(60, min(99, driver["skill"]))
        for category in ["intermediate", "short_track", "superspeedway", "road_course"]:
            driver[category] = max(60, min(120, driver.get(category, driver["skill"]) + get_age_category_change(driver)))
		#PROSPECT DEVELOPMENT
    for prospect in prospects:
        prospect["age"] += 1
        prospect["skill"] += random.randint(-3, 5) if prospect["age"] <= 23 else random.randint(-2, 2)
        prospect["skill"] = max(60, min(99, prospect["skill"]))
        for category in ["intermediate", "short_track", "superspeedway", "road_course"]:
            prospect[category] = max(60, min(120, prospect.get(category, prospect["skill"]) + random.randint(-1, 2)))

    graduate_prospects_to_free_agents_age_25()
    retire_unsigned_prospects_age_30()
    refresh_prospect_team_affiliations()
    maybe_top_prospects_switch_team_associations()
    maybe_driver_buys_team_stake()
    apply_pending_announced_retirement_moves()
    maybe_announce_future_retirement_and_successor()
    lock_pending_announced_retirement_moves()

    champion = max(standings, key=standings.get) if standings else "No Champion"
    if champion in career_stats:
        career_stats[champion]["championships"] += 1
    # Championship is shown in the season recap above.

    retired_drivers = []
    expired_contracts = []
    for driver in list(drivers):
        if driver.get("is_player"):
            continue
        current_team, current_seat = find_team_and_seat(driver["name"])
        is_current_driver_owner = bool(current_team and is_driver_owner_for_team(driver["name"], current_team))
        has_announced_final_season = is_driver_already_in_pending_retirement(driver["name"])
        if has_announced_final_season:
            driver["contract_years"] = max(driver.get("contract_years", 1), 1)
        retirement_chance = 0 if has_announced_final_season else get_retirement_chance(driver)
        if random.randint(1, 100) <= retirement_chance:
            retired_drivers.append(driver)
        elif is_current_driver_owner:
            # Driver-owners are locked into their seats until they retire.
            # Retirement is their only offseason move/transfer.
            driver["contract_years"] = max(3, driver.get("contract_years", 1))
        elif driver.get("contract_years", 0) <= 0:
            # Young prospects/rookies should not hit the open market every year.
            # Unless they clearly underperformed for the team's standards, the
            # current team gives them more time and extends them normally.
            if current_team and current_seat and should_protect_young_driver_from_team_churn(driver, current_team, current_seat):
                driver["contract_years"] = 1 if (is_open_seat(current_seat) and not current_seat.get("open_full_time", False)) else random.randint(2, 4)
                if is_full_time_seat(current_seat):
                    number_text = get_seat_number_text(current_seat)
                    record_offseason_event(
                        "extension",
                        f"{driver['name']} re-signs with {current_team['name']} in the {number_text} car for {driver['contract_years']} year{'s' if driver['contract_years'] != 1 else ''}.",
                        driver=driver["name"],
                        team=current_team.get("name"),
                        number=str(current_seat.get("number")),
                        event_type="young_driver_stability_extension"
                    )
                continue
            re_sign_chance = 93
            if driver["age"] >= 40:
                re_sign_chance -= 18
            if driver["skill"] >= 90:
                re_sign_chance += 8
            elif driver["skill"] >= 84:
                re_sign_chance += 4
            current_team, current_seat = find_team_and_seat(driver["name"])
            is_current_open_seat = current_team and current_seat and get_seat_status(current_seat) == "open"
            if is_current_open_seat:
                re_sign_chance += 10
            if current_team and get_seat_status(current_seat) == "chartered" and current_team.get("car_rating", 75) >= 88:
                re_sign_chance += 8
            if is_young_talented_driver(driver) and current_team and current_team.get("car_rating", 75) >= 84:
                re_sign_chance = max(re_sign_chance, 98)
            if standings.get(driver["name"], 0) < 70 and driver["skill"] < 78:
                re_sign_chance -= 10
            re_sign_chance = max(35, min(99, re_sign_chance))
            if random.randint(1, 100) <= re_sign_chance:
                driver["contract_years"] = 1 if is_current_open_seat else random.randint(2, 5)
                if current_team and current_seat and is_full_time_seat(current_seat):
                    number_text = get_seat_number_text(current_seat)
                    record_offseason_event(
                        "extension",
                        f"{driver['name']} re-signs with {current_team['name']} in the {number_text} car for {driver['contract_years']} year{'s' if driver['contract_years'] != 1 else ''}.",
                        driver=driver["name"],
                        team=current_team.get("name"),
                        number=str(current_seat.get("number"))
                    )
            else:
                expired_contracts.append(driver)

    # Capture the full-time roster before anyone is removed for retirement,
    # contract expiration, charter movement, or silly-season movement. Recap
    # reconciliation needs this true pre-offseason state.
    pre_silly_roster_snapshot = get_full_time_roster_snapshot()

    for retired in retired_drivers:
        remove_contract_extension_event(retired["name"])
        record_offseason_event("retirement", f"{retired['name']} has retired.")
        remove_driver_from_all_teams(retired["name"])
        if retired in drivers:
            drivers.remove(retired)
        add_retired_driver_record(retired, "Retired")
        standings.pop(retired["name"], None)
        season_stats.pop(retired["name"], None)
        career_stats.pop(retired["name"], None)

    for free_agent in expired_contracts:
        remove_contract_extension_event(free_agent["name"])
        old_team_data, old_seat = find_team_and_seat(free_agent["name"])
        old_number_text = get_seat_number_text(old_seat) if old_seat else None
        remove_driver_from_all_teams(free_agent["name"])
        destination = move_driver_to_free_agent_or_prospect(free_agent, old_team_data.get("name", "") if old_team_data else "", reason="contract_expired")
        if destination == "prospect":
            if old_number_text:
                record_offseason_event("free_agent", f"{free_agent['name']} returns to the prospect pool after leaving the {old_number_text} car.")
            else:
                record_offseason_event("free_agent", f"{free_agent['name']} returns to the prospect pool.")
        else:
            if old_number_text:
                record_offseason_event("free_agent", f"{free_agent['name']} becomes a free agent after leaving the {old_number_text} car.")
            else:
                record_offseason_event("free_agent", f"{free_agent['name']} becomes a free agent.")

    # Manufacturer movement now happens after retirements/contracts are resolved
    # but before the charter market, so charter sales/closures and zero-charter
    # manufacturer exits are evaluated from the same offseason state.
    maybe_new_manufacturer_enters()
    maybe_manufacturer_leaves_nascar()
    maybe_switch_team_manufacturer()

    run_charter_market()
    maybe_zero_charter_teams_close()
    process_manufacturers_with_zero_charters()
    promote_driver_owner_to_declared_team_seat()
    lock_declared_driver_owner_seats()

    # Main driver market. Prospect-affiliation correction now runs inside
    # silly_season() before generic empty-seat filling.
    silly_season()

    # Scripted moves are applied after the open market but before the one final
    # validation pass, instead of after cleanup. This keeps scripted moves from
    # being bolted on after recap/roster reconciliation.
    apply_scripted_2026_to_2027_moves()
    apply_scripted_2027_to_2028_moves()

    # One stable final pass replaces the previous stack of repeated force passes.
    run_final_offseason_roster_validation()

    cleanup_invalid_contract_extension_events()
    ensure_full_time_roster_changes_logged(pre_silly_roster_snapshot)
    cleanup_invalid_contract_extension_events()
    cleanup_redundant_offseason_events(pre_silly_roster_snapshot)
    cleanup_invalid_contract_extension_events()
    # Absolute final guard: nothing after this should be able to leave an active
    # chartered seat blank. This catches charter vacancies created by late
    # scripted moves, duplicate-driver cleanup, or recap reconciliation.
    finalize_chartered_driver_coverage(pre_silly_roster_snapshot)

    silly_season_history[current_year] = list(current_offseason_events)
    print_silly_season_events(current_offseason_events, f"\n=== {current_year} OFFSEASON MOVES ===")
    is_offseason_running = False

    while len(prospects) < 20:
        prospects.append(generate_prospects())

    valid_driver_names = {d["name"] for d in drivers}
    prospect_names = {p.get("name") for p in prospects}
    full_time_names = get_full_time_driver_names()
    free_agents[:] = list(dict.fromkeys([name for name in free_agents if name in valid_driver_names and name not in prospect_names and name not in full_time_names and not is_protected_driver_owner(name)]))
    for name in list(free_agent_unsigned_years.keys()):
        if name not in free_agents:
            free_agent_unsigned_years.pop(name, None)

    active_names = get_active_driver_names()
    for driver_name in list(standings.keys()):
        standings[driver_name] = 0
    for driver_name in list(season_stats.keys()):
        season_stats[driver_name]["wins"] = 0
        season_stats[driver_name]["top5"] = 0
        season_stats[driver_name]["top10"] = 0
        season_stats[driver_name]["starts"] = 0
        season_stats[driver_name]["laps_led"] = 0
        season_stats[driver_name]["dnqs"] = 0
        season_stats[driver_name]["finish_total"] = 0
    release_temporary_injury_substitutes_to_free_agents()
    injury_substitute_drivers.clear()
    injury_substitute_assignments.clear()
    active_injury_substitutes.clear()



# FUNCTION FOR USER TO VIEW SEASON STANDINGS
def view_standings():
    if chase_active:
        print("\n=== NASCAR Standings - THE CHASE ===")
        print("Chase drivers are marked with CHASE. The championship is decided by total points after the final 10 races.\n")
    else:
        races_left = max(0, REGULAR_SEASON_RACES - current_race) if 'current_race' in globals() else REGULAR_SEASON_RACES
        print("\n=== NASCAR Standings ===")
        if races_left > 0:
            print(f"Top 16 in points qualify for The Chase after {REGULAR_SEASON_RACES} regular-season races. Regular-season races left: {races_left}.\n")
    active_names = get_active_driver_names()
    active_standings = {
    	driver: points
    	for driver, points in standings.items()
    	if driver in active_names and season_stats.get(driver, {}).get("starts", 0) > 0
    }
    sorted_standings = sort_standings_items(active_standings.items())
    position = 1
    for driver, points in sorted_standings:
    		chase_marker = get_chase_label(driver)
    		stats = season_stats.get(driver, {
    			"wins": 0,
    			"top5": 0,
    			"top10": 0,
    			"starts": 0,
                "laps_led": 0
    		})
    		number = get_driver_number(driver)
    		team_name = get_driver_team_name(driver)
    		print(
    			f"{position}. #{number} {format_driver_name(driver)} | {team_name} | {points} pts | AVG: {format_avg_finish(stats)}{chase_marker} \n"
    			f"Starts: {stats['starts']} | W: {stats['wins']} | T5: {stats['top5']} | T10: {stats['top10']} \n"
    			)
    		position += 1
    position = 1
    		
# ====================================================

def view_schedule(current_race):
    print("\n=== NASCAR Cup Series Schedule / Results ===")
    for i, race in enumerate(schedule):
        race_number = i + 1
        race_name = get_race_display_name(race)
        track_type = race["type"]
        if race_history[i]:
            winner = format_saved_winner(race_history[i])
            print(
                f"{race_number:>2}. {race_name:<22} "
                f"| {winner:<22}"
            )
        elif i == current_race:
            print(
                f"{race_number:>2}. {race_name:<22} "
                f"{track_type} | NEXT RACE"
            )
        else:
            print(
                f"{race_number:>2}. {race_name:<22} "
                f"{track_type}"
            )

    choice = input("\nEnter a completed race number to view full results, or press Enter to return: ").strip()
    if not choice:
        return

    try:
        race_index = int(choice) - 1
    except ValueError:
        print("Invalid race number.")
        return

    if race_index < 0 or race_index >= len(schedule):
        print("Invalid race number.")
        return

    if not race_history[race_index]:
        print("\nThat race has not been completed yet.")
        return

    print_saved_race_result(race_history[race_index])

#HISTORY SECTION
#===================================================
def get_driver_bio_info(driver_name):
    driver = get_driver_data(driver_name)
    retired_record = next((retired for retired in retired_drivers_history if retired.get("name") == driver_name), None)
    age = driver.get("age") if driver else retired_record.get("age") if retired_record else None
    birth_year = driver.get("birth_year") if driver else retired_record.get("birth_year") if retired_record else None
    if birth_year is None and isinstance(age, int):
        birth_year = current_year - age
    if age is None and isinstance(birth_year, int):
        age = current_year - birth_year
    last_year_stats = None
    yearly_for_bio = driver_yearly_stats.get(driver_name, {})
    if yearly_for_bio:
        last_year_stats = yearly_for_bio[max(yearly_for_bio.keys())]

    team_data, seat = find_team_and_seat(driver_name)
    if team_data and seat:
        status = "Chartered" if is_chartered_seat(seat) else "Open" if is_open_seat(seat) else "Inactive"
        return {
            "birth_year": birth_year,
            "age": age,
            "team": team_data.get("name", "Unknown"),
            "manufacturer": team_data.get("manufacturer", driver.get("manufacturer", "Unknown") if driver else "Unknown"),
            "number": seat.get("number", "??"),
            "seat_status": status,
            "contract_years": driver.get("contract_years", "N/A") if driver else "N/A",
        }

    return {
        "birth_year": birth_year,
        "age": age,
        "team": "Free Agent" if driver_name in free_agents else (last_year_stats.get("team") if last_year_stats else "Retired/Inactive"),
        "manufacturer": (driver.get("manufacturer", "Unknown") if driver else retired_record.get("manufacturer") if retired_record else "Unknown"),
        "number": last_year_stats.get("number") if last_year_stats else "N/A",
        "seat_status": "Not active",
        "contract_years": driver.get("contract_years", "N/A") if driver else "N/A",
    }


def print_driver_bio_info(driver_name):
    bio = get_driver_bio_info(driver_name)
    print("\nBio:")
    print(
        f"Birth Year: {bio.get('birth_year', 'Unknown')} | "
        f"Age: {bio.get('age', 'Unknown')} | "
        f"Team: {bio.get('team', 'Unknown')} | "
        f"Car: #{bio.get('number', 'N/A')} | "
        f"Manufacturer: {bio.get('manufacturer', 'Unknown')} | "
        f"Status: {bio.get('seat_status', 'Unknown')} | "
        f"Contract: {bio.get('contract_years', 'N/A')} year(s)"
    )


def format_year_list(years):
    years = sorted(set(years))
    return ", ".join(str(year) for year in years)


def get_driver_accomplishments(driver_name):
    """Build a readable accomplishments list for Driver Lookup pages."""
    accomplishments = []

    cup_championship_years = []
    for year, standings_list in standings_history.items():
        if standings_list and standings_list[0].get("driver") == driver_name:
            cup_championship_years.append(year)
    if cup_championship_years:
        accomplishments.append(f"{format_year_list(cup_championship_years)} NASCAR Cup Series Champion")

    rookie_years = []
    national_years = []
    truck_years = []
    for year, recap in season_recap_history.items():
        if recap.get("rookie_of_year") == driver_name:
            rookie_years.append(year)
        if recap.get("oreilly_series_champion") == driver_name:
            national_years.append(year)
        if recap.get("truck_series_champion") == driver_name:
            truck_years.append(year)

    if rookie_years:
        accomplishments.append(f"{format_year_list(rookie_years)} NASCAR Cup Series Rookie of the Year")
    if national_years:
        accomplishments.append(f"{format_year_list(national_years)} NASCAR National Series Champion")
    if truck_years:
        accomplishments.append(f"{format_year_list(truck_years)} NASCAR Truck Series Champion")

    return accomplishments


def print_driver_accomplishments(driver_name):
    accomplishments = get_driver_accomplishments(driver_name)
    print("\nAccomplishments:")
    if accomplishments:
        for accomplishment in accomplishments:
            print(accomplishment)
    else:
        print("No championships or major awards recorded.")


def driver_lookup():
    search = input("Enter driver name: ").strip().lower()

    matches = []
    all_driver_names = set()

    for driver in drivers:
        all_driver_names.add(driver["name"])

    for retired in retired_drivers_history:
        all_driver_names.add(retired["name"])

    for name in driver_yearly_stats:
        all_driver_names.add(name)

    for name in all_driver_names:
        if search in name.lower():
            matches.append(name)

    if not matches:
        print("\nNo driver found.")
        return

    if len(matches) > 1:
        print("\nMultiple matches found:")
        for i, name in enumerate(matches, start=1):
            print(f"{i}. {name}")

        try:
            selected = int(input("Choose driver number: "))
            driver_name = matches[selected - 1]
        except (ValueError, IndexError):
            print("Invalid selection.")
            return
    else:
        driver_name = matches[0]

    print(f"\n=== Driver Lookup: {driver_name} ===")
    print_driver_bio_info(driver_name)

    total = career_stats.get(driver_name)

    if not total:
        for retired in retired_drivers_history:
            if retired["name"] == driver_name:
                total = retired.get("stats", {})
                break

    if total:
        print("\nCareer Totals:")
        print(
            f"Starts: {total.get('starts', 0)} | "
            f"Wins: {total.get('wins', 0)} | "
            f"Top 5s: {total.get('top5', 0)} | "
            f"Top 10s: {total.get('top10', 0)} | "
            f"AVG: {format_avg_finish(total)} | "
            f"DNQs: {total.get('dnqs', 0)} | "
            f"Championships: {total.get('championships', 0)}"
        )
    else:
        print("\nCareer totals unavailable.")

    yearly = driver_yearly_stats.get(driver_name, {})

    if not yearly:
        print("\nNo year-by-year stats available yet.")
        print_driver_accomplishments(driver_name)
        return

    print("\nYear-by-Year:")
    for year in sorted(yearly.keys()):
        stats = yearly[year]
        avg_finish = stats.get('avg_finish', '--')
        if isinstance(avg_finish, (int, float)):
            avg_display = f"{avg_finish:.1f}"
        else:
            avg_display = str(avg_finish)
        print(
            f"{year}: #{stats['number']} | "
            f"{stats['team']} | "
            f"{stats['points']} pts | "
            f"Pos: {stats['standings_position']} \n"
            f"Starts: {stats['starts']} | "
            f"Wins: {stats['wins']} | "
            f"T5: {stats['top5']} | "
            f"T10: {stats['top10']} | "
            f"AVG: {avg_display} | "
            f"DNQ: {stats.get('dnqs', 0)} \n"
        )

    career_wins = get_driver_career_race_wins(driver_name)
    print("\nCareer Race Wins:")
    if career_wins:
        for win in career_wins:
            print(f"{win['year']} ({win['race_number']}) | {win['track']}")
    else:
        print("No race wins recorded.")

    print_driver_accomplishments(driver_name)


def standings_lookup():
    try:
        year = int(input("Enter year: "))
    except ValueError:
        print("Invalid year.")
        return

    if year not in standings_history:
        print(f"\nNo standings history found for {year}.")
        return

    print(f"\n=== Final Standings: {year} ===")

    for entry in standings_history[year]:
        print(
            f"{entry['position']}. "
            f"#{entry['number']} {entry['driver']} | "
            f"{entry['team']} | "
            f"{entry['points']} pts{' | CHASE' if entry.get('made_chase') else ''} \n"
            f"Starts: {entry['starts']} | "
            f"Wins: {entry['wins']} | "
            f"T5: {entry['top5']} | "
            f"T10: {entry['top10']} | "
            f"AVG: {entry.get('avg_finish', '--') if isinstance(entry.get('avg_finish', '--'), str) else '{:.1f}'.format(entry.get('avg_finish'))} \n"
        )


def race_winner_lookup():
    query = input("Enter year or track name: ").strip()
    if not query:
        print("No year or track entered.")
        return

    if query.isdigit():
        year = int(query)
        if year not in race_winner_history:
            print(f"\nNo race winner history found for {year}.")
            return

        print(f"\n=== Schedule / Results: {year} ===")

        season_results = race_winner_history[year]

        for i, race in enumerate(schedule):
            race_number = i + 1
            saved_result = season_results[i] if i < len(season_results) else None

            if saved_result:
                race_display_name = saved_result.get("race_name") or get_race_display_name(race)
                print(
                    f"{race_number:>2}. {race_display_name:<22} "
                    f"Winner: {format_saved_winner(saved_result)} | "
                    f"Pole: {saved_result.get('pole', 'N/A')} | "
                    f"Most Led: {saved_result.get('most_laps_led_driver', 'N/A')} ({saved_result.get('most_laps_led', 0)}) | "
                    f"Lead Changes: {saved_result.get('lead_changes', 0)} | "
                    f"Stage 1: {saved_result.get('stage_1_winner', 'N/A')} | "
                    f"Stage 2: {saved_result.get('stage_2_winner', 'N/A')}"
                )
            else:
                print(
                    f"{race_number:>2}. {get_race_display_name(race):<22} "
                    f"{race['type']} | Not run"
                )

        choice = input("\nType a race number to view full results, or press Enter to go back: ").strip()
        if not choice:
            return
        try:
            race_number = int(choice)
        except ValueError:
            print("Invalid race number.")
            return
        if race_number < 1 or race_number > len(schedule):
            print("Invalid race number.")
            return
        saved_result = season_results[race_number - 1] if race_number - 1 < len(season_results) else None
        print_saved_race_result(saved_result)
        return

    track_query = query.lower()
    matches = []
    for item in get_completed_race_stream():
        race = item.get("race", {})
        track = str(race.get("track", ""))
        race_name = str(race.get("race_name", ""))
        if track_query in track.lower() or track_query in race_name.lower():
            matches.append(item)

    if not matches:
        print(f"\nNo race winner history found for track search: {query}")
        return

    display_track = matches[0].get("race", {}).get("track") or query
    print(f"\n=== Race Winner History: {display_track} ===")
    for index, item in enumerate(matches, start=1):
        race = item.get("race", {})
        print(
            f"{index}. {item.get('year')} Race {item.get('race_number')} - "
            f"{race.get('race_name', race.get('track', 'Unknown'))}: "
            f"Winner: {format_saved_winner(race)} | "
            f"Pole: {race.get('pole', 'N/A')}"
        )

    choice = input("\nType a listed number to view full results, or press Enter to go back: ").strip()
    if not choice:
        return
    try:
        selected = int(choice)
    except ValueError:
        print("Invalid selection.")
        return
    if selected < 1 or selected > len(matches):
        print("Invalid selection.")
        return
    print_saved_race_result(matches[selected - 1].get("race"))

def season_recap_lookup():
    try:
        year = int(input("Enter year: "))
    except ValueError:
        print("Invalid year.")
        return

    print_season_recap(year)
    print_silly_season_recap(year)

def series_history():
    if not standings_history:
        print("\nNo completed seasons in history yet.")
        return

    print("\n=== Series History ===")
    for year in sorted(standings_history.keys()):
        standings_list = standings_history.get(year, [])
        recap = season_recap_history.get(year, {})

        if standings_list:
            champion_entry = standings_list[0]
            champion = champion_entry.get("driver", "No Champion")
            champion_number = champion_entry.get("number", "?")
            champion_team = champion_entry.get("team", "Unknown")
            champion_wins = champion_entry.get("wins", 0)
            champion_text = f"#{champion_number} {champion} ({champion_team}) - {champion_wins} wins"
        else:
            champion_text = "No Champion"

        oreilly_champion = recap.get("oreilly_series_champion", "N/A")
        truck_champion = recap.get("truck_series_champion", "N/A")

        print(f"\n{year}")
        print(f"- NASCAR Cup Series Champion: {champion_text}")
        print(f"- National Series Champion: {oreilly_champion}")
        print(f"- Truck Series Champion: {truck_champion}")
        if recap.get("rookie_of_year") and recap.get("rookie_of_year") != "N/A":
            print(f"- Rookie of the Year: {recap.get('rookie_of_year')}")

        races = race_winner_history.get(year, [])
        completed_races = [race for race in races if race]

def flip_database_lookup():
    print("\n=== Flip Database ===")
    if not flip_database:
        print("No flips have been recorded yet.")
        return

    for index, flip in enumerate(flip_database, start=1):
        print(
            f"{index}. {flip.get('year', '?')} "
            f"{flip.get('race_name', flip.get('track', 'Unknown'))} | "
            f"{flip.get('driver', 'Unknown')} rolled {flip.get('rolls', 0)} time(s)"
        )


def photo_finish_database_lookup():
    print("\n=== Photo Finish Database ===")
    if not photo_finish_database:
        print("No photo finishes have been recorded yet.")
        return

    sorted_finishes = sorted(photo_finish_database, key=lambda finish: finish.get("margin", 999))
    for index, finish in enumerate(sorted_finishes, start=1):
        margin = finish.get("margin")
        margin_text = f"{margin:.3f} seconds" if isinstance(margin, (int, float)) else "Unknown margin"
        print(
            f"{index}. {finish.get('year', '?')} "
            f"{finish.get('race_name', finish.get('track', 'Unknown'))} | "
            f"{finish.get('winner', 'Unknown')} over {finish.get('runner_up', 'Unknown')} "
            f"by {margin_text}"
        )



def get_completed_race_stream():
    races = []
    for year in sorted(race_winner_history.keys()):
        for index, race in enumerate(race_winner_history.get(year, []), start=1):
            if race:
                races.append({"year": year, "race_number": race.get("race_number", index), "race": race})
    for index, race in enumerate(race_history, start=1):
        if race:
            races.append({"year": current_year, "race_number": race.get("race_number", index), "race": race})
    races.sort(key=lambda item: (item["year"], item["race_number"]))
    return races


def win_streaks_lookup():
    print("\n=== Win Streaks ===")
    races = get_completed_race_stream()
    streaks = []
    current_driver = None
    current_streak = []
    for item in races:
        winner = item["race"].get("winner")
        if not winner:
            continue
        if winner == current_driver:
            current_streak.append(item)
        else:
            if current_driver and len(current_streak) >= 2:
                streaks.append((current_driver, list(current_streak)))
            current_driver = winner
            current_streak = [item]
    if current_driver and len(current_streak) >= 2:
        streaks.append((current_driver, list(current_streak)))
    if not streaks:
        print("No winning streaks of 2+ races have been recorded yet.")
        return
    streaks.sort(key=lambda item: len(item[1]), reverse=True)
    for index, (driver, streak) in enumerate(streaks, start=1):
        first = streak[0]
        last = streak[-1]
        print(
            f"{first['year']} | {driver} | {len(streak)}  \n"
            f"({first['race_number']}) {first['race'].get('race_name', first['race'].get('track', 'Unknown'))} "
            f"through ({last['race_number']}) {last['race'].get('race_name', last['race'].get('track', 'Unknown'))} \n"
        )


def winless_streaks_lookup():
    print("\n=== Active Driver Winless Streaks ===")
    races = get_completed_race_stream()
    if not races:
        print("No completed races have been recorded yet.")
        return
    active_names = get_active_driver_names()
    previous_winners = {item["race"].get("winner") for item in races if item["race"].get("winner")}
    eligible = [name for name in active_names if name in previous_winners]
    if not eligible:
        print("No active previous winners have a winless streak yet.")
        return
    total_races = len(races)
    rows = []
    for driver_name in eligible:
        last_win_position = None
        last_win_item = None
        for position, item in enumerate(races, start=1):
            if item["race"].get("winner") == driver_name:
                last_win_position = position
                last_win_item = item
        if last_win_position is None:
            continue
        rows.append((total_races - last_win_position, driver_name, last_win_item))
    rows.sort(reverse=True, key=lambda row: row[0])
    for index, (streak, driver_name, last_win_item) in enumerate(rows[:10], start=1):
        last_win_name = last_win_item["race"].get("race_name", last_win_item["race"].get("track", "Unknown"))
        print(f"{index}. {driver_name} - {streak} races | ({last_win_item['year']} ({last_win_item['race_number']}) | {last_win_name})")


def first_time_winners_lookup():
    print("\n=== First-Time Winners ===")
    races = get_completed_race_stream()
    if not races:
        print("No completed races have been recorded yet.")
        return

    # Start with each driver's real-life/pre-2026 Cup wins so established winners
    # do not show up as first-time winners just because this save began in 2026.
    known_driver_names = set()
    known_driver_names.update(driver.get("name") for driver in drivers if driver.get("name"))
    known_driver_names.update(retired.get("name") for retired in retired_drivers_history if retired.get("name"))
    known_driver_names.update(driver_yearly_stats.keys())
    known_driver_names.update(career_stats.keys())
    for item in races:
        winner_name = item.get("race", {}).get("winner")
        if winner_name and winner_name != "N/A":
            known_driver_names.add(winner_name)

    known_win_totals = {}
    for driver_name in known_driver_names:
        known_win_totals[driver_name] = get_pre_2026_cup_stats(driver_name).get("wins", 0)

    first_time_winners = []
    for item in races:
        race = item.get("race", {})
        winner = race.get("winner")
        if not winner or winner == "N/A":
            continue

        previous_wins = known_win_totals.get(winner, get_pre_2026_cup_stats(winner).get("wins", 0))
        is_first_time_winner = race.get("first_time_winner")
        if is_first_time_winner is None:
            is_first_time_winner = previous_wins == 0

        if is_first_time_winner:
            winner_result = next(
                (result for result in race.get("results", []) if result.get("driver") == winner),
                {}
            )
            first_time_winners.append({
                "driver": winner,
                "number": race.get("winner_number", winner_result.get("number", "?")),
                "team": winner_result.get("team", get_driver_team_name(winner)),
                "year": item.get("year", "?"),
                "race_number": item.get("race_number", race.get("race_number", "?")),
                "race_name": race.get("race_name", race.get("track", "Unknown")),
                "track": race.get("track", "Unknown"),
            })

        known_win_totals[winner] = previous_wins + 1

    if not first_time_winners:
        print("No first-time winners have been recorded in this save yet.")
        return

    for index, win in enumerate(first_time_winners, start=1):
        number_text = f"#{win.get('number')} " if win.get("number") not in [None, "", "?"] else ""
        team_text = f" | {win.get('team')}" if win.get("team") and win.get("team") != "Unknown" else ""
        print(
            f"{index}. {win.get('year')} Race {win.get('race_number')} - "
            f"{win.get('race_name')}: {number_text}{format_driver_name(win.get('driver', 'Unknown'))}"
            f"{team_text}"
        )


def injury_history_lookup():
    print("\n=== Injury History ===")
    if not injury_history:
        print("No driver injuries have been recorded yet.")
        return

    for index, injury in enumerate(injury_history, start=1):
        driver = injury.get("driver", "Unknown")
        year = injury.get("year", "?")
        race = injury.get("race", "Unknown race")
        missed = injury.get("races_missed", "?")
        if injury.get("career_ending"):
            missed_text = "career-ending injury"
        else:
            missed_text = f"missed {missed} race{'s' if missed != 1 else ''}"
        substitute = injury.get("substitute")
        if substitute and substitute not in ["TBD", "N/A"]:
            sub_number = injury.get("substitute_number")
            sub_team = injury.get("substitute_team")
            if sub_number and sub_number != "??":
                sub_text = f" | Substitute: #{sub_number} {format_driver_name(substitute)}"
            else:
                sub_text = f" | Substitute: {format_driver_name(substitute)}"
        elif substitute == "TBD":
            sub_text = " | Substitute: not assigned yet"
        else:
            sub_text = ""
        number = injury.get("number")
        driver_text = f"#{number} {format_driver_name(driver)}" if number not in [None, "", "??"] else format_driver_with_number(driver)
        print(f"{index}. {year} | {race} | {driver_text} - {missed_text}{sub_text}")


def suspension_history_lookup():
    print("\n=== Suspension History ===")
    if not suspension_history:
        print("No driver suspensions have been recorded yet.")
        return
    for index, item in enumerate(suspension_history, start=1):
        number = item.get("number")
        driver_text = f"#{number} {format_driver_name(item.get('driver', 'Unknown'))}" if number not in [None, "", "??"] else format_driver_with_number(item.get("driver", "Unknown"))
        victim = item.get("victim")
        victim_text = f" after an incident with {format_driver_with_number(victim)}" if victim else ""
        races = item.get("races", "?")
        print(f"{index}. {item.get('year', '?')} | {item.get('race', 'Unknown race')} | {driver_text} - {races} race suspension for {item.get('reason', 'an incident')}{victim_text}")

def misc_history_menu():
    while True:
        print("\n=== Misc. Stats ===")
        print("1. View Flips")
        print("2. View Photo Finishes")
        print("3. Injury History")
        print("4. Suspension History")
        print("5. Win Streaks")
        print("6. Winless Streaks")
        print("7. Most Wins")
        print("8. Transfer History")
        print("9. First-Time Winners")
        print("10. Back")
        choice = input("Choose an option: ")
        if choice == "1":
            flip_database_lookup()
        elif choice == "2":
            photo_finish_database_lookup()
        elif choice == "3":
            injury_history_lookup()
        elif choice == "4":
            suspension_history_lookup()
        elif choice == "5":
            win_streaks_lookup()
        elif choice == "6":
            winless_streaks_lookup()
        elif choice == "7":
            most_wins_history_lookup()
        elif choice == "8":
            transfer_history_lookup()
        elif choice == "9":
            first_time_winners_lookup()
        elif choice == "10":
            break
        else:
            print("Invalid option.")
def team_lookup():
    search = input("Enter team name: ").strip().lower()
    if not search:
        print("No team entered.")
        return

    current_match = next((team_data for team_data in teams if search in team_data.get("name", "").lower()), None)
    history_name = None
    if current_match:
        history_name = current_match["name"]
    else:
        matches = [name for name in team_history.keys() if search in name.lower()]
        if matches:
            history_name = matches[0]

    if not history_name:
        print("No team found.")
        return

    record = build_team_history_record(history_name)
    print(f"\n=== {history_name} Team Lookup ===")
    current_team = current_match or next((team_data for team_data in teams if team_data.get("name") == history_name), None)
    if current_team:
        print(f"Manufacturer: {current_team.get('manufacturer', 'Unknown')}")
        print(f"Current Team Rating: {current_team.get('car_rating', 'N/A')}")

    print(f"Starts: {record.get('starts', 0)}")
    print(f"Wins: {record.get('wins', 0)}")
    print(f"Top 5s: {record.get('top5', 0)}")
    print(f"Top 10s: {record.get('top10', 0)}")
    print(f"Championships: {record.get('championships', 0)}")

    print("\nDrivers in Team History:\n")
    if not record.get("drivers"):
        print("- No completed-season team history yet.")
    else:
        for driver_name in sorted(record["drivers"].keys()):
            info = record["drivers"][driver_name]
            numbers = ", ".join(sorted(info.get("numbers", []), key=lambda value: int(value) if str(value).isdigit() else 999))
            years = sorted(info.get("years", []))
            year_text = f"{years[0]}-{years[-1]}" if len(years) > 1 else str(years[0]) if years else "Unknown years"
            print(
                f"- {driver_name} | #{numbers} | {year_text} \n"
                f"Starts: {info.get('starts', 0)} | "
                f"Wins: {info.get('wins', 0)} | "
                f"Top 5s: {info.get('top5', 0)} | "
                f"Top 10s: {info.get('top10', 0)} | "
                f"Championships: {info.get('championships', 0)} \n"
            )

    print("\nCurrent Lineup:")
    if current_team:
        visible_seats = [seat for seat in current_team.get("seats", []) if not is_inactive_seat(seat)]
        if not visible_seats:
            print("- No active cars.")
        for seat in visible_seats:
            driver_name = seat.get("driver") or "Open"
            print(f"- #{seat.get('number', '?')} {driver_name} ({get_seat_status(seat)})")
    else:
        print("- Team is not currently active.")

def history_menu():
    while True:
        print("\n=== History Menu ===")
        print("1. Driver Lookup")
        print("2. Standings Lookup")
        print("3. Race Winner Lookup (Year or Track)")
        print("4. Season Recap Lookup")
        print("5. Series History")
        print("6. Misc. Stats")
        print("7. Team Lookup")
        print("8. Back")

        choice = input("Choose an option: ")

        if choice == "1":
            driver_lookup()

        elif choice == "2":
            standings_lookup()

        elif choice == "3":
            race_winner_lookup()

        elif choice == "4":
            season_recap_lookup()

        elif choice == "5":
            series_history()

        elif choice == "6":
            misc_history_menu()

        elif choice == "7":
            team_lookup()

        elif choice == "8":
            break

        else:
            print("Invalid option.")
#==========================================



#Offseason menu
def offseason_menu(team):
    global current_race
    global current_year
    offseason_complete = False
    offseason_has_run = False
    while not offseason_complete:
        print(f"\n=== {current_year} Offseason Menu ===")
        print("1. View Teams, Drivers, Ratings")
        print("2. View final standings")
        print("3. View schedule / results")
        print("4. View history")
        print("5. Silly Season")
        print("6. Start next season")
        
        choice = input("Choose an option: ")
        if choice == "1":
            view_teams_drivers_ratings_menu()
        elif choice == "2":
            view_standings()
        elif choice == "3":
            view_schedule(current_race)
        elif choice == "4":
            history_menu()
        elif choice == "5":
            if offseason_has_run:
                print("\nSilly Season has already been completed. Start the next season to continue.")
            else:
                save_completed_season_history()
                offseason()
                current_race = 0
                reset_race_history()
                reset_chase_state()
                advance_to_next_year()
                offseason_has_run = True
                print("\nThe offseason is complete. \nSchedule / Results has been reset for the new season.")
        elif choice == "6":
            if not offseason_has_run:
                print("You need to run Silly Season before advancing to the next season.")
            else:
                print("\nStarting new season!")
                offseason_complete = True
        else:
            print("Invalid option.")

def main():
    global team, current_race
    team = create_team()
    standings[team["driver"]] = 0
    season_stats[team["driver"]] = {
        "wins": 0,
        "top5": 0,
        "top10": 0,
        "starts": 0,
        "laps_led": 0,
        "dnqs": 0
    }
    career_stats[team["driver"]] = {
        "wins": 0,
        "top5": 0,
        "top10": 0,
        "starts": 0,
        "laps_led": 0,
        "dnqs": 0,
        "championships": 0
    }
    current_race = 0

    while True:
        menu()
        choice = input("Choose an option: ")

        if choice == "1":
            view_teams_drivers_ratings_menu()

        elif choice == "2":
            upgrade_shop(team)

        elif choice == "3":
            if current_race < len(schedule):
                current_race = race_weekend_menu(team, current_race)
            else:
                print("=== SEASON COMPLETE ===")
                offseason_menu(team)

        elif choice == "4":
            view_standings()
            
        elif choice == "5":
            view_schedule(current_race)
            
        elif choice == "6":
            history_menu()

        elif choice == "7":
            view_nascar_news()

        elif choice == "8":
            skip_ahead_menu(team)
            
        #elif choice == "9":
        #    print("Thanks for playing!")
        #    break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
