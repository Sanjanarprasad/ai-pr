from app.github_client import get_repo


def get_pr_files(repo_name: str, pr_number: int):

    repo = get_repo(repo_name)

    pr = repo.get_pull(pr_number)

    files = pr.get_files()

    return files