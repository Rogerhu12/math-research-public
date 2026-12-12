# R2594 — All three nontrivial quartic shifts vanish integrally in one rank-two curve's own division fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-all-three-nontrivial-quartic-shifts-vanish-integrally-in-one-rank-two-curves-own-division-fields.md)。以下保留全部证明正文。

# All three nontrivial quartic shifts vanish integrally in one rank-two curve's own division fields

Let $E:y^2=x^3+39x$ and $K=\mathbf Q(i)$. This is the rank-two CM curve with parameter $D=-39$ in the work of Coates, Liang and Sujatha on ordinary study primes. [Coates–Liang–Sujatha, §4](https://arxiv.org/pdf/1005.4206) Choose any sufficiently large prime satisfying
$$
             p\equiv1\bmod16,\qquad (p/3)=(p/13)=-1.                           \tag{1}
$$
These conditions describe a set of natural density $1/32$. In $K$, choose $p=\pi\bar\pi$ and take $F_m=K(E[p^m])$, $G_m=\Delta\times P_m$, where $\Delta$ is the prime-to-$p$ part and $P_m$ the wild $p$-part. Denote the residual Teichmüller characters of the two CM slots by $\lambda,\bar\lambda$ and set
$$
 h=(p-1)/4,\qquad \theta=(\lambda/\bar\lambda)^h .
$$
The order-four character $\theta$ cuts out $M=K(\sqrt[4]p)$, up to the choice of which CM slot labels $\theta$ rather than its inverse. In particular $M$ lies in the original residual division field. We prove:

1. For $j=1,2,3$ the curves $C_j:y^2=x^3+39p^jx$ have analytic rank zero and $\operatorname{Sel}_{p^\infty}(C_j/K)=0$. Their full division fields $K(C_j[p^m])$ coincide with $F_m$ for every $m$.
2. For $z_j=\lambda\theta^j$ the entire $z_j$-component of the $p$-class group of $F_m$ and of its one-sided pro-$p$ ray group allowing arbitrary ramification above $\pi$ vanish. For $\bar z_j=\bar\lambda\theta^{-j}$ the same holds with the two places interchanged. On each of these six characters the global units identify integrally with the semilocal principal units at the allowed place, and the opposite semilocal principal units identify integrally with the full two-sided $p$-ramified abelian Galois group. These are free rank-one $\mathbf Z_p[P_m]$ modules. At $z_j$, allowing all ramification at $\pi$ and ray exponent $e\ge1$ at the opposite place gives a group of exact length
$$
          p^{m-1}\#\{1\le a<e:\ a\equiv-jh\bmod(p-1)\}.                        \tag{2}
$$
The conjugate formula interchanges the places. These statements are about the actual class field groups of the original $F_m$.
3. In the full class group, in the one-sided ray group, and even after an opposite-side ray cutoff $e\le h$, **restriction of the character $\lambda$ to $\ker\theta$ adds no other component**. Of its four extensions to $\Delta$ only $\lambda$ can contribute. The same statement holds in the conjugate slot with the conjugate ray convention. The ordinary elliptic groups and the integral point groups satisfy
$$
 \operatorname{Sel}_{p^\infty}(E/M)=\operatorname{res}\operatorname{Sel}_{p^\infty}(E/K),
 \qquad \Sha(E/M)[p^\infty]=\operatorname{res}\Sha(E/K)[p^\infty],\qquad E(M)=E(K).
                                                                                \tag{3}
$$
For the real quartic field $\mathbf Q(\sqrt[4]p)$ the corresponding right sides are over $\mathbf Q$. The remaining unshifted component includes the original problem.

## Simultaneous two-isogeny descent

Write $E_b:y^2=x^3+bx$, with quotient $E_{-4b}$ by $(0,0)$. The two explicit isogeny Selmer images are described by squareclasses $d$ for which the homogeneous space
$$
                w^2=d u^4+(b/d)v^4                                             \tag{4}
$$
is everywhere locally soluble, using $b$, respectively $-4b$, on the two sides. One tests squarefree $d$ supported on primes of the coefficient and the sign. The evident elements are $1$ and the coefficient squareclass, contributed by infinity and $(0,0)$; multiplying by the coefficient interchanges the two terms up to squares of variables. These standard formulas follow from the descent map given away from $(0,0)$ by the $x$-coordinate: write $x=d(u/v)^2$ in the equation and clear denominators. Equivalently the local Kummer image is represented by the locally soluble coverings (4). At a prime one may use primitive integral $u,v$ and integral $w$. For these coefficients $E_b$ and $E_{-4b}$ each have exactly one nonzero rational $2$-torsion point. If both isogeny Selmer images consist only of the two evident classes then the ordinary pure $2$-Selmer group is zero: the isogeny Selmer exact sequence bounds the full $2$-Selmer size by $2\cdot2/2=2$, and rational torsion contributes that size.

At an odd $\ell$ where the coefficient has odd valuation, multiply by the coefficient squareclass if needed to make $d$ a unit at $\ell$. Then $(d/\ell)=1$ is necessary: if $u$ is a unit this follows by reduction, while if $u$ is not a unit and $v$ is a unit the second term has odd valuation strictly less than the valuation of the first term for coefficient valuations one or three. The two fixed primes have $(3/13)=(13/3)=1$; they are both quadratic nonresidues modulo the study prime. Also $(-1/3)=(2/3)=(2/13)=-1$, $(-1/13)=1$ and $-1,2$ are squares modulo $p$.

First let $b=39p^j$ with $j=1$ or $3$. On the positive side write $d=3^x13^yp^z$, using exponents in $\mathbf F_2$: negativity is impossible at the real place. At $3$ and $13$ the odd-valuation test gives $z=x$ and $z=y$, so only the two torsion classes occur. For the negative coefficient $-4b$ write $d=(-1)^t2^u3^x13^yp^z$, and multiply by the negative torsion squareclass to take $z=0$. The odd-valuation test at $3$ gives $t+u=0$ (the change of sign when complementing cancels the $p$-edge); at $13$ it gives $y+u=0$; at $p$ it gives $x+y=0$. Thus the only possible extra element is $d=-78$. At $2$, equation (4) for this candidate has right side
$$
               2\bigl(-39u_0^4+p^j v_0^4\bigr).
$$
Primitivity and evenness of the valuation require both $u_0,v_0$ odd, so their fourth powers are $1\bmod16$. Since $p^j\equiv1\bmod16$ and $39\equiv7\bmod16$, the right side is $20\bmod32$, which is not a square.

For $b=39p^2$ the positive side has $z=0$ from the condition at $3$. Modulo the torsion class $39$, only $d=3$ remains in addition to $1$. If $u_0$ is a $p$-unit, reducing (4) requires $3$ a square modulo $p$. Otherwise divide by $p^2$ and use that $v_0$ is a unit to require $13$ a square there. Both possibilities fail.

On the negative side use $d=(-1)^t2^u3^x13^yp^z$, now taking $y=0$ by the negative torsion class $-39$. The conditions at $13$ and $3$ give respectively $u=z$ and $t=x$. If $u=z=0$, the only extra possibility is $d=-3$, eliminated at $p$ by the same two alternatives with units $-3$ and $52$, both quadratic nonresidues there. If $u=z=1$, write $d=2sp$ with $s=1$ or $s=-3$. At $2$ both variables must again be odd and the right side in (4) is $2p(su_0^4-(39/s)v_0^4)$. For $s=1$ and $s=-3$ the quantity $s-39/s$ is $10\bmod16$ in each case, so the right side is again $20\bmod32$. This finishes all three descents. In particular the full $2^\infty$-Selmer groups have corank zero. The rank-zero converse of Burungale–Tian yields $L(C_j/\mathbf Q,1)\ne0$ for all three curves. [Burungale–Tian, Annals of Mathematics 203 (2026), Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01)

## Bounding the study-primary part at its own bad prime

The conductor of each $C_j/\mathbf Q$ is $O(p^2)$, since it is potentially good and tamely additive at the study prime, and the valuations of its model discriminant at the fixed places $2,3,13$ are bounded. Convexity for the normalized weight-two modular $L$-function gives $L(C_j/\mathbf Q,1)\ll_\epsilon p^{1/2+\epsilon}$ uniformly. For example this follows by the functional equation of conductor $O(p^2)$, the absolutely convergent Euler product to the right of the critical strip with the uniform Hasse bounds, and Phragmén–Lindelöf. The archimedean period of its displayed invariant differential is a fixed constant times $p^{-j/4}$ by scaling the fixed curve. Minimal models introduce no $p$-factor since $v_p(\Delta)=3j<12$; at all the fixed places any scaling is bounded even over $K$.

Over $K$ the full CM torsion field is abelian, and $L(C_j/K,1)=L(C_j/\mathbf Q,1)^2$ by the $-1$ self-twist of the rational model. The full rank-zero BSD theorem of Burungale–Flach now gives the absolute bound
$$
             |\Sha(C_j/K)|\ll_\epsilon p^{\,1+j/2+\epsilon}.                   \tag{5}
$$
Indeed its complex period is a fixed factor times the square of the indicated real period, up to the bounded minimal-differential changes, the discriminant of $K$ is fixed, and the product of Tamagawa numbers is at least one. Torsion over $K$ is uniformly bounded: reduce away from the residue characteristic at primes over $7$ and $11$, where all the curves have good supersingular reduction with rational trace zero. Their groups over the two residue fields $\mathbf F_{49}$ and $\mathbf F_{121}$ have orders $64$ and $144$, respectively. This suffices also for the primary parts at those two residue characteristics.

If $p$ divided $|\Sha(C_j/\mathbf Q)|$, the alternating perfect Cassels–Tate pairing on its finite $p$-primary part would give $p^2$ as a divisor of its order. Its finiteness also follows by restriction to $K$, of degree two, or directly from analytic rank zero. The two quadratic components of $\Sha(C_j/K)[p^\infty]$ are both the same rational group by the $-1$ self-twist. Hence $p^4$ would divide $|\Sha(C_j/K)|$, contradicting (5) even at $j=3$. Thus all three whole usual $p^\infty$-Selmer groups vanish over $K$; their $p$-Selmer groups do also as there is no global $p$-torsion. This argument does not need a special half-integral-weight formula for quartic twists or a good-reduction BSD formula applied at a bad prime. [Burungale–Flach, full rank-zero CM theorem](https://arxiv.org/abs/2206.09874)

## Identifying the native quartic character

Choose a primary Gaussian prime generator $\pi$ above $p$, and use reduction at $\pi$ to identify $\mu_4$ with the fourth roots in $\mathbf F_p^\times$. For a prime ideal $(\alpha)$ of $K$ away from all conductors, take the primary generator. With the matching CM type the Hecke value of $E$ at this ideal is a Gaussian unit times $\alpha$. In the quotient of the two slots the extra factor from the unit is $1$ or $-1$, which is killed by the even power $h$. Therefore the Frobenius value of the indicated angular character is
$$
 \left(\frac{\alpha}{\pi}\right)_4
 \left(\frac{\bar\alpha}{\pi}\right)_4^{-1}
     =\left(\frac{\alpha}{\pi}\right)_4
         \left(\frac{\alpha}{\bar\pi}\right)_4
     =\left(\frac{p}{\alpha}\right)_4 .
$$
In the first equality, conjugating a fourth root of unity inverts it. In the last equality apply Gaussian biquadratic reciprocity to the two primary prime factors separately. The reciprocity signs agree since their norms coincide, and their product is one. The final symbol is exactly the action of Frobenius on $\sqrt[4]p$ divided by $\sqrt[4]p$. Multiplicativity or Chebotarev now identifies the characters globally. Interchanging the initial CM type inverts the character and permutes the three asserted shifts. The degree over $K$ is four by the valuation of $p$ at $\pi$. This also shows $\theta^2$ is the quadratic character of $\sqrt p$.

The change of variables over $M$ from $E$ to $C_j$ uses $t=\sqrt[4]p$ and multiplies $x,y$ by $t^{2j},t^{3j}$, respectively. At every precision the two characters of $C_j$ are those of $E$ times $\theta^{\pm j}$ and $\theta^{\mp j}$. This gives the displayed three shifts as a set without choosing the sign convention for $[i]$ on the tangent line. On the original two diagonal entries $(a,b)$ the resulting change is
$$
       (a,b)\longmapsto
              (a\,\theta(a,b)^{\pm j},\,b\,\theta(a,b)^{\mp j}),
       \qquad \theta(a,b)=(a/b\bmod p)^h
$$
with Teichmüller values lifted at full precision. This change leaves $\theta$ itself unchanged because $4\mid h$. The inverse change uses the opposite signs. The two representations thus have identical kernels, showing $K(C_j[p^m])=F_m$ for the whole actual division tower.

## Local and integral consequences

We give the details that differ from [R2590](R2590-a-quadratic-shift-vanishes-in-the-original-wild-division-tower-at-a-positive-density-of-study-primes.md). At the two places $\pi,\bar\pi$ the inertia exponents of $z_j$ are $1+jh$ and $-jh$ modulo $p-1=4h$, respectively. Neither is zero or one for these large primes. The Cartier dual has no invariant line at either place as well. The local $H^1$ has dimension one at each place by the Euler characteristic. For the appropriate $C_k[\pi]$ with $k=j$ or $4-j$, the isogeny Kummer local condition is the whole group at $\pi$ and zero at $\bar\pi$: the Lie derivative of $[\pi]$ has valuation one and zero respectively, on compact local groups with no $\pi$-kernel. Away from $p$ the ordinary condition is unramified; the fixed bad places still have potentially good reduction with Tamagawa numbers prime to $p$.

A nonzero $z_j$ component of the one-sided ray group of $F_m$ would have a residual $G_m$-equivariant quotient to $\mathbf F_p(z_j)$, by Nakayama for the remaining $p$-group action. Inflation–restriction takes this to a nonzero global class over $K$, since $G_m$ is abelian and a tame element acts by a scalar different from one. At $\pi$ the unrestricted local class is allowed. At $\bar\pi$ it is zero since the unramified quotient at $F_m$ is fixed by inertia while the target has nontrivial inertia, and local inflation from the abelian decomposition group contributes no class. At all other primes the finite inertia of $F_m/K$ has order prime to $p$ (CM gives potentially good finite inertia in the Gaussian units at the fixed bad places). Thus unramified restriction gives the usual local condition downstairs. The resulting class would lie in the zero isogeny Selmer group from the preceding sections. This proves the one-sided result, in particular the unramified statement.

For completeness, global class field theory identifies one-sided vanishing with surjectivity of actual global units on the semilocal principal units at $\pi$ on this branch. The two $\mathbf Z_p$ ranks are $|P_m|$ by Dirichlet over the totally imaginary extension of $K$ and the rational normal-basis theorem. Torsion of principal units has cyclotomic tame character whereas $z_j$ differs from that character on local inertia. Thus the map is an integral isomorphism, and the two-sided ray exact sequence gives the isomorphism to the opposite semilocal units by taking the quotient by the graph of the global-unit map. As in R2590, the generic tame character cuts out a cohomologically trivial integral local-unit lattice: the local fundamental class identifies Tate cohomology of the multiplicative group over each wild subgroup with shifted Tate cohomology of the trivial lattice, the commuting tame action is trivial there, and the valuation sequence transfers the vanishing to the nontrivial tame component of units. Wild norm coinvariants then equal invariants from level $F_1$, of rank one, so Nakayama and the $\mathbf Z_p$ ranks give freeness over $\mathbf Z_p[P_m]$. These identifications preserve the norm maps.

Imposing at $\bar\pi$ a ray cutoff $e$ simply quotients this opposite semilocal unit lattice by its $e$-th unit subgroup. Locally $\zeta_{p^m}-1$ is a uniformizer since the CM division field at each split place is an unramified extension of the full local cyclotomic field. The degree-$a$ residue layer has inertia character $\omega^a$; each extension of that tame inertia character to $\Delta$ occurs with multiplicity $p^{m-1}$ in the semilocal layer. Indeed the full two-slot $G_m$ is generated by the two ordinary inertia axes, giving order $\varphi(p^m)^2$, local inertia order $\varphi(p^m)$, and total graded residue dimension $\varphi(p^m)$. There are $p-1$ extending tame characters, with equal multiplicities by the finite-field normal basis theorem at each place and induction over places. This gives (2) and its conjugate. Since the least positive $-jh$ among the three residues is $h$, all three vanish together up to and including exponent $e=h$. The idempotent over $\ker\theta$ is the sum of the four extension idempotents, as claimed.

## Descent over the actual quartic subfields

On the $\pi$-slot of the usual Selmer group of $E/M$ the integral four-character decomposition identifies each nontrivial component with the isogeny-primary usual Selmer group of the corresponding $C_j/K$. This can be read directly from the quartic change of variables $t=\sqrt[4]p$: the factor in a twisted Galois action is the Gaussian automorphism by which an element of $\operatorname{Gal}(M/K)$ changes $t$; it acts by the corresponding scalar on each CM slot. Restriction–corestriction divides by four, a unit at the study prime, so this statement respects all the local Kummer conditions and full primary coefficients. The conjugate slot gives the same result on the whole elliptic Selmer group. The three vanishing results prove (3) for Selmer and, by the same cohomology argument, for $\Sha$. The corresponding point group has the same rank over $M$ as over $K$.

For equality of integral point groups, first observe that all torsion in the extensions of degree at most eight over $\mathbf Q$ under consideration has uniformly bounded order, for instance by Merel's uniform boundedness theorem. Here one can instead bound its prime-to-$7$ and prime-to-$11$ parts by reduction at these two fixed good primes and taking the finitely many possible residue degrees at degree at most eight. Thus there is a fixed integer containing all possible torsion primes and exponents, independent of large $p$. Its division field for the fixed $E/K$ is unramified at the new $p$. Every nontrivial intermediate extension of the cyclic quartic $M/K$ is ramified over $p$, so no new torsion can occur. Now for $P\in E(M)$, the differences $\sigma P-P$ lie in the fixed torsion since ranks agree. They give a homomorphism from a group of exponent four, so $4P\in E(K)$. Every fourth-division field of a point in $E(K)$ is unramified at $p$ by good reduction and finite étaleness of $[4]$ there. This puts $P$ in $E(K)$. Taking invariants of complex conjugation, whose fixed field in $M$ is $\mathbf Q(\sqrt[4]p)$, gives the real point statement. Restriction–corestriction at degree two similarly identifies the real quartic and rational usual $p$-primary conclusions.

Thus every nontrivial slot of this actual quartic change is arithmetically controlled throughout the original wild tower. The trivial slot still contains the original rank-two curve, and none of the character vanishing statements above proves its whole ordinary primary group finite at infinitely many different primes.
