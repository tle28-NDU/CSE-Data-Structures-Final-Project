import json

from graph import Graph
from dijkstra import dijkstra
from minHeap import MinHeap

def load_museum_data(filepath):
    with open(filepath, "r") as f:
        data = json.load(f)

    g = Graph()

    rooms = data["rooms"]

    for room_id, room_info in data["rooms"].items():
        g.add_vertex(room_id)

    for room1, room2, walk_time in data["corridors"]:
        g.add_edge(room1, room2, walk_time)

    return g, rooms, data["crowd_multipliers"]

def get_effective_room_times(rooms, crowd_multipliers, day, time_str):
    multiplier = crowd_multipliers.get(day, {}).get(time_str, 1.0) # Default to 1.0 if no specific multiplier is found
    effective_times = {}
    for room_id, info in rooms.items():
        effective_times[room_id] = info["base_dwell_min"] + (info["base_wait_min"] * multiplier)

    return effective_times

def select_exhibits(rooms, effective_times, time_budget):
    heap = MinHeap()
    seleccted_rooms = []
    accumulated_time = 0

    for room_id in rooms:
        utility = rooms[room_id]["rating"] / effective_times[room_id]  # Utility = rating per minute
        heap.insert((-utility, room_id))  # Use negative utility for max-heap behavior

    while len(heap) > 0:
        neg_utility, room_id = heap.remove()
        if effective_times[room_id] + accumulated_time <= time_budget:
            seleccted_rooms.append(room_id)
            accumulated_time += effective_times[room_id]
    return seleccted_rooms

def generate_itinerary(g, rooms, effective_times, selected_rooms, start_room = "room_1"):
    print("=" * 65)
    print("                  BRITISH MUSEUM ITINERARY PLANNER") 
    print("=" * 65)

    current_room = start_room
    total_tour_time = 0

    print(f"Starting at {current_room}.")

    for next_room in selected_rooms:
        if next_room == current_room:
            print(f"Already in {current_room}. No travel needed.")
            continue

        distances, predecessors = dijkstra(g, current_room, node_times=effective_times)

        path = []
        current = next_room
        while current is not None:
            path.append(current)
            current = predecessors[current]
        path.reverse()

        path_names = " -> ".join([rooms[room]["name"] for room in path])

        print(f" Route to {rooms[next_room]['name']}")
        print(f"  Path: {path_names}")
        print(f" Exhibit Dwell + Crowd Time: {effective_times[next_room]} minutes")
        print(f" Cumulative Tour Time: {distances[next_room]} minutes\n")

        total_tour_time += distances[next_room]
        current_room = next_room

    print("="  * 65)
    print(f"        Total Estimated Tour Time: {total_tour_time} minutes")
    print("="  * 65)

def main():
    g, rooms, crowd_multipliers = load_museum_data("british_museum_data.json")

    day = input("Enter the day of your visit (e.g., 'Monday'): ")
    time_str = input("Enter the time of your visit (e.g., '14:00'): ")
    time_budget = int(input("Enter your total time budget in minutes: "))

    print(f"\nCalculating effective room times for {day} at {time_str} with a budget of {time_budget} minutes...")

    effective_times = get_effective_room_times(rooms, crowd_multipliers, day, time_str)
    selected_rooms = select_exhibits(rooms, effective_times, time_budget)

    generate_itinerary(g, rooms, effective_times, selected_rooms)

if __name__ == "__main__":
        main()