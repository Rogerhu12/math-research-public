# R1919 — One sign on the whole inert auxiliary product and the full-depth diagonal comparison

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-sign-on-the-whole-inert-auxiliary-product-and-the-full-depth-diagonal-comparison.md)。以下保留全部证明正文。

# One sign on the whole inert auxiliary product and the full-depth diagonal comparison

Take $E:y^2=x^3+225$, $R:y^2=x^3-1800$, $K=\mathbf Q(\sqrt{-3})$. Use the two rational diagonal rows and the complex crossed row from [the diagonal calibration](../notes/2026-12-08-the-two-diagonal-tables-and-the-mordell-weil-calibration-of-the-mixed-symbol-at-inert-primes.md) and [the crossed comparison](../notes/2026-12-08-two-inert-auxiliary-primes-and-one-mixed-residue-symbol-for-the-rank-two-curve-with-coefficient-225.md). Clear the fixed diagonal denominators. The study prime $p$ here is sufficiently large and **inert** in $K$. Let $q,r$ be distinct inert primes with
$$
         k_q=v_p(q+1)>0,\qquad k_r=v_p(r+1)>0,\qquad h=\min(k_q,k_r).
$$
Let $G=G_q\times G_r$ be the product of the full $p$-quotients of the two circles. Denote the unaveraged group ring tables by $\Theta_E,\Theta_R,\Theta_{ER}$, with no signed trace yet for the last one. Write $\iota$ for inversion of group elements without conjugating coefficients.

We choose centered origins below. For these origins we have an **unsquared identity of arrays** over a coefficient field
$$
                   \Theta_{ER}\Theta_{ER}^{\iota}
                         =c\,\Theta_E\Theta_R,                    \tag{1}
$$
where $c$ is a unit at $p$. Its sign is common to the entire product $G$, including characters of different conductors. The square of the scalar is fixed up to the old normalizations. In arbitrary origins one may additionally need a group element on the right, irrelevant for the leading comparison. No primitivity of the auxiliary rows is assumed in (1).

Write $M_E,M_R,M_{ER}$ for the actual mixed coordinates, using the integer signed trace for the last one. Put $t=v_p(\exp\Sha(E/\mathbf Q)[p^\infty])$, interpreted as infinity for unbounded exponent. Then
$$
       M_E M_R \equiv u M_{ER}^2\bmod p^h,\qquad
       M_E M_R \equiv 0\bmod p^{\min(h,t)}                       \tag{2}
$$
for a unit $u$. In particular whenever $M_R$ is a unit the diagonal coordinate has the **full** divisibility by $p^{\min(h,t)}$. If the usual primary is infinite, the entire diagonal projection is zero on every such pair at its actual depth. The diagonal calibration supplies these pairs at arbitrarily large prescribed depths, simultaneously with primitive rational point determinant. The previous square comparison alone gave half the depth there.

## 1. The even tower and its integral normalization

At $p$ take a ray of successive nonbacktracking neighbors from the original vertex. At radius $j\ge1$ its complete orbit is the sphere, indexed by
$$
       \mathcal O_{K,p}^\times/
             \mathbf Z_p^\times(1+p^j\mathcal O_{K,p})
                 =\Delta\times\Gamma_{j-1},\quad
       |\Delta|=p+1,\quad \Gamma_a\simeq\mathbf Z/p^a .
$$
Use the Teichmüller factor and a compatible generator of the wild factor. At $q,r$ retain the full original first spheres. Sum over every lift to these three orbits, grouping by $G$ and $\Gamma_{j-1}$. Denote any of the three resulting tables by $A_j$, and its original table by $A_0$.

The rational normalizer used in the crossed comparison acts on every circle by inversion followed by a translation. On the odd-order quotients translate the origins by the unique half of that translation, compatibly on the tower. This centers the three arrays at once. For each diagonal vector this normalizer acts on the old line by some $\epsilon_A=\pm1$, since it preserves the full torus-invariant line and squares to a scalar. In the crossed case its action is coefficient conjugation in the chosen normalization. Consequently for simultaneous inversion of all retained labels,
$$
               A_{j,E}^\iota=\epsilon_E A_{j,E},\quad
               A_{j,R}^\iota=\epsilon_R A_{j,R},\quad
               \overline{A_{j,ER}}=A_{j,ER}^\iota .               \tag{3}
$$
The action at $p$ has the same description as at the first spheres because the normalizer fixes the base vertex and normalizes the simply transitive torus quotient at each radius. Every array has zero pushforward upon forgetting either $q$ or $r$ since the corresponding spherical eigenvalue is zero.

Work integrally in a fixed finite coefficient ring over $\mathbf Z_p$ containing the row values, enlarged by any fixed old constants needed below. Write $T=\gamma-1$, $\omega_i=(1+T)^{p^i}-1$, $\varphi_i=\omega_i/\omega_{i-1}$ for $i\ge1$. For even $j\ge2$ put
$$
 P_j=\prod_{2\le i\le j-2,\ i\ {\rm even}}\varphi_i,
                 \qquad Q_j=\omega_{j-1}/P_j.
$$
The following actual power series are defined with coefficients in the integral group ring of $G$:
$$
                F_A\equiv (-1)^{j/2} A_j/P_j \pmod{Q_j},
                 \qquad F_A(0)=(p+1)A_0 .                        \tag{4}
$$
Indeed the trace of $A_2$ to the initial wild quotient is $-(p+1) A_0$ by summation over the first neighbors. For $j\ge4$ even, the trace from $j$ to $j-1$ is minus the transfer of $A_{j-2}$. This sums the forward neighbors at each parent using $a_p=0$ for all three rows. In polynomials,
$$
         A_j\equiv-\varphi_{j-2} A_{j-2}\pmod{\omega_{j-2}}.
$$
This proves divisibility by $P_j$ inductively, and after division gives compatibility modulo $Q_{j-2}$. The polynomials $Q_j=T\prod_{i<j,\ i\ {\rm odd}}\varphi_i$ are distinguished, with arbitrarily high order in $(p,T)$. Compatible remainders give a unique power series by completeness and closedness of each principal ideal. Division here is cancellation in polynomials, or equivalently passage from the ideal $(P_j)$ modulo $\omega_{j-1}$ to the quotient by $Q_j$. It preserves the zero pushforwards. In particular the normalizing value at zero is a unit multiple of the original table, even though the raw even traces at high levels contain powers of $p$.

## 2. A nonzero mixed series modulo the study prime on each diagonal

For either rational diagonal $f$ on the old quotient, consider
$$
         H(g)=\sum_{u,v}\ell_q(u)\ell_r(v) f(g q_u r_v)
                                             \quad\bmod p,          \tag{5}
$$
where $q_u,r_v$ are the first neighbors and $\ell_t$ is the first additive coordinate modulo $p$. The zero marginals imply invariance under both full compact tori at $q,r$. At those places use their inverse images under projective reduction, and elsewhere the original level with the full old torus stabilizers. We claim $H$ is nonconstant on the positive norm part of this cover.

At the identity the integral rectangular table is nonzero for all large $q,r$. For $E$ this follows from [the two signs in every row](../notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md). For $R$, the old function is nonzero at the identity by its normalization. Apply the same two-character adjacency estimate to the indicator of its nonzero locus on the positive part, starting at any first $q$-neighbor, which is negative. In either case the table has a nonzero rectangular difference over the integers. Otherwise it would be a sum of a row function and a column function and the two integral zero marginals would make it zero. Its alphabet is fixed, so the difference stays nonzero modulo all sufficiently large $p$.

The $G_t^{\rm fr}=\operatorname{PGL}_2(\mathbf F_t)$ translates of $\ell_t$ span the augmentation space on the lines, by the additive translation and dilation argument of [the grouped rank theorem](../notes/2026-12-11-full-integral-rank-after-grouping-by-the-actual-first-logarithm-and-uniform-column-deletions.md). Even their pairwise differences span it. Indeed some translate minus the original is nonconstant, as a nontrivial finite-line translation fixing infinity cannot change all values by a nonzero constant, and the log is nonconstant on the finite line. That difference has sum zero and the same argument applies. Varying the frames independently in (5) therefore detects the nonzero rectangular difference, and the value cannot be constant. All these frames remain on the positive component since the twisting norm character is unramified at $q,r$.

We spell out the use of [Cornut–Vatsal, CM points and quaternion algebras, §2.2, Corollary 2.10](https://personal.math.ubc.ca/~vatsal/research/Part2.pdf). Use the definite algebra itself with the collection consisting of the empty set of added ramified primes. The parity condition is $1+1$ even. The varying place is $p$, split in the quaternion algebra. We may take the compact level before quotient by center, using old torus units and a sufficiently small normalized principal level, with the full unit torus at three. Unit reduced norms are all units except at three, where they are the unit norms from $K_3$. The finite norm quotient over $\mathbf Q$ has precisely two elements, as in the grouped rank theorem. Passing to the central quotient or including the old ramified uniformizer does not remove either sign. The function descends to these levels.

Among the $p+1$ tame translations the subgroup represented by $K^\times\mathbf Q_p^\times$ has order six. Indeed the ratio of an element to its conjugate must be a root of unity in $K$ and conversely the six such ratios arise from units and $\sqrt{-3}$. These translations give equal values in (5) because the corresponding rational element can be removed globally and its other components fix the function. In particular the factor at three of $\sqrt{-3}$ is allowed. Choose representatives for the remaining cosets. Their reciprocity elements are pairwise distinct modulo the $p$-rational subgroup in the theorem. The CM points on the ray leave every finite set of CM classes since their local conductor grows. Use the compact open Galois subgroup represented by units fixing the other levels and principal units at $p$, shrinking at the old places if necessary. Its orbit varies only the wild label in the evaluation, and every even-radius component has positive norm sign. Corollary 2.10 gives independent choices on the positive norm component for all the representatives at every sufficiently large even radius. Holding all but one fixed and taking two different values of $H$ for that one proves that the full tame sum over $\Delta$ is nonzero for some wild label, since six is a unit.

It follows that the mixed coefficient of $F_E$ and that of $F_R$ are both nonzero series modulo $p$. Indeed their normalized finite remainders recover the mixed coefficients just tested after multiplication by the respective $P_j$ and a sign. A zero power series modulo $p$ would give zero at every level.

## 3. Lifting the comparison without varying the sign on the auxiliary characters

In all power series below, $\iota$ acts also by $1+T\mapsto(1+T)^{-1}$. Set
$$
             U=F_{ER}F_{ER}^\iota,\qquad V=F_E F_R^\iota .
$$
We first claim $U^2=c_0 V^2$ for a fixed nonzero scalar $c_0$ which is a unit at $p$. To check this, specialize at a character $\xi$ of $G$ nontrivial in both coordinates, and at a primitive character of $\Gamma_{j-1}$ for any even $j\ge2$. Use the multiplication of opposite crossed Waldspurger identities in [the two study-prime types, §3](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md), now with the same extra anticyclotomic twist at $p$ on all rows. We give the details that ensure the scalar is independent of the characters and levels.

The pair of crossed absolute squares uses exactly the same four primitive Hecke values as the two diagonal absolute squares, counted with multiplicity. This is the base change factorization with the twist and its inverse. The toric characters on the new unit circles extend with the old markings since their orders are powers of $p$ and the global units have order six. The unramified changes at the old inert places are trivial on rational uniformizers, and the character at the ramified uniformizer at three is trivial since its square is rational. All old factors are therefore unchanged. The moving factor at $p$ agrees for the three rows. On the spherical lines the normalized Satake multisets are $\{i,-i\}$ and the primitive ring character is the same. In the unit circle integral all distances between radius-$j$ points depend only on the level up to which two paths agree. Hence the matrix coefficient integrals are identical. More explicitly, the average at equality has coefficient $1/((p+1)p^{j-1})$, the total character weight on distinct siblings is its negative, and the remaining ancestor blocks sum to zero by primitivity. The distance-two coefficient is $-1/p$, so the local integral is nonzero. The local normalizing factors also agree, and the number of lifts in the unaveraged sum is the same in every array. The analogous cancellations at $q,r$ are those of the crossed comparison. This multiplies the formulas without dividing by any central value.

By (3), for the raw tables the resulting identity has left side $(A_{j,ER}A_{j,ER}^\iota)^2$ and right side a fixed scalar times $(A_{j,E}A_{j,R}^\iota)^2$, absorbing the diagonal signs. The scalar has only the fixed algebraic factors of the old comparison. Dividing both sides by $(P_j P_j^\iota)^2$ at these characters is legitimate since $\varphi_{j-1}$ is absent from $P_j$. Thus $U^2=c_0 V^2$ at all indicated specializations. At fixed $\xi$ these are infinitely many distinct wild characters, so the identity holds in power series by Weierstrass preparation. On either trivial auxiliary axis both sides are zero. Fourier inversion gives the claim.

Adjoin a square root $c_1$ of $c_0$ to the coefficient ring. We explain why the two possible signs cannot occur at different $\xi$. Use $X=\sigma_q-1$, $Y=\sigma_r-1$ and
$$
   \mathcal B=\mathcal O[X,Y]\big/
       \left(\frac{(1+X)^{p^{k_q}}-1}{X},
                    \frac{(1+Y)^{p^{k_r}}-1}{Y}\right),
$$
where $\mathcal O$ here denotes the local coefficient integers. The ideal of tables with both zero marginals is $XY\mathcal O[G]$, and multiplication by $XY$ identifies $\mathcal B$ with that ideal as a module. This follows from the cyclic presentations, or from the bases of successive differences in each variable. Divide each $F_A$ by $XY$ in this sense. The inverses of $X,Y$ under the **involution** are $-X/(1+X),-Y/(1+Y)$, so we can likewise form
$$
                          U'=U/(XY)^2,\qquad V'=V/(XY)^2
$$
as products of those divided arrays in $\mathcal B[[T]]$. One may also check these products by evaluation at the nontrivial pairs, where ordinary division is defined.

Every such character evaluation of $\mathcal B$ has the same residual map $X=Y=0$ modulo the maximal ideal of a common finite extension. The reduction of $V'$ under this map is nonzero. Indeed it is the product of the two mixed series of Section 2, with wild inversion on the second and unit factors from inversion in the auxiliary variables. These series lie in a power series ring over a field. In particular $V'(\xi)$ is never the zero series. For each $\xi$, the coefficient domain therefore gives
$$
                      U'(\xi)=\pm c_1 V'(\xi).
$$
Reducing the series in a common residue field forces a **single sign**, because both reductions are independent of $\xi$, $c_1$ is a unit and the characteristic is odd. Multiplying back and including the zero axes shows $U=\pm c_1 V$ over the entire group ring. At $T=0$ cancel $(p+1)^2$ by (4) and use (3) for the remaining diagonal inversion. This proves (1).

## 4. Extracting the actual coordinate

Take $X^2Y^2$ modulo $p^h$ in (1). Through these degrees the positive-degree coefficients of the cyclic relations are zero, and each array has both zero marginals. Simultaneous inversion preserves the mixed coefficient. The signed integer trace of the crossed comparison changes that coefficient by a unit, using the real or the purely imaginary line determined by $\chi_{-8}(qr)$. This proves the first statement of (2). For the second, the crossed comparison and the full derivative vanishing of the two study-prime types give $M_{ER}^2=0\bmod p^{\min(h,t)}$. The reference has $a_p(R)=0$ at the present study primes, so its study condition is automatic.

In particular on the primitive reference pairs the obstruction at depth $h$ now uses the whole coordinate modulo $p^h$. At any such pair a nonzero diagonal coordinate certifies finiteness. The argument proves a nonzero **series** after reduction, while the desired mixed moment is its specialization at zero. Establishing nonzero specializations for infinitely many different study primes remains necessary.
