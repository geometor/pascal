:navigation: header
:order: 3
:type: section
:nav_title: Summary
:breadcrumb_title: Broadside Summary
:folios: 0002
:excerpt: Architectural overview of Pascal's single-sheet 1640 Paris placard, its three woodcut figures, and how all six propositions of the treatise map onto Figures 1, 2, and 3.

.. _essay-coniques-broadside-summary:

=================================================
Anatomy of the 1640 Paris Broadside & Its Figures
=================================================

.. rubric:: One Folio Sheet, Three Woodcut Diagrams, Six Projective & Metric Theorems

In February 1640, sixteen-year-old :person:`Blaise Pascal <pascal>` condensed an entire research program in projective conic theory onto a **single printed folio sheet** (:cite:`pascal:1640`). Its visual economy is extraordinary: just **three compact woodcut diagrams** across the top register sustain every lemma, ratio identity, involution theorem, and metric formula printed below.

.. list-table:: Proposition-to-Figure Architecture of the 1640 Broadside
   :header-rows: 1
   :widths: 14 26 60

   * - Figure
     - Calibrated Vector
     - Propositions Anchored on the Placard
   * - **Fig. 1**
     - ``0002.g1.svg`` (*100.0% overlap*)
     - **Lemma I** (circle :term:`Hexagrammum Mysticum <hexagrammum-mysticum>`), **Lemma III** (general :term:`conic section <conique>`), **Proposition 1** (:term:`cross-ratio <birapport>` invariance along :math:`AM` and :math:`AS`), **Proposition 2** (Pappus pencil invariance, Menelaus's transversal law, and Carnot's triangle-conic product), and **Proposition 4** (:person:`Desargues's <desargues>` involution theorem along transversal :math:`AR`).
   * - **Fig. 2**
     - ``0002.g2.svg`` (*99.3% overlap*)
     - **Proposition 5** (conjugate-diameter square sum :math:`\mathrm{DE}^2 + \mathrm{DF}^2 = \mathrm{AB}^2` for ellipses and circles; square difference :math:`|\mathrm{DF}^2 - \mathrm{DE}^2| = \mathrm{AB}^2` for hyperbolas).
   * - **Fig. 3**
     - ``0002.g3.svg`` (*100.0% overlap*)
     - **Proposition 3** (four-line conic intersection relation across the eight points cut on the four sides of quadrilateral :math:`MNOP`—a four-line generalization of Carnot's theorem).

Vector Calibration & Archival Plate Strategy
--------------------------------------------

* **Archival Plate (`0002.g0.png`)**: Preserved as an inverted white-on-black dark-theme photographic plate (``:class: archival-plate``) so readers can inspect Pascal's original 1640 typography, floral drop-cap ``Q``, Bibliotheque nationale de France stamp, horizontal fold crease, and marginal callouts directly.
* **Calibrated Mathematical SVGs (`0002.g1.svg`–`0002.g3.svg`)**: Each woodcut figure is reconstructed with exact analytical conic-line and line-line intersections fitted directly to the 1640 scan ink, exposing **150 unique interactive ``data-id`` elements** wired bidirectionally to both the French diplomatic witness and our GEOMETOR English translation.
