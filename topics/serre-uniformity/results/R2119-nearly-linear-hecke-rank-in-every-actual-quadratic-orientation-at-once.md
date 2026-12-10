# Nearly linear Hecke rank in every actual quadratic orientation at once

**Proved.** Let $E/\mathbf Q$ be non-CM with any nonempty set of actual exceptional primes $p>37$, and at each choose any attained nonsplit Cartan normalizer level $p^a$. Write $N$ for their product, $t=\omega(N)$ and $D=\prod_{p^a\Vert N}p^{2a-1}(p-1)$. At each such prime let $K_p$ denote its original rotation field. Independently we may include a two-marking modulo the alternating subgroup of $\mathrm{GL}_2(\mathbf F_2)=S_3$; write $e=1$ if included and zero otherwise. Its sign field is the discriminant squareclass of $E$ (allow the trivial character). No restrictions on the invariant or any of its poles are imposed.

Take the smooth projective modular curve $X$ with oriented nonsplit Cartan markings modulo $p^a$ at the chosen prime powers, and the optional alternating marking at two. It has the elementary abelian group $B$ of $2^{t+e}$ independent orientation switches. Write $P$ for one lift of the actual marked point, $J_X$ for the Jacobian and $\rho:G_{\mathbf Q}\to B$ for the original vector of quadratic characters. Distinct factors in this vector may coincide. For each nontrivial $\chi:B\to\{\pm1\}$ put
$$
  Z_\chi=\sum_{\beta\in B}\chi(\beta)[\beta P],\qquad
  x_\chi=[Z_\chi]\in J_X(\overline{\mathbf Q}),\qquad
  \epsilon_\chi=\chi\circ\rho .
$$
Use $Z_1=(T_3-4)\sum_{\beta\in B}[\beta P]$ for the trivial character, again of degree zero. Here $T_m$ denotes the **cyclic** degree-$m$ Hecke correspondence transporting the markings. Put
$$
 r_\chi=\dim_{\mathbf Q}\langle T_m x_\chi:(m,30N)=1\rangle_{\mathbf Q}
    \quad\text{in }J_X(\overline{\mathbf Q})\otimes\mathbf Q .
$$

For absolute constants $c_0,c_1>0$ take $Y=\lfloor c_0\sqrt{D/2^t}\rfloor$. Then simultaneously for **all** these characters
$$
 r_\chi\ \ge\
 \frac{\#\{m\le Y:(m,30N)=1\}\log 2}
      {\log(1+4Y^2)}\ \gg_\eta N^{1-\eta}
             \quad(N\text{ sufficiently large},\ \eta>0).       \tag{1}
$$
For one prime power $N=p^a$, this gives $r_\chi\ge c_1 N/\log N$. These are ranks on the $\chi$-component over $\mathbf Q$ twisted by the actual $\epsilon_\chi$. Different $\chi$-components are independent even when their arithmetic fields agree. In particular for $N=p$ and $e=1$, the two components with a nontrivial two-sign give $\gg p/\log p$ distinct weight-two Hecke eigenvalue systems **each**, counting embeddings, with vanishing central values after their respective original twists. This includes every integral $j$. Below we specify when these are even-sign central zeros. We do not assume that any prescribed eigenform contributes.

The Hecke torsion and gonality arguments are related to [R1010, §§4–6](R1010-original-CM-divisor-nontorsion-in-nonCM-part.md), which concerned a particular CM divisor on a different six-level curve. Here we use the original non-CM point and count simultaneous independent eigenvalue systems by comparing all subsets of a short list. We make no assumption on the field of definition of any individual isogeny neighbor.

## 1. Level, Galois action and reduction

At a factor $p^a$ the determinant on the nonsplit Cartan is the unramified quadratic norm and is onto (residue-field norm and then trace on successive principal-unit layers). Its projective order is $p^{a-1}(p+1)$; division of the projective group order gives index $p^{2a-1}(p-1)$. The extra alternating factor has index two and determinant is trivial there. The Chinese remainder theorem and full determinants give one geometric component, of congruence index $2^eD$ in $\mathrm{PSL}_2(\mathbf Z)$, and all local scalar matrices lie in the level group. Hence by [D. Abramovich, *A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/pdf/alg-geom/9609012),
$$
                     \operatorname{gon}_{\mathbf C}X\ge (7/800)2^eD .       \tag{2}
$$

The switches are rational: they are right changes of marking normalizing the level group on the union of Weil-pairing components. They commute with the indicated prime-to-level isogenies. The points $\beta P$ are all different because the only geometric automorphisms of $E$ are scalar signs. Galois acts on them by $\rho$, so $\sigma Z_\chi=\epsilon_\chi(\sigma)Z_\chi$. All the classes in the span descend to the $\epsilon_\chi$-twist of the connected $\chi$-factor up to isogeny: apply the integral multiple $\sum_{\beta\in B}\chi(\beta)\beta$ of the rational projector and then twist by $[-1]$. This also makes the rank comparison precise if the arithmetic character is trivial.

At 5 the level is prime to the residue characteristic and $X$ and its Jacobian have good reduction: on a fine level the model is smooth and the effective marking stabilizers at interior points have order dividing 24, while the cusp inertia has order supported on the level. The quotient is tame at these stabilizers; equivalently use the prime-to-level models in the cited modular arguments. We use the classical Eichler–Shimura congruence on the reduced Jacobian
$$
                       T_5=\mathrm{Fr}+5\,\mathrm{Fr}^{-1}
$$
in rational endomorphisms, with $\mathrm{Fr}$ the 5-power Frobenius. The two components of the reduced isogeny correspondence are relative Frobenius and its transpose; the marking correction by $[5]$ is scalar, hence trivial. This is the usual prime-to-level congruence as in [R1010, (1010.10)](R1010-original-CM-divisor-nontorsion-in-nonCM-part.md); using a full auxiliary fine level and descending up to isogeny gives the same identity. In particular it holds integrally after composing with $\mathrm{Fr}$ by torsion-freeness of the endomorphism group. It may therefore be evaluated on geometric torsion using the bijective Frobenius on geometric points.

Suppose a degree-zero divisor $Z$ with character $\epsilon_\chi$ gives a torsion point. Reduction is injective on torsion over the local quadratic or trivial field at 5: its absolute ramification index is at most two, and the kernel of reduction lies in the formal logarithm's domain of injectivity, since $1/2>1/(5-1)$. If the character ramifies there, an inertia element negates the reduced point and fixes it, so $2[Z]=0$. Otherwise Frobenius acts by $\epsilon_\chi(5)$, giving $(T_5-6\epsilon_\chi(5))[Z]=0$ by the congruence and injectivity. Thus in all cases one may use the integral operator
$$
 U_\chi=2\quad(5\text{ ramified}),\qquad
 U_\chi=T_5-6\epsilon_\chi(5)\quad(5\text{ unramified})
$$
to kill torsion relations coming from these particular divisors.

## 2. Many distinct subset sums

Write $d_m=m\prod_{\ell\mid m}(1+1/\ell)$, the number of cyclic order-$m$ subgroups. For $I=\{m\le Y:(m,30N)=1\}$ and coefficients $a_m\in\{0,\pm1\}$ not all zero, consider
$$
                  U_\chi\sum_{m\in I} a_m T_m Z_\chi .             \tag{3}
$$
This is a nonzero **divisor**. In fact products at the pairwise coprime degrees $m,3,5$ compose into cyclic isogenies of the product degree. The terms with the largest auxiliary factor (3 for the trivial character, 5 for the unramified case, both when both apply) cannot cancel with the others, since $m$ is prime to 15. Different cyclic degrees and kernels give different target invariants: homomorphisms from $E$ to a fixed isogenous curve form a free group of rank one, and a cyclic isogeny must be primitive, since a nontrivial integer multiple would kill a full torsion square. Thus two such isogenies into isomorphic targets agree up to sign under an isomorphism. For one given kernel the transported markings for different switches remain distinct under this identification, as the isogeny induces an isomorphism on level torsion. All statements here apply in characteristic zero.

The total variation of (3), i.e. the sum of absolute multiplicities, is at most
$$
               12\cdot8\cdot 2^{t+e}\sum_{m\le Y}d_m
               \ \le\ 192\cdot 2^{t+e}Y^2.
$$
Indeed $d_m\le\sigma_1(m)$ and $\sum_{m\le Y}\sigma_1(m)=\sum_{d\le Y}d\lfloor Y/d\rfloor\le Y^2$. Take $c_0=1/200$. The bound is then strictly smaller than (2). If $\sum a_m T_m x_\chi$ were torsion, (3) would be principal, giving a nonconstant function of degree less than the gonality. This is impossible. All $2^{|I|}$ subset sums are consequently distinct modulo torsion.

## 3. Why distinct subset sums here force large rank

A rank-one group can accommodate arbitrarily many distinct subset sums. We use the bounds on the **operators** and the integral Hecke action on the cyclic space to prevent this.

The prime-to-$30N$ cyclic Hecke operators are commuting, self-adjoint for the Jacobian polarization. Indeed the dual isogeny reverses the correspondence, with scalar marking adjustment by $[m]$ trivial on this level. Coprime-degree correspondences commute by the unique primary decomposition of the kernel. At a prime $\ell$ the cyclic $\ell^j$ operators are the distance-$j$ sums on the $(\ell+1)$-regular isogeny tree, equivalently obtained by removing the immediate backtracking steps. Thus $T_\ell^2=T_{\ell^2}+(\ell+1)I$ and $T_\ell T_{\ell^j}=T_{\ell^{j+1}}+\ell T_{\ell^{j-1}}$ for $j\ge2$, with the same scalar convention. One may check these identities on the generic non-CM fiber by counting cyclic extensions of a fixed chain, which proves the correspondence identities. In particular the indicated span is stable under their algebra.

In the faithful differential representation in characteristic zero the eigenvalues of $T_m$ have absolute value at most $d_m$: pullback along either projection of the normalized correspondence scales the $L^2$ norm of holomorphic differentials by $\sqrt{d_m}$ and trace is the adjoint. Thus the commuting algebra is a product of totally real fields (simultaneous real eigenvalues and no nilpotents). Its image on the rational cyclic span is a quotient, still with this eigenvalue bound. All its $T_m$ preserve the saturated lattice given by intersection with the Mordell–Weil group of the common finite field of definition modulo torsion. On the cyclic span the joint real eigenspaces each have dimension one: over $\mathbf C$ the projection of the generating vector spans the entire part for each character. In particular there are exactly $r_\chi$ simultaneous characters there.

Map each subset operator $\sum_{m\in S}T_m$ to its vector of these $r_\chi$ real eigenvalues. They belong to $[-Y^2,Y^2]^{r_\chi}$ and the vectors of distinct subsets differ. Their sup distance is at least one: the characteristic polynomial of the difference on the invariant lattice is integral, so the product of its nonzero eigenvalues is a nonzero integer up to sign. There is at least one such eigenvalue by simultaneous diagonalizability and §2. Packing the box, for instance into intervals of length at most $1/2$, gives $2^{|I|}\le(1+4Y^2)^{r_\chi}$. This proves the first inequality in (1).

Finally $D=N^2\prod_{p\mid N}(1-1/p)$ and $2^t=N^{o(1)}$ (bound $2$ by $p^\varepsilon$ except for finitely many primes). Hence $Y=N^{1-o(1)}$ and inclusion-exclusion gives
$$
 |I|=Y\,\varphi(30N)/(30N)+O(2^{t+3})=N^{1-o(1)}
$$
since every Euler factor is at least $1/2$. For one prime power $Y\asymp N$ and the same formula gives $|I|\gg N$. This completes the rank proof.

## 4. Two actual sets of central zeros for a single coefficient

Take $N=p$ and $e=1$. Write $\delta$ for the sign of $E[2]$, $\varepsilon$ for the character of $K_p$ and $\xi=\delta\varepsilon$. For the character of $B$ reading only the two-switch, the quotient by its kernel has level group $A_3\times N_{\rm ns}(p)$. For the product character it is the equal-sign subgroup of $S_3\times N_{\rm ns}(p)$. Pullback and norm identify the corresponding anti-invariant Jacobians up to isogeny with precisely the two $\chi$-components of $J_X$: the composition on the upstairs side is the sum over the kernel. These isogenies commute with the Hecke operators in (1).

Use the geometric spectrum of [R330, §§3–4](R330-actual-discriminant-double-cover-and-persistent-central-zero.md), [R1917, §§3–5](R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md) and the sign table of [R1923, §§1–3](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md). These identifications are about the modular curves, independent of any nonintegrality used in those papers to get points. The two components respectively have weight-two trivial-nebentypus new spectra of exact level $4p^2$ with
$$
 \begin{array}{c|c|c}
  \epsilon_\chi & W_4 & W_{p^2}\\ \hline
  \delta & -1 & +1\\
  \xi & -1 & -1 .
 \end{array}
$$
There are $\gg p/\log p$ distinct eigensystems in each indicated space on whose rational isotypic factors the original modified point projects nontorsion after the indicated twist. Indeed the Hecke module in (1) is generated by that point, and a rational factor with torsion projection contributes no character to its rational span. The unramified eigenvalue systems of this span occur in the modular Jacobian by the algebra argument in §3. Counting embeddings here means counting distinct systems, not claiming as many rational simple factors.

For every such system $f$ we have $L(f\otimes\epsilon_\chi,1)=0$: otherwise Shimura's algebraicity and conjugacy of critical values give nonvanishing for the full orbit, and [K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms* (2004), Corollary 14.3](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120) gives rank zero on the rational twisted factor, as in the cited arguments. For $p\nmid\operatorname{cond}(\epsilon_\chi)$ the root number in the first row is $\delta(-1)$ for odd conductor and $-\delta(-1)$ for even conductor; in the second row it is $-\xi(-1)$ for odd conductor and $\xi(-1)$ for even conductor. This follows from the same two-place calculation and the opposite $p$-sign. Thus whenever the corresponding sign is positive, **all these active systems have central order at least two**. No common-sign assertion at ramified $p$ is needed.

The result controls the support of the actual point rather than every system in the ambient space. An upper bound of smaller order than $p/\log p$ on the ranks of just one such actual twist, uniformly for the relevant original inputs, would give an absolute exclusion. A nonzero central value on one unspecified factor of a much larger space does not supply that bound.
