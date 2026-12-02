"""Deterministic source-first Book Codex assembler for Pascal's *Essay pour les Coniques* (1640).

Assembles 100% of ``docsrc/essay_coniques_1640/`` directly from
``resources/essay_coniques_1640/`` on every ``publish assemble`` invocation:

- Book Root ``.. collection::`` container (``index.rst``) from
  ``structure_map.json["collections"]``
- French archival title page (``title-fr.rst``) & treatise summary (``summary.rst``)
- Both codex units (``essay-coniques`` across 5 tracks: GEOMETOR semantic English,
  1640 collated French compiled straight from ``folios/0003.rst``–``0011.rst``,
  Clarke 1929 historical companion, Summary, and Notes with GitHub provenance tables;
  plus ``broadside`` across 4 tracks featuring inverted ``0002.g0.png`` and all 3
  calibrated 1640 ``.euclid-graphic`` vector figures ``0002.g1.svg``–``0002.g3.svg``).
"""

from __future__ import annotations

import json
import re
import shutil
import sys
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        sync_collection_containers,
    )
except ModuleNotFoundError:
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        sync_collection_containers,
    )

EDITION_SLUG = "essay_coniques_1640"
GITHUB_BLOB_BASE = (
    "https://github.com/geometor/pascal/blob/main/resources/essay_coniques_1640/folios"
)
ROOT_TRACKS = "English: index | French: title-fr | Summary: summary"
ESSAY_TRACKS = (
    "English: index | French (1640): fr | Clarke (1929): clarke "
    "| Summary: summary | Notes: notes"
)
BROADSIDE_TRACKS = "English: index | French (1640): fr | Summary: summary | Notes: notes"

__all__ = ["EDITION_SLUG", "assemble_edition"]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    src_bytes = src.read_bytes()
    if dst.is_file() and dst.read_bytes() == src_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return True


def _invert_plate_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        return False
    with tempfile.TemporaryDirectory() as td:
        tmp_out = Path(td) / dst.name
        invert_archival_plate(src, tmp_out)
        new_bytes = tmp_out.read_bytes()
    if dst.is_file() and dst.read_bytes() == new_bytes:
        return False
    if write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(new_bytes)
    return True


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        if s.startswith(":") and ":" in s[1:]:
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
            i += 1
            continue
        break
    body = "\n".join(lines[i:]).strip()
    return meta, body


def _demote_top_headings(blocks: list[str]) -> list[str]:
    """Demote ``===`` title underlines inside folio bodies to ``---``."""
    out: list[str] = []
    for blk in blocks:
        lines = blk.splitlines()
        if len(lines) == 2 and re.fullmatch(r"={3,}", lines[1].strip()):
            out.append(f"{lines[0]}\n{'-' * len(lines[1].strip())}")
        elif (
            len(lines) == 3
            and re.fullmatch(r"={3,}", lines[0].strip())
            and re.fullmatch(r"={3,}", lines[2].strip())
        ):
            out.append(f"{lines[1]}\n{'-' * max(3, len(lines[1].strip()))}")
        else:
            out.append(blk)
    return out


def _render_provenance_table(
    folios: list[str],
    smap_folios: dict[str, Any],
    figures: list[str],
) -> str:
    fig_str = ", ".join(f"``{f}``" for f in figures) if figures else "—"
    lines = [
        "Folio Audit Trail & Scholarly Provenance",
        "----------------------------------------",
        "",
        (
            "Primary source witness: Blaise Pascal, *Essay pour les Coniques* "
            "(Paris: single-sheet folio broadside, February 1640; BnF exemplar facsimile "
            "and Brunschvicg & Boutroux critical edition, *Œuvres de Blaise Pascal*, "
            "Tome I, 2\\ :sup:`e` éd., Paris: Hachette, 1923, pp. 252–260; Internet Archive "
            "``uvresdeblaisepas00pasc``)."
        ),
        "",
        ".. list-table::",
        "   :header-rows: 1",
        "   :widths: 12 14 24 50",
        "",
        "   * - Folio",
        "     - Witness p.",
        "     - Calibrated Assets",
        "     - Witness Notes & Archival Links",
    ]
    for fid in folios:
        fmeta = smap_folios.get(fid, {})
        pp = str(fmeta.get("printed_page") or "—")
        asset_cell = f"``0002.g0.png``; {fig_str}" if fid == "0002" else "—"
        note_summary = str(fmeta.get("notes") or "Visually verified 1640/1923 folio scan.")
        scan_url = f"{GITHUB_BLOB_BASE}/{fid}.png"
        rst_url = f"{GITHUB_BLOB_BASE}/{fid}.rst"
        notes_url = f"{GITHUB_BLOB_BASE}/{fid}.notes.rst"
        lines.extend(
            [
                f"   * - `{fid} <{scan_url}>`__",
                f"     - {pp}",
                f"     - {asset_cell}",
                f"     - {note_summary} (`folio <{rst_url}>`__ · `notes <{notes_url}>`__)",
            ]
        )
    lines.append("")
    return "\n".join(lines)


def _render_title_fr(book_docsrc: Path, *, write: bool) -> list[str]:
    """Assemble ``docsrc/essay_coniques_1640/title-fr.rst`` from archival title witnesses."""
    content = (
        ":type: book_title\n"
        ":layout: book\n"
        ":language: fr\n"
        ":title: Essay pour les Coniques\n"
        ":book_title: Essay pour les Coniques\n"
        ":book_subtitle: Par B. P. — A Paris, M. DC. XL.\n"
        ":author: Blaise Pascal\n"
        ":folios: 0001, 0002\n"
        ":page: Title, 1640 Broadside\n"
        f":tracks: {ROOT_TRACKS}\n"
        ":excerpt: Titre original du placard parisien de février 1640 (Essay pour les "
        "Coniques, Par B. P.) et témoin critique Brunschvicg & Boutroux (1923).\n\n"
        ".. _essay-coniques-1640-title-fr:\n\n"
        "Essay pour les Coniques\n"
        "=======================\n\n"
        ".. rubric:: Par B. P. — A Paris, M. DC. XL. (février 1640)\n\n"
        ".. container:: title-page\n\n"
        "   | **ESSAY POUR LES CONIQUES.**\n"
        "   | *Par B. P.*\n"
        "   | *A PARIS, M. DC. XL.*\n"
        "   |\n"
        "   | **ŒUVRES DE BLAISE PASCAL**\n"
        "   | *publiées suivant l'ordre chronologique par*\n"
        "   | **LÉON BRUNSCHVICG** et **PIERRE BOUTROUX**\n"
        "   | Tome I (Deuxième édition, Paris, Librairie Hachette, 1923, pp. 252–260)\n"
    )
    if _write_if_changed(book_docsrc / "title-fr.rst", content, write=write):
        return ["title-fr.rst"]
    return []


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
) -> dict[str, Any]:
    """Assemble ``docsrc/essay_coniques_1640/`` from ``resources/essay_coniques_1640/``."""
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root
        else Path(__file__).resolve().parents[3]
    )
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / EDITION_SLUG

    audit = audit_edition_structure(ed_dir)
    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = smap.get("folios") or {}
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])
    containers: list[dict[str, Any]] = list(smap.get("collections") or [])

    diffs: list[str] = []

    # 1. Book Root declarative .. collection:: container
    coll_results = sync_collection_containers(book_docsrc, containers, write=write)
    for cr in coll_results:
        if cr.get("changed"):
            diffs.append(str(cr.get("path") or "index.rst"))

    # 2. Title page + Book Root summary
    diffs.extend(_render_title_fr(book_docsrc, write=write))

    root_sum_src = ed_dir / "summaries" / "book_root.rst"
    if root_sum_src.is_file():
        _, sbody = _split_source_meta_and_body(root_sum_src.read_text(encoding="utf-8"))
        rendered_rs = (
            ":type: summary\n"
            ":title: Essay on Conics (1640) — Codex Summary\n"
            ":layout: book\n"
            ":folios: 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0008, 0009, 0010, 0011\n"
            f":tracks: {ROOT_TRACKS}\n\n"
            f"{sbody.strip()}\n"
        )
        if _write_if_changed(book_docsrc / "summary.rst", rendered_rs, write=write):
            diffs.append("summary.rst")

    # 3. Assemble each unit
    units_out: list[dict[str, Any]] = []
    svg_copied = 0
    for umeta in smap_units:
        ukey = str(umeta["unit"])
        unit_dir = book_docsrc / ukey
        order_val = int(umeta.get("order") or 1)
        canon_id = str(umeta.get("canonical_id") or ukey)
        crumb = str(umeta.get("breadcrumb_title") or canon_id)
        title_fr = str(umeta.get("title_fr") or umeta.get("title_en") or ukey)
        pages_str = str(umeta.get("pages") or "")
        folios: list[str] = list(umeta.get("folios") or [])
        folios_csv = ", ".join(folios)
        figures: list[str] = list(umeta.get("figures") or [])
        plates: list[str] = list(umeta.get("archival_plates") or [])
        card_img = str(umeta.get("card_image") or "")
        media_style = str(umeta.get("media_style") or "vector")
        excerpt = str(umeta.get("excerpt") or "")
        has_clarke = bool(umeta.get("has_clarke"))
        anchors_fr: list[str] = list(umeta.get("anchors_fr") or [])

        tracks_val = ESSAY_TRACKS if has_clarke else BROADSIDE_TRACKS
        toctree_entries = (
            ["fr", "clarke", "summary", "notes"] if has_clarke else ["fr", "summary", "notes"]
        )
        changed_files: list[str] = []

        # Sync calibrated 1640 woodcut SVGs (and prune any stray matching PNG diagrams)
        for svg_name in figures:
            if _copy_if_changed(folios_dir / svg_name, unit_dir / svg_name, write=write):
                svg_copied += 1
                changed_files.append(svg_name)
            stale_png = unit_dir / Path(svg_name).with_suffix(".png").name
            if stale_png.is_file():
                changed_files.append(f"prune:{stale_png.name}")
                if write:
                    stale_png.unlink()

        # Sync inverted archival broadside plate
        for pl_name in plates:
            if _invert_plate_if_changed(folios_dir / pl_name, unit_dir / pl_name, write=write):
                changed_files.append(pl_name)

        # Track 1: Primary GEOMETOR Semantic English -> index.rst
        en_src = ed_dir / "en" / f"{ukey}.rst"
        if en_src.is_file():
            en_meta, en_body = _split_source_meta_and_body(en_src.read_text(encoding="utf-8"))
            en_body = re.split(r"\n+\.\.\s+toctree::\b", en_body)[0].strip()
            ex = excerpt or en_meta.get("excerpt") or ""
            fm_en = [
                ":layout: book",
                f":canonical_id: {canon_id}",
                f":breadcrumb_title: {crumb}",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_en.append(f":folios: {folios_csv}")
            if pages_str:
                fm_en.append(f":page: {pages_str}")
            fm_en.append(f":tracks: {tracks_val}")
            if ex:
                fm_en.append(f":excerpt: {ex}")
            if card_img:
                fm_en.append(f":card_image: {card_img}")
                fm_en.append(f":media_style: {media_style}")
            toc_block = (
                "\n\n.. toctree::\n   :hidden:\n\n"
                + "\n".join(f"   {t}" for t in toctree_entries)
                + "\n"
            )
            rendered_en = "\n".join(fm_en) + "\n\n" + en_body + toc_block
            if _write_if_changed(unit_dir / "index.rst", rendered_en, write=write):
                changed_files.append("index.rst")

        # Track 2: 1640 Collated French -> fr.rst
        fr_override = ed_dir / "fr" / f"{ukey}.rst"
        if fr_override.is_file():
            _, fr_body = _split_source_meta_and_body(fr_override.read_text(encoding="utf-8"))
        else:
            recs: list[FolioRecord] = []
            for fid in folios:
                fpath = folios_dir / f"{fid}.rst"
                if fpath.is_file():
                    rec = parse_folio_rst(fpath, structure_entry=smap_folios.get(fid))
                    recs.append(replace(rec, body_blocks=_demote_top_headings(rec.body_blocks)))
            raw_fr = assemble_unit_folios(
                recs,
                edition_slug="",
                heading=title_fr,
                canonical_id=canon_id,
                order=order_val,
                track_type="fr",
                rst_class="french-source",
                anchor=anchors_fr[0] if anchors_fr else "",
                skip_leading_headings=False,
                strip_superseded_pngs=True,
                emit_inline_folios=False,
            )
            _, fr_body = _split_source_meta_and_body(raw_fr)
        fm_fr = [
            ":layout: book",
            ":type: fr",
            ":language: fr",
            f":canonical_id: {canon_id}",
            f":breadcrumb_title: {crumb}",
            f":order: {order_val}",
        ]
        if folios_csv:
            fm_fr.append(f":folios: {folios_csv}")
        if pages_str:
            fm_fr.append(f":page: {pages_str}")
        fm_fr.append(f":tracks: {tracks_val}")
        rendered_fr = "\n".join(fm_fr) + "\n\n" + fr_body.strip() + "\n"
        if _write_if_changed(unit_dir / "fr.rst", rendered_fr, write=write):
            changed_files.append("fr.rst")

        # Track 3 (optional): Clarke (1929) Historical Companion -> clarke.rst
        if has_clarke:
            cl_src = ed_dir / "clarke" / f"{ukey}.rst"
            if cl_src.is_file():
                _, cl_body = _split_source_meta_and_body(cl_src.read_text(encoding="utf-8"))
                fm_cl = [
                    ":layout: book",
                    ":type: translation",
                    ":language: en",
                    f":canonical_id: {canon_id} (Clarke 1929)",
                    ":breadcrumb_title: Clarke (1929)",
                    f":order: {order_val}",
                ]
                if folios_csv:
                    fm_cl.append(f":folios: {folios_csv}")
                if pages_str:
                    fm_cl.append(f":page: {pages_str}")
                fm_cl.append(f":tracks: {tracks_val}")
                rendered_cl = "\n".join(fm_cl) + "\n\n" + cl_body.strip() + "\n"
                if _write_if_changed(unit_dir / "clarke.rst", rendered_cl, write=write):
                    changed_files.append("clarke.rst")

        # Track 4: Summary -> summary.rst
        sum_src = ed_dir / "summaries" / f"{ukey}.rst"
        if sum_src.is_file():
            _, sum_body = _split_source_meta_and_body(sum_src.read_text(encoding="utf-8"))
            fm_sum = [
                ":layout: book",
                ":type: summary",
                f":canonical_id: {canon_id} (Summary)",
                ":breadcrumb_title: Summary",
                f":order: {order_val}",
            ]
            if folios_csv:
                fm_sum.append(f":folios: {folios_csv}")
            if pages_str:
                fm_sum.append(f":page: {pages_str}")
            fm_sum.append(f":tracks: {tracks_val}")
            rendered_sum = "\n".join(fm_sum) + "\n\n" + sum_body.strip() + "\n"
            if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=write):
                changed_files.append("summary.rst")

        # Track 5: Notes + deterministic GitHub provenance table -> notes.rst
        not_src = ed_dir / "notes" / f"{ukey}.rst"
        if not_src.is_file():
            _, not_body = _split_source_meta_and_body(not_src.read_text(encoding="utf-8"))
        else:
            not_title = f"{umeta.get('title_en', ukey)} — Notes"
            not_body = f"{not_title}\n{'=' * len(not_title)}"
        not_body = re.split(r"\n+Folio Audit Trail & Scholarly Provenance\n-+", not_body)[0].strip()
        prov_table = _render_provenance_table(folios, smap_folios, figures)
        fm_not = [
            ":layout: book",
            ":type: notes",
            f":canonical_id: {canon_id} (Notes)",
            ":breadcrumb_title: Notes",
            f":order: {order_val}",
        ]
        if folios_csv:
            fm_not.append(f":folios: {folios_csv}")
        if pages_str:
            fm_not.append(f":page: {pages_str}")
        fm_not.append(f":tracks: {tracks_val}")
        rendered_not = "\n".join(fm_not) + "\n\n" + not_body + "\n\n" + prov_table
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=write):
            changed_files.append("notes.rst")

        for cf in changed_files:
            diffs.append(f"{ukey}/{cf}")

        units_out.append(
            {
                "unit": ukey,
                "folios": folios,
                "figures": len(figures),
                "changed_files": changed_files,
            }
        )

    return {
        "edition": EDITION_SLUG,
        "audit": audit,
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "svg_copied": svg_copied,
        "diffs": [] if write else diffs,
    }
