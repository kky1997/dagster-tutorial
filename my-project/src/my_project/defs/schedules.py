import dagster as dg


# Set a schedule to run, which will materilise the assets
# below is scheduled for every day at midnight
@dg.schedule(cron_schedule="0 0 * * *", target="*")
def tutorial_schedule(
    context: dg.ScheduleEvaluationContext,
) -> dg.RunRequest | dg.SkipReason:
    return dg.SkipReason(
        "Skipping. Change this to return a RunRequest to launch a run."
    )