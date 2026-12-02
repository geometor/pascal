"""Tests for deterministic Book Codex assembly of Pascal's *Essay pour les Coniques* (1640)."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

from geometor.pascal.assemble import EDITION_SLUG, assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
DOC_BOOK = REPO_ROOT / "docsrc" / EDITION_SLUG


def test_structure_map_complete_11_folios() -> None:
    """All 11 archival 1640/1923 scans are registered with diplomatic RST and notes."""
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))
    folios = smap["folios"]
    assert len(folios) == 11
    assert len(smap["units"]) == 2
    assert len(smap["collections"]) == 1
    folios_dir = ED_DIR / "folios"
    for fid in folios:
        assert (folios_dir / f"{fid}.png").is_file(), f"Missing scan {fid}.png"
        assert (folios_dir / f"{fid}.rst").is_file(), f"Missing transcription {fid}.rst"
        assert (folios_dir / f"{fid}.notes.rst").is_file(), f"Missing notes {fid}.notes.rst"


def test_calibrated_1640_woodcut_svgs_contract() -> None:
    """All 3 original 1640 placard figures are valid 5-layer .euclid-graphic SVGs."""
    folios_dir = ED_DIR / "folios"
    expected_layers = ["graphics", "highlights", "elements", "points", "labels"]
    for k in range(1, 4):
        svg_path = folios_dir / f"0002.g{k}.svg"
        assert svg_path.is_file(), f"Missing {svg_path.name}"
        root = ET.fromstring(svg_path.read_text(encoding="utf-8"))
        assert "euclid-graphic" in (root.attrib.get("class") or "")
        assert root.attrib.get("viewBox")
        assert not [el for el in root.iter() if el.tag.endswith("script")]
        layer_ids = [
            el.attrib.get("data-layer")
            for el in root
            if el.tag.endswith("g") and el.attrib.get("data-layer") in expected_layers
        ]
        assert layer_ids == expected_layers, f"{svg_path.name} layers mismatch: {layer_ids}"


def test_assemble_edition_idempotent_zero_diffs() -> None:
    """Dry-run assembly reports audit_ok=True and zero drift against committed docsrc/."""
    res = assemble_edition(REPO_ROOT, write=False)
    assert res["edition"] == EDITION_SLUG
    assert res["audit"]["ok"] is True
    assert res["collections_count"] == 1
    assert len(res["units"]) == 2
    assert res["diffs"] == [], f"Out-of-sync assembled files: {res['diffs']}"
    for u in res["units"]:
        assert u["changed_files"] == [], f"Unit {u['unit']} drifted: {u['changed_files']}"
    # Zero routine diagram PNGs in docsrc/
    for k in range(1, 4):
        assert not list(DOC_BOOK.rglob(f"0002.g{k}.png"))
    # Inverted archival 1640 broadside plate present
    assert (DOC_BOOK / "broadside" / "0002.g0.png").is_file()
