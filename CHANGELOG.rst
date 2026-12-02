=========
changelog
=========

0.2.0 (2026-12-01)
------------------

- **Complete February 1640 Paris Broadside Recovery & Archival Folio Edition**: Ingested 11 canonical archival scans (``0001``–``0011``) from Internet Archive ``uvresdeblaisepas00pasc``—including the full BnF photographic facsimile of Pascal's original February 1640 broadside (``0002.png``) and Brunschvicg & Boutroux's critical edition (Tome I, 2\ :sup:`e` éd., 1923, pp. 252–260)—visually audited into diplomatic French ``<NNNN>.rst`` + philological ``<NNNN>.notes.rst`` recovering 100% of the placard (all four previously missing middle compound-ratio, four-line, Desargues involution, and conjugate-diameter propositions plus broadside collation fixes).
- **Calibrated Original 1640 Figures & Inverted Broadside Facsimile**: Calibrated all 3 original 1640 woodcut diagrams as interactive 5-layer ``.euclid-graphic`` vector SVGs (``0002.g1.svg``–``0002.g3.svg``, 99.25%–100.0% stroke-to-ink overlap, 150 unique ``data-id``s), plus inverted archival broadside plate ``0002.g0.png`` in the new ``broadside`` unit.
- **5-Track Semantic Translation & Source-First Collection Assembly**: Authored a fresh complete GEOMETOR semantic English translation (``index.rst`` with 597 live ``:g:`` bindings and 21 validated ``euclid:`` InterSphinx links) while preserving Clarke's 1929 abridged English translation on companion track ``clarke.rst``; replaced the contrived Book Root table of contents with a declarative ``.. collection::`` container built via ``src/geometor/pascal/assemble.py`` and ``publish assemble``, with ``tests/test_assemble.py``.

0.1.1 (2026-11-29)
------------------

- Removed legacy ``mathjax3_config`` override from ``docsrc/conf.py`` to inherit ``photon-platform/publish`` ``v0.6.0`` MathJax v4 click-to-zoom and unified ``GeometorStage`` assets; refreshed social banners and rebuilt documentation.

0.1.0 (2026-11-15)
------------------

- Initialize ``geometor.pascal`` (codex archetype): the French mathematician and philosopher whose 1640 broadside Essay pour les Coniques unveiled the Mystic Hexagram theorem for any conic section.
