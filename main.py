"""Macros do MkDocs (mkdocs-macros-plugin).

Disponibiliza no Markdown a macro {{ nb() }}: descobre automaticamente o
notebook do capítulo da página atual e devolve a URL dele no GitHub.
Uso nos arquivos docs/capNN.md:

    [Notebook do capítulo]({{ nb() }})

    # ou, para referenciar outro capítulo:
    [Notebook do cap. 4]({{ nb("cap04") }})
"""

import glob
import os
import posixpath

DEFAULT_BRANCH = "main"


def _notebook_path(chapter: str) -> str | None:
    """Caminho relativo do notebook do capítulo, ex.: cap04_*/04_*.ipynb."""
    for folder in sorted(glob.glob(f"{chapter}_*")):
        for path in sorted(glob.glob(os.path.join(folder, "*.ipynb"))):
            if ".ipynb_checkpoints" not in path:
                return path.replace(os.sep, "/")
    return None


def define_env(env):
    repo_url = (env.conf.get("repo_url") or "").rstrip("/")

    @env.macro
    def nb(chapter: str = "") -> str:
        """URL do notebook do capítulo no GitHub (detecta o capítulo da página)."""
        if not chapter:
            src = posixpath.basename(env.page.file.src_path or "")
            chapter = src.removesuffix(".md").split("_")[0]

        notebook = _notebook_path(chapter)
        if notebook:
            return f"{repo_url}/blob/{DEFAULT_BRANCH}/{notebook}"

        # Sem notebook: cai para a pasta do capítulo (existe por causa do .gitkeep).
        folders = sorted(glob.glob(f"{chapter}_*"))
        if folders:
            return f"{repo_url}/tree/{DEFAULT_BRANCH}/{folders[0].replace(os.sep, '/')}"
        return repo_url
