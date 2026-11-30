from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]


@pytest.fixture(scope="module")
def cl():
    spec = importlib.util.spec_from_file_location("check_leaks", ROOT / "tools" / "check_leaks.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def ci(monkeypatch: pytest.MonkeyPatch):
    """Come nella CI di GitHub: il log è pubblico."""
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setenv("RTIT_LEAK_MOSTRA", "1")  # anche se qualcuno la imposta, in CI non vale


# Composti a pezzi: interi in questo file li troverebbe il controllo stesso
CELLULARE = "34" + "7 123 4567"
EMAIL = "mario.verdi" + "@" + "posta.it"


def test_in_ci_l_esito_non_ripete_i_dati_trovati(cl, ci, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("RTIT_LEAK_DENYLIST", "Tavola Segreta, Cognomesegreto")
    f = tmp_path / "nota.md"
    f.write_text(f"riga uno\nchiama il +39 {CELLULARE}\nscrivi a {EMAIL}\nCognomeSegreto\n", "utf-8")
    trovati = cl.scan([f])
    testo = "\n".join(trovati)
    assert len(trovati) == 4  # il numero con +39 risulta sia "telefono" sia "cellulare"
    for privato in (CELLULARE, "mario.verdi", "posta.it", "cognomesegreto", "Cognomesegreto"):
        assert privato not in testo
    assert f"{f}:2: telefono" in testo and f"{f}:3: email" in testo
    assert f"{f}:4: termine privato n. 2 di RTIT_LEAK_DENYLIST" in testo


def test_in_locale_su_richiesta_mostra_i_valori(cl, tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("CI", raising=False)
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    monkeypatch.setenv("RTIT_LEAK_MOSTRA", "1")
    monkeypatch.setenv("RTIT_LEAK_DENYLIST", "cognomesegreto")
    f = tmp_path / "nota.md"
    f.write_text("CognomeSegreto\n", "utf-8")
    assert cl.scan([f]) == [f"{f}:1: termine privato 'cognomesegreto'"]


def test_nessuna_fuga(cl, ci, tmp_path: Path):
    f = tmp_path / "nota.md"
    f.write_text("Mario Rossi, +39 000 000 0001, segreteria@roundtable.it\n", "utf-8")
    assert cl.scan([f]) == []
