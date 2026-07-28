from pydantic import BaseModel


class User(BaseModel):
    login: str


class PullRequest(BaseModel):
    number: int
    title: str
    user: User


class Repository(BaseModel):
    full_name: str


class GitHubWebhook(BaseModel):
    action: str
    repository: Repository
    pull_request: PullRequest