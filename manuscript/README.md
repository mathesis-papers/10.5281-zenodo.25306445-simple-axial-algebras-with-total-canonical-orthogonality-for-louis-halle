# Simple axial algebras with total canonical orthogonality for Louis Halle Rowen's question

Haobo Ma and Wenlin Zhang. Licensed CC BY 4.0.

## Build

Run `tectonic note.tex` with Tectonic 0.17.0, or run `pdflatex note.tex` twice
with a TeX distribution that supplies Latin Modern, AMS-LaTeX, `booktabs`,
`geometry`, `hyperref` and `xurl`. The bibliography is included in `note.tex`.

## Proof coverage

Question 5.1(3) in [The axial radical](https://arxiv.org/html/2611.29405v1#S5.I1.i3)
asks for a nontrivial algebra with total canonical orthogonality. The pinned
[Lean declaration `result`](https://github.com/the-omega-institute/trureturing/blob/2a4de162f9b9084f76bb55c133ad766276d7986e/D5/S3/QuadraticForms/RowenTotalAxialOrthogonality.lean#L396)
proves existence in dimension three over the rationals, with primitive axes
and the three basic fusion rules. The written proofs establish simplicity,
give a family over every field with at least four elements, exclude dimension
one and two over any field, and determine when the family's skeletal subspace
is an ideal.

Run `python3 verify.py` with Python 3.10 or later to check the exact rational
eigenbases and vector identities of the first construction and the skeletal
subspace calculation at \(k=2\), \(\ell=7/8\). Theorems 1 and 3 and
Corollaries 2 and 5 give the general deductions from these identities.
