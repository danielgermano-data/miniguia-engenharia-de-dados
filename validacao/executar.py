"""Exercício de ETL sobre um dia da curva oficial de carga do ONS."""

import csv
from collections import defaultdict
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import sys

arquivo = Path(sys.argv[1])
digest = hashlib.sha256(arquivo.read_bytes()).hexdigest()
assert digest == "0c7e02591887591ec0a1e758eeb744dcd24c69e91c09e032ce7772838676cc32"
grupos = defaultdict(dict)
with arquivo.open(encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f, delimiter=";"):
        hora = row["din_instante"]
        if not hora.startswith("2024-06-01"):
            continue
        grupo = grupos[row["id_subsistema"]]
        assert hora not in grupo
        grupo[hora] = Decimal(row["val_cargaenergiahomwmed"])
assert len(grupos) == 4 and all(len(v) == 24 for v in grupos.values())
print(
    json.dumps(
        dict(
            data="2024-06-01",
            sha256=digest,
            horas_por_subsistema={k: len(v) for k, v in grupos.items()},
            carga_media_mwmed={
                k: str(round(sum(v.values()) / len(v), 2)) for k, v in grupos.items()
            },
        ),
        indent=2,
    )
)
