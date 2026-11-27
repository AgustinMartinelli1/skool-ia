#!/usr/bin/env python3
"""
mini-grafo-codigo.py — grafo de imports de un repo TS/JS. Sin dependencias.

Es el equivalente casero de la PASADA ESTRUCTURAL de Graft: determinista,
sin API key, sin red. Graft hace esto con tree-sitter (mejor: resuelve
símbolos, no solo archivos) y encima le pone una pasada semántica con LLM.
Esto sirve para entender el concepto y como plan B en clase.

Lo que revela:
  · blast radius — a cuántos archivos afecta tocar uno
  · huérfanos — archivos que nadie importa
  · ciclos — dependencias circulares

Uso:
  python3 mini-grafo-codigo.py ./src
"""
import os, re, sys, collections

IMPORT = re.compile(r"""(?:^|\n)\s*(?:import[\s\S]*?from|export[\s\S]*?from|import)\s*["']([^"']+)["']""")
EXT = (".ts", ".tsx", ".js", ".jsx", ".mjs")

def resolver(base, spec, archivos):
    if not spec.startswith("."):
        return None                                    # dependencia externa
    p = os.path.normpath(os.path.join(os.path.dirname(base), spec))
    for cand in [p] + [p + e for e in EXT] + [os.path.join(p, "index" + e) for e in EXT]:
        if cand in archivos:
            return cand
    return None

def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else "./src"
    archivos = {}
    for root, dirs, files in os.walk(raiz):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist"}]
        for fn in files:
            if fn.endswith(EXT):
                p = os.path.normpath(os.path.join(root, fn))   # normpath: './src/x' → 'src/x'
                archivos[p] = open(p, encoding="utf-8", errors="ignore").read()

    if not archivos:
        print(f"No hay archivos TS/JS en {raiz}"); sys.exit(1)

    aristas, externas = [], collections.Counter()
    for p, body in archivos.items():
        for spec in IMPORT.findall(body):
            destino = resolver(p, spec, archivos)
            if destino:
                aristas.append((p, destino))
            else:
                externas[spec] += 1

    entrantes = collections.Counter(d for _, d in aristas)
    salientes = collections.Counter(o for o, _ in aristas)
    rel = lambda p: os.path.relpath(p, raiz)

    print(f"\n═══ Grafo de código — {raiz} ═══")
    print(f"{len(archivos)} archivos · {len(aristas)} imports internos · "
          f"{len(externas)} dependencias externas\n")

    print("── Blast radius: tocar esto afecta a… ──")
    for p, n in entrantes.most_common(8):
        quien = sorted(rel(o) for o, d in aristas if d == p)[:4]
        print(f"  {rel(p):<34} ← {n} archivo(s): {', '.join(quien)}")

    huerfanos = [p for p in archivos if entrantes[p] == 0 and not rel(p).startswith("index")]
    if huerfanos:
        print("\n── Nadie los importa (¿entrypoints o código muerto?) ──")
        for p in sorted(huerfanos):
            print(f"  {rel(p)}")

    hojas = [p for p in archivos if salientes[p] == 0]
    if hojas:
        print("\n── Hojas: no dependen de nada interno (lo más seguro de tocar) ──")
        for p in sorted(hojas):
            print(f"  {rel(p)}")

    # ciclos por DFS
    ady = collections.defaultdict(list)
    for o, d in aristas:
        ady[o].append(d)
    ciclos, estado = [], {}
    def dfs(n, camino):
        estado[n] = 1
        for m in ady[n]:
            if estado.get(m) == 1:
                ciclos.append(camino[camino.index(m):] + [m] if m in camino else [n, m])
            elif estado.get(m) is None:
                dfs(m, camino + [m])
        estado[n] = 2
    for p in archivos:
        if estado.get(p) is None:
            dfs(p, [p])

    print("\n── Ciclos ──")
    if ciclos:
        for c in ciclos[:5]:
            print("  " + " → ".join(rel(x) for x in c))
    else:
        print("  ninguno ✓")

    print("\n── Dependencias externas ──")
    print("  " + (", ".join(f"{k} ({v})" for k, v in externas.most_common(10)) or "ninguna"))
    print()
    print("Esto es la pasada ESTRUCTURAL, la barata: determinista y sin LLM.")
    print("La pasada semántica (qué hace cada subsistema y por qué) sí necesita")
    print("un modelo — eso es lo que agrega `graft build --deep`.\n")

if __name__ == "__main__":
    main()
