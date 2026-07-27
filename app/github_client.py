from github import Github
from app.config import GITHUB_TOKEN

github = Github(GITHUB_TOKEN)


def get_repo(repo_name: str):
    return github.get_repo(repo_name)