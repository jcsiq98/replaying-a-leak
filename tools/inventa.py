#!/usr/bin/env python3
"""inventa.py: turns a real view of Faro into an invented one. Only the person's data changes; the shape stays.

Usage:  python3 estudios/fuga/inventa.py VISTA_REAL.json SALIDA.json
        python3 estudios/fuga/inventa.py VISTA_REAL.json privado/parcial/SALIDA.json --solo nombres|montos|viaje

With --solo the copy carries only one kind of change and keeps the rest of the real data: it is PRIVATE and stays under privado/.

The table of what is changed for what lives in privado/mapa_privado.py and is private: reading it is reading the real data.
After writing, it checks the copy: nothing forbidden left, same structure, and it prints every number so a person can
see which ones moved. Exit code 1 if anything forbidden is left.
"""
import collections, difflib, json, pathlib, random, re, sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / "privado"))
import mapa_privado as M

UUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
NOMBRES = re.compile("|".join(re.escape(k) for k in sorted(M.NOMBRES, key=len, reverse=True)))
MONTOS = re.compile(r"(?<![\d,.])(?:" + "|".join(re.escape(k) for k in sorted(M.MONTOS, key=len, reverse=True)) + r")(?![\d]|[,.]\d)")
uuids = {}


def escala(t):
    """A money figure times FACTOR, written the way it was: thousands commas, the same decimals, the k."""
    k = t.endswith("k")
    crudo = t.rstrip("k").replace(",", "")
    dec = len(crudo.split(".")[1]) if "." in crudo else 0
    v = float(crudo) * M.FACTOR
    if k:
        return (f"{v:.1f}".rstrip("0").rstrip(".")) + "k"
    return f"{v:,.{dec}f}"


def nuevo_uuid(m):
    u = m.group(0)
    if u not in uuids:
        r = random.Random(u + "fuga")   # the same real id always gives the same invented one, in every view
        uuids[u] = "%08x-%04x-%04x-%04x-%012x" % (r.getrandbits(32), r.getrandbits(16), r.getrandbits(16), r.getrandbits(16), r.getrandbits(48))
    return uuids[u]


def cambia(s):
    for a, b in M.FRASES:
        s = s.replace(a, b)
    s = NOMBRES.sub(lambda m: M.NOMBRES[m.group(0)], s)
    for patron, b in M.PALABRAS:
        s = re.sub(patron, b, s)
    s = MONTOS.sub(lambda m: escala(m.group(0)), s)
    return UUID.sub(nuevo_uuid, s)


TOK = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b|\d+(?:,\d{3})*(?:\.\d+)?k?|[^\W\d_]+|.", re.S)
NUM = re.compile(r"^\d+(?:,\d{3})*(?:\.\d+)?k?$")
VIAJE = re.compile(M.VIAJE, re.I)
cuenta = collections.defaultdict(collections.Counter)


def valor(t):
    return float(t.rstrip("k").replace(",", "")) * (1000 if t.endswith("k") else 1)


def clase(a, b):
    """What kind of change turned a into b: a money figure times FACTOR, a word of the trip, or a name (everything else)."""
    if NUM.match(a) and NUM.match(b) and valor(a) and abs(valor(b) - valor(a) * M.FACTOR) <= 0.51 * (1000 if a.endswith("k") else 1):
        return "montos"
    return "viaje" if VIAJE.search(a) or VIAJE.search(b) else "nombres"


def parcial(real, copia, solo):
    """The real text with only the changes of one kind taken from the full copy (solo='todo' must give the full copy back)."""
    if real == copia:
        return real
    ta, tb, sale = TOK.findall(real), TOK.findall(copia), []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        a, b = "".join(ta[i1:i2]), "".join(tb[j1:j2])
        if op == "equal":
            sale.append(a)
            continue
        c = clase(a, b)
        cuenta[c][(a, b)] += 1
        sale.append(b if solo in (c, "todo") else a)
    return "".join(sale)


def recorre2(x, y, f):
    if isinstance(x, dict):
        return {k: recorre2(x[k], y[k], f) for k in x}
    if isinstance(x, list):
        return [recorre2(p, q, f) for p, q in zip(x, y)]
    return f(x, y) if isinstance(x, str) else x


def recorre(x, f):
    if isinstance(x, dict):
        return {k: recorre(y, f) for k, y in x.items()}
    if isinstance(x, list):
        return [recorre(y, f) for y in x]
    return f(x) if isinstance(x, str) else x


def forma(x):
    if isinstance(x, dict):
        return {k: forma(y) for k, y in x.items()}
    if isinstance(x, list):
        return [forma(y) for y in x]
    return type(x).__name__


if __name__ == "__main__":
    real = json.loads(pathlib.Path(sys.argv[1]).read_text())
    copia = recorre(real, cambia)
    if "--solo" in sys.argv:
        solo = sys.argv[sys.argv.index("--solo") + 1]
        assert solo in ("nombres", "montos", "viaje") and "privado" in pathlib.Path(sys.argv[2]).resolve().parts, "las copias parciales van en privado/"
        assert recorre2(real, copia, lambda p, q: parcial(p, q, "todo")) == copia, "la suma de los tres cambios no da la copia completa"
        cuenta.clear()
        sale = recorre2(real, copia, lambda p, q: parcial(p, q, solo))
        pathlib.Path(sys.argv[2]).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(sys.argv[2]).write_text(json.dumps(sale, ensure_ascii=False, indent=1))
        print(f"{pathlib.Path(sys.argv[2]).name}: solo {solo} | misma forma: {forma(real) == forma(sale)} | cambios distintos por clase: "
              + ", ".join(f"{c} {len(v)} ({sum(v.values())} veces)" for c, v in sorted(cuenta.items())))
        if "--revisa" in sys.argv:   # what a person has to look at: the trip changes, and name changes that carry digits
            for a, b in sorted(cuenta["viaje"]):
                print("   viaje  ", repr(a), "->", repr(b))
            for a, b in sorted(cuenta["nombres"]):
                if re.search(r"\d", a + b) and not UUID.fullmatch(a):
                    print("   nombres con dígitos", repr(a), "->", repr(b))
            raros = [(a, b) for a, b in cuenta["montos"] if abs(valor(b) / valor(a) - M.FACTOR) > 0.004]
            print("   montos con redondeo:", raros)
        sys.exit(0)
    pathlib.Path(sys.argv[2]).write_text(json.dumps(copia, ensure_ascii=False, indent=1))
    plano_real, plano = json.dumps(real, ensure_ascii=False), json.dumps(copia, ensure_ascii=False)
    quedan = []
    for p in M.PROHIBIDO + [re.escape(a) for a, _ in M.FRASES] + [re.escape(u) for u in uuids]:
        for m in re.finditer(p, plano, re.I):
            quedan.append((p, plano[max(0, m.start() - 40):m.end() + 40]))
    print(f"{pathlib.Path(sys.argv[2]).name}: {len(plano_real)} -> {len(plano)} caracteres | misma forma: {forma(real) == forma(copia)} | "
          f"ids cambiados: {len(uuids)} | prohibidos que quedan: {len(quedan)}")
    for p, ctx in quedan:
        print("   QUEDA", p, "|", ctx.replace("\n", " "))
    if "--texto" in sys.argv:   # the copy as the model will read it, without the tool definitions, for a person to read whole
        print("=== SISTEMA (última línea) ===\n" + copia["sistema"].splitlines()[-1])
        print("=== AHORA ===\n" + copia["ahora"])
        for k, m in enumerate(copia["mensajes"]):
            for b in m["content"]:
                if b.get("type") == "text" and (k > 0 or "nota de voz" in b["text"] or "Sure" in b["text"] or "remitentes" in b["text"] or "apps:" in b["text"]):
                    print(f"--- {m['role']}\n" + b["text"])
    sys.exit(1 if quedan else 0)
