# R2119: exact two-power division of the genuine neighbors and isolated primes congruent to five modulo twelve

For every original exceptional prime \(p>37\) with \(p\equiv5\pmod {12}\), the specific signed neighbor produces an infinite-order rational point on
\[
                        y^2=x^3-1728p^3/\Delta .
\]
This holds for every original \(J\), including rational cubes and integral invariants, and requires no other exceptional prime. More generally, the actual point indexed by a nonempty set \(S\) of such primes has exact two-adic free index \(|S|\). The proof constructs its rational \(2^{|S|}\)-division point and identifies the torsor of halves of that point with the four original three-isogenies.

The complete source, including its final cube-case argument, was read at immutable commit 75b01591702e750449fa9972bc81bc123d09b617, blob 47d79eb76e589c529ef76e9f0fc8a39b806eb333: [source note](../notes/2026-12-08-the-original-three-lines-and-rational-two-power-division-of-the-neighbor-sums.md). The first 20403 characters were already read at d13e93fef7da11a5debd40e9db120a622436fd58; the unchanged prefix was verified and the complete 3500-character addition read separately. Statements 1--4 below give the construction and its first consequences; §7 removes the noncube restriction from the isolated-prime consequence.


Let $E/\mathbf Q$ be non-CM and admit a nonsplit-normalizer prime $p>37$. For a rational short model $E:y^2=x^3+Ax+B$ use the standard invariants $c_4=-48A$, $c_6=-864B$, $\Delta=-16(4A^3+27B^2)$. Put $R=(c_4,c_6)$ on $C:y^2=x^3-1728\Delta$. For each nonempty squarefree set $S$ of attained primes use the signed point
$$
 Y_S\in C_S(\mathbf Q),\qquad C_S:y^2=x^3-1728\Delta^{\epsilon_S}D_S^3,
 \quad N=\prod_{p\in S}p,\quad \epsilon_S\equiv N\bmod6,\quad
 D_S=\prod_{p\in S}D_p
$$
from [the composite construction](../notes/2026-12-08-the-regular-quadratic-representation-from-all-composite-order-neighbors.md). Here $\epsilon_S=\pm1$ and $D_p=[p^*d_{K_p}^{[p=3\bmod4]}]$ is the original real character.

1. The four geometric halves of $R$ are canonically identified, as a Galois set, with the four cyclic subgroups of $E[3]$ of order three. Accordingly $R$ is not twice a rational point for any such original $E$. At every actual pole it is twice a local point. At an attained prime $p$ of good or quadratically good supersingular reduction it is twice a local point exactly when $p=2\bmod3$.
2. There is an explicit rational point $Z_S$ on the very same twist $C_S$ with
$$
                         2^{|S|}Z_S=Y_S.                                    \tag{1}
$$
Both the rational twist and the actual point are retained. For a single prime the coherent three-line construction also gives a rational half independent of the choice of a three-line.
3. If $\Delta$ is not a rational cube, the original mark has odd free index whenever $C(\mathbf Q)$ has rank one. If $J=s^3$ is a rational cube, the same assertion holds provided $[s^2+12s+144]\ne[3]$. On a common rational direction of rank one, the actual neighbor mark has free coefficient divisible by $2^{|S|}$, on either side of these tests. For a neighbor known to be of infinite order its canonical height is at least $4^{|S|}c$ for an absolute positive $c$. Equivalently (1) supplies a subgroup of index at least $2^{|S|}$ in its saturation after removing torsion. These are actual index statements.
4. On the three nonzero points of two-torsion identify $C[2]$ with $C_S[2]$ as in §6. The specific divided point of (5) has Kummer class $b_S\kappa(R)$, where $b_S=\prod_{p\in S}\big((a_p-p-1)/2\big)$ is an integer. In particular, if $J$ is not a cube and all the primes in $S$ are $5\bmod12$, $Y_S$ is of infinite order and its free index has two-adic valuation exactly $|S|$. This includes a single attained prime, integral $J$, and the maximum attained prime without any height or denominator condition.

## 1. The halves, their differences and the local conditions

The three-division polynomial divided by three is
$$
 g(z)=z^4+2Az^2+4Bz-A^2/3.
$$
Its four roots are the abscissas of the two nonzero points on the respective cyclic subgroups. For each root set
$$
 H_z=\big(24(3z^2+A),\,864(z^3+Az+B)\big).                                \tag{2}
$$
Let $u=3z^2+A,\ v=z^3+Az+B$. One has
$$
 12zv-u^2=3g(z),\qquad
 u^3-54v^2+8A^3+54B^2=-27(z^2+A)g(z).
$$
Thus $H_z$ belongs to $C$, and $v\ne0$ since a point of exact order three is not of order two. Its doubling slope is $u^2/v=12z$, giving $2H_z=R$. The distinct slopes show all four halves are distinct. Formula (2) is rational and natural under scaling. It works for every smooth short model in characteristic zero, including the Weierstrass models used on the auxiliary modular curves.

Half differences identify unordered partitions of the four lines into two pairs with the three nonzero points of $C[2]$. Indeed for four halves, the two pairs in a given partition have the same difference, and the three values are distinct. Thus $E[3]$ with its lines naturally determines the difference group, including its Galois action. Rational divisibility of $R$ would give a rational three-isogeny. Lemos, [*Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies*, Theorem 1.1](https://arxiv.org/pdf/1702.01985), excludes that alternative in the present original nonsplit-normalizer setting. The same equivalence is valid over each local field. At a true pole the Tate curve has its canonical $\mu_3$ line, also stable after a quadratic twist. At a prime $p>37$ where a quadratic twist has good supersingular reduction, the projective action on $E[3]$ is unramified. Frobenius has characteristic polynomial $X^2+p$ modulo three because its integer trace at $p$ is zero. It has a stable line exactly for $p=2\bmod3$. These two local conclusions use the actual three-isogenies, including at $p$; no good-reduction assertion is imposed on all other attained primes.

For comparison with ordinary-class descent let $L=\mathbf Q(\sqrt[3]\Delta)$ when $J$ is not a cube. The original Kummer value is $c_4-12\sqrt[3]\Delta$. For the fixed partition $(ij)(kl)$, put $T=z_i z_j+z_k z_l$. Then $(z_i+z_j)^2=T-2A$. The cubic resolvent for the four roots gives $(T-2A/3)^3=-\Delta/27$. Thus its three choices give precisely $36(z_i+z_j)^2=c_4-12\sqrt[3]\Delta$ and its conjugates. In particular, if $J$ is not a cube in $\mathbf Q_3$, $h_2(L)=0$ and $\delta=[\Delta]$ is supported, up to sign, on primes having a single prime in $L$, the unique permissible nonzero positive unit class in the [ordinary-class bound](../notes/2026-12-08-two-descent-on-the-actual-neighbor-twists-over-the-original-cubic-resolvent.md) is represented by this specific $c_4-12\sqrt[3]\Delta$. The absence of a rational half and the valuation test together prove the assertion without having to choose a unit generator.

## 2. Comparing all differences along an isogeny

Let $n$ be squarefree and prime to six. For $U$ a cyclic subgroup of order $n$, take $E_U=E/U$ with the differential whose pullback is the chosen differential on $E$. The normalized modular factor $a_U$ in the composite construction has $a_U^6=\Delta_U/\Delta^{\epsilon_n}$. The neighbor mark $R_U\in C_0=B_{-1728\Delta^{\epsilon_n}}$ is obtained from the quotient mark by dividing the coordinates by $a_U^2,a_U^3$. Transport a line $i$ of $E[3]$ to the line of $E_U[3]$ using the actual quotient isogeny; it induces a bijection because $3\nmid n$. Use (2) at that line of $E_U[3]$ and the same coordinate division to define a half $H_U(i)$ of $R_U$.

For a pair $i,j$ the difference $H_U(i)-H_U(j)$ is independent of $U$, as a point of the one $C_0[2]$. To see this, compare two isomorphisms $C[2]\longrightarrow C_0[2]$. The first sends a partition through the quotient isogeny and scales the resulting difference point. The second sends $O$ to $O$ and the three points with abscissa $12v$, $v^3=\Delta$, to the points with abscissa $12v^{\epsilon_n}$. These formulas give group isomorphisms, since any permutation of the three nontrivial elements preserves the group law. They are defined on the generic pair on $X_0(n)$. Choosing any short model there suffices: away from the exceptional $j$'s the automorphisms are scalars and preserve each cyclic subgroup.

Over $\mathbf Q(X_0(n))$, the polynomial $X^3-\Delta$ is irreducible since $\Delta=c_4^3/j$ and $j$ has pole order one at the cusp $\infty$. Its splitting group is $S_3$, as $-3$ is not a square in this field with constant field $\mathbf Q$. The centralizer of $\mathrm{GL}_2(\mathbf F_2)=S_3$ in itself is trivial. Therefore the two isomorphisms are equal. The identity extends to all smooth pairs in characteristic zero: it is an identity between maps on finite étale group schemes, and can be checked on a full-level cover carrying the family and differential. Both maps commute with isomorphisms and twists of the chosen models, with the indicated square scalings of the roots. This argument uses the unrestricted generic pair before specialization and consequently includes the case of a cube discriminant.

Sum the $H_U(i)$ with the product signs from the original construction. The difference upon replacing $i$ by $j$ is a sum of $\prod_{p\mid n}(p+1)$ copies of the same two-torsion point, since the signs do not affect two-torsion. This number is even if $n>1$. The sum is independent of $i$ and transforms under Galois by the product character of the signs. Hence it descends to a rational half on the prescribed twist. The same construction with all signs $+1$ gives a rational half of the unsigned sum for generic $E$, without any assumption on an exceptional prime.

## 3. The unsigned prime correspondence

On the curve $C_*:y^2=x^3-1728$, use the affine coordinates $(c_4,c_6)$ to parametrize a short model of discriminant one; the equation is $v^2=u^3-c_4u/48-c_6/864$. The unsigned sum over all order-$p$ subgroups is an algebraic map $f_p:C_*\to C_*$ over $\mathbf Q$. On the affine part it is given by summing over the finite étale subgroup scheme of lines with the rational modular factors above. Properness and smoothness extend it through the point at infinity. It sends $O$ to $O$: at the Tate cusp write $Q=w^6$ and normalize the original coordinates by the sixth root $w\prod_{j\ge1}(1-w^{6j})^4$. Every fully étale neighbor goes to the identity with parameter of positive order, and the multiplicative neighbor has positive order $p^2$ in the $6p$-th root variable. These are exactly the expansions underlying the original signed sum, and do not require the presence of a Cartan field. The original coordinates also tend to the identity. Consequently $f_p$ is a group endomorphism. Every endomorphism of $C_*$ over $\mathbf Q$ is integer multiplication: its differential is a rational scalar preserving the complex period lattice.

The deck scaling by $s$ with $s^{12}=1$ changes the original coordinates to $(s^{-4}c_4,s^{-6}c_6)$. The eta quotient has weight $2(1-\epsilon_p)$, so the image coordinates transform by this same deck transformation to the power $\epsilon_p$. For $\epsilon_p=-1$ the resulting endomorphism is zero, since an integer multiplication intertwining the two inverse primitive order-three actions must vanish. For $\epsilon_p=1$ write it as $[a_p]$. The same calculation with a general discriminant after scaling to one over a finite extension gives the strict identities
$$
 \sum_{|U|=p}R_U =
 \begin{cases}
       [a_p]R,&p=1\bmod6,\\
       O,&p=5\bmod6 .
 \end{cases}                                                              \tag{3}
$$
In the first case the scaling is the same on source and target; in the second the identity is independent of any scaling.

The integer $a_p$ is even. For example, apply the unsigned halves of §2 to the generic discriminant-one family on $C_*$. They give a rational map $h:C_*\to C_*$ with $[2]h=f_p$. After subtracting $h(O)\in C_*[2]$ this is an endomorphism over $\mathbf Q$, hence integer multiplication. This proves evenness without a numerical trace evaluation. For notation set $a_p=0$ in the inert case.

## 4. The integral signed sum divided by one factor of two per prime

For $A\subseteq S$ and $U_A$ an order-$\prod_{p\in A}p$ subgroup, let $R_{U_A}$ denote its marked point and use $R_{U_\varnothing}=R$. The factors compose strictly for two coprime orders $n,m$:
$$
  a_{nm}(E,U)=a_m(E/U_n,U_m)\,a_n(E,U_n)^{\epsilon_m}.                    \tag{4}
$$
Here $U_m$ on the right is the image in the quotient, and each successive differential is transported by pullback. The quotient of the two sides has sixth power one by the discriminant identity. It is constant on the geometrically connected $X_0(nm)$. At its multiplicative cusp $\eta(nm\tau)^4\eta(\tau)^{-4\epsilon_n\epsilon_m}$ is the common eta product. The transported differential contributes $n^{2(1-\epsilon_m)}$, which, with $n^{2\epsilon_m}$ and $m^2$, gives $(nm)^2$. This proves that the constant is one. In particular, for fixed $U_A$ the unweighted sum over all additional $p$-lines equals $a_pR_{U_A}$ if $p=1\bmod6$, and equals zero if $p=5\bmod6$, by (3) applied after that quotient. In the latter identity the sum is in the curve with the changed exponent.

Let $S_-=\{p\in S:p=5\bmod6\}$, and let $h_p$ denote the true quadratic sign of a $p$-line. In $B_{-1728\Delta^{\epsilon_S}}$ define
$$
 Z_S=\!\!\sum_{S_-\subseteq A\subseteq S}(-1)^{|A|}
          \left(\prod_{p\in S\setminus A}\frac{a_p}{2}\right)
          \sum_{\substack{U_A\\h_p(U_A[p])=-1\ (p\in A)}}R_{U_A}.          \tag{5}
$$
The first inclusion allows equality. Omitting primes of $S\setminus A$ preserves $\epsilon_A=\epsilon_S$, so no rational identification of the two different curve coefficients is used. Multiplying (5) by $2^{|S|}$ expands the sign of each line as $1-2\mathbf1_{h_p=-1}$. Applying (3) to each unconstrained prime, using (4), gives exactly the true signed sum. This establishes (1) before descent.

Reversing the chosen signs at any one $p$ negates (5) **in the group itself**. For a fixed pattern at the other primes, the sum with the two possible choices of the distinguished half-set is the unsigned sum at $p$. If $p=5\bmod6$ this is zero. If $p=1\bmod6$ the two resulting copies of the term omitting $p$ add to $a_p$ times the same lower-order point, exactly cancelling that unsigned sum. Thus the Galois action on (5) is precisely $D_S$, and the descended point is rational on $C_S$. This check is necessary because an arbitrary geometric preimage under $[2^{|S|}]$ need not transform by the right character. The identity uses the prime-by-prime unsigned correspondence rather than an assumption about the higher torsion of $C$.

## 5. Indices and the cube case

For a noncube $\Delta$, $C$ has no rational two-torsion. Its odd torsion is two-divisible. Hence the rational nondivisibility of $R$ gives an odd coefficient on a free generator whenever its rational rank is one. For $\Delta=t^3$, put $s=c_4/t$. Then $J=s^3$ and the unique rational point $T$ of order two on $C$ has abscissa $12t$. The two-isogeny descent character takes $R$ to $[c_4-12t]$ and $T$ to $[3(12t)^2]=[3]$. It kills twice the group, so $T$ is not twice a rational point; in particular there is no rational four-torsion. Since $[t]=[J-1728]$ and $s\ne12$,
$$
                    [c_4-12t]=[t(s-12)]=[s^2+12s+144].
$$
If this class differs from $3$, $R+T$ cannot be twice a point. Along with the absence of a rational half of $R$, this proves the asserted odd free coefficient. No parity claim about the free coefficient in the remaining cube case follows merely by recognizing the four geometric halves.

All $C_S$ become isomorphic to $C_*$ over a field of degree at most six by adjoining a sixth root of their rational scaling factor. Canonical height is unchanged by this identification. Northcott on the fixed curve in degree at most six gives an absolute positive gap for the canonical height of a nontorsion point. Apply it to the actual $Z_S$ to get the stated $4^{|S|}$ lower bound. The saturation index means the coefficient on the primitive generator of the rational line spanned by $Y_S$ modulo torsion, in the full rational Mordell group. It follows directly from (1).

For a common character and exponent two independent lower bounds on rank still require two genuinely independent points. In particular, because (1) kills the mod-two class of each nonempty signed sum, these sums by themselves cannot supply independent mod-two Selmer classes. Their rational halves or the heights of the points require separate arguments. A Tate pole or good-reduction condition on an arbitrary $p$ outside the local hypotheses of §1 makes no claim about a full global half or an upper bound on an isolated exceptional prime.

## 6. The torsor of halves of the divided point

Use the specific point $Z_S$ of (5), including its sign convention. Twisting by $D_S$ preserves the two-torsion representation. The identification $\Phi_S:C[2]\to C_S[2]$ sends the point of abscissa $12v$, $v^3=\Delta$, to the one of abscissa $12D_Sv^{\epsilon_S}$ when $D_S$ is the chosen representative of the squareclass. Rational square changes of the representative give the usual compatible change of coordinates. Write $\kappa_C$ for the multiplication-by-two connecting map. We prove the exact equality
$$
 \kappa_{C_S}(Z_S)=(b_S\bmod 2)(\Phi_S)_*\kappa_C(R),\qquad
 b_S=\prod_{p\in S}\left(\frac{a_p-p-1}{2}\right).                         \tag{6}
$$

First the unsigned prime identities (3) lift from points to their particular halves:
$$
 \sum_{|U|=p} H_U(i)=
 \begin{cases}
 [a_p]H(i),&p=1\bmod6,\\
 O,&p=5\bmod6 .
 \end{cases}                                                               \tag{7}
$$
Here $H(i)$ is (2) on the original curve. By (3) the difference of the sides is in the two-torsion of the output curve. Since $p+1$ and $a_p$ are even, the difference is independent of the line $i$ by §2. It is rational at the generic point of the space of short models with differential. That target has no rational nonzero two-torsion: in $\mathbf Q(A,B)$ the valuation of $\Delta$ at $4A^3+27B^2$ is one, also giving a noncube for $\Delta^{-1}$. Consequently the difference is zero. The identity of these sections extends over the full smooth locus, for example by pulling back to the level cover on which the subgroups and the line are defined. This generic computation uses the variable discriminant before passing to discriminant one. Applying (7) to a partial quotient, transporting the line $i$ and using (4) in the coordinates of its halves, gives exactly the same lifted identity with any previously selected prime factors retained.

In (5) replace each $R_{U_A}$ by $H_{U_A}(i)$, taking $H_\varnothing(i)=H(i)$. Call the resulting point $W_i$, initially in the curve before the last quadratic twist. Its double is $Z_S$. By (7), the sum for any one sign choice and for its reversal is zero by the cancellation in §4, with $i$ held fixed throughout. Thus after applying the twist isomorphism these four geometric choices on $C_S$ transform by $gW_i=W_{gi}$, with the actual Galois permutation of the original three-lines. This equality concerns the individual halves and pays the possible two-torsion discrepancy in deriving it from an identity of doubles.

The half-set selected by a negative sign has exactly $(p+1)/2$ lines. Indeed they are the projective lines in $\mathbf F_{p^2}$ and the quadratic character of the norm is a nontrivial character on $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. For squarefree orders the number of partially selected $U_A$ is the product of these counts. By §2 the difference between the two terms associated to $i,j$ is precisely $\Phi_S(H(i)-H(j))$ for every one of the partial quotients in (5). The coefficients of this common two-torsion point add up modulo two to
$$
 \sum_{S_-\subseteq A\subseteq S}(-1)^{|A|}
       \prod_{p\in S\setminus A}\frac{a_p}{2}
       \prod_{p\in A}\frac{p+1}{2}
       =b_S.
$$
Summands that would omit a prime of $S_-$ are already zero since $a_p=0$ there. Hence $gW_i-W_i=b_S\Phi_S(gH(i)-H(i))$, proving (6).

If $b_S$ is even, (5) is twice a rational point on its required twist. If $b_S$ is odd, $i\mapsto W_i$ identifies its four halves with the four original three-lines, and (5) has no rational half by §1. When $J$ is not a cube, $\Delta^{\epsilon_S}D_S^3$ is still not a cube, so $C_S(\mathbf Q)$ has only odd-order torsion. Its torsion subgroup is two-divisible. A point with no rational half therefore has infinite order and represents a nonzero class modulo two in the free group. The coefficient of $Y_S$ on the primitive generator of its rational line has two-adic valuation exactly $|S|$. For every $p=5\bmod12$ one has $a_p=0$, $(p+1)/2$ odd. Any nonempty subset of these primes gives $b_S$ odd. In particular every single such original prime gives an unconditional infinite-order point on
$$
                   y^2=x^3-1728 p^3/\Delta
$$
since $D_p=p$ in this congruence class. This inference uses the explicit halves of the divided point and does not require that $R$ or $Y_S$ have large height. If a cubic discriminant leaves rational two-torsion on the output, the nontrivial Kummer class still follows from (6); an inference about the free quotient must also account for that torsion.

For the ordinary-class application of §1 and the companion two-descent paper, equation (6) identifies the precise nonzero Selmer class on each eligible output when $b_S$ is odd, even when only one prime is attained. In dimension one it is the same transported original class. This conclusion leaves the class-number restriction in force and supplies no general upper bound on $p$.

## 7. Eliminating rational torsion for any original invariant at $p=5\bmod12$

Suppose $b_S$ is odd and that at least one $p\in S$ is $5\bmod12$. For **every** original invariant $J$, the free index of the signed point $Y_S$ on its rational line has two-adic valuation exactly $|S|$. In particular every nonempty set of attained primes all $5\bmod12$ has this conclusion. Neither integrality of $J$ nor the presence of an additional attained prime is required.

It remains to consider $J=s^3$, so $\Delta=t^3$. At the chosen $p$ use the actual potential supersingularity from [R15 §6](R15-ramification-splitting-and-cube-numerator.md), also recorded in [R21 §2](R21-twelfth-power-signature-and-cm-twists.md). This local assertion needs only containment in the nonsplit normalizer: after acquiring semistable reduction over a tame extension of ramification index at most six, ordinary or multiplicative reduction has a cyclotomic and a trivial diagonal inertia character. The cyclotomic image there has order at least $(p-1)/6>2$. A triangular subgroup of order prime to $p$ is diagonalizable if it fixes a line, and the intersection of a split torus with a nonsplit normalizer has projective order at most two. This gives the required contradiction. For potentially multiplicative reduction a quadratic twist is enough.

Let $d=v_p(\Delta_{\min})$. Changing model changes this valuation by a multiple of twelve. Thus $3\mid d$, and [R294 §2, (294.10)–(294.13)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) gives $d=0,3,6,9$ and the least good-reduction ramification index $12/\gcd(12,d)$. These formulas follow directly from short-model scaling at $p>3$ and $p$-integrality of $J$. If $d=3$ or $9$, then $v_p(c_6^2/\Delta_{\min})>0$: the numerator has even valuation at least $d$. The good special fiber would consequently have $j=1728$. It is ordinary at $p=1\bmod4$. For instance the Hasse coefficient of $X^{p-1}$ in $(X^3+aX)^{(p-1)/2}$ is a nonzero binomial coefficient times $a^{(p-1)/4}$ when $a\ne0$. The remaining cases $d=0,6$ give good reduction or a quadratic twist with good reduction. In the latter case scale by $p^{1/2}$ as in (294.12); equivalently a minimal short equation has coefficients divisible by $p^2,p^3$, and dividing them by these powers gives a good quadratic twist. As good reduction is supersingular, §1 gives a $\mathbf Q_p$-rational half of the original $R$. The isomorphism $\Phi_S$ and (6) imply $\kappa_{C_S}(Z_S)|_{\mathbf Q_p}=0$.

Write $k=12t^{\epsilon_S}D_S$. The twist $C_S:y^2=x^3-k^3$ has the unique rational point of order two $T_0=(k,0)$. Translate $X=x-k$ to obtain $y^2=X(X^2+3kX+3k^2)$. The abscissa of the double of a point with $y\ne0$ is $(X^2-3k^2)^2/(4y^2)$ in these translated coordinates. A local half of $T_0$ would require $X^2=3k^2$. Since $(3/p)=-1$ for $p=5\bmod12$, this is impossible in $\mathbf Q_p$, independently of $D_S$. Thus there is no rational four-torsion. The rational torsion contributes exactly the two possible Kummer classes $0$ and $\kappa(T_0)$; the second has nonzero restriction at $p$. In contrast $\kappa(Z_S)$ is globally nonzero by (6) and §1 and restricts to zero at $p$. It cannot come from rational torsion. Hence $Z_S$ is nonzero in the free group modulo two, and (1) proves the asserted exact index. On the isolated prime $p$ the resulting point on $y^2=x^3-1728p^3/\Delta$ has infinite order with free index twice an odd integer, for cube and noncube $J$ alike.


## An additional consequence for the original mark

When at least one attained prime is \(5\bmod12\), the original mark \(R\) itself is nonzero in \(C(\mathbf Q)/(2C(\mathbf Q)+C(\mathbf Q)_{\mathrm{tors}})\), for every \(J\). For a noncube this was already proved in §5. In the cube case §7 makes \(R\) locally twice at that prime, while the unique rational point of order two on \(C\) is not locally twice, by the same equation \(X^2=3k^2\). Its global Kummer class is nonzero by the four-three-line description and Lemos. Therefore that class cannot be supplied by rational torsion. This gives an odd primitive free coefficient if the original rational Mordell group has rank one, and more generally a nonzero class in its free quotient modulo two.

## Independent algebra and descent checks

Root checked the two polynomial identities and the doubling formula exactly in \(\mathbf Z[z,A,B]\), with
\[
 Q=3z^2+A,\qquad V=z^3+Az+B,\qquad
 \Psi=3z^4+6Az^2+12Bz-A^2 .
\]
The residual polynomials in
\[
 12zV-Q^2-\Psi,\qquad
 Q^3-54V^2+8A^3+54B^2+9(z^2+A)\Psi
\]
both vanish identically. Substituting the slope \(12z\) gives exactly \(x(2H)=-48A\) and \(y(2H)=-864B\). This computation verifies the same marked point used throughout the Galois argument.

The generic \(S_3\)-centralizer argument is applied before specialization to a cube discriminant. The unsigned identities for the particular halves are also proved before imposing discriminant one; the absence of generic rational two-torsion kills their possible translation. These two checks ensure the sign reversals hold for the divided points themselves, rather than only after multiplying them by two. The eta composition is normalized at the multiplicative cusp, so there is no unaccounted sixth-root factor in the successive prime operators.

The local torsion exclusion in §7 was independently checked against the complete short-model scaling in [R294, §2](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), and the potential supersingularity input in [R15](R15-ramification-splitting-and-cube-numerator.md) and [R21](R21-twelfth-power-signature-and-cm-twists.md). Lemos' Theorem 1.1 was read in the primary preprint. Root and height reviewed the full construction, and height independently confirmed the final local exclusion.

This supplies an actual rational point and its exact free two-adic index. Rank upper bounds, comparisons between different characters, or absolute control of the exceptional prime still require their own hypotheses and proofs.
