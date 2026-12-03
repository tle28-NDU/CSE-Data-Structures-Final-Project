import json

from graph import Graph
from dijkstra import dijkstra


def load_museum_data(filepath):
    with open(filepath, "r") as f:
        data = json.load(f)

    g = Graph()

    rooms = data["rooms"]

    for room_id in rooms:
        g.add_vertex(room_id)

    for room1, room2, walk_time in data["corridors"]:
        g.add_edge(room1, room2, walk_time)

    return g, rooms, data["crowd_multipliers"]


def get_effective_room_times(rooms, crowd_multipliers, day, time_str):
    multiplier = crowd_multipliers.get(day, {}).get(time_str, 1.0)
    effective_times = {}
    for room_id, info in rooms.items():
        effective_times[room_id] = info["base_dwell_min"] + (info["base_wait_min"] * multiplier)

    return effective_times


def plan_tour(
    g,
    rooms,
    effective_times,
    time_budget,
    must_see_list=None,
    start_room="room_1",
):
    """Build a continuous itinerary that fits within the time budget."""
    if must_see_list is None:
        must_see_list = []

    if start_room not in rooms or start_room not in g.adj:
        raise ValueError(f"Start room {start_room!r} is not in the museum graph")

    itinerary = []
    visited = {start_room}
    current_room = start_room
    total_time = 0.0

    start_dwell = effective_times[start_room]
    if start_dwell > time_budget:
        return itinerary, total_time

    itinerary.append({"type": "visit", "room": start_room, "dwell": start_dwell})
    total_time += start_dwell

    must_sees = list(
        dict.fromkeys(
            room_id
            for room_id in must_see_list
            if room_id in rooms and room_id != start_room
        )
    )

    while True:
        distances, predecessors = dijkstra(g, current_room)
        remaining_must_sees = [room_id for room_id in must_sees if room_id not in visited]

        def feasible_candidates(candidates):
            feasible = []
            for room_id in candidates:
                travel_time = distances.get(room_id, float("inf"))
                step_time = travel_time + effective_times[room_id]
                if total_time + step_time <= time_budget:
                    feasible.append((room_id, travel_time, step_time))
            return feasible

        candidates = feasible_candidates(remaining_must_sees)
        is_must_see = bool(candidates)

        if not candidates:
            optional_rooms = [
                room_id
                for room_id in rooms
                if room_id not in visited and room_id not in must_sees
            ]
            candidates = feasible_candidates(optional_rooms)

        if not candidates:
            break

        best_room, travel_time, step_time = max(
            candidates,
            key=lambda candidate: (
                rooms[candidate[0]]["rating"] / candidate[2]
                if candidate[2] > 0
                else float("inf"),
                -candidate[1],
            ),
        )

        path = []
        room_id = best_room
        while room_id is not None:
            path.append(room_id)
            room_id = predecessors.get(room_id)
        path.reverse()

        if not path or path[0] != current_room:
            raise ValueError(f"Could not reconstruct a route from {current_room} to {best_room}")

        itinerary.append(
            {"type": "walk", "path": path, "transit_time": travel_time}
        )
        itinerary.append(
            {"type": "visit", "room": best_room, "dwell": effective_times[best_room]}
        )
        total_time += step_time
        visited.add(best_room)
        current_room = best_room

        if is_must_see:
            must_sees.remove(best_room)

    return itinerary, total_time


def print_itinerary(itinerary, total_time, time_budget, rooms):
    """Print an easy-to-follow chronological tour timeline."""
    print("\n" + "=" * 65)
    print("          BRITISH MUSEUM PERSONALIZED TOUR ITINERARY")
    print("=" * 65)
    print(f"{'TIME':<10} ACTION & LOCATION")
    print("-" * 65)

    clock = 0.0
    for step in itinerary:
        if step["type"] == "visit":
            room_id = step["room"]
            name = rooms[room_id]["name"]
            dwell = step["dwell"]
            print(f"{clock:<6.1f} min ENTER: {name} ({room_id})")
            print(f"{'':<10} Spend {dwell:.1f} mins viewing exhibit and waiting\n")
            clock += dwell
        elif step["type"] == "walk":
            path = step["path"]
            path_names = " -> ".join(rooms[room_id]["name"] for room_id in path)
            transit_time = step["transit_time"]
            print(f"{clock:<6.1f} min WALK: {path_names} ({transit_time:.1f} mins)\n")
            clock += transit_time

    print("=" * 65)
    print(f"TOTAL TOUR DURATION: {total_time:.1f} / {time_budget:.1f} minutes")
    print("=" * 65)


def main():
    g, rooms, crowd_multipliers = load_museum_data("british_museum_data.json")

    day = input("Enter the day of your visit (e.g., 'Monday'): ")
    time_str = input("Enter the time of your visit (e.g., '14:00'): ")
    time_budget = float(input("Enter your total time budget in minutes: "))
    print("\nList of available rooms:")
    for room_id, room_info in rooms.items():
        print(f"  {room_id}: {room_info['name']}")

    raw_must_see = input(
        "\nEnter must-see exhibits (comma-separated IDs, e.g., "
        "'room_4, room_18') or press Enter to skip: "
    )
    must_see_list = [
        room_id.strip()
        for room_id in raw_must_see.split(",")
        if room_id.strip()
    ]

    print(
        f"\nCalculating schedule for {day} at {time_str} "
        f"({time_budget:g} min budget)..."
    )

    effective_times = get_effective_room_times(rooms, crowd_multipliers, day, time_str)
    itinerary, total_time = plan_tour(
        g,
        rooms,
        effective_times,
        time_budget,
        must_see_list=must_see_list,
    )

    print_itinerary(itinerary, total_time, time_budget, rooms)


if __name__ == "__main__":
    main()