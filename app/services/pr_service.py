from app.github_client import get_repo


def get_pr_files(repo_name: str, pr_number: int):

    repo = get_repo(repo_name)

    pr = repo.get_pull(pr_number)

    files = pr.get_files()

    changed_files = []

    for file in files:
        changed_files.append({
            "filename": file.filename,
            "status": file.status,
            "additions": file.additions,
            "deletions": file.deletions,
            "changes": file.changes,
            "patch": file.patch
        })

    return changed_files