from __future__ import annotations

import json
from pathlib import Path
from typing import Any

CONTRACTS_DIR = Path(__file__).resolve().parent.parent / "contracts"


def _resolve_contract_path(name: str, contracts_dir: Path) -> Path:
    clean_name = name.strip()
    filename = clean_name if Path(clean_name).suffix == ".json" else f"{clean_name}.json"
    return contracts_dir / filename
 

def load_contracts(name: str, contracts_dir: Path = CONTRACTS_DIR) -> dict[str, Any]:
    path = _resolve_contract_path(name, contracts_dir)
    if not path.exists():
        raise FileNotFoundError(f"Contract not found: {path}")

    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)

    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object in contract: {path}")

    return data