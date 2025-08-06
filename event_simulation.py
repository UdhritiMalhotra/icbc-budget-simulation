import random
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# CONFIGURATION
# ----------------------------

NUM_SIMULATIONS = 1000
EXPECTED_ATTENDANCE = 400
ATTENDANCE_STD_DEV = 30

hotel_options = {
    "Delta": {"cost_per_room": 250, "marriott": True, "capacity": 50},
    "Residence Inn": {"cost_per_room": 200, "marriott": True, "capacity": 60},
    "Comfort Suites": {"cost_per_room": 180, "marriott": False, "capacity": 70}
}

event_options = {
    "Trivia Night": {"fixed_cost": 1200, "prob_success": 0.7, "extra_revenue_per_school": 1000, "expected_new_schools": 3},
    "Karaoke Night": {"fixed_cost": 900, "prob_success": 0.5, "extra_revenue_per_school": 1000, "expected_new_schools": 2}
}

MARROTT_ROOM_PERCENTAGE_MIN = 0.7

# ----------------------------
# SIMULATE ONE FULL EVENT PLAN
# ----------------------------

def simulate_one_run():
    actual_attendance = int(np.random.normal(EXPECTED_ATTENDANCE, ATTENDANCE_STD_DEV))
    required_rooms = int(actual_attendance / 4)

    marriott_rooms_needed = int(required_rooms * MARROTT_ROOM_PERCENTAGE_MIN)
    non_marriott_rooms = required_rooms - marriott_rooms_needed

    booked_rooms = {}
    total_cost = 0
    rooms_to_fill = required_rooms

    for name, h in hotel_options.items():
        if h["marriott"]:
            rooms = min(h["capacity"], marriott_rooms_needed)
        else:
            rooms = min(h["capacity"], non_marriott_rooms)

        booked_rooms[name] = rooms
        rooms_to_fill -= rooms
        total_cost += rooms * h["cost_per_room"]

    if rooms_to_fill > 0:
        return None  # Not enough rooms available

    results = {}
    for event_name, e in event_options.items():
        success = random.random() < e["prob_success"]
        new_schools = e["expected_new_schools"] if success else 0
        revenue = new_schools * e["extra_revenue_per_school"]
        net_gain = revenue - e["fixed_cost"]
        results[event_name] = net_gain

    best_event = max(results, key=results.get)
    total_net = results[best_event]
    final_budget = -total_cost + total_net
    return final_budget

# ----------------------------
# RUN SIMULATION & PLOT RESULTS
# ----------------------------

def run_simulations():
    results = []

    for _ in range(NUM_SIMULATIONS):
        result = simulate_one_run()
        if result is not None:
            results.append(result)

    print(f"\n✅ Ran {len(results)} successful simulations.")
    print(f"Mean final budget: ${np.mean(results):.2f}")
    print(f"Median final budget: ${np.median(results):.2f}")
    print(f"95% Confidence Interval: ${np.percentile(results, 2.5):.2f} to ${np.percentile(results, 97.5):.2f}")

    # Plot results
    plt.hist(results, bins=40, edgecolor='black')
    plt.title("Distribution of Final Budget Outcomes")
    plt.xlabel("Final Net Budget ($)")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("budget_distribution.png")
    print("📊 Saved histogram to budget_distribution.png")
    plt.show()

if __name__ == "__main__":
    run_simulations()