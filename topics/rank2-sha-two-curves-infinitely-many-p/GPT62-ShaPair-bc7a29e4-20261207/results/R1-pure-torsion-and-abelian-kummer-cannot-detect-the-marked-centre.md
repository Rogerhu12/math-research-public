# R1 — Pure torsion and ordinary Kummer augmentations cannot detect the original marked centre

**Proved, geometric/comparison obstruction only.** Retain the actual E137 one-motive M and the old plus family in R112/R116, not a replacement point. Use the full-depth image and finite-window independence proved in [6f31 R1](../../GPT62-ShaPair-6f31c8b2-20261206/results/R1-full-depth-independent-Kummer-and-singular-cofactor.md), commit ea01c4b64d316660dde1b7e675c91a507e40e3b9. This result concerns the new actual fixed curves of #85 R148 and the fixed zero-orbit points of R146. In contrast to the metabelian restriction in 6f31 R1, the pure torsion image below can be arbitrarily non-solvable.

## 1. Exact intersection with every fixed pure torsion tower

Let k be the R112 base, E=E137, L_{p,a}=k(E[p^a]), F_{p,a}=k(M[p^a]). For a finite window S of sufficiently large study primes and arbitrary a_p>=1, write F=prod F_{p,a_p}, L=prod L_{p,a_p} (composita). Over k, Gal(F/k)=prod G_{p,a_p}; the subgroup H=Gal(F/L)=prod H_{p,a_p} has derived group U=prod U_{p,a_p}. Here H_{p,a} is the full upper-unitriangular block group with free row r, column s and corner z over Z/p^a; U_{p,a} is its corner group. These are the groups of the original fixed marked point in 6f31 R1.

Take any fixed abelian variety A/k having E as a direct factor, and any fixed finite Galois D/k. This includes E times Jac of the actual rational mixed curve D of R148 (rename that curve D_mix to avoid collision), times Jac of the actual normalized elliptic mixed curve, and further fixed factors, after taking the product of conjugates if necessary. Put W0=D k(A_tors), the field of *all* torsion, not just p-power torsion. Then for all sufficiently large p in S, uniformly in the exponents and window,

$$ F\cap W_0=L. $$

**Proof.** We use two established Serre theorems for an abelian variety over a number field: uniform powers of local homotheties, and independence of its ell-adic representations after a fixed finite extension. Published reference: A. Galateau and C. Martinez, *Homotheties explicites des representations ell-adiques*, JTNB 35 (2023), 567–590, Theorem 1.5 (p.568) and Lemma 2.3 (pp.570–571), https://doi.org/10.5802/jtnb.1257. Their original published pages were inspected; the latter cites J.-P. Serre, *Un critere d'independance pour une famille de representations ell-adiques*, Comment. Math. Helv. 88 (2013), 543–576, Theorem 1. In particular over some fixed finite extension D'/D the adelic image of A is the product of its local images, and all local scalar b-th powers occur for a common positive integer b (apply the uniform homothety theorem over D'). Thus an element of Gal(bar k/D') acts on the entire torsion of A by the scalar t=2^b at all odd places and by 1 at 2. It fixes D and is central on W0/k: the latter Galois group embeds in Gal(D/k) times the adelic torsion image, and this element has identity D component and scalar torsion component. Neither full scalar surjectivity (Lang's conjecture) nor the Mumford–Tate conjecture is needed.

Since E is a direct factor, L lies in W0. Set J=F intersect W0 and let N=Gal(F/J), a normal subgroup of Gal(F/k) contained in H. The scalar element lifts to an element g of Gal(F/k), whose projection to each Cartan is t I. Its image in Gal(J/k) is central. Consequently every commutator [g,h], h in H, lies in N. On each pure corner U_{p,a}, conjugation acts by t^2; on H_{p,a}/U_{p,a} it acts by t on both row and column, since det(t I)=t^2. Exclude the finitely many primes dividing 2(t^2-1). Multiplication by t^2-1 on the corner is then invertible at every depth. Taking commutators with the individual pure corners gives U subset N. Taking commutators with individual rows and columns modulo U gives all H/U because t-1 is a unit. Hence N=H, proving J=L. This uses the actual joint full group and does not assume independence between the pure torsion fields and the marked fields. The same finite set of excluded primes works for every window.

## 2. Adding all ordinary abelian division points and scalar radicals still leaves the full centre

Let W1/k be any Galois extension containing W0 such that W1/W0 is abelian (possibly infinite). Then

$$ F\cap W_1\ \subseteq\ F^U,\qquad U\subseteq \operatorname{Gal}(FW_1/W_1)|_F. $$

Indeed J1=F intersect W1 has intersection L with W0 by section 1, and J1 W0/W0 is a subextension of the abelian extension W1/W0. Its Galois group equals Gal(J1/L), a quotient of H. Hence it kills H'=U. The second inclusion follows by the ordinary Galois compositum restriction isomorphism. It gives independent pure corner translations for every p in the finite window, even after fixing W1 and all row and column coordinates.

This applies to the maximal abelian extension of W0, in particular to the field obtained by adjoining all division points of any fixed collection of abelian-variety points defined over D and all roots of fixed scalars in D, retaining their Galois conjugates. Over W0 the torsion translations of every such point give homomorphisms into abelian torsion groups; the scalar radicals give homomorphisms into roots of unity, which already lie in W0 by the Weil pairing for E. The compositum is abelian over W0, with no assumption that these Kummer images are full. It includes the actual R146 31- and 48-orbit points, transported to their fixed E1 factor, and their fixed conormal constants, after adding their finite normal splitting field to D. No irreducibility or Mumford–Tate information about the R148 Jacobians is required.

## 3. Consequence for the actual nonsingular angular comparison

At any depth a, impose Q=1 mod p^a and p not dividing N_Q=#E(F_Q). In the original R116 orientation the cofactor is

$$d_{Q,p^a}=\det(1-c)z+r\operatorname{adj}(1-c)s\pmod {p^a}.$$

It records the power residue Z_Q^{(Q-1)/p^a} in mu_{p^a}. The determinant is a unit on this fibre. With any finite Galois subfield of W1 fixed and the remaining marked coordinates fixed, pure corner translation therefore makes this *actual* cofactor uniformly distributed modulo p^a. For a finite window the cofactor variables vary independently. This is a finite-group counting statement, hence a Chebotarev statement whenever the corresponding predicates are conjugacy invariant; no density is assigned to a Frobenius element of an infinite extension.

More explicitly, retain the fixed positive-density old plus family of 6f31 R1 and include its old field in D. For each large p, allow a prediction of the power residue Z_Q^{(Q-1)/p}, whenever Q=1 mod p and p does not divide N_Q, from Frobenius in an arbitrary finite Galois subfield W_p of W1; the field and its finite levels may vary with p, not Q. Allow a list of at most K candidate residues for a fixed integer K. Predictions are required to be conjugacy equivariant (or made in the original marking with that same equivariance for the success condition); the list bound is in a common mu_p orientation. This excludes an arbitrary non-equivariant choice of a conjugate Frobenius representative after seeing the answer. The cofactor and candidate list then transform together under changes of orientation.

Fix a finite S of p>K. Condition on the Frobenius in the compositum of W_p, the fixed old field, and the finite marked quotient F^U, taking depth one. The full product U survives this conditioning by section 2 (including F^U does not remove any element of U). If p is active, the fraction of the independent corner choices meeting the candidate list is at most K/p. If inactive we impose no condition. This yields the finite-window bound by averaging over the conditioning data. The active event has relative density

$$a_p=\frac{1}{p-1}\frac{m_p-1}{m_p},\qquad m_p=p-1\text{ (split)},\quad m_p=p+1\text{ (inert)},$$

since the determinant-one Cartan has size m_p and only its identity has eigenvalue 1; determinant is uniform in F_p^*. The active events for the fixed finite window are independent even with the fixed old Frobenius conditions by 6f31 R1. Therefore the relative upper density of simultaneous prediction success is bounded by

$$\prod_{p\in S}(1-a_p(1-K/p)).$$

As S exhausts the large study primes the product tends to zero since a_p is asymptotic to 1/p. This proves that no such model recovers the actual marked cofactor at all active primes on a positive-upper-density auxiliary family. The argument only uses finite-window upper bounds; it requires neither a uniform Chebotarev estimate nor an infinite-tail theorem.

The same proof applies to predicting the actual angular residue on the R129 direction-corrected plus family at any p with c_p a unit: the same cofactor multiplied by the actual c_p and old sign is still uniform. If such a bounded-list model predicts those actual residues at every active prime on a positive-upper-density family, necessarily sum_{p: c_p mod p !=0} 1/p converges. If the model predicts the full original angular product B_Q and the proposed comparison B_Q^4=Z_Q^{+/-1} is to hold on that family (with the stipulated old sign), this would predict the marked cofactor with at most twice the candidate list, so that conjunction has density zero. This rules out a pure-cohomology/ordinary-Kummer finite-congruence proof of the positive-density comparison, not the comparison itself.

## 4. Scope and next step

The actual R148 fixed mixed curves and their proper H^1 are natural new sources. Their entire adelic torsion information, even supplemented by the actual R146 zero-orbit abelian points and ordinary scalar radicals, cannot detect the marked Heisenberg centre in the finite-congruence sense above. A nontrivial mixed extension, e.g. one retaining an actual torus/one-motive or relative-cohomology boundary, is not ruled out. Nor is a formula depending on the whole integer Frobenius polynomial with precision growing with Q, or on the original varying ray conductor. An infinite torsion field has no finite-density Frobenius distribution of the kind used here. We do NOT replace the original order-Q-1 Cartier coefficient by any proper-cohomology eigenvalue.

The remaining target is actual nonvanishing of c_p for infinitely many p, or a genuine other original witness. This theorem does not establish any new nonzero c_p, does not prove either usual Sha objective, and does not identify the original angular residue with a pure-cohomology prediction. The full-depth marked Galois result and R129 are registered inputs; their complete upstream chains were not independently re-proved.
