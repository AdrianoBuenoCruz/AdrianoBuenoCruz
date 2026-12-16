"""Atualiza a atividade do Gestor Agro e os indicadores públicos do perfil."""

from datetime import datetime
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen

OWNER = "AdrianoBuenoCruz"
PROJECTS = (("gestao-agro", "Gestor Agro"),)
START = "<!-- projetos:auto:start -->"
END = "<!-- projetos:auto:end -->"


def api(path):
    url = "https://api.github.com/" + path
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-readme-updater",
    }
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=15) as response:
        return json.load(response)


def latest_commit(repo):
    commits = api(f"repos/{OWNER}/{repo}/commits?per_page=1")
    if not commits:
        raise RuntimeError(f"Sem commits públicos: {repo}")
    commit = commits[0]
    date = datetime.fromisoformat(
        commit["commit"]["committer"]["date"].replace("Z", "+00:00")
    )
    message = commit["commit"]["message"].splitlines()[0].strip()
    message = re.sub(r"\s+", " ", message)[:90]
    return date, f"- {date:%d/%m/%Y} · [{dict(PROJECTS)[repo]}]({commit['html_url']}) — {escape(message)}"


STATS_START = "<!-- perfil:stats:start -->"
STATS_END = "<!-- perfil:stats:end -->"


def public_names():
    names = set()
    page = 1
    while True:
        repos = api(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        names.update(r["name"] for r in repos if r.get("private") is False
                     and r["owner"]["login"].lower() == OWNER.lower())
        if len(repos) < 100:
            return names
        page += 1


def update_stats(readme):
    if readme.count(STATS_START) != 1 or readme.count(STATS_END) != 1:
        raise ValueError("Seção de estatísticas ausente ou duplicada")
    public = public_names()
    if OWNER not in public:
        raise ValueError("Lista pública incompleta")
    links = set(re.findall(r"https://github.com/" + OWNER + r"/([a-zA-Z0-9_.-]+)", readme))
    selected = (links & public) - {OWNER}
    languages = {}
    for name in sorted(selected):
        sizes = api(f"repos/{OWNER}/{name}/languages")
        if sizes:
            lang = max(sizes, key=sizes.get)
            languages[lang] = languages.get(lang, 0) + 1
    summary = f"**{len(public)}** repositórios públicos · **{len(selected)}** projetos em destaque"
    if languages:
        order = sorted(languages.items(), key=lambda item: (-item[1], item[0]))
        summary += "\n\nLinguagem principal por projeto · " + " · ".join(
            f"{escape(lang)} **{count}**" for lang, count in order)
    before, rest = readme.split(STATS_START)
    _, after = rest.split(STATS_END)
    return before + STATS_START + "\n" + summary + "\n" + STATS_END + after


def main():
    readme_path = Path("README.md")
    readme = readme_path.read_text(encoding="utf-8")
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise RuntimeError("Marcadores da seção automática não encontrados.")

    entries = [latest_commit(repo) for repo, _ in PROJECTS]
    entries.sort(key=lambda item: item[0], reverse=True)
    section = "\n" + "\n".join(line for _, line in entries) + "\n"
    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    updated = before + START + section + END + after
    try:
        updated = update_stats(updated)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"::warning::Estatísticas preservadas ({type(exc).__name__})")
    if updated != readme:
        readme_path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
