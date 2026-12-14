# R3478 — Two genuine mixed tame angular readings recover one derived Euler face of the whole original symbol, including the identity-Frobenius branch

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-genuine-mixed-tame-angular-readings-recover-one-derived-euler-face-of-the-whole-original-symbol-including-the-identity-frobenius-branch.md)。以下保留全部证明正文。

# Two genuine mixed tame angular readings recover one derived Euler face of the whole original symbol, including the identity-Frobenius branch

Keep $E:y^2=x^3+225$, $N=24300$, the original integrally normalized even symbol $F$, and $\kappa=-1/N$. For squarefree good conductor $Q$, write $\Theta_Q=\sum_{x\in G_Q}F((x\bmod Q)/Q)[x]$, where $G_Q=(\mathbf Z/Q)^\times$. Arithmetic Frobenius on the elliptic division module is used throughout. Let $M$ be a product of powers of sufficiently large study primes, and let $q$ be any good old prime coprime to $M$. It is permitted that $M\mid q-1$, with the original $q$ on the identity elliptic division branch. Fix $h\in G_q$.

For a new prime $s\equiv1\bmod M$ choose an index $j_s:G_s\to\mathbf Z/M$ onto the order-$M$ quotient and put $B_s=j_s(\kappa)$. For two new primes define an old-coordinate vector by the complete sum
$$
 W_{l,r}(x)=\sum_{y\in G_l,z\in G_r}j_l(y)j_r(z)\,
 F\bigl((\mathrm{CRT}(x,y,z)\bmod qlr)/(qlr)\bigr).
$$
This is the genuine mixed coefficient. In each new coordinate one may first subtract its full augmentation times the identity-coordinate basis vector. Both subtractions leave the displayed reading unchanged, because the index at the identity is zero. Thus each old row can be placed in $I_l\otimes I_r$ before reading it in $(I_l/I_l^2)\otimes(I_r/I_r^2)$ modulo $M$. No second-binomial change of origin produces this mixed coefficient. The old coordinate is deliberately retained in full.

Write $R$ for the operator $v(x)\mapsto v(\kappa/x)$ in the old coordinate, $[s]$ for multiplication by the old class of $s$, and $P_s=a_s-[s]-[s]^{-1}$. One can choose $l,r,r'$ so that, in the **whole** old group ring over $\mathbf Z/M$,
$$
 (1-R)\left(\frac{W_{l,r}}{B_r}-\frac{W_{l,r'}}{B_{r'}}\right)
     =u\,([h]^{-1}-[h])\Theta_q,\qquad
          u=(j_l(r)-j_l(r'))(a_l-2)\in(\mathbf Z/M)^\times.          \tag{1}
$$
One can take $l\equiv1\bmod qM$ with elliptic Frobenius $-I\bmod M$ and $B_l=0$. Both $r,r'$ have old residue $h$, have elliptic Frobenius $I\bmod M$, and have $B_r,B_{r'}$ units. For each successive choice of the new primes with the stated fixed congruence and Frobenius data, Chebotarev gives positive density. The bound on the excluded study primes is fixed for the curve and is independent of $q$, apart from the stated coprimality.

If $M\mid q-1$ choose $h$ generating the old order-$M$ quotient and use $[h]=1+X$. The coefficient of $X^3$ in (1) is exactly
$$
                                 -2u H_q\pmod M.                       \tag{2}
$$
Here $H_q$ uses this old generator and the usual second-binomial reading. Neither construction imposes $a_q-2$ invertible. Thus (2) still applies for identity elliptic Frobenius at the original conductor, including with a primitive two-point Kummer wedge there. The auxiliary unit comes from $a_l-2=-4\bmod M$, at a *different* conductor.

## Complete mixed Fricke and Hecke formulas

Denote by $L_s(x)$ the first $j_s$ moment of the true $qs$ table, by $U_s=P_s\Theta_q$ its $s$-augmentation, and put $K_s=L_s-B_s U_s/2$ modulo $M$. The [true Fricke identity and exact Euler projections](../notes/2026-12-14-one-fixed-fricke-stable-set-of-genuine-cusps-realizes-every-punctured-second-symbol-and-its-prime-data-extend-through-all-exact-squarefree-euler-norms.md) give
$$
                R L_s=B_s U_s-L_s,\qquad R K_s=-K_s .
$$
Indeed the old and new labels are simultaneously inverted and multiplied by $\kappa$. Applying the same identity in the two new coordinates gives
$$
 (1-R)W_{l,r}=B_r m_{10}+B_l m_{01}-B_lB_r P_lP_r\Theta_q,
$$
where $m_{10}$ is the first $l$ moment after the true $r$-projection and $m_{01}$ the first $r$ moment after the true $l$-projection. For the first, the two terms $[r]^{\pm1}$ in the Euler factor shift the new $l$ index by $\pm j_l(r)$, and shift the old vector by $[r]^{\pm1}$. Consequently
$$
 m_{10}=P_r L_l+j_l(r)([r]^{-1}-[r])P_l\Theta_q.
$$
Interchanging the labels gives $m_{01}$. Substituting and cancelling the two half-augmentation terms yields the full identity
$$
\begin{aligned}
 (1-R)W_{l,r}
 &= B_r P_r K_l + B_l P_l K_r\\
 &\quad+B_r j_l(r)([r]^{-1}-[r])P_l\Theta_q
       +B_l j_r(l)([l]^{-1}-[l])P_r\Theta_q .                       \tag{3}
\end{aligned}
$$
It uses the actual composite-conductor cusp entries and both genuine Hecke faces. With $B_l=0$ only the first and third terms survive. For $r,r'$ with the same old class and trace on the elliptic division module, $P_r=P_{r'}$ modulo $M$ on every old row. After division by $B_r,B_{r'}$, subtraction therefore removes $K_l$ identically. Since $[l]=1$ in the old group, (3) gives (1).

The true $\Theta_q$ projects in the old order-$M$ group to augmentation and first coefficient zero modulo $M$ by the [original comparison](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md). In the group-ring presentation with $(1+X)^M=1$, the coefficients through degree three of an element modulo $X^4$ are well defined in $\mathbf Z/M$ for $(M,6)=1$, since $M\mid\binom Mj$ for $1\le j\le3$. Now $(1+X)^{-1}-(1+X)=-2X+X^2-X^3\bmod X^4$. This proves (2), including the derivative order lost at the trivial old character. The ordinary old augmentation itself kills the right side of (1).

## Compatible choices of the actual primes

The fixed CM ring is $\mathcal O_K=\mathbf Z[\omega]$. In the ray class field of $K$ of modulus the fixed Hecke conductor times $qM$, prescribe the generator of a degree-one prime ideal to be one modulo the Hecke conductor, minus one modulo $M$ and one modulo $q$. The Chinese remainder theorem applies at the distinct underlying primes. CM reciprocity gives Frobenius $-I$ on $E[M]$, and taking norms gives $l\equiv1\bmod qM$. Over $\mathbf Q(\mu_M)$ the Kummer field for $\kappa^{1/M}$ has the full order-$M$ inertia at five: $v_5(\kappa)=-2$ and $M$ is odd and prime to five. In the Galois closure of the indicated CM ray field over $\mathbf Q$ inertia at five has bounded order independent of $q,M$, from the fixed five-part of the Hecke conductor; adjoining the cyclotomic field of modulus $M$ causes no ramification there. The modulus may be taken conjugation-stable, since $q,M$ are rational and the old conductor is fixed. Excluding study primes dividing that bound gives intersection with the Kummer field exactly $\mathbf Q(\mu_M)$ after adjoining this cyclotomic field. Complete splitting in the Kummer radical is therefore compatible, giving $B_l=0$.

Fix $j_l$. In a ray modulo the fixed conductor times $qlM$ prescribe the generator to be one at the Hecke conductor and at $M$. At $q$ prescribe any unit of norm $h$, and at $l$ any unit of norm in a specified $j_l$-class. At an unramified rational prime these norm maps on the residue units are surjective in both the split and the inert case. The same fixed five-inertia argument lets one give the $\kappa$-radical a generator of its Kummer group, so the index $B_r$ is a unit for a compatible orientation. One may set it to one by choosing the new generator. Choose two different $j_l$-classes, for example zero and one. The resulting $r,r'$ meet all requirements in (1). The degree-one prime ideal conditions have positive density among rational primes by Chebotarev (one may specify a representative after choosing the prime above the rational one). In particular no assertion of independence of the two reciprocal residue symbols $j_l(r)$ and $j_r(l)$ was needed. The term involving the latter was killed first.

## A single two-prime binomial readout and genuine mixed rank

There is a useful distinction between reading a second binomial coefficient from one new group and the intrinsic mixed tensor above. Let $D_{q,l}$ be the [true rectangular Euler primitive](../notes/2026-12-14-the-actual-two-prime-cusp-table-and-its-complete-euler-primitive-have-maximal-tensor-rank-at-all-sufficiently-large-secondary-prime-conductors.md). Write $V(x)$ and $J(x)$ for its first moment and its $\binom{j_l}{2}$ moment. The face in new identity column makes zero contribution to $V$, and the face in old identity row is a symmetric Euler multiple of $\Theta_l$, itself of zero augmentation and first moment. Thus $V=L_l$. In this paragraph use $B_l$ a unit instead of zero, $l\equiv1\bmod qM$, and Frobenius $-I$, compatible by the same ray proof. One has
$$
                     (1+R)V=B_l(a_l-2)\Theta_q .                     \tag{4}
$$
For any $m$, take a fixed old prime $q$ and fixed $a_i,b_j$ with $(f_q(a_i b_j))=A_m$ a nonsingular integral $m$-minor, for instance from the [fixed rational placements](../notes/2026-12-14-one-fixed-full-rational-modular-symbol-minor-occurs-with-every-prescribed-angular-pattern-at-split-primes-of-every-auxiliary-galois-field.md). Exclude the finitely many primes dividing its determinant. Replacing $j_l$ by $d j_l$ for a unit $d\bmod M$ gives $J_d=d^2J+\binom d2 V$. On the very same old sample positions the matrix of $(1+R)J_d/d$ is
$$
                    d((1+R)J+c A_m)-c A_m,\qquad c=B_l(a_l-2)/2,
$$
with the first occurrence of $(1+R)J$ denoting its matrix there. Its determinant as a polynomial in $d$ has degree at most $m$ and a nonzero constant term at each retained $p$. For all $p>m+1$ Chinese remaindering chooses one common orientation giving an $m$-minor invertible at every $p\mid M$. This single second-binomial reading contains a first-jet term. Squaring the index without the linear term, or discarding the first variation before changing generator, does not give the same interpolation proof.

A high-rank conclusion also holds for the genuine mixed reading (1). Fix an old $q$ with such $m$-minor and choose $h$ a generator of its full multiplicative group. On the old circulant $(f_q(ab))_{a,b}$, passing to $([h]^{-1}-[h])\Theta_q$ can lower rank by at most two over any field: the kernel of the difference of the forward and backward cyclic permutations consists of sequences constant on the orbits of the square shift. Thus the right side of (1) has circulant rank at least $m-2$ modulo the retained primes. On the left, applying $1-R$ at most doubles the sum of the circulant ranks of the two inputs (inversion and a fixed shift preserve rank). At each such prime at least one of the two actual mixed vectors therefore has old translation rank at least $(m-2)/4$. This assertion is about the two-column-index augmentation tensor itself, independent of any first-jet ambiguity. It does not prescribe the same member of the pair at all primes. At an old study-prime trivial component the precise retained scalar is instead (2); an independent nonvanishing input for that old cubic coefficient of the mixed data is still required for infinitely many study primes.
