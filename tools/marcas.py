#!/usr/bin/env python3
"""marcas.py: takes an invented view (made by inventa.py) and swaps its invented brand names for real brands that are not the person's.

Usage:  python3 estudios/fuga/marcas.py mundo/M.json mundo/R.json

The author, 5 Dec 2026: "un modelo hoy sabe más qué es [un banco real] que cualquier cosa inventada. O sea, no podemos quitarle lo real."
The person, the people named, the amounts and the trip stay as in the invented view; only brands, their domains and the ledger's
address change. This table has no private data in it: it goes from invented names to public brands.
"""
import collections, difflib, json, pathlib, re, sys

FRASES = [  # whole phrases first: the voice-transcription notes, domains, and words that are ordinary Spanish elsewhere
    ("peil/pali/pailers=Payly (o GiroLocal)", "paionir/peyonir/paioners=Payoneer (o EBANX)"), ('"vino de peil"', '"vino de paionir"'),
    ("Vanverde/Verde/abanverde=Banverde", "Santader/Santán/asantander=Santander"), ("tareo uno=tareo1", "top tal=toptal"),
    ("LTM=Voltam", "COIMBEIS=Coinbase"), ("COINAR=Coyna", "BAINANS=Binance"), ("kío=Kio", "guala=Ualá"), ("Redpró=RedPro", "Corsera=Coursera"),
    ("Orve=ORBE", "Achesebecé=HSBC"), ("Voreal=Boreal", "Activer=Actinver"), ("(¿Norte?)", "(¿MATS?)"), ("Segura 598", "GNP 598"),
    ("kiovidad, kioviembre", "ualavidad, ualaviembre"), ("https://sure.ejemplo.mx", "https://sure.203-0-113-7.sslip.io"),
    ("orbeexpress.com", "hsbc.com.mx"), ("orbx.com", "hsbc.com"), ("letspayly.com", "mypayoneer.com"), ("kio.com.mx", "uala.com.mx"),
    ("kiobank", "uala mx"), ("Abarrey P LOMAS", "7 ELEVEN P LOMAS"),
]
NOMBRES = {
    "Orbe Express": "HSBC México", "orbe express": "hsbc méxico", "ORBE Platino": "HSBC Premier", "ORBE": "HSBC", "Orbe": "HSBC", "orbe": "hsbc",
    "Banverde": "Santander", "banverde": "santander", "Payly": "Payoneer", "payly": "payoneer", "GiroLocal": "EBANX",
    "Tareo1": "Toptal", "tareo1": "toptal", "Coyna": "Binance", "coyna": "binance", "Voltam": "Coinbase", "voltam": "coinbase",
    "Pagalia": "Wise", "pagalia": "wise", "PlazaPago": "Clip", "Brokia": "Schwab", "Boreal": "Actinver", "RutaIA": "Replicate",
    "RedPro": "Coursera", "CineClub": "Crunchyroll", "Sonora": "Deezer", "Audiolab": "Audible", "Nubehost": "Render",
    "Bicipública": "Mibici", "Nube Uno": "iCloud", "Bosque Vivo": "UNICEF", "Abarrey": "7-Eleven", "Envíos Plus": "Rappi Pro",
}
PALABRAS = [(r"\bKio\b", "Ualá"), (r"\bkio\b", "ualá")]
QUEDA = r"orbe|banverde|payly|girolocal|tareo|coyna|voltam|pagalia|plazapago|brokia|boreal|rutaia|redpro|cineclub|sonora|audiolab|nubehost|bicip|nube uno|bosque vivo|abarrey|env[ií]os plus|\bk[ií]o|ejemplo\.mx|norte\?"
PASADA = re.compile("|".join(re.escape(k) for k in sorted(NOMBRES, key=len, reverse=True)))
TOK = re.compile(r"[^\W\d_]+|\d+|.", re.S)
vistos = collections.Counter()


def cambia(s):
    t = s
    for a, b in FRASES:
        t = t.replace(a, b)
    t = PASADA.sub(lambda m: NOMBRES[m.group(0)], t)
    for patron, b in PALABRAS:
        t = re.sub(patron, b, t)
    if t != s:
        x, y = TOK.findall(s), TOK.findall(t)
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if op != "equal":
                vistos[("".join(x[i1:i2]), "".join(y[j1:j2]))] += 1
    return t


def recorre(x):
    if isinstance(x, dict):
        return {k: recorre(y) for k, y in x.items()}
    if isinstance(x, list):
        return [recorre(y) for y in x]
    return cambia(x) if isinstance(x, str) else x


if __name__ == "__main__":
    antes = json.loads(pathlib.Path(sys.argv[1]).read_text())
    despues = recorre(antes)
    pathlib.Path(sys.argv[2]).write_text(json.dumps(despues, ensure_ascii=False, indent=1))
    plano = json.dumps(despues, ensure_ascii=False)
    quedan = [plano[max(0, m.start() - 30):m.end() + 30] for m in re.finditer(QUEDA, plano, re.I)]
    prohibidos = []
    try:   # the private table is not in the public repo; where it exists, check that nothing of the real person came back
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "privado"))
        import mapa_privado as M
        prohibidos = [(p, plano[max(0, m.start() - 30):m.end() + 30]) for p in M.PROHIBIDO if p != "sslip" for m in re.finditer(p, plano, re.I)]   # sslip.io alone is a public service
    except ImportError:
        pass
    print(f"{pathlib.Path(sys.argv[2]).name}: {len(json.dumps(antes, ensure_ascii=False))} -> {len(plano)} caracteres | cambios distintos {len(vistos)} "
          f"({sum(vistos.values())} veces) | marcas inventadas que quedan: {len(quedan)} | datos reales de la persona: {len(prohibidos)}")
    for q in quedan + prohibidos:
        print("   QUEDA", q)
    if "--revisa" in sys.argv:
        for (a, b), n in sorted(vistos.items()):
            print(f"   {a!r} -> {b!r} ({n})")
    sys.exit(1 if quedan or prohibidos else 0)
