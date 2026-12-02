:navigation: header
:order: 20
:nav_title: About

=====
About
=====

.. rubric:: Extracting Historical Semantic Knowledge & Repurposing It for Exact Symbolic Reasoning

About This Edition
------------------

Primary Digital Scriptorium codex for Blaise Pascal's *Essay pour les Coniques* (Paris, February 1640), assembled deterministically from 11 archival scans (the BnF photographic broadside facsimile plus Brunschvicg & Boutroux's 1923 critical edition, pp. 252–260) with all three original 1640 diagrams calibrated as interactive ``.euclid-graphic`` vector SVGs, fresh GEOMETOR semantic translation, Clarke (1929) companion track, and exact symbolic projective geometry in :mod:`geometor.pascal`.


The GEOMETOR Mission
--------------------

The GEOMETOR project, directed by **phi ARCHITECT**, is dedicated to the systematic recovery, exact formalization, and dynamic re-expression of foundational geometric and philosophical knowledge:

- **Extracting Historical Semantic Knowledge**: Recovering the deductive structure of classical geometric, axiomatic, and philosophical treatises—elevating verbatim primary prose, primary-source folio scans (``publish folio``), and calibrated ``.euclid-graphic`` diagrams into addressable semantic graphs.
- **Exact Symbolic Grounding (``geometor.model``)**: Anchoring geometric constructions in 100% exact symbolic algebra (``SymPy``) and Rational Trigonometry invariants over closed-form radical fields.
- **Repurposing Knowledge Across Mediums**: Deploying extracted structures across multi-track **Book Codices**, EPUB 3 editions, computable canons, interactive SVG laboratories, and visual broadcasts.

Sources, Provenance & Repository Architecture
---------------------------------------------

- **Python Package**: ``src/geometor/pascal/`` (Python 3.13)
- **Codex Edition Track**: ``docsrc/essay_coniques_1640/`` (``:layout: book``)
- **Edition Structure Map**: ``resources/essay_coniques_1640/structure_map.json``
- **Archival PDFs & Folios**: ``resources/essay_coniques_1640/pdfs/`` (parsed via ``publish folio-ingest``)
- **Scholarly Apparatus**: ``resources/persons.json``, ``resources/citations.json``, ``resources/glossary.json``
- **Automated Verification**: ``tests/`` (``pytest`` + ``ruff``) and ``docsrc/`` (``publish build``)
