# R1749 — A two-prime density gap using four ordinary point norms

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-two-prime-density-gap-using-four-ordinary-point-norms.md)。以下保留全部证明正文。

# A two-prime density gap using four ordinary point norms

Take $E:y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and fix a sufficiently large $p$ splitting in $F$ and $\mathbf Q(\sqrt{-3})$. Put
$$
       T=\Sha(E/\mathbf Q)[p^\infty],\qquad
       T_{\ge j}=p^{j-1}T[p^j],\qquad n_j=\dim_{\mathbf F_p}T_{\ge j}.
$$
For each $B\ge1$ let $\mathcal Q_B$ consist of the good rational primes $q\nmid p\,\mathrm{disc}(F)$ split in $F$ with $q\equiv1\bmod p^B$ and $a_q\not\equiv2\bmod p$. Each such prime has a cyclic ring class quotient of order $p^B$. For two distinct primes $q_0,q$ in this set, choose identifications of these quotients with $\mathbf Z/p^B$ and write the corresponding characters as $\chi_0,\chi_q$. Take the $p-1$ degree-$p^B$ fields $D_s/F$ defined by
$$
                        \chi_0+[s]\chi_q,\qquad s\in\mathbf F_p^\times,
$$
where $[s]$ can be **any** unit lift of $s$. These fields have conductor $q_0q$. Say there is a success at $s$ if
$$
                       \operatorname{Tr}_{D_s/F}E(D_s)
                                      \not\subseteq p^B E(F).
                                                                    \tag{1}
$$
More generally call it a success through $j\le B$ if the right side in (1) is replaced by $p^j E(F)$. No full-orbit, Heegner primitivity or auxiliary rank condition is imposed in this test.

For a set of anchors $q_0$ of relative natural density $1-p^{-2}$ in $\mathcal Q_B$, the following statements hold.

* The upper relative natural density of $q\in\mathcal Q_B$ admitting at least **four** successes through $j$ is at most $p^{-n_j}$. The estimate even allows searching over the lifts separately at each slope and over the identifications.
* If $T$ is finite and $j>\frac12\operatorname{length}T$, then **every** other prime $q$ gives at least $p-2$ successes through $j$, for every choice of lifts and identifications.

Consequently for each $B$ the property that the upper relative density of four successes in (1) is greater than $p^{-2}$ at an anchor forces $p^{B-1} T=0$ provided the anchor is in the indicated set. One may dispense with selecting anchors altogether. If $T$ is infinite then **for every $B$** the anchors for which that upper relative density exceeds $p^{-2}$ have upper relative density at most $p^{-2}$. If $T$ is finite then for all sufficiently large $B$ they have lower relative density at least $1-p^{-2}$. These are iterated densities, first varying $q$ at each fixed $q_0$. They concern actual rational auxiliary primes. A result on the positive side of this gap for infinitely many study primes is still needed.

## A cubic obstruction for any norm

Use the simultaneous graphs of [the actual Heegner point formula](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md). Put $k=\mathbf F_p$, $S=\operatorname{Sel}_p(E/\mathbf Q)$ and write $M=E(\mathbf Q)^\wedge_p$, with $M/p$ having basis $P_1,P_2$. Put $S_j=\operatorname{im}(\operatorname{Sel}_{p^j}(E/\mathbf Q)\to S)$, so $S_j/(M/p)=T_{\ge j}$.

For a direction $\chi$ write $l_\chi$ for the linear mixed row and $Q_\chi$ for the homogeneous quadratic alternating positive block of the residual graph. Its restriction to $\ker l_\chi$ is the [intrinsic quadratic obstruction](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md), up to the common pairing convention. The cubic functional
$$
              B_j(\chi)= (l_\chi\wedge Q_\chi)(P_1,P_2,-)|_{S_j}
                                  \ \in T_{\ge j}^{\vee}             \tag{2}
$$
depends only on that restriction when $l_\chi\ne0$. In particular a change by a wedge with $l_\chi$ has no effect. The row may be normalized by pairing with the negative generator $T_-$ as in [the split prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md). Under this normalization the row and restricted block agree with the cochain obstructions, up to fixed nonzero factors from the pairing and sign conventions. The graph uses a single residual localization basis and the dual basis for its singular coordinates.

We claim that **every success through $j$ forces $B_j(\chi)=0$**. In the cyclic graph use the parameter $z=(\sigma-\sigma^{-1})/2$. Truncate at degree two modulo $p^j$, which is permissible since $j\le B$ and $p>3$. Write the matrix and the point parameter as
$$
 \mathcal A=\begin{pmatrix} A+z^2Q & z\ell\\ -z\ell^{\rm t}&0\end{pmatrix},
 \qquad
 \binom{x_0+z x_1+z^2 x_2}{v_0+z v_1+z^2 v_2}.
$$
Here $A$ is the constant positive block, $\ell^{\rm t}$ lifts the row and the reductions of $Q,\ell^{\rm t}$ give the blocks in (2). The augmented vector is the trace, with $x_0$ a rational point vector, $v_0$ the negative component. If $l_\chi|_{S_j}=0$ there is nothing to prove. Otherwise choose $u\in\ker(A\bmod p^j)$ with $\ell^{\rm t}u=1$. Pairing the degree-one positive equation with $u$ gives $v_0=0$. For a successful norm write $x_0=p^t P$ with $0\le t<j$ and $P$ primitive in $M$. We have
$$
                   \ell^{\rm t}x_0=0,\qquad
                  A x_2+Q x_0+\ell v_1=0\bmod p^j .
$$
Pairing again with $u$ gives $p^t\mid v_1$. Pair with any vector in the constant kernel, divide by $p^t$ and reduce modulo $p$. It follows that $P\bmod p$ is killed by $l_\chi$ and contraction of $Q_\chi$ with it on $S_j$ is proportional to $l_\chi$. Thus contraction of the wedge in (2) with this nonzero point vector vanishes on $S_j$. This proves the claim, even if the row vanishes on both rational points.

For the two-prime family four distinct successes force the polynomial $B_j(\chi_0+s\chi_q)$ of degree at most three to vanish identically. In particular
$$
                         (dB_j)_{\chi_0}(\chi_q)=0.                 \tag{3}
$$
This condition is invariant under rescaling either character. It uses only the residue characters.

## The norm when the original group is finite

Suppose $T$ is finite with $w=\tfrac12\operatorname{length}T$. For **any** cyclic direction with $l_\chi|_{M/p}\ne0$, the signed Pfaffian in the integral tame graph lifts formally to $zH(z)$ with $H(0)$ a primitive rational point vector times $p^w$. This follows by using every finite pair of the constant block and the mixed row on the two free coordinates for the linear term. The formal vector $H$ is still in the kernel by cancellation of $z$. Its image in the full group ring therefore gives a compact class with the stated trace. Its old rational projection is a point. On every nontrivial character it is also a point, by the unit Pfaffian formula and invertibility of $z$ there. This includes zero projections. Saturation gives an actual completed point, which can be approximated by a point modulo $p^B$ for (1). Thus $j>w$ gives a success. If $l_{\chi_0}|_{M/p}\ne0$, at most one finite slope has vanishing row on the plane, proving the asserted $p-2$ bound.

## Counting rational primes with the differential condition

We give the counting argument since separate attainability for each functional would not imply the density claim. Normalize a residual prime character by choosing a place over $q$ and a fixed primitive $p$-th root of unity. On the first residue factor use the logarithm of the $p$-th power residue symbol relative to that root, with the negative on the conjugate factor. This determines the ring class character since $p$ does not divide the class number. Changing these choices rescales the character. We count Frobenius elements with this choice made, and use only scale-invariant events for rational primes.

First, on the admissible Frobenius set the row $l_q$ has uniform distribution on $S^\vee$ with these orientations. To see this, include in a finite Galois quotient the division data through $p^B$, fixed cocycles for $S,T_-$, their cup primitives as in the split prescription, and the $p$-th roots of ratios of generators of class-number powers of the finitely many split prime ideals in their ramification supports and at the bad and study places. At inert and ramified rational primes the ideal classes are fixed by conjugation and have zero image in an odd anticyclotomic quotient when unramified there. At a split fixed place the unramified value of the new character is determined by Frobenius on the indicated radical, dividing by the class number and using a fixed reciprocity convention. In particular for two normalized primes with the same fixed-place data their difference character vanishes at all the fixed places.

For that difference the corrected primitive formula (2)–(3) of the split prescription applies as a difference of the two evaluations. The only local requirements in the formula are acyclicity at the two new primes and triviality of the difference character at the fixed places. At the new places $g-1$ is invertible on $E[p]$ by the defining congruences, with $g$ the selected Frobenius. The two conjugate contributions add, with the same nonzero factor under the generator normalization. Thus the row is determined by the finite data, even without imposing splitting at every fixed place. More explicitly the comparison first shows equality for equal data, then computes changes for different data with the same fixed-place part. All finite data under discussion can be realized outside the finite excluded set by Chebotarev.

Within any allowed division and fixed-place fiber, left multiplication by commutators of elliptic translations shifts the row through all of $S^\vee$ and preserves the other conditions. In detail choose two translations over the division field through $p^B$, fixing the radicals, one of value $r(x)e_1$ on $x\in S$ and zero on $T_-$, the other zero on $S$ and of value $e_2$ on $T_-$, for $e_p(e_1,e_2)=1$. These are possible by absolute irreducibility, the matrix-unit argument and scalar-weight separation of the split prescription. The commutator has zero cocycle values, and evaluation of $d\theta=e_p(x\cup T_-)$ shows its primitive increment is $\pm r(x)$. Thus the correction term at Frobenius is unchanged and the row is shifted by an arbitrary prescribed vector. Each such left multiplication is a bijection of the finite Frobenius set. This proves uniformity, and in particular the condition $l_{\chi_0}|_{M/p}\ne0$ selects relative density $1-p^{-2}$.

Now fix such an anchor and put $L=\ker l_{\chi_0}$. Choose reflection-invariant first lifts in the twice extended coefficient $E[p]\otimes k[t]/t^2$ twisted by $1+t\chi_0$, for a basis of $L$. Enlarge the finite data to include the anchor field, these cocycles, and the primitives of all their pairwise cups under the symmetric pairing
$$
                  [u,v]_2=[t]\, e_p(u(t),v(-t)).
$$
Add the new fixed-place radicals, including at the anchor. We assert that conditional on the first row, the value of $(dB_j)_{\chi_0}(\chi_q)$ is uniform on $T_{\ge j}^\vee$. For two primes in the same row and fixed-place fiber, write $\epsilon$ for the difference character. The difference of the derivatives is
$$
          (l_{\chi_0}\wedge (dQ)_{\chi_0}(\epsilon))(P_1,P_2,-)
                            \big|_{S_j},                             \tag{4}
$$
where the varying form need only be evaluated on $L$. This is because $l_\epsilon=0$. By the mixed obstruction identity, the form on $L$ in (4) is computed by the corrected primitives of the twice extended coefficient. In the [cochain evaluation](../notes/2026-12-10-the-differential-of-the-minimum-split-trace-spans-the-original-selmer-group-and-determines-the-full-new-primary.md), formula (4), the inverse $(g-1)^{-1}$ still exists when the new prime does not split in the anchor field. Modulo $t$ it is invertible by acyclicity. This is the only needed change in the evaluation. At fixed places $\epsilon$ vanishes as above, and the two lifts are locally coboundaries at either new prime. This proves finite dependence for the derivative as well.

Choose elements $a,b$ fixing the division, anchor and radical fields with translations on $S$ equal to $r(\cdot)e_1,r'(\cdot)e_2$ and zero on $T_-$. Choose $h$ with anchor value one, with trivial division action and zero first translations. This is possible since the anchor character, elliptic translations and radicals have respective scalar weights zero, one and two. On $[h,a]$ the lifted cocycles take values $t r(\cdot)e_1$ up to a common sign. Thus on $[[h,a],b]$ the lifted cocycles vanish while their pairwise cup primitives change by the alternating form $\pm r\wedge r'$, by expansion of the differential on these commutators. The original row primitives do not change, since the first translations of $[h,a]$ vanish. This is the triple commutator calculation of the quadratic obstruction, and works by left multiplication on every Frobenius element under consideration, as all correction terms are fixed. We may choose arbitrary sums of these shifts. It follows that (4) is shifted uniformly through the image of all alternating forms on $L$.

That image is $T_{\ge j}^\vee$. Indeed choose a basis $P,R$ of the point plane with $l_{\chi_0}(P)=0$, $l_{\chi_0}(R)=1$. The expression becomes, up to a fixed nonzero factor, evaluation of the alternating form at $P$ and $u-l_{\chi_0}(u)R$ for $u\in S_j$. The latter vectors modulo $P$ identify $T_{\ge j}$ with $(L\cap S_j)/kP$. This proves uniformity using bijections within the same first-row fibers.

Finally take the normal closure of the finite data over $\mathbf Q$. Admissibility is a nonempty union of conjugacy classes, with the scalar $-1$ giving examples. Averaging over choices of primes above each rational prime amounts to uniform averaging over its Frobenius conjugacy class. The zero differential and the nonzero anchor-plane restriction are unchanged by those choices. Chebotarev therefore gives relative natural density exactly $p^{-n_j}$ for (3). The inclusions and the lower bound proved earlier settle the claims. Since all $n_j$ are even, any nonzero $T_{\ge j}$ has dimension at least two. This proves both the exponent bound and the density dichotomy.
