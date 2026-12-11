# R2188 — A skew matrix of reductions of true trace points recovers every ordinary truncation using only residual Selmer input

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-skew-matrix-of-reductions-of-true-trace-points-recovers-every-ordinary-truncation-using-only-residual-selmer-input.md)。以下保留全部证明正文。

# A skew matrix of reductions of true trace points recovers every ordinary truncation using only residual Selmer input

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and take a sufficiently large good split prime $p$. Write $S=\operatorname{Sel}_p(E/\mathbf Q)$, $A=\Sha(E/\mathbf Q)[p^\infty]$ for the usual locally trivial primary group, $n=\dim_{\mathbf F_p}A[p]$ and $r=\operatorname{corank}_{\mathbf Z_p}A$. Suppose $n>0$. This even integer is less than $p$. Fix *only* a basis $a_1,\ldots,a_n$ of $A[p]$, arbitrary finite Selmer lifts $u_i\in S$, and two old rational point generators modulo prime-to-$p$ index. For an arbitrary target $P=p^m$ no lift of any $a_i$ in $A$ to higher order is required as input.

**Theorem.** One can build a tame square plane $U/K$ of group $(\mathbf Z/P)^2$ as in [R2176](../notes/2026-12-11-arbitrary-depth-simultaneous-capitulation-of-prescribed-original-classes-in-two-generator-tame-fields.md), with distinguished cyclic axes $D_i/K$ and named inert conducting primes $q_1,\ldots,q_n$, using the given residual data and the full $P$-Kummer classes of the two known points. There are two further conducting primes. Each distinguished cyclic field kills an actual original Weil–Châtelet class $w_i$ of order $P$ with $p^{m-1}w_i=a_i$; the whole rational plane kernel is $C=\bigoplus_i\langle w_i\rangle$. Despite use of only the original socle, one has
$$
                      C\cap A=A[P].                               \tag{1}
$$
From genuine generators of the cyclic trace-zero point lattices there is an alternating matrix $M_m\in\operatorname{Mat}_n(\mathbf Z/P)$ with
$$
                \ker M_m \ \simeq\ C\cap A=A[P].                   \tag{2}
$$
Every off-diagonal entry is a local unit normalization of reduction of a true trace generator on one axis at the named conductor of the other axis, multiplied by the change of inertia generator. Both factors used to normalize the local row and the inertia parameter are units. The two extra conductor rows vanish on the entire Weil–Châtelet kernel. A construction and the orientation of the matrix are given below.

Thus a principal Pfaffian of order $2k$ which is nonzero modulo $P$ proves $r\le n-2k$. If the full Pfaffian is nonzero, the original usual primary is finite and
$$
                    |A|=p^{2v_p(\operatorname{Pf} M_m)}.           \tag{3}
$$
Conversely, when $A$ is finite the full Pfaffian is nonzero at every sufficiently high precision. In particular when $n=2$ a single nonzero crossing reduction at one precision already certifies finiteness. The matrix also specifies the two-plane saturation group of [R2180](../notes/2026-12-11-recovering-the-whole-ordinary-truncation-from-the-saturation-of-two-disjoint-point-lattices.md), when two planes are built solely from this residual input with disjoint conductors.

## Calibrating the conducting primes and the genuine lifts

Apply the mixed theorem of R2176 with every *input* order $p$ and common *axis* order $P$. Complete $u_1,\ldots,u_n$ to a basis of $S$ by the two old point Kummer classes $b_1,b_2$. The named rows are dual to the $u_i$ and the remaining two rows are dual to the $b_t$. Write $q'_1,q'_2$ for the primes in these two extra rows. Their primitive inertia labels in the plane agree; each named label is projectively distinct from the others and the extra label modulo $p$. The $i$th axis is split at $q_i$ over $K$ and totally ramified of degree $P$ at every other conductor. Every conductor $q$ is congruent to $-1\bmod P$, its old division-field Frobenius is conjugate to complex conjugation at precision $P$, and the entire plane is split above $p$ and at the fixed bad places over $K$.

Impose one additional full-precision calibration. At all the $q_i$ both *old rational point* $P$-Kummer classes have zero finite evaluation. At $q'_1,q'_2$ their two rows give a diagonal matrix over $\mathbf Z/P$ with unit diagonal. This is compatible with every original row and every alternating first lifting form: on the kernel of the full division and splitting-test field the joint evaluations of the $n$ residual $u_i$ and the two $P$-Kummer lifts of $b_1,b_2$ fill their full mixed product by residual absolute irreducibility, scalar disjointness and Nakayama as in R2176. Prescribe the full two columns first. Products of commutators on this kernel change no one of these evaluations and impose the required first forms. The named and extra primes are then supplied independently by Chebotarev. The construction allows any finite list of earlier conductors to be avoided.

For each axis use either split slot $e$ over $K$, write $H_i=\ker(\operatorname{Tr}:\operatorname{Res}_{D_i/K}E\to E)$ and $z_i=\sigma_i-1$ for a rotation generator. The free lattice $eH_i(K)^{\wedge}_p$ over $R_i=\mathbf Z_p[C_P]/N$ has quotient by $z_i$ canonically isomorphic to the one-slot entire relative Weil–Châtelet kernel, by the integral splitting of the full point lattice and the connecting sequence for $z_i:\operatorname{Res} E\to H_i$. The boundary for $z_i:H_i\to H_i$ gives its coefficient lift in $H^1(K,eE[P])$ with the constant-tuple kernel convention, as in [R2185](../notes/2026-12-11-full-local-logarithms-on-each-capitulating-trace-lattice-and-one-tame-prime-detecting-them-integrally.md). Choose an axis basis $Q_i$ representing a generator whose $p^{m-1}$-multiple is the projection of $a_i$; it can be represented in the completed slot by the projection of an actual point modulo $P$ by density. Apply this boundary and assemble the chosen slot with its conjugate in the other slot. By quadratic descent this yields a rational class
$$
   \xi_i\in H^1(\mathbf Q,E[P]),\qquad
   \xi_i\longmapsto w_i\in H^1(\mathbf Q,E),\qquad
   p^{m-1}\xi_i=\operatorname{incl}_{p,P}u_i .                     \tag{4}
$$
For the last equality, the full trace Selmer argument of R2176 puts the included chosen $u_i$ in the $z_i$-Kummer image, and projection of that image to the relative Weil–Châtelet group is injective. Do the same after conjugation. Different allowed generator choices need not give the same matrix. The kernel type and the conclusions below are intrinsic.

## The two local lines and the skew matrix

At a named or extra conducting prime $q$, the rational finite Kummer line $F_q\subset H^1(\mathbf Q_q,E[P])$ is a free line over $\mathbf Z/P$. Frobenius on $E[P]$ is a reflection with eigenvalues $+1,-1$, and the good reduction group contributes its $+1$ finite quotient of order $P$ at this precision. The tame singular quotient is the other free line, since $q\equiv-1\bmod P$. The local pairing
$$
  (x,y)_q=P\operatorname{inv}_q\big(e_P(x\mathbin{\cup} y)\big)
                 \quad\text{in }\mathbf Z/P                         \tag{5}
$$
uses the identification $\frac1P\mathbf Z/\mathbf Z\to\mathbf Z/P$ taking $k/P$ to $k$. Here $P\operatorname{inv}_q$ denotes that identification and $e_P$ is the Weil pairing on coefficients. This local cup form is **symmetric** in degree one, because interchange contributes a minus sign both to the cup and to the Weil pairing. It is perfect, and $F_q$ is its own orthogonal by local Tate duality. A primitive generator of $F_q$ consequently tests the entire singular quotient.

At a fixed conductor $q$ every distinguished axis which is ramified there has the *same* local cyclic field over $K_q$. Only the projective ring class character at $q$ is active there: all other individual characters are split at the rational principal prime $(q)$. Thus write $\theta_q$ for a single common local cyclic character of order $P$, up to choice of generator. Every ramified axis character differs from it by a unit scalar. In the full cyclic trace kernel the local $p$-completed point group is the constant $E(K_q)[P]$ tuples in the corresponding slots. In detail the extension is totally ramified and has unchanged residue field $\mathbf F_{q^2}$. On residue points the trace is multiplication by $P$; good reduction lifts their $P$-torsion uniquely to rational $P$-torsion over $K_q$. The remaining formal pro-$q$ subgroup has trivial $p$-completion even on the trace kernel. Hence the local class of $Q_i$ is represented by its true torsion reduction $\overline Q_{i,q}$ in that slot.

For a constant tuple $T$ of such $P$-torsion, a $z_i$-preimage is, up to the orientation sign of the rotation, the array $0,T,2T,\ldots,(P-1)T$. Since $P$ is odd this array has trace zero. All its coordinates are $K_q$-rational. The local cocycle of the preimage is therefore exactly the constant tuple $\pm\theta_{i,q}(g)T$. In particular every local $\xi_i$ from an axis ramified at $q$ restricts over $K_q$ to the common character $\theta_q$ times a torsion vector. The conjugate slot has the same property since the ring class characters are anticyclotomic. Any two classes of this kind have zero Weil cup: over $K_q$ the coefficients are trivial and the cup square of the degree-one scalar $\theta_q$ vanishes since $p$ is odd. Restriction to $K_q$ is injective on the rational local $p$-primary Brauer group by quadratic transfer. This proves the pairwise vanishing over $\mathbf Q_q$ as well. The singular value of each such class is, with these choices, exactly its true reduction times the unit change of inertia generator. A singular value zero makes this whole local cocycle zero.

At its own named prime $q_i$ the axis $D_i$ is split, so $\xi_i$ is finite. It is a primitive generator of $F_{q_i}$ by (4) and the unit residual row $u_i(q_i)$, since the finite local cotorsion quotient at precision $P$ is free. For $i\ne j$ set
$$
                 (M_m)_{ij}=(\xi_i,\xi_j)_{q_i},
                 \qquad (M_m)_{ii}=0 .                              \tag{6}
$$
The local first argument in (6) is the finite primitive generator. The second is the pure tame class just computed, so (6) is the promised local unit pairing with the reduction of $Q_j$ at the conductor $q_i$. Projection to one CM slot over $K$ retains the precise order of this rational singular value, since restriction is injective and reflection interchanges the two slots.

Apply global reciprocity to the pair $\xi_i,\xi_j$. Outside the conductors both are finite: their Weil–Châtelet images die in extensions which are locally split or unramified of good reduction there, giving zero relative local kernels. At all conductors except $q_i,q_j$ both are pure tame for the same character, so their cup is zero. Only the two displayed entries remain, with the same sign under interchange by the symmetry in (5). Hence $(M_m)_{ij}+(M_m)_{ji}=0$. This gives an alternating matrix over the full $\mathbf Z/P$, including all higher digits.

The two extra conductor rows are also zero as *singular localizations of the whole global kernel*. Pair $\xi_i$ in turn with the full $P$-Kummer classes of the two original rational points. At the named primes the old point classes are exactly zero by calibration. Outside the conductors all terms vanish by finite isotropy. At the two extra primes the finite old point rows have a unit diagonal and zero off diagonal. Reciprocity therefore forces the singular values of every $\xi_i$ at both extra primes to be zero.

## An upper bound from every actual finite Selmer class

Define a map from $\operatorname{Sel}_P(E/\mathbf Q)$ to $(\mathbf Z/P)^n$ using its finite localizations at the named $q_i$, with the primitive local basis $\xi_i|_{q_i}$ for its $i$th coordinate. It kills the entire old $E(\mathbf Q)/P$ by construction. It induces an injection
$$
                      \iota_m:A[P]\hookrightarrow(\mathbf Z/P)^n.  \tag{7}
$$
To prove this, first use all $n+2$ finite rows, adding the two extra ones in any primitive bases. Their joint map on the full finite Selmer group is injective: on its $p$-socle it is injective by the original independent residual rows. Indeed the $p$-socle equals the image of $\operatorname{Sel}_p$ under inclusion of coefficients. On global cohomology this follows from absence of rational $p$-torsion and the exact coefficient sequence, and the lifted residual class is locally finite because its image in elliptic Weil–Châtelet cohomology is unchanged. Locally at the chosen primes inclusion takes finite coordinates modulo $p$ to $p^{m-1}$ times their lifts in the free local quotient modulo $P$. Injection on the socle suffices for injection of the finite $p$-group. If the $n$ named rows vanish on a class, subtract an old point Kummer class matching its two extra evaluations, possible by the unit old diagonal. The resulting class vanishes on every row and hence is zero. This proves (7) by ordinary finite Kummer exactness.

For any $\tau\in\operatorname{Sel}_P(E/\mathbf Q)$, pair $\tau$ globally with each $\xi_j$. Its local class is always finite. The only possibly nonzero cups are at named primes because the singular values of the $\xi_j$ at both extra primes are zero. If $\tau_{q_i}=t_i(\xi_i)_{q_i}$, global reciprocity gives $\sum_i t_i(M_m)_{ij}=0$ for each $j$. Thus the image in (7) lies in the left kernel, which equals the right kernel of this alternating matrix.

Conversely identify $(\mathbf Z/P)^n$ with $C$ by sending its basis to the $w_i$, as supplied by R2176 with its *residual* packet. A combination $\sum c_iw_i$ belongs to the original ordinary primary if and only if its singular values vanish at the named conductors: all other localizations of $C$ vanish. The $i$th such value vanishes exactly if $\sum_j(M_m)_{ij}c_j=0$ by the unit finite tester at $q_i$. Hence the right kernel in (6) equals $C\cap A$ in these coordinates. This is a subgroup of $A[P]$ since $C$ is killed by $P$. Combining the injection (7) into the kernel and this reverse order bound proves (1)–(2) by finiteness. It also shows that (7) identifies the *entire* saturation defect with the finite evaluations of the original usual Selmer group modulo the known points. Two disjoint planes of this construction satisfy the hypotheses and whole-kernel intersection of R2180 by (1).

## Finite certificates and the remaining nonvanishing question

Write the alternating normal form over the principal ideal ring $\mathbf Z/P$ in blocks $p^{d_j}\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, putting $d_j=m$ for a zero block, and order the $d_j$ increasingly. Then (2) gives
$$
                        A[P]\simeq\bigoplus_{j=1}^{n/2}
                                            (\mathbf Z/p^{d_j})^2. \tag{8}
$$
A nonzero principal $2k$-Pfaffian modulo $P$ shows $\sum_{j\le k}d_j<m$: every such Pfaffian is divisible by this product of the smallest $k$ elementary factors, by a congruence change to alternating normal form and multilinearity. Hence at least $2k$ of the original $n$ cyclic factors have length strictly below $m$, proving the upper bound on $r$. For the full Pfaffian, nonzero reduction is equivalent to $\sum_jd_j<m$. In that case $A[P]$ has no element of order $P$, so $A=A[P]$ by the structure of a cofinitely generated primary group. Formula (8) gives (3). If $A$ is finite, eventually its actual $d_j$ have fixed finite sum, giving the converse.

The first possibly nonzero matrix digit also has the usual intrinsic interpretation. For $m\ge2$ every entry of $M_m$ is divisible by $p$: $p^{m-1}w_i=a_i$ is locally trivial, so every singular localization of $\xi_i$ has order at most $p^{m-1}$. With a common sign depending on the convention for Cassels–Tate, $(M_m)_{ji}/p\bmod p$ represents the ordinary Cassels–Tate pairing on the two bottom classes $a_i,a_j$ in $\frac1p\mathbf Z/\mathbf Z$. Indeed use $w_i$ as a Weil–Châtelet $p^{m-1}$-division of $a_i$, and lift the locally trivial $a_j$ to $\operatorname{Sel}_{p^{m-1}}$ by including $u_j$ from order $p$. The local Tate-pairing formula for Cassels–Tate uses its finite local point coordinates against the localizations of $w_i$. All conductor rows of $u_j$ except $q_j$ are zero modulo $p$. At $q_j$ the finite coordinate at order $p^{m-1}$ is $p^{m-2}$ times the reduction of the primitive finite coordinate of $\xi_j$, by (4). Thus the local sum is, up to the single convention sign, $p^{m-2}(M_m)_{ji}/P$, as claimed. This uses the usual division-and-localization description of Cassels–Tate, or equivalently its compatibility with the finite Kummer cup product. [Milne, *Arithmetic Duality Theorems*, I §6](https://www.jmilne.org/math/Books/ADTnot.pdf).

For $n=2$ formula (6) is just one torsion reduction, of $Q_2$ at $q_1$, or of $Q_1$ at $q_2$ up to the indicated unit. Its nonzero order at any precision gives (3). This is an actual upper bound from prime-to-$p$ reduction on the original elliptic curve over a ramified axis field. The construction proves the exact comparison and the certificate. It does not prove nonvanishing of such a full Pfaffian at infinitely many study primes.
