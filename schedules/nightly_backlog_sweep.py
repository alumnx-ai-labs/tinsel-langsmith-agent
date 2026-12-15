from managed_deepagents import define_schedule

schedule = define_schedule(
    cron="0 22 * * *",
    timezone="America/Los_Angeles",
    prompt=(
        "Run the nightly returns-backlog sweep. List the open return requests, "
        "flag anything older than 7 days, and give a short summary."
    ),
)
