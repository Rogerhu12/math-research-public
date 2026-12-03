# Literature update: residual Massey criteria, horizontal twists, and the new cyclic Sha paper

Checked against primary sources on 2026-12-03. This is an applicability audit; none of the unreviewed external arguments below is used as a proved input to the two-curve goal.

## Ray–Sujatha: a published fine-Selmer criterion

Anwesh Ray and R. Sujatha, *Massey products and the Iwasawa theory of fine Selmer groups*, Canadian Journal of Mathematics, online 2026-10-16, DOI https://doi.org/10.4153/S0008414X26102478. Author version https://arxiv.org/abs/2508.17156v2 and https://arxiv.org/pdf/2508.17156v2, revised 2026-09-08. Read §6.2, Theorem 6.10, Corollary 6.11, Theorems 7.1 and 7.3.

Theorem 7.1, under total ramification at p and finite decomposition of the S-primes, identifies fine-Selmer cotorsion with μ=0 with existence of some n>0 for which residual Massey products (κ repeated n times, λ), ranging over the allowed defining systems, span the indicated H² of the residual dual representation. Corollary 6.11 identifies the quotient by that span with a graded augmentation piece of residual Iwasawa H². The integer n and the final H¹ input are not prescribed.

The two-curve R26 cubic is a specified characteristic-zero triple involving the two actual Robert first derivatives. Neither its two inputs nor length nor normalization is selected by the preceding residual span statement. Thus this published criterion does not prove its nonvanishing. Even μ=0 alone puts no uniform bound on augmentation order: Z_p[[T]]/(T^m) has μ=0 for arbitrary m. The theorem's local decomposition assumptions also require checking on the exact extension before use.

## Horizontal nonvanishing has a different variable

Marius Fischer and Asbjørn Christian Nordentoft, *Diophantine rank stability and non-vanishing of L-functions*, https://arxiv.org/abs/2606.31646v1, https://arxiv.org/pdf/2606.31646v1, Theorems 1.1, 1.3 and 1.4 and §1.2. Read these statements and the displayed interpolation formula. Theorem 1.3 assumes all untwisted central values nonzero; it obtains simultaneous nonvanishing for many finite-order Dirichlet twists. Theorem 1.4 supplies joint orderly auxiliary primes for sufficiently large residual primes, including a sharper two-representation criterion. It does not remove the central-value premise in Theorem 1.3. Its interpolation variable is the product of auxiliary prime-to-p conductor character groups.

Daniel Kriz and Asbjørn Christian Nordentoft, *Horizontal p-adic L-functions*, https://arxiv.org/abs/2310.20678v3, https://arxiv.org/pdf/2310.20678v3, revised 2025-11-16. Read Theorems 1.1–1.4 and the explanation preceding Corollary 1.5. The odd-order higher-rank statement starts from a nonzero mod-p Kurihara number; the simultaneous theorem starts from nonzero central values. The automatic density-one corollary cited there is for non-CM curves. These results produce nonzero twisted L-values and sometimes control their valuations, but do not identify the original untwisted anticyclotomic or cyclotomic-normal coefficient of E137 or E219.

## Latest cyclic Sha paper already includes CM, but starts at rank zero

Peter Graham, *The p-primary Tate–Shafarevich groups of elliptic curves in cyclic extensions and their invariant parts*, Hexagon https://hexagonmath.org/2612.00109v2, PDF https://hexagonmath.org/pdf/2612.00109v2, 2026-12-01. This is Hexagon version 2, called version 3 in the contributor's change note and linked to tag cyclic-fixed-sha-v3. Read the current introduction, Theorem 1, Corollaries 2–3, and §§2–5. The new version removes the earlier multiplicative-reduction restriction and includes CM curves.

The starting assumption is L(E,1)≠0. Eligible p additionally avoid #Sha(E/Q), the finite base Mordell–Weil group and specified local factors. The paper realizes and describes primary Sha groups over varying cyclic fields, including the square restriction on their Galois-fixed parts for CM curves. This cannot supply finiteness of the original rank-two base Sha. Its Lean checks are explicitly described as counting, congruence and matrix consequences of stated arithmetic inputs; no formal verification of a rank-two base finiteness theorem is claimed. Author archive: https://doi.org/10.5281/zenodo.24720912 ; source release: https://github.com/6/clank-lab/tree/cyclic-fixed-sha-v3/results/cyclic-fixed-sha .

## Version checks

The primary arXiv records still show only v1 for Banwait 2609.08431 (2026-09-08) and Chang–Xiao 2611.38422 (2026-11-28). A secondary search listing's “updated Dec” did not correspond to a new version in the source record. Their previously recorded finite-prime/conditional-criterion scope therefore has no observed new theorem to audit in this check.

Read-source references in this tool session: publisher turn865951299view0; Ray–Sujatha turn724126399view1, turn775402830view0/1; Fischer–Nordentoft turn428826190view0; Kriz–Nordentoft turn724126399view3; current Hexagon PDF turn763265643view0 and version history turn379186290view2; arXiv version records turn783471497view1 and turn379186290view1.
