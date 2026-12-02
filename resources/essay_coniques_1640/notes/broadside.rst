:navigation: header
:order: 4
:type: section
:nav_title: Notes
:breadcrumb_title: Broadside Collation Notes
:folios: 0002
:excerpt: Bibliographical provenance, physical description, calibration audit, and key textual variants discovered by collating the 1640 broadside facsimile directly against Brunschvicg and Boutroux.

.. _essay-coniques-broadside-notes:

======================================================
Bibliographical & Collation Notes on the 1640 Placard
======================================================

.. rubric:: Witness Provenance, Vector Calibration Audit & Broadside vs. Brunschvicg Variants

Archival Witness
----------------

* **Exemplar**: Photographic folding facsimile (``2316 × 3068`` px, Internet Archive ``uvresdeblaisepas00pasc``, leaf n305, plate caption ``t. I, p. 252.``) of the Bibliothèque nationale de France copy of :person:`Blaise Pascal's <pascal>` *ESSAY POUR LES CONIQUES. Par B. P. — A PARIS, M. DC. XL.* (:cite:`pascal:1640`).
* **Surviving Original Copies**: Only two copies of the original 1640 printing (originally struck in roughly fifty copies) are known to survive: the Paris exemplar in the Bibliothèque nationale de France (reproduced here) and the Hannover exemplar preserved among the papers of :person:`Gottfried Wilhelm Leibniz <leibniz>`.

Direct Visual Collation: 1640 Broadside vs. Brunschvicg (1908/1923)
-------------------------------------------------------------------

Collating ``0002.png`` line-by-line against Brunschvicg & Boutroux Tome I (pp. 252–260, folios ``0003``–``0011``) reveals **six substantive typographical variants** where neither witness alone is error-free:

.. list-table:: Substantive Variants Between the 1640 Placard and Brunschvicg (1908/1923)
   :header-rows: 1
   :widths: 18 24 24 34

   * - Passage
     - 1640 Broadside (``0002.png``)
     - Brunschvicg (pp. 252–260)
     - Critical Restoration
   * - Lemma I (p. 253)
     - ``és points, O, P, Q, N,``
     - ``ès points O, P, O, N :`` *(err.)*
     - **Restored ``O, P, Q, N``** from 1640 broadside.
   * - Prop. 1 (p. 255)
     - ``plus vniuerselle``
     - ``plvs universelle`` *(err.)*
     - **Restored ``plus universelle``** (modernizing initial *v*).
   * - Prop. 2 (p. 256–257)
     - ``EF, FC`` *(err.)*
     - ``EF, FG``
     - **Adopted Brunschvicg ``EF, FG``** (geometrically required on ``AM``).
   * - Prop. 3 Margin (p. 257)
     - ``Fig. III.``
     - ``Fig. II.`` *(err.)*
     - **Restored ``Fig. III.``** (matches woodcut ``3`` and points ``A..P``).
   * - Prop. 3 Points (p. 257)
     - ``C, B, E, D, H, G, L, K`` *(err.)*
     - ``C, B, F, D, H, G, L, K``
     - **Adopted Brunschvicg ``F``** (``E`` is the external vertex; ``F`` lies on conic).
   * - Prop. 4 (p. 258)
     - ``x y Z δ`` / ``y r, γ ψ`` / ``rectangle droictes``
     - ``X, Y, Z, δ`` / ``γR, γψ`` *(err.)* / ``rectangle [des] droites``
     - **Restored ``YR, Yψ``** and Brunschvicg's ``[des]`` (matching Fig. 1 ``y``).
   * - Prop. 5 (p. 259)
     - ``droicte AB``
     - ``droitce AB`` *(err.)*
     - **Restored ``droicte AB``** from 1640 broadside.

Ink-to-Vector Calibration Audit
-------------------------------

* ``0002.g1.svg`` (**Fig. 1**): ``660 × 326`` viewBox, **100.00%** stroke-to-ink overlap (``<= 2.5 px``), 80 unique ``data-id`` elements (26 points, 1 conic, 11 lines, 40 segment/chord overlays, 2 polygons).
* ``0002.g2.svg`` (**Fig. 2**): ``430 × 310`` viewBox, **99.25%** stroke-to-ink overlap (``<= 2.5 px``; **99.92%** at ``<= 3.0 px``), 34 unique ``data-id`` elements (15 points, 1 conic, 8 lines, 10 segment overlays).
* ``0002.g3.svg`` (**Fig. 3**): ``476 × 448`` viewBox, **100.00%** stroke-to-ink overlap (``<= 2.5 px``), 36 unique ``data-id`` elements (14 points, 1 conic, 4 lines, 16 segment overlays, 1 quadrilateral).
