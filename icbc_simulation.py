import random
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# CONFIGURATION
# ----------------------------

NUM_SIMULATIONS = 1000

# School + Team assumptions
MEAN_SCHOOLS = 20
STD_SCHOOLS = 3
AVG_STREAMS_PER_SCHOOL = 2
COMPETITORS_PER_TEAM = 3
FINALISTS_PER_SCHOOL = 6  # avg number of competitors per school in Final Weekend
FACULTY_PER_SCHOOL = 1

# Fee structure (from ICBC doc)
SCHOOL_FEE = 315
FIRST_STREAM_FEE = 230
SUBSEQUENT_STREAM_FEE = 215
FINAL_COMPETITOR_FEE = 350
FACULTY_FEE = 250

# Sponsorship & merch
SPONSORSHIP_REVENUE = 6500 + 3000 + 3000  # KPMG + Chubb + Commerce
MERCH_MIN = 1000
MERCH_MAX = 2000

# Hotel cost assumptions
ROOM_COST = 225  # avg blended rate
ROOMS_PER_SCHOOL = 10  # Approximate based on 2 teams and 1 faculty per school

# Event cost (fixed)
TRIVIA_COST = 1200
KARAOKE_COST = 900

# ----------------------------
# SIMULATE ONE SCENARIO
# ----------------------------

def simulate_one_run():
    num_schools = max(5, int(np.random.normal(MEAN_SCHOOLS, STD_SCHOOLS)))
    total_teams = num_schools * AVG_STREAMS_PER_SCHOOL
    total_competitors = total_teams * COMPETITORS_PER_TEAM
    total_finalists = num_schools * FINALISTS_PER_SCHOOL
    total_faculty = num_schools * FACULTY_PER_SCHOOL

    # Preliminary round fees
    prelim_fees = (num_schools * SCHOOL_FEE) + \
                  (num_schools * FIRST_STREAM_FEE) + \
                  (num_schools * (AVG_STREAMS_PER_SCHOOL - 1) * SUBSEQUENT_STREAM_FEE)

    # Final weekend fees
    final_fees = (total_finalists * FINAL_COMPETITOR_FEE) + \
                 (total_faculty * FACULTY_FEE)

    # Random merch revenue
    merch = random.randint(MERCH_MIN, MERCH_MAX)

    # Total revenue
    total_revenue = prelim_fees + final_fees + SPONSORSHIP_REVENUE + merch

    # Total cost (hotels + event)
    total_rooms = num_schools * ROOMS_PER_SCHOOL
    hotel_cost = total_rooms * ROOM_COST
    event_cost = max(TRIVIA_COST, KARAOKE_COST)  # conservative

    total_cost = hotel_cost + event_cost

    net = total_revenue - total_cost
    return net

# ----------------------------
# RUN SIMULATIONS
# ----------------------------

results = [simulate_one_run() for _ in range(NUM_SIMULATIONS)]

mean_result = np.mean(results)
median_result = np.median(results)
conf_interval = (np.percentile(results, 2.5), np.percentile(results, 97.5))

# ----------------------------
# PLOT RESULTS
# ----------------------------

plt.figure(figsize=(10, 6))
plt.hist(results, bins=40, edgecolor='black', color='orange')
plt.title("Simulated Net Budget Outcomes for ICBC Event (N = 1000)")
plt.xlabel("Net Budget ($)")
plt.ylabel("Frequency")
plt.grid(True)
plt.tight_layout()
plt.show()

# 🟢 Add this AFTER the plot window closes
print(f"\n✅ Mean final net budget: ${mean_result:,.2f}")
print(f"✅ Median final net budget: ${median_result:,.2f}")
print(f"✅ 95% Confidence Interval: ${conf_interval[0]:,.2f} - ${conf_interval[1]:,.2f}")