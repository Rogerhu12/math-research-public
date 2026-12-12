# R2798. One full-time embedded sphere through all new common-reference positions

With the **changed** initial metric of R2698 there is one continuous path in spatial $C^2$ through the thirteen actual CommonFine positions on the original material sphere at their specified times. It consists of embeddings with
$$
 D'_0<3.306939,\quad\delta_{\rm mat}>.66289,\quad\delta_E>.06459.
$$
Reach truncated at $.3308$ again equals focal radius truncated there.

**A concrete selection.** Start with R2774. At zero add the R2698 physical field $W$. Replace each of the thirteen fourth-level increments by its R2698 common-reference solution, retaining the underlying third level. Interpolate these replacements by secants on the same 62-interval grid with zero extra increment at all other knots. Keep the same four interior polynomials. This fixes the new metric at all times. On the two peak regions the positions agree with R2774 but the relative metric errors must be recomputed. An alternative uses the degree-eight interiors of the second mesh and its own second-level vectors away from the thirteen knots, switching to the third level with the same new increments at those knots.

**Proof for a larger family.** Keep sets 1 and 2 of R2694, and the interior position and differential allowances $.000125,.00328,.000028$ of R2742. These include the R2774 and R2794 interiors. In place of set 3 take the convex hull of zero, $W$ and the thirteen new increments. The R2694 directed quintic estimates give the following six upper bounds in millionths, with columns as in R2774.

Field|Shoulder|$x$|$q$|Disk|$r$|$q/r$
---|---:|---:|---:|---:|---:|---:
$W$|.016|.260|.294|.0074|.231|.134
Thirteen increments|.226|1.206|7.378|.027|7.149|1.276

Thus the combined displacement and differential bounds of R2694 remain $.00038,.0077,.0083$. Apply the same support comparison and spatial homotopy. The diameter price over R2506 is below $2(.016)10^{-6}$. The displacement comparisons use the same $.00076$ allowance against R2151 at both ends together. These estimates hold for every continuous selection with the prescribed new initial map. In particular absolute curvatures at most $3.0238$ would suffice for thickness. The conclusion concerns geometry. The full-time metric test is separate.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/0f53986457a02a9393b5baec9c1df7f399ee60b2/.github/workflows/larger-6b811939-bound-the-whole-physical-cone-for-the-new-common-input.yml) · [Public run 48973819097](https://github.com/Rogerhu12/math-research-public/actions/runs/48973819097) parts 0–2, verifying R2646 row 1 and the seven R2698 solution archives by their pinned hashes and equality of the common field. SHA-256 of coupled-report.json follows in part order.

```
def3f7ef45a4a77b8f55b969e2aaa5d578db898d0d846bfd68cd704288833069
5fa13d60f93d4271494f56efea06d196a828803d6dfe6ca7cb1caa35618b132b
543df1ffd05bf8a70b9d4e1ed2b725434c715431cb11bdf8d1fad49f0d8ba327
```
