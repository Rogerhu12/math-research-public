# Maximal simultaneous auxiliary adic images over a fixed full-six field

**Proved.** Let $B$ be any fixed number field and $S$ any fixed finite set of primes containing $2,3$. Put $R=\prod_{\ell\in S}\mathbf Z_\ell$ and let $\mathcal D_B\subset R^\times$ be the image of $G_B$ under the $S$-adic cyclotomic character. Except for finitely many geometric $j$-invariants, every $E/B$ with $E[6]$ rational over $B$ has the following **exact joint linear image**:
$$
 \rho_{E,S}(G_B)=
 \{g\in\mathrm{GL}_2(R): g\equiv I\bmod6,\quad \det g\in\mathcal D_B\}.        \tag{1}
$$
The assertion is vacuous unless $\mu_6\subset B$. Neither the individual $E$ nor its conductor nor its height is a parameter of the exceptional list. We do not assert effectivity.

In particular, in the [four remaining rational-cube comparisons](R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md), after the same simultaneous twist fixing the reference $A$ let $B=\mathbf Q(A[6])$. For every fixed $S$, all sufficiently large exceptional $p$ satisfy (1). Therefore every fixed additional adic constraint excluding even one element of (1) gives an absolute bound on $p$ in these four families. We will also deduce full mod-four image over $\mathbf Q$ for sufficiently large $p$, with no condition on $p\bmod12$.

## Every strict congruence refinement ramifies at a cusp

Fix $6\mid n$ supported on $S$, and put $B_n=B(\mu_n)$. Work on a fixed pairing component of the full basis curve $X(n)$ over $B_n$. Its quotient to $X(6)$ on the compatible component is geometrically Galois with group
$$
             G_n=\ker(\mathrm{SL}_2(\mathbf Z/n)\to\mathrm{SL}_2(\mathbf Z/6)).
$$
There is no extra sign factor: of the two global representatives differing by $-I$, exactly one fixes a specified reduction to a 6-basis when the projective class preserves it. This uses full bases and the usual isomorphism of a marked elliptic curve with the simultaneously negated marking. Both groups of congruence matrices contain no elliptic stabilizers after passage to the modular action. The geometric curve $X(6)$ has genus one: the projective index is $72$, the cusp widths are six and there are twelve cusps, so the genus is $1+72/12-12/2=1$.

We show directly that the inertia groups over the cusps generate $G_n$. Their generators include all conjugates of $U(6)=I+6E_{12}$ by $\mathrm{SL}_2(\mathbf Z)$ reduced modulo $n$: in the upper half-plane the cusp of a conjugating matrix is its translate of infinity and the width downstairs is six. These reductions give all conjugators in $\mathrm{SL}_2(\mathbf Z/n)$ by elementary generation. Powers give $U(6j)$ for arbitrary $j$; by CRT we may address one prime power at a time. For $\ell\ge5$ the upper and lower elementary matrices so obtained generate the whole local special linear group by row reduction.

For $\ell=2,3$ use the layers $j\ge1$ of the kernel of reduction modulo $\ell$. In each layer the map $I+\ell^jX\mapsto X\bmod\ell$ has image contained in the trace-zero matrices. It is already spanned by the conjugates of $E_{12}$: take also $E_{21}$ up to sign, and conjugate by the lower shear with parameter one to get a matrix with diagonal entries $-1,1$. This spans even in characteristic two, where the scalar matrix is required. These generators in each layer are supplied by powers of the cusp elements supported at that single prime. Induction up the finite filtration proves generation of the full kernel. This proves the claim, including composite levels.

For each proper subgroup $U<G_n$, the connected intermediate curve $X(n)/U\to X(6)$ is therefore ramified: an unramified intermediate cover would have every cusp inertia acting trivially on the cosets of $U$, impossible by generation. Riemann–Hurwitz over a genus-one base gives genus at least two. All these curves are defined over $B_n$ on the specified pairing component, and there are only finitely many subgroups and possible pairing choices. By G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern* (1983), the Mordell conjecture, their $B_n$-points give just finitely many $j$-values.

For $E[6]$ rational over $B$, choose an $n$-basis and matching pairing. The image of $G_{B_n}$ in this basis lies in $G_n$. If it is a proper subgroup $U$, the marked point descends on $X(n)/U$ to $B_n$. Thus outside the finite list it is all of $G_n$. This is a statement on the linear image: even though the moduli problem identifies opposite bases, the image under consideration fixes the ordered basis modulo six, and $-I$ is not in $G_n$. The determinant on $G_B$ has its full prescribed image by the Weil pairing; therefore its image modulo $n$ equals the reduction of the right side of (1).

## One finite layer controls the product of towers

Write $G$ for the right side of (1). It is open because the cyclotomic image has finite index (bounded by $[B:\mathbf Q]$), and reduction modulo six is a finite condition. Choose $b\ge2$ large enough that
$$
                  P_b=\prod_{\ell\in S}(I+\ell^b M_2(\mathbf Z_\ell))\subset G .
$$
Use the finite result once at $n=\prod_{\ell\in S}\ell^{b+1}$. For the actual closed image $H\subset G$ outside that list, $H\cap P_b$ surjects onto $P_b/P_{b+1}$. Its projection to each local principal subgroup is the entire subgroup: a leading matrix at level $j\ge b$ is retained one layer higher on raising to the $\ell$-th power by binomial expansion, including at two since $j\ge2$. Thus all successive layers are attained, and the projection is compact and closed. Finally a closed subgroup of a product of these pro-$\ell$ groups surjecting to every factor is the product: in every finite product quotient its order is divisible by each local order and these are pairwise coprime. Hence $P_b\subset H$, and the already proved surjectivity in the finite quotient gives $H=G$. This avoids a union of exceptional lists over infinitely many exponents.

## The same four original families

In the [actual six-marking setting](R2119-the-actual-full-six-marking-preserves-negative-central-signs-for-four-fixed-cm-comparisons.md) use the fixed reference of discriminant $-d^3$, $d=19,43,67,163$. After the common quadratic twist, the actual isomorphism at six puts $E[6]$ over $B=\mathbf Q(A[6])$. There are only four fixed choices of $B$. For each exceptional geometric invariant in the finite list which is rational and non-CM, choose one rational model. All other rational models of it are quadratic twists. They have the same projective images and thus the same failure of projective surjectivity. By J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques* (1972), the open image theorem for each fixed non-CM curve, only finitely many primes on that finite list can be actual nonsplit-normalizer primes. This gives the asserted absolute threshold for fixed $S$.

In fact the actual **full 2-adic image** over $\mathbf Q$ is then $\mathrm{GL}_2(\mathbf Z_2)$. By (1) it contains the kernel of $\mathrm{SL}_2(\mathbf Z_2)\to\mathrm{SL}_2(\mathbf F_2)$ on the normalized model. Its mod-two image is $S_3$: it is transitive by the rational-isogeny exclusion in the original problem and has nontrivial sign $\mathbf Q(\sqrt{-d})$. This field ramifies at the odd prime $d$, so it is not contained in the 2-power cyclotomic field. As it is the only nontrivial abelian subextension of the $S_3$ field, the mod-two action and the 2-adic determinant have full product image. Their common kernel is exactly the group just supplied by (1). This proves full image on the normalized curve. For any quadratic twist the projective image is unchanged. Every subgroup with this full projective image contains $-I$ if it maps onto the image modulo $\{\pm I\}$: indeed lifts up to sign of the coordinate interchange and $\operatorname{diag}(1,-1)$ have commutator $-I$. A quadratic twist does map onto that quotient, so its image is still full.

This removes the entire nonfull mod-four alternative of [R1933, §3](R1933-original-octahedral-rank-bridge-and-forced-zero.md) for sufficiently large exceptional coefficients on these four comparisons and includes every higher dyadic layer. The bound depends on the fixed auxiliary set; taking it to include the varying exceptional coefficient would not give a uniform conclusion.

## The exact gcd of the original pole orders

This has a consequence for the original denominator, without referring to a choice of level structure on the new auxiliary factors. In the same four comparisons write
$$
                      D_E=\gcd_{v_qJ<0}(-v_q J).
$$
Recall the exact module criterion of the rational-cube reduction: $6\mid D_E$ and every $m\mid D_E$ gives $E[m]\simeq A[m]$ for the same model pair. For any fixed real $R_0\ge3$, once the original exceptional coefficient exceeds a bound depending only on $R_0$, we have
$$
         v_2(D_E)=v_3(D_E)=1,\qquad
         \text{every prime divisor of }D_E/6\text{ exceeds }R_0.
$$
Indeed take $S$ to include all primes up to $R_0$. The CM field is contained in $B$, for it is the sign field at two. Over $B$ the CM endomorphisms are defined and the image on $A[\ell^j]$ is contained in the multiplication units of $\mathcal O_K/\ell^j$. This follows as well from the rank-one projective CM lattice, locally free at every prime of the maximal order, including the ramified one. For $\ell=2,3$ the CM action is trivial modulo $\ell$, so its image modulo $\ell^2$ has order at most $\ell^2$; (1) contains the full trace-zero kernel of order $\ell^3$ there. For each other $\ell\in S$ the CM image modulo $\ell$ is abelian while (1) contains the nonabelian special linear group. This proves the assertion, since a common quadratic twist preserves the isomorphism criterion. It constrains the gcd, not the valuation of every individual pole.
