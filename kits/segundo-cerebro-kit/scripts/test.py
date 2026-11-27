#!/usr/bin/env python3
"""
test.py — self-test del kit. Sin dependencias.

No prueba que los archivos existan: prueba que el kit HACE lo que promete.
Si el badge de CI está en verde, estas 20 afirmaciones son ciertas hoy.

Uso:  python3 scripts/test.py
"""
import os, re, subprocess, sys, tempfile, shutil, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OK, FAIL = [], []

def check(nombre, cond, detalle=""):
    (OK if cond else FAIL).append(nombre)
    print(f"  {'✓' if cond else '✗'} {nombre}" + (f"  — {detalle}" if detalle and not cond else ""))

def run(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd or ROOT, shell=isinstance(cmd, str),
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

print("\n═══ self-test · segundo-cerebro-kit ═══\n")

# ── 1. Sintaxis ────────────────────────────────────────────────────────────
print("Sintaxis")
for f in sorted(os.listdir(os.path.join(ROOT, "scripts"))):
    if f.endswith(".sh"):
        rc, out = run(["bash", "-n", os.path.join(ROOT, "scripts", f)])
        check(f"bash -n scripts/{f}", rc == 0, out[:200])
for f in ("seed.py", "seed-codigo.py", "mini-grafo.py", "mini-grafo-codigo.py"):
    rc, out = run([sys.executable, "-m", "py_compile", os.path.join(ROOT, "demos", f)])
    check(f"py_compile demos/{f}", rc == 0, out[:200])

# ── 2. Los demos se regeneran ──────────────────────────────────────────────
print("\nGeneración de los demos")
rc, out = run([sys.executable, "demos/seed.py", "--clean"])
check("seed.py --clean corre", rc == 0, out[:300])
d1 = os.path.join(ROOT, "demos", "demo-1-wiki")
d2 = os.path.join(ROOT, "demos", "demo-2-wiki-grafo")
n1 = sum(1 for _, _, fs in os.walk(os.path.join(d1, "wiki")) for _ in fs)
n2raw = sum(1 for _, _, fs in os.walk(os.path.join(d2, "raw")) for _ in fs)
check("demo-1 tiene ≥20 páginas curadas", n1 >= 20, f"tiene {n1}")
check("demo-2 tiene ≥15 fuentes crudas", n2raw >= 15, f"tiene {n2raw}")
check("los DEMO.md sobreviven al --clean",
      os.path.isfile(os.path.join(d1, "DEMO.md")) and os.path.isfile(os.path.join(d2, "DEMO.md")))
check("demo-1 tiene UNA sola fuente cruda (el contraste con demo-2)",
      sum(1 for _, _, fs in os.walk(os.path.join(d1, "raw")) for _ in fs) == 1)

rc, out = run([sys.executable, "demos/seed-codigo.py"])
check("seed-codigo.py corre", rc == 0, out[:300])
d3 = os.path.join(ROOT, "demos", "demo-3-graft")
nts = sum(1 for _, _, fs in os.walk(d3) for f in fs if f.endswith(".ts"))
check("demo-3 tiene ≥18 archivos TypeScript", nts >= 18, f"tiene {nts}")

# ── 3. Lo sembrado a propósito sigue ahí ───────────────────────────────────
print("\nHallazgos sembrados para las demos")
check("el duplicado de entidad existe (renata + renata-quintal)",
      os.path.isfile(os.path.join(d1, "wiki/personas/renata.md")) and
      os.path.isfile(os.path.join(d1, "wiki/personas/renata-quintal.md")))
sonrisa = open(os.path.join(d1, "wiki/clientes/sonrisa-maya.md"), encoding="utf-8").read()
check("la contradicción de alcance está marcada, no resuelta",
      "Contradicción detectada" in sonrisa and "Sin resolver" in sonrisa)
pagalo = [p for p, _, fs in os.walk(os.path.join(d2, "raw")) for f in fs
          if "Pagalo" in open(os.path.join(p, f), encoding="utf-8").read()]
check("Pagalo MX aparece en ≥3 fuentes crudas", len(pagalo) >= 3, f"aparece en {len(pagalo)}")
wiki_txt = "".join(open(os.path.join(p, f), encoding="utf-8").read()
                   for p, _, fs in os.walk(os.path.join(d2, "wiki")) for f in fs)
check("Pagalo MX NO tiene página en el wiki (es el punto ciego)",
      not os.path.isfile(os.path.join(d2, "wiki/tecnico/pagalo-mx.md")))

# ── 4. El grafo encuentra lo que promete ───────────────────────────────────
print("\nmini-grafo.py")
out_dir = tempfile.mkdtemp()
rc, out = run([sys.executable, "../mini-grafo.py", "./raw", "--wiki", "./wiki",
               "--out", out_dir], cwd=d2)
check("corre sobre demo-2", rc == 0, out[:300])
rep_path = os.path.join(out_dir, "GRAPH_REPORT.md")
check("genera GRAPH_REPORT.md", os.path.isfile(rep_path))
check("genera graph.html", os.path.isfile(os.path.join(out_dir, "graph.html")))
rep = open(rep_path, encoding="utf-8").read() if os.path.isfile(rep_path) else ""
check("detecta Pagalo MX como punto ciego",
      "Pagalo MX" in rep and "punto ciego" in rep)
check("detecta Café Xtabentún (el prospecto con el mismo patrón)", "Xtabentún" in rep)
check("reporta huecos vs el wiki", "Huecos" in rep or "huecos" in rep)
check("declara la procedencia de las aristas",
      "co-ocurrencia observada" in rep)
m = re.search(r"(\d+) de los 10 nodos centrales no existen", rep)
check("cuantifica los puntos ciegos en el titular", bool(m),
      "no encontró el titular '<n> de los 10 nodos centrales'")
html = open(os.path.join(out_dir, "graph.html"), encoding="utf-8").read()
dm = re.search(r"const DATA = (\{.*?\});", html, re.S)
check("el HTML lleva el grafo embebido y parseable", bool(dm))
if dm:
    data = json.loads(dm.group(1))
    check("el grafo tiene nodos y aristas",
          len(data["nodes"]) > 5 and len(data["edges"]) > 5,
          f"{len(data['nodes'])} nodos, {len(data['edges'])} aristas")
shutil.rmtree(out_dir, ignore_errors=True)

# ── 5. El grafo de código ──────────────────────────────────────────────────
print("\nmini-grafo-codigo.py")
rc, out = run([sys.executable, "../mini-grafo-codigo.py", "./src"], cwd=d3)
check("corre sobre demo-3", rc == 0, out[:300])
check("resuelve los imports internos (0 externas en este repo)",
      "0 dependencias externas" in out, out[:200])
check("types.ts sale como mayor blast radius",
      bool(re.search(r"types\.ts\s+←\s+1[0-9]", out)), "no detectó ≥10 dependientes")
check("no reporta ciclos en el repo demo", "ninguno ✓" in out)

# ── 6. wiki-lint encuentra problemas reales ────────────────────────────────
print("\nwiki-lint.sh")
rc, out = run(["bash", os.path.join(ROOT, "scripts/wiki-lint.sh"), "--dir",
               os.path.join(d1, "wiki")])
check("corre y no truena", rc == 0, out[:300])
check("mide densidad de wikilinks", "wikilinks por pagina" in out)
check("detecta links rotos o huérfanas", "rotos" in out and "huerfanas" in out)
rc, outj = run(["bash", os.path.join(ROOT, "scripts/wiki-lint.sh"), "--dir",
                os.path.join(d1, "wiki"), "--json"])
try:
    j = json.loads(outj)
    check("--json emite JSON válido con métricas", "metrics" in j and j["metrics"]["paginas"] > 0)
except Exception as e:
    check("--json emite JSON válido con métricas", False, str(e)[:120])

# ── 7. brain-init + entidades ──────────────────────────────────────────────
print("\nbrain-init.sh y generate-entidades.sh")
tmp = tempfile.mkdtemp()
rc, out = run(["bash", os.path.join(ROOT, "scripts/brain-init.sh"), tmp])
check("brain-init crea un vault nuevo", rc == 0, out[:300])
for f in ("CLAUDE.md", "index.md", "log.md", "entidades.md", ".gitignore"):
    check(f"  crea {f}", os.path.isfile(os.path.join(tmp, f)))
check("  ignora los artefactos de grafo",
      "graphify-out" in open(os.path.join(tmp, ".gitignore"), encoding="utf-8").read())
check("brain-init es idempotente",
      run(["bash", os.path.join(ROOT, "scripts/brain-init.sh"), tmp])[0] == 0)

# aliases escritos a mano se preservan al regenerar
os.makedirs(os.path.join(tmp, "wiki/personas"), exist_ok=True)
open(os.path.join(tmp, "wiki/personas/ana-osandon.md"), "w", encoding="utf-8").write(
    "---\ntitle: Ana Osandón\ntype: persona\nstatus: activo\nupdated: 2026-08-17\n---\n# Ana Osandón\n")
env = dict(os.environ, BRAIN_DIR=tmp)
subprocess.run(["bash", os.path.join(ROOT, "scripts/generate-entidades.sh")],
               env=env, capture_output=True, text=True)
ent = open(os.path.join(tmp, "entidades.md"), encoding="utf-8").read()
check("generate-entidades registra la entidad nueva", "Ana Osandón" in ent)
ent2 = ent.replace('aliases: "Ana Osandón"', 'aliases: "Ana O", "Zoom de Ana", "Ana Osandón"')
open(os.path.join(tmp, "entidades.md"), "w", encoding="utf-8").write(ent2)
subprocess.run(["bash", os.path.join(ROOT, "scripts/generate-entidades.sh")],
               env=env, capture_output=True, text=True)
ent3 = open(os.path.join(tmp, "entidades.md"), encoding="utf-8").read()
check("PRESERVA los aliases escritos a mano al regenerar", "Zoom de Ana" in ent3)
shutil.rmtree(tmp, ignore_errors=True)

# ── 8. El contrato ─────────────────────────────────────────────────────────
print("\nEl contrato (CLAUDE.md)")
claude = open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8").read()
check("declara raw/ como inmutable", "INMUTABLE" in claude.upper())
check("define las 3 operaciones", all(op in claude.upper() for op in ("INGEST", "QUERY", "LINT")))
check("incluye la regla de entidades", "entidades.md" in claude)
check("incluye el formato de contradicción", "Contradicción" in claude)
for p in ("ingest", "query", "lint", "graph-harvest"):
    check(f"existe prompts/{p}.md", os.path.isfile(os.path.join(ROOT, "prompts", f"{p}.md")))
for s in ("segundo-cerebro", "graph-scout"):
    check(f"existe la skill {s}", os.path.isfile(os.path.join(ROOT, "skills", s, "SKILL.md")))

# ── Resultado ──────────────────────────────────────────────────────────────
print(f"\n═══ {len(OK)} pasan · {len(FAIL)} fallan ═══")
if FAIL:
    print("\nFallaron:")
    for f in FAIL:
        print(f"  ✗ {f}")
    sys.exit(1)
print("Todo verde.\n")
