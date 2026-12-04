# R12 — Linear prime constellations give exact moving denominators of an original-product lift

**Status. Proved intermediate result.** For each sufficiently large split study prime $p$, on the original simultaneous generic Gaussian auxiliaries of [source R31](../../Astra-ShaPair-371d49f5-20261204/results/R31-the-original-first-coefficient-as-a-marked-definite-toric-jet.md), a fixed directional positive rational lift $U_Q^{\rm dir}$ of the complete [R3](R3-the-four-colours-and-original-219-brandt-product.md) residue has many prime denominators of exact valuation $-2$. More precisely, for $X$ large (depending on $p$), there are $\gg_p X^2/(\log X)^4$ pairs of primes $(Q,P)$ with
$$
 X<Q<1.01X,\qquad 130X<P<140X,\qquad v_P(U_Q^{\rm dir})=-2 .
 \tag{1}
$$
The dyadic ray is $Q=1\bmod8$. The class of $U_Q^{\rm dir}$ in $\mathbf F_Q^\times/\{\pm1\}$ is exactly $\mathcal B_Q$. Thus the rational classes $U_Q^{\rm dir}$ span an infinite-dimensional space modulo rational $p$th powers and any fixed group of rational $S$-units. This assertion about rational classes allows their reductions at their own primes $Q$ to be trivial. The directional lift $U_Q^{\rm dir}$ is distinct in characteristic zero from the CM norm $V_Q$ in R7: only their explicitly stated reductions are related by a fixed power. The denominator lower bound here is for $U_Q^{\rm dir}$, not for the R7 norm.

## The direction of norm 219

In [R9](R9-fixed-weight-one-theta-coefficients-of-the-original-219-product.md), take the same primitive shell $A^2+B^2+C^2=219 Q^2$, with $Q\nmid(A,B,C)$ meaning the three coordinates are not all divisible by $Q$. Take the fixed linear form
$$
          L=5(A+B)+13C,\qquad 5^2+5^2+13^2=219 .
$$
For the representative with $L>0$, set $w=4{\bf1}_{A,B,C\equiv\pm3Q\ (8)}-1$ and $U_Q^{\rm dir}=\prod L^w$ on this entire shell modulo signs. To check that this lifts the same original residue, $\ell_J(S)$ of R9 ranges over all linear forms in the three coordinates as the symmetric matrix $S$ varies (the coordinate matrix is invertible in odd characteristic). In the rank-one computation in R9 the common factor for one normalized quaternion $\beta$ is nonzero for this $L$: the reductions of the primitive vectors on the line are nonzero isotropic vectors in the three-square space, and the orthogonal plane to $(5,5,13)$ has binary discriminant square class $-219$. Since $(-219/Q)=-1$, this plane has no nonzero isotropic vector. Thus on each branch $L(\bar\beta J\beta)$ equals $F_J(x_\beta)$ times a common nonzero scalar modulo $Q$. The scalar cancels by the branchwise zero sum of weights. This proves the stated lift and the existence of the $L>0$ convention. Every $L$ is odd and $0<L\le219Q$ by Cauchy–Schwarz.

Write $P$ for a prime value of the coordinate $L$ and require that
$$
                  s=(219Q-P)/2,\qquad t=(219Q+P)/4
 \tag{2}
$$
are distinct odd primes. With $k=\mathbf Q(\sqrt{-219})$ set
$$
 m=(A-B)/2,\quad z=(13(A+B)-10C)/2,\qquad
 \alpha=(z+m\sqrt{-219})/2 .
$$
For odd coordinates $m,z$ are integers. The orthogonal decomposition gives $2(z^2+219m^2)=(219Q)^2-P^2$, so $z^2+219m^2=4st$. In particular $z,m$ have the same parity and $\alpha\in O_k$ with norm $st$. Conversely enumerate *all* elements of $O_k$ with this norm and use
$$
       A=(5P+13z)/219+m,\quad B=(5P+13z)/219-m,\quad
       C=(13P-10z)/219.                                   \tag{3}
$$
When these are integral they have squared sum $219Q^2$ and hence are odd. They give exactly that positive $P$ slice, with its correct multiplicities. In the box (1), $P\ne Q$ so these shell points are primitive. Integrality and their weight only depend on $Q,P,z,m$ modulo $8\cdot219$.

## An admissible seed and its full ray transfer

Use the four primes
$$
             Q_0=241,\quad P_0=33457,\quad s_0=9661,\quad t_0=21559 .
$$
They satisfy (2). All norm-$s_0t_0$ elements are described by
$$
          (z,m)=(\pm23936,\pm1090),\quad(\pm24755,\pm1003)
$$
with independent signs in each pair. Only $(-23936,\pm1090)$ give integral points in (3); these yield $(-1747,433,3079)$ and $(433,-1747,3079)$. Both have weight $-1$ since $433=1\bmod8$ and $Q_0=1\bmod8$. Here is an exhaustive verification in Python 3, requiring only the standard library.

```python
from math import isqrt

Q, P, s, t = 241, 33457, 9661, 21559
assert all(n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
           for n in (Q, P, s, t))
assert (219*Q - P, 219*Q + P) == (2*s, 4*t)
bound, points, pairs = isqrt((4*s*t)//219), [], []
for m in range(-bound, bound + 1):
    n = 4*s*t - 219*m*m
    root = isqrt(n)
    if root*root != n:
        continue
    for z in {root, -root}:
        pairs.append((z, m))
        a, c = 5*P + 13*z, 13*P - 10*z
        if a % 219 == c % 219 == 0:
            points.append((a//219 + m, a//219 - m, c//219))
assert len(pairs) == 8
assert sorted(points) == [(-1747,433,3079), (433,-1747,3079)]

```

Let $H/k$ be the ray class field of $16\cdot219 O_k$. It is Galois over $\mathbf Q$ since the modulus is stable under conjugation. Prescribe that the Frobenius conjugacy classes over $\mathbf Q$ of $s,t$ in $H$ equal those of $s_0,t_0$ respectively. Both seed primes split in $k$: a norm-$s_0t_0$ element exists, an inert prime cannot occur there to odd order, and neither prime is ramified. The new primes split too. For either of the two ideals above $s$ choose its counterpart above $s_0$ with the same ray class; conjugating pairs gives a bijection on these two-element sets, even if the two classes agree. Do the same for $t$. There are four ideals of norm $st$ in $O_k$, one for each pair of choices. Under the two bijections each has the same ray class as its corresponding seed ideal, hence is principal exactly when that seed ideal is principal. For every principal pair, the quotient is generated by some $u\equiv1\bmod16\cdot219 O_k$ locally at the modulus. Multiplying its two seed generators by $u$ gives precisely the two new generators, since $O_k^\times=\{\pm1\}$. Their residue classes modulo this modulus are unchanged. For $\alpha=(z+m\sqrt{-219})/2$, its coordinates $m$ and $(z-m)/2$ in the integral basis $1,(1+\sqrt{-219})/2$ thus retain their residues. If $P,Q$ retain their seed residues modulo $8\cdot219$, (3) selects the same two solutions with the same weights. Therefore the whole positive $P$ slice has total exponent $-2$. All other possible multiples of $P$ in the full product are excluded: even positive coordinates never occur and $3P>219Q$ throughout (1). Hence $v_P(U_Q^{\rm dir})=-2$ exactly.

## Original auxiliary ray and positive singular series

We use the unconditional Artin-symbol version of the prime-constellation theorem of [C. Frei and M. Tinková, *Mathematika* 73, e70142, Theorem 1.4 and (1.15), first published November 26, 2026](https://doi.org/10.1112/mtk.70142), [authors' text](https://arxiv.org/html/2408.17441v3#S1.SS2). It allows a separate fixed finite Galois field and a prescribed Frobenius conjugacy class for each of the nonproportional affine-linear forms. Its asymptotic is weighted by their von Mangoldt logarithms. At primes dividing the common conductor of the maximal rational abelian subfields the finite positivity test is exactly compatibility with those abelian restrictions; outside this conductor the tests are the ordinary local nondivisibility conditions.

Let $K=\mathbf Q(i)$. Impose the original old signs by requiring $Q\equiv241\bmod8\cdot3\cdot73\cdot137$. Indeed the seed is $1\bmod24$ and both $(73/241)$ and $(137/241)$ are $-1$ (Euler's criterion gives $-1$ in both cases). This makes $Q$ split in $k_3$, inert in $k_{219},k_{137}$ and split in $K$. At a sufficiently large split study $p$, take the Gaussian ray field $G/K$ of $4pO_K$, Galois over $\mathbf Q$. In its relative ray group prescribe residue $1\bmod4$ and $(z_p,z_p^{-1})$ at the two split places of $p$, choosing $z_p$ outside the original finite exceptional set, in particular $z_p\ne\pm1$. Prescribe this element's rational Frobenius conjugacy class for the form $Q$. A degree-one prime of norm $Q$ with the chosen orientation has a generator $1\bmod4$ (in particular primary), and those residues at $p$. This gives $Q=1\bmod4p$ and the actual generic R31 restriction. The conjugate orientation may be exchanged. Exclude the finitely many old bad primes in R31 and $p$ dividing the four seed primes or the fixed moduli.

Here are full local compatibility checks even though the seed does not generally have $Q_0=1\bmod p$. Let $D$ be a common multiple of the rational conductors of the maximal abelian subextensions of $H$ and $G$, and of $8\cdot3\cdot73\cdot137\cdot219p$. Take no new prime divisors. Factor a sufficiently large multiple $W$ of $4D$ as $W_{\rm old}p^e$ with $(W_{\rm old},p)=1$. Its old prime divisors are among $2,3,73,137$. At old places require $Q\equiv Q_0,\ P\equiv P_0\bmod W_{\rm old}$; $W_{\rm old}$ is taken divisible by $4$ times the old conductor and $4(8\cdot219)$. The resulting $s,t$ retain their seed residues at every prime to $p$ in their fixed abelian conductor (division by $2,4$ is allowed using those extra powers). For the rational $Q$ condition choose a Gaussian prime generator $\lambda_*$ congruent to $-15+4i$ modulo $4W_{\rm old}$ and to $(z_p,z_p^{-1})$ modulo $(p)$, with prime norm $Q_*$. Such generators follow from the Gaussian class number one, CRT and the ray class prime theorem; degree-two prime ideals contribute zero density. Then $Q_*\equiv241\bmod W_{\rm old}$ and $\operatorname{Frob}_{Q_*}(G)$ is in the required conjugacy class, so its rational residue class modulo $D$ is compatible with that class. Take $Q\equiv Q_*\bmod W$. At $p$ choose $P\not\equiv0,\pm219Q_*\bmod p$ to make all four outputs units; lift this with the old seed residues by CRT. No $s,t$ class is prescribed at $p$ since $H$ is unramified there and its maximal abelian conductor is prime to $p$.

Now substitute $Q=q_0+Wx$, $P=b_0+Wy$ with these integer residue representatives. The four forms $Q,P,(219Q-P)/2,(219Q+P)/4$ are integer affine forms with pairwise nonproportional linear parts. The $Q,s,t$ classes just specified and the unrestricted class for $P$ satisfy the abelian conductor test by the chosen residues. For primes dividing $W$ all four outputs are units by construction. For any prime $\ell\nmid W$, necessarily $\ell\ge5$, each zero locus is a proper affine line modulo $\ell$ and four lines cannot cover the entire plane. Thus the singular series is positive. The box in (1) pulls back to a convex region of area $\asymp_p X^2$ with all four outputs positive and $\asymp X$; the theorem yields (1) on division by the four logarithms. Prime powers if included in the von Mangoldt convention give $O_p(X^{3/2}(\log X)^5)=o_p(X^2)$ by counting the other free variable.

Finally each fixed $Q$ uses every indicated $P$ as an actual prime of its reduced positive denominator, to exact valuation $-2$. Summing over (1) gives a lower bound $\gg_p X^2/(\log X)^3$ for the sum of the logarithms of those denominators on the auxiliary primes in that interval. The average over them is $\gg_p X/(\log X)^2$ by the prime number theorem. For the independence claim, choose successive boxes with all their indicated $P$ larger than the support of all previously chosen $U_Q^{\rm dir}$ and the prescribed finite set $S$. Pick one pair from each. A relation over $\mathbf F_p$ with finite support is ruled out successively by the prime of the last chosen member, whose valuation is $-2$ and hence a unit modulo odd $p$.

The reduction $\mathcal B_Q^{(Q-1)/p}$ still pairs the entire rational factorization with power residue symbols at the same varying $Q$. Neither the prime-constellation theorem nor rational Kummer independence computes this diagonal value.