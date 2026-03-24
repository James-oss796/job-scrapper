def validate_jobs(jobs):
    valid = []
    invalid = []

    for job in jobs:
        if job["title"] and job["company"]:
            valid.append(job)
        else:
            invalid.append(job)

    return valid, invalid