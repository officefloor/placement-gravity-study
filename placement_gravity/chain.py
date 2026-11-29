"""Measure one chain of a degradation-harness run: every checkpoint's addition (PLAN.md §4).

A chain is a branch ``evolve/<run>/<strategy>/<arm>/chain<n>``. Each checkpoint k is a commit
``cpNN agent <id>`` (the agent's change) followed by ``cpNN reset <id>`` (the harness's capture).
The addition of checkpoint k is the diff from the agent commit's parent to the agent commit,
restricted to production Java (``src/main/java``). The wiring of the OfficeFloor arm is read from
``src/main/resources/officefloor/**/*.yml`` at both ends of the same diff.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from . import refactor, shape

ROOT = Path(__file__).resolve().parent.parent
CLASSPATH = f"{ROOT / 'lib' / 'officefloorslim.jar'}:{ROOT / 'instrument' / 'classes'}"
JAVA_SRC = "src/main/java/"
WIRING = "src/main/resources/officefloor/"
AGENT = re.compile(r"^cp(\d+) agent (\S+)$")
RESET = re.compile(r"^cp(\d+) reset (\S+)$")


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True,
                          text=True).stdout


@dataclass
class Checkpoint:
    cp: int
    rule: str
    commit: str
    parent: str
    noop: bool = False


def checkpoints(repo: Path, branch: str, base_ref: str) -> list[Checkpoint]:
    """The agent commit of each checkpoint. A checkpoint with a reset commit but no agent commit is a
    no-op (the agent changed nothing; the harness makes no empty commit): its addition is empty."""
    base = git(repo, "merge-base", branch, base_ref).strip()
    agents, resets = {}, {}
    for line in git(repo, "log", "--reverse", "--format=%H %P %s", f"{base}..{branch}").splitlines():
        sha, rest = line.split(" ", 1)
        parent, subject = rest.split(" ", 1)
        if m := AGENT.match(subject):
            agents[int(m.group(1))] = Checkpoint(int(m.group(1)), m.group(2), sha, parent.split()[0])
        elif m := RESET.match(subject):
            resets[int(m.group(1))] = (m.group(2), parent.split()[0])
    for cp, (rule, parent) in resets.items():
        if cp not in agents:
            agents[cp] = Checkpoint(cp, rule, parent, parent, noop=True)
    return [agents[k] for k in sorted(agents)]


def changed_java(repo: Path, a: str, b: str, java_src: str = JAVA_SRC
                 ) -> list[tuple[str | None, str | None]]:
    """(before path, after path) for every production .java file the diff a..b touches."""
    pairs = []
    for line in git(repo, "diff", "--name-status", "-M", a, b, "--", java_src).splitlines():
        parts = line.split("\t")
        status = parts[0]
        if status.startswith("R"):
            old, new = parts[1], parts[2]
        elif status == "A":
            old, new = None, parts[1]
        elif status == "D":
            old, new = parts[1], None
        else:
            old = new = parts[1]
        if (old or new).endswith(".java"):
            pairs.append((old, new))
    return pairs


#: A line that is only brackets and punctuation, or only a comment: not code.
_NOT_CODE = re.compile(r"^[\s{}()\[\];,]*$|^\s*(//|/\*|\*)")


def lines_added(repo: Path, a: str, b: str, java_src: str, wiring_root: str) -> dict:
    """The code lines the diff a..b adds (logic or organisation, PLAN.md 4.9): in production Java,
    every added line that is not blank, only brackets and punctuation, or only a comment (``java``),
    those of them that are ``import`` or ``package`` lines (``imports``); and in the wiring, every
    added line that is neither blank nor only a comment (``wiring``). A changed line is an added
    line, as in the diff."""
    out = {"java": 0, "imports": 0, "wiring": 0}
    for root, key in ((java_src, "java"), (wiring_root, "wiring")):
        path = ""
        for line in git(repo, "diff", "-U0", "-M", a, b, "--", root).splitlines():
            if line.startswith("+++ "):
                path = line[6:]
            elif line.startswith("+") and not line.startswith("+++"):
                text = line[1:]
                if key == "java" and path.endswith(".java") and not _NOT_CODE.match(text):
                    out["java"] += 1
                    out["imports"] += text.lstrip().startswith(("import ", "package "))
                elif key == "wiring" and path.endswith((".yml", ".yaml")) and text.split("#", 1)[0].strip():
                    out["wiring"] += 1
    return out


def materialise(repo: Path, rev: str, path: str, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = subprocess.run(["git", "-C", str(repo), "show", f"{rev}:{path}"], check=True,
                          capture_output=True).stdout
    dest.write_bytes(data)
    return dest


def materialise_many(repo: Path, rev: str, paths: list[str], dest: Path) -> None:
    """Many files at rev under dest, by one ``git cat-file --batch``."""
    if not paths:
        return
    req = "".join(f"{rev}:{p}\n" for p in paths).encode()
    out = subprocess.run(["git", "-C", str(repo), "cat-file", "--batch"], input=req, check=True,
                         capture_output=True).stdout
    i = 0
    for p in paths:
        nl = out.index(b"\n", i)
        head = out[i:nl].split()
        if len(head) < 3 or head[1] == b"missing":
            i = nl + 1
            continue
        size = int(head[2])
        f = dest / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(out[nl + 1:nl + 1 + size])
        i = nl + 1 + size + 1


def flows(repo: Path, rev: str, root: str = WIRING, paths: list | None = None) -> list[list[str]]:
    """The OfficeFloor control flows at rev (H1, PLAN.md 4.2a): per wiring file, the simple names of
    the classes it wires. A request's functions are the classes of its file, joined by ``next`` and
    ``outputs``, not by Java calls. None for an arm without wiring. ``paths``, if given, receives
    each flow's wiring file in the same order (the container of PLAN.md 4.2g is the file)."""
    out = []
    for f in git(repo, "ls-tree", "-r", "--name-only", rev, "--", root).splitlines():
        if f.endswith((".yml", ".yaml")):
            names = []
            for line in git(repo, "show", f"{rev}:{f}").splitlines():
                m = re.match(r"\s*class:\s*([\w.$]+)", line.split("#", 1)[0])
                if m:
                    names.append(m.group(1).split(".")[-1].split("$")[-1])
            if names:
                out.append(sorted(set(names)))
                if paths is not None:
                    paths.append(f)
    return out


def extract(repo: Path, rev: str, java_src: str, dest: Path) -> Path:
    """The production Java tree at rev, under dest. Empty where rev has none (a stack's empty base)."""
    dest.mkdir(parents=True, exist_ok=True)
    if git(repo, "ls-tree", "-r", "--name-only", rev, "--", java_src).strip():
        archive = subprocess.run(["git", "-C", str(repo), "archive", rev, java_src],
                                 check=True, capture_output=True).stdout
        subprocess.run(["tar", "-x", "-C", str(dest)], input=archive, check=True)
    return dest


def wired_types(repo: Path, rev: str, root: str = WIRING) -> set[str]:
    """The simple names of the classes the OfficeFloor wiring at rev declares (``class:`` entries):
    their public methods are functions whose parameters the framework injects."""
    out = set()
    for f in git(repo, "ls-tree", "-r", "--name-only", rev, "--", root).splitlines():
        if f.endswith((".yml", ".yaml")):
            for line in git(repo, "show", f"{rev}:{f}").splitlines():
                m = re.match(r"\s*class:\s*([\w.$]+)", line.split("#", 1)[0])
                if m:
                    out.add(m.group(1).split(".")[-1])
    return out


#: An OfficeFloor endpoint is a wiring file under ``rest/`` named for its path and HTTP method.
ENDPOINT_FILE = re.compile(r"\.(GET|POST|PUT|DELETE|PATCH|HEAD|OPTIONS)\.ya?ml$")
#: A Spring endpoint is a method with a request mapping; ``@RequestMapping`` on a class only gives
#: the path's prefix and is not one.
SPRING_MAPPING = re.compile(r"@(Get|Post|Put|Delete|Patch|Request)Mapping\b")
TYPE_DECLARATION = re.compile(r"(class|interface|record|enum)\s+\w+")


def spring_mappings(text: str) -> int:
    """The method mappings in one Java file: each mapping annotation whose next declaration (past
    the annotation's own arguments, other annotations and comments) is not a type's."""
    code = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    code = re.sub(r"//[^\n]*", "", code)
    code = re.sub(r'"(?:\\.|[^"\\])*"', '""', code)          # strings cannot hide a brace or an @

    def skip(k: int) -> int:
        """Past whitespace and annotations, with their bracketed arguments, from k."""
        while True:
            while k < len(code) and code[k].isspace():
                k += 1
            m = re.match(r"@\s*[\w.]+", code[k:])
            if not m or code[k:].startswith("@interface"):
                return k
            k += m.end()
            while k < len(code) and code[k].isspace():
                k += 1
            if k < len(code) and code[k] == "(":
                depth = 0
                while k < len(code):
                    depth += {"(": 1, ")": -1}.get(code[k], 0)
                    k += 1
                    if depth == 0:
                        break

    n = 0
    for m in SPRING_MAPPING.finditer(code):
        k = skip(m.start())
        n += not TYPE_DECLARATION.match(re.sub(r"^((public|protected|private|abstract|final|static|sealed)\s+)*", "",
                                               code[k:k + 200]))
    return n


OPENAPI_METHODS = ("get", "put", "post", "delete", "patch", "head", "options")


def api_interface(tag: str) -> str:
    """The interface openapi-generator names for an operation's first tag: ``owners`` ->
    ``OwnersApi``, ``pet-types`` -> ``PetTypesApi``."""
    return "".join(p[:1].upper() + p[1:] for p in re.split(r"[^A-Za-z0-9]+", tag) if p) + "Api"


def endpoints(repo: Path, rev: str, java_src: str, root: str = WIRING) -> dict:
    """The REST endpoints at rev (PLAN.md 9 row 140): their number and the classes that handle them.
    OfficeFloor: each wiring file under ``rest/`` named ``<path>.<METHOD>.yml``, handled by the
    classes its ``class:`` entries name. Spring, as a Spring application declares them, both ways:
    each method annotation ``@GetMapping`` ... ``@PatchMapping``, or ``@RequestMapping`` naming a
    method, in the production Java, handled by the class of its file; and each operation (path and
    method) of an OpenAPI document among the production resources (a YAML or JSON file declaring
    ``openapi:`` or ``swagger:``) whose generated interface (``<Tag>Api``, its first tag) a class
    implements, handled by that class. An operation no class implements is not counted: it is
    documentation (OfficeFloor's document repeats the endpoints its wiring declares)."""
    import yaml
    n, handlers = 0, set()
    resources = str(Path(java_src.rstrip("/")).parent / "resources")
    api_tags: list[str] = []
    for f in git(repo, "ls-tree", "-r", "--name-only", rev, "--", resources).splitlines():
        if not f.endswith((".yml", ".yaml", ".json")) or "/officefloor/" in f:
            continue
        text = git(repo, "show", f"{rev}:{f}")
        if not re.search(r'^\s*"?(openapi|swagger)"?\s*:', text, re.M):
            continue
        try:
            doc = yaml.safe_load(text) or {}
        except yaml.YAMLError:
            continue
        if not isinstance(doc, dict) or not ("openapi" in doc or "swagger" in doc):
            continue
        for ops in (doc.get("paths") or {}).values():
            for m, op in (ops or {}).items() if isinstance(ops, dict) else []:
                if m.lower() in OPENAPI_METHODS:
                    tags = (op or {}).get("tags") or ["default"]
                    api_tags.append(api_interface(str(tags[0])))
    if api_tags:
        # an operation is served only where a class implements its generated interface; a document
        # no class implements (OfficeFloor's, which documents the endpoints its wiring declares)
        # adds none
        impl = subprocess.run(["git", "-C", str(repo), "grep", "-n", "-E", r"implements\b", rev, "--", java_src],
                              capture_output=True, text=True).stdout
        served: dict[str, set[str]] = {}
        for line in impl.splitlines():
            parts = line.split(":", 3)
            if len(parts) == 4 and parts[1].endswith(".java"):
                for api in re.findall(r"\b(\w+Api)\b", parts[3].split("implements", 1)[-1]):
                    served.setdefault(api, set()).add(Path(parts[1]).stem)
        for api in api_tags:
            if api in served:
                n += 1
                handlers |= served[api]
    for f in git(repo, "ls-tree", "-r", "--name-only", rev, "--", root.rstrip("/") + "/rest").splitlines():
        if ENDPOINT_FILE.search(f):
            n += 1
            for line in git(repo, "show", f"{rev}:{f}").splitlines():
                m = re.match(r"\s*class:\s*([\w.$]+)", line.split("#", 1)[0])
                if m:
                    handlers.add(m.group(1).split(".")[-1].split("$")[-1])
    found = subprocess.run(["git", "-C", str(repo), "grep", "-l", "-E",
                            r"@(Get|Post|Put|Delete|Patch|Request)Mapping", rev, "--", java_src],
                           capture_output=True, text=True).stdout
    for line in found.splitlines():
        path = line.split(":", 1)[-1]               # rev:path
        if path.endswith(".java"):
            k = spring_mappings(git(repo, "show", f"{rev}:{path}"))
            if k:
                n += k
                handlers.add(Path(path).stem)
    return {"endpoints": n, "handlers": sorted(handlers)}


def wiring(repo: Path, rev: str, root: str = WIRING) -> dict:
    """The OfficeFloor wiring at rev (``parse_wiring``). Zero for an arm without wiring files."""
    files = [f for f in git(repo, "ls-tree", "-r", "--name-only", rev, "--", root).splitlines()
             if f.endswith((".yml", ".yaml"))]
    return parse_wiring({f: git(repo, "show", f"{rev}:{f}") for f in files})


def parse_wiring(texts: dict[str, str]) -> dict:
    """Nodes, edges and lines of wiring files (path -> text). A node is a ``class:`` entry; an edge
    is a ``next:`` or an entry of an ``outputs:`` map; a line is a line that is neither blank nor only
    a comment. ``largest_lines`` is the line count of the file with the most (PLAN.md §4.5).
    ``links``: each edge as ``file|from|to``, the node it leaves and the node it names, once however
    many outputs join the two (H5's flow links, PLAN.md 4.2c). ``link_from``: for each link, the
    node's class (simple name), its ``method:`` if given, and the output it leaves by (None for
    ``next:``), so that its weight can be read from the Java (H5's weights, 24 November 2026)."""
    nodes = edges = lines = 0
    largest, largest_lines = None, 0
    links: set[str] = set()
    link_from: dict[str, dict] = {}
    for f in sorted(texts):
        in_outputs = None
        own = 0
        node = None
        cls: dict[str, str] = {}
        meth: dict[str, str] = {}
        pending: list[tuple[str, str, str | None]] = []
        for raw in texts[f].splitlines():
            line = raw.split("#", 1)[0].rstrip()
            if not line.strip():
                continue
            own += 1
            indent = len(line) - len(line.lstrip())
            key = line.strip()
            if in_outputs is not None and indent <= in_outputs:
                in_outputs = None
            if indent == 0 and key.endswith(":"):
                node = key[:-1].strip()
            if key.startswith("class:"):
                nodes += 1
                cls[node] = key.split(":", 1)[1].strip().split(".")[-1].split("$")[-1]
            elif key.startswith("method:") and in_outputs is None:
                meth[node] = key.split(":", 1)[1].strip()
            elif key.startswith("next:"):
                edges += 1
                link = f"{f}|{node}|{key.split(':', 1)[1].strip()}"
                links.add(link)
                pending.append((link, node, None))
            elif key.startswith("outputs:"):
                in_outputs = indent
            elif in_outputs is not None and ":" in key:
                edges += 1
                link = f"{f}|{node}|{key.split(':', 1)[1].strip()}"
                links.add(link)
                pending.append((link, node, key.split(":", 1)[0].strip()))
        for link, n, out in pending:
            link_from.setdefault(link, {"class": cls.get(n), "method": meth.get(n), "output": out})
        lines += own
        if own > largest_lines:
            largest, largest_lines = f, own
    return {"files": len(texts), "nodes": nodes, "edges": edges, "lines": lines,
            "largest_file": largest, "largest_lines": largest_lines, "links": sorted(links),
            "link_from": link_from}


#: A Java token, for the system's size against a context window (PLAN.md 4.2f): comments and
#: whitespace are dropped; a string, text block or character literal is one token, as is each
#: identifier, keyword, number and operator or separator.
_TOKEN = re.compile(r'"""(?:.|\n)*?"""|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|[A-Za-z_$][\w$]*'
                    r'|\d[\w.]*|>>>=|<<=|>>=|>>>|->|::|\+\+|--|&&|\|\||[=!<>+\-*/%&|^]=|\.\.\.|\S')


def java_tokens(text: str) -> int:
    """The tokens of a Java source text (an approximation of a lexer: strings before comments, so a
    "//" inside a string is not a comment)."""
    out, i = 0, 0
    for m in re.finditer(r'"""(?:.|\n)*?"""|"(?:\\.|[^"\\\n])*"|/\*.*?\*/|//[^\n]*', text, re.S):
        out += len(_TOKEN.findall(text[i:m.start()]))
        if not m.group().startswith("/"):
            out += 1
        i = m.end()
    return out + len(_TOKEN.findall(text[i:]))


def tree_places(repo: Path, cps: list, work: Path, java_src: str, wiring_root: str, light: bool,
                keep, shapes: list[str]) -> dict:
    """Per unit, the places of the production tree before it: {"files": {path: record}, "flows":
    [...]}. A checkpoint chain indexes its whole tree at k - 1 (already extracted for the shape). A
    history keeps one index running: the whole tree before its first unit, then, before each later
    unit, the files that differ between the previous unit's parent and this one's (whatever came
    between, merges and commits that are not units included), so the index is the tree at each
    unit's parent."""
    listing, removed = [], {}
    if not light:
        listing = [f"{line.split(chr(9))[0]}\t{line.split(chr(9))[1]}" for line in shapes]
    else:
        prev = None
        for c in cps:
            unit = f"cp{c.cp:02d}"
            d = work / unit / "places"
            if prev is None:
                paths = [p for p in git(repo, "ls-tree", "-r", "--name-only", c.parent).splitlines()
                         if p.endswith(".java") and (keep is None or keep(p))]
                gone = []
            elif prev == c.parent:
                paths, gone = [], []
            else:
                pairs = changed_java(repo, prev, c.parent, java_src)
                paths = [n for _, n in pairs if n and (keep is None or keep(n))]
                gone = [o for o, n in pairs if o and o != n]
            materialise_many(repo, c.parent, paths, d)
            removed[unit] = gone
            listing.append(f"{unit}\t{d}")
            prev = c.parent
    (work / "places.tsv").write_text("\n".join(listing) + "\n")
    subprocess.run(["java", "-cp", CLASSPATH, "Pull", "--places", str(work / "places.tsv"),
                    str(work / "places.jsonl")], check=True)
    by_unit: dict[str, dict] = {}
    roots = {line.split("\t")[0]: Path(line.split("\t")[1]) for line in listing}
    for r in (json.loads(l) for l in (work / "places.jsonl").read_text().splitlines() if l):
        # the file's tokens, so the tree's size can be read against a context window (PLAN.md 4.2f)
        src = roots[r["unit"]] / r["path"]
        r["tokens"] = java_tokens(src.read_text(errors="replace")) if src.exists() else 0
        by_unit.setdefault(r["unit"], {})[r["path"]] = r
    out, running = {}, {}
    for c in cps:
        unit = f"cp{c.cp:02d}"
        if light:
            for p in removed.get(unit, []):
                running.pop(p, None)
            running.update(by_unit.get(unit, {}))
            files = dict(running)
        else:
            files = by_unit.get(unit, {})
        flow_files: list[str] = []
        out[unit] = {"files": files,
                     "flows": [] if light else flows(repo, c.parent, wiring_root, flow_files),
                     "flow_files": flow_files}
    return out


#: No wiring: an arm, or a history, without OfficeFloor configuration.
NO_WIRING = {"files": 0, "nodes": 0, "edges": 0, "lines": 0, "largest_file": None, "largest_lines": 0,
             "links": [], "link_from": {}}


def measure(repo: Path, branch: str, base_ref: str, work: Path, java_src: str = JAVA_SRC,
            wiring_root: str = WIRING, cps: list[Checkpoint] | None = None,
            keep=None) -> dict:
    """Run the instrument over every checkpoint of the chain; returns the parsed records.
    ``java_src`` and ``wiring_root`` are the stack's production Java and OfficeFloor wiring roots
    (the petclinic layout by default; a ui stack declares its own in ``stack.yaml``)."""
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    # A history (PLAN.md 3.2, 3.3) gives its own units (``cps``) and the files that count
    # (``keep``). It is read light: the tree before a unit is the before versions of the files it
    # changes, not the whole repository, and there is no amount, wiring or literature pass.
    light = cps is not None
    cps = cps if light else checkpoints(repo, branch, base_ref)
    manifest, amounts, wires, shapes, ends = [], [], {}, [], {}
    wire_changes: dict[str, list] = {}
    # the production Java files each unit changes that existed before it (modified, renamed or
    # deleted): with the wiring files, the existing files a change has to go back into (H4)
    java_existing: dict[str, int] = {}
    java_changed: dict[str, list] = {}   # every production Java file a unit changes: [before, after]
    added_lines: dict[str, dict] = {}
    for c in cps:
        unit = f"cp{c.cp:02d}"
        java_existing[unit] = 0
        java_changed[unit] = []
        if not light and not c.noop:      # logic and organisation (PLAN.md 4.9): corpus A only
            added_lines[unit] = lines_added(repo, c.parent, c.commit, java_src, wiring_root)
        for old, new in changed_java(repo, c.parent, c.commit, java_src):
            if keep and not keep(new or old):
                continue
            java_existing[unit] += old is not None
            java_changed[unit].append([old, new])
            path = new or old
            before = (str(materialise(repo, c.parent, old, work / unit / "before" / old))
                      if old else "-")
            after = (str(materialise(repo, c.commit, new, work / unit / "after" / new))
                     if new else "-")
            manifest.append(f"{unit}\t{path}\t{before}\t{after}\t{old or '-'}")
        if light:
            (work / unit / "before").mkdir(parents=True, exist_ok=True)
            shapes.append(f"{unit}\t{work / unit / 'before'}\t-")
            wires[unit] = {"before": NO_WIRING, "after": NO_WIRING}
            wire_changes[unit] = []
            continue
        tree = extract(repo, c.commit, java_src, work / unit / "tree")
        amounts.append(f"{unit}\t{tree}")
        # the tree at k - 1 (the agent commit's parent), for the hosts' shape before the addition
        prior = extract(repo, c.parent, java_src, work / unit / "prior")
        shapes.append(f"{unit}\t{prior}\t{','.join(sorted(wired_types(repo, c.parent, wiring_root))) or '-'}")
        wires[unit] = {"before": wiring(repo, c.parent, wiring_root),
                       "after": wiring(repo, c.commit, wiring_root)}
        ends[unit] = endpoints(repo, c.commit, java_src, wiring_root)   # PLAN.md 9 row 140
        # the wiring files this checkpoint changes (status, path), for reopening (PLAN.md 4.4)
        wire_changes[unit] = [] if c.noop else [
            [line.split("\t")[0][0], line.split("\t")[-1]]
            for line in git(repo, "diff", "--name-status", c.parent, c.commit, "--", wiring_root).splitlines()
            if line.split("\t")[-1].endswith((".yml", ".yaml"))]
    (work / "manifest.tsv").write_text("\n".join(manifest) + "\n")
    # RefactoringMiner at each agent commit, and the injected (wired) types, as hints
    real = [(f"cp{c.cp:02d}", c.commit) for c in cps if not c.noop]
    found = refactor.run(repo, real, work / "refactorings.jsonl")
    hint_lines = []
    for f in found:
        hint_lines += refactor.hints(f)
    for c in ([] if light else cps):
        for t in sorted(wired_types(repo, c.commit, wiring_root)):
            hint_lines.append(f"cp{c.cp:02d}\tinjected\t{t}")
    (work / "hints.tsv").write_text("\n".join(hint_lines) + "\n")
    # a guard: every path a hint names must be a path of the manifest (or the hint can never apply)
    paths = {p for line in manifest for p in (line.split("\t")[1], line.split("\t")[4])}
    unmatched = 0
    for h in hint_lines:
        f = h.split("\t")
        if f[1] in ("method", "type"):
            named = [f[2], f[4]]
        elif f[1] == "moved":
            named = [f[2]]
        elif f[1] == "rename" and f[2] != "member":
            named = [f[3]]
        else:
            named = []
        unmatched += any(p not in paths for p in named)
    # the chain's base (where it leaves base_ref): the amount added is read from it (PLAN.md 4.6)
    if not light:
        base = git(repo, "merge-base", branch, base_ref).strip()
        amounts.append(f"base\t{extract(repo, base, java_src, work / 'base' / 'tree')}")
    (work / "amount.tsv").write_text("\n".join(amounts) + "\n")
    subprocess.run(["java", "-cp", CLASSPATH, "Pull", str(work / "manifest.tsv"),
                    str(work / "hints.tsv"), str(work / "pull.jsonl")], check=True)
    subprocess.run(["java", "-cp", CLASSPATH, "Pull", "--amount", str(work / "amount.tsv"),
                    str(work / "amount.jsonl")], check=True)
    # choice (H1, PLAN.md 4.2a): the places of the tree before each checkpoint, by the types they
    # hold and the calls they make, and (OfficeFloor) the flows its wiring declares
    places = tree_places(repo, cps, work, java_src, wiring_root, light, keep, shapes)
    (work / "shape.tsv").write_text("\n".join(shapes) + "\n")
    shaped = shape.run(work / "shape.tsv", work / "shape.jsonl")
    trees = {line.split("\t")[0]: Path(line.split("\t")[1]) for line in shapes}
    methods = shape.complete(shaped, trees)
    if not light:
        from . import literature
        literature.attach(methods, trees)   # the literature's shape measures, per method and class
    records = [json.loads(l) for l in (work / "pull.jsonl").read_text().splitlines() if l]
    amount = {r["unit"]: r for r in
              (json.loads(l) for l in (work / "amount.jsonl").read_text().splitlines() if l)}
    if light:   # no amount is read on a history
        amount = {f"cp{c.cp:02d}": {"positions": 0, "methods": 0} for c in cps}
    return {"checkpoints": [c.__dict__ for c in cps], "records": records, "amount": amount,
            "wiring": wires, "wiring_changes": wire_changes, "endpoints": ends, "java_existing": java_existing,
            "lines_added": added_lines, "java_changed": java_changed,
            "refactorings": found, "hints": len(hint_lines),
            "shape": methods, "shape_problems": [r for r in shaped if r["kind"] == "problem"],
            "hints_unmatched": unmatched, "places": places}
