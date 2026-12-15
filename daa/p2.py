# Implement job sequencing with deadlines using a greedy method.

jobs = [
    ('A', 2, 100),
    ('B', 1, 19),
    ('C', 2, 27),
    ('D', 1, 25),
    ('E', 3, 15)
]

# Sort jobs by descending profit
jobs.sort(key=lambda job: job[2], reverse=True)

max_deadline = max(job[1] for job in jobs)
slots = [None] * (max_deadline + 1)
total_profit = 0

for job_id, deadline, profit in jobs:
    # Find the latest available slot
    for t in range(min(deadline, max_deadline), 0, -1):
        if slots[t] is None:
            slots[t] = job_id
            total_profit += profit
            break

scheduled_jobs = [job for job in slots[1:] if job is not None]

print("Scheduled jobs:", *scheduled_jobs)
print("Maximum profit:", total_profit)


# The goal is to schedule jobs to maximize the total profit while completing each job before its deadline.
# 1. Greedy approach
# Assume each job takes one unit of time.
# 1. Sort all jobs in descending order of profit.
# 2. For each job, find the latest available time slot on or before its deadline.
# 3. If a slot is available, schedule the job and add its profit.
# 4. If no slot is available, skip the job.