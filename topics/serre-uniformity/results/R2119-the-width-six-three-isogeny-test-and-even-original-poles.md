# A three-isogeny test on the width-six target, including both choices at eight modulo nine

Let $E/\mathbf Q$ be non-CM, and let $p>37$ be an attained nonsplit-normalizer prime, $p=2\bmod3$. Write $J=j(E)$, $K$ for the original rotation field, and $d_2=[J-1728]$ for the original two-division sign, as a rational squareclass. Let $\delta$ be the fundamental discriminant representing $d_2 d_K$. For each of the following **actual width-six** parameters $s$ choose the indicated $j$ (the subscript variable $j$ here is an exponent):

$$
\begin{array}{c|c|c}
p\bmod9 & (s,j) & v_2(J)\bmod3\text{ required below}\\\hline
2 &(2p^2,2)&2\\
5 &(2p,1)&2\\
8 &(p,1)\text{ or }(p^2,2)&1 .
\end{array}

$$
The last row permits exactly one entry if $v_pJ\ne0\bmod3$ and $p$ is to cancel in the parameter. Let $m$ be the positive cube-free representative of $s/(4J)$ modulo rational cubes (a rational minus sign is a cube). Suppose:
1. $\delta$ defines a nontrivial quadratic field and $(\delta,6)=1$. Either sign of $\delta$ is allowed. The imaginary field among $T=\mathbf Q(\sqrt\delta)$ and $T'=\mathbf Q(\sqrt{-3\delta})$ has ordinary class number prime to three.
2. $m$ is prime to $6$. Every $q\mid m$ is $1\bmod3$, and $(\delta/q)=-1$. In particular $p\nmid m$. There is no prescribed symbol $(d_K/q)$.

Write $A_b:y^2=x^3+b^2$ and $B=A_{4m}^{(\delta)}$. Then

$$
 \dim_{\mathbf F_3}\operatorname{Sel}_3(B/\mathbf Q)\le1 .

$$
It vanishes, with $B(\mathbf Q)$ of rank zero, for the indicated rows:

$$
\begin{array}{c|c|c}
m\bmod9 & \delta<0 & \delta>0\\\hline
1 &(\delta/3)=-1&(\delta/3)=+1\\
4 &(\delta/3)=+1&(\delta/3)=-1\\
7 &\text{all}&\text{none by this root-sign test}.
\end{array}                                                       \tag{1}

$$
This conclusion uses the actual $d_2 d_K$ on the width-six target. It changes both the twisting field for descent and the role of the primes of $m$ from the width-three test.

Let $D_J$ be the positive reduced denominator and put $L(p)=p(p-1)\log[p(p+1)/(p-1)]/2$. For every $q\mid m$, unconditionally under 1–2, $q$ is a true pole of $J$. In fact

$$
 -v_qJ=p t_q,\qquad t_q\equiv2v_qm\bmod6,\qquad
 m^{2p}\mid D_J.                                                 \tag{2}

$$
For the zero-Selmer rows, the squared period bound for this actual rational target gives $\log D_J\le L(p)/2$. Consequently

$$
 m\le \left(\frac{p(p+1)}{p-1}\right)^{(p-1)/8}.

$$
When $m>1$, if $N$ is the product of the attained large prime powers of the same original curve (or any selected product including $p$), then

$$
                           N/p<(p-1)/8.                          \tag{3}

$$
For $m=1$ a nonintegral $J$ still gives the usual $N/p<(p-1)/4$; (3) uses an actually present prime of $m$. For nonintegral $J$ this excludes an attained Galois depth at least two at $p$. At all inputs here $v_pJ\equiv j\bmod3$ and $v_pJ>0$. Thus the own-prime cubic-contact lower bound also compares with the full-height rank-zero upper bound, excluding depth at least two for sufficiently large $p$, including integral $J$. The comparison is $h(J)\ge(1/\sqrt2-o(1))p^h\log p$ at an attained $p^h$ under noncubical positive contact, versus $h(J)\le L(p)/2+O(p^2)$; both inputs must be for the same original $J,p$. The test does not bound the first layer at arbitrary $m,\delta$.

## The actual target and its two descent fields

For $p=2\bmod3$ the width-six table has exponent $-1$ on $J$ and quadratic character $d_2d_K$. Thus $A_{s/J}^{(\delta)}$ is $\mathbf Q$-isomorphic to the indicated $B$. The missing width-three column at $p=8\bmod9$ is unnecessary here. See [the two actual rational twists](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md). The local and norm arguments of the preceding three-isogeny descent can be repeated as follows. For $y^2=x^3+a$, the isogenous curve is $y^2=x^3-27a$, and the two connecting maps are the norm-cube classes of $y-\sqrt a$ and $y'-\sqrt{-27a}$ in the respective quadratic algebras. Here $a=(4m)^2\delta^3$. The two algebras are genuine quadratic fields $T,T'$ (the case $\delta=-3$ was excluded). The exact isogeny Selmer sequence bounds the ordinary 3-Selmer dimension above by the sum of the two individual dimensions.

At any rational prime having a single place in a quadratic field, the norm-cube condition forces its valuation to vanish modulo three: the residue degree is one or two. Every $q\mid m$ is inert in both fields, because $(-3/q)=1$. Every $\ell\mid\delta$ ramifies in both fields. At a remaining split odd prime outside 3 the difference of the two factors in $(y-\sqrt a)(y+\sqrt a)=x^3$ is a unit. For integral $x,y$ at most one factor can have positive valuation; for negative valuation the square/cube equation gives a multiple of three for the negative valuation of $y$. Thus all such valuations are zero modulo three, and likewise for the dual equation (with scaled corresponding coefficient). At 3, $T'$ is ramified and $2\sqrt a$ is a unit in a split component of $T$, giving the same conclusion there. At 2, the original squareclass $\delta$ is unramified and $A_{4m}$ is good: division by 4 and 8 in the usual change gives $Y^2+mY=X^3$, of odd discriminant. Its dual also has good reduction. Both degree-three isogenies on these good abelian schemes are étale, so at a split component the Kummer class is unramified and has valuation zero modulo three.

All remaining classes are therefore represented by units or by ordinary ideal classes of order dividing three. The one real quadratic field has unit dimension one and the imaginary one has dimension zero modulo cubes, since it is not $\mathbf Q(\zeta_3)$. Scholz reflection gives $r_3(\mathrm{Cl}_{\rm real})\le r_3(\mathrm{Cl}_{\rm imaginary})$: for negative $\delta$ take the positive radicand $-3\delta$, for positive $\delta$ take $\delta$. This proves the asserted dimension bound. The curve has no rational 3-torsion: the line $x=0$ would require $\delta$ square, and the other roots have $x^3=-4a$ and $y^2=-3a$, requiring $-3\delta$ square.

Since the only primes of $m$ are $1\bmod3$, $m=1,4,7\bmod9$. The rational curve $A_{4m}$ is 3-isogenous to the cubic-sum curve for $m$. Its conductor is $3^c\prod_{q\mid m}q^2$ with $c=2$ for $m=7\bmod9$ and $c=3$ otherwise, and its sign is positive for $m=1\bmod9$ and negative for $m=4,7\bmod9$. These are the same cubic-sum conductor and root-number formulas as in the preceding three-isogeny result, also for cube-free $m$ with squared prime factors. The discriminant $\delta$ is prime to this conductor. Twisting therefore multiplies the root number by $\operatorname{sign}(\delta)(\delta/3)^c$, which gives precisely (1). By 3-parity and the alternating Cassels–Tate pairing on the finite quotient, the finite 3-Selmer dimension has the parity of the root number (zero parity at sign $+1$), since $B(\mathbf Q)[3]=0$. The dimension bound now gives zero, hence also zero rational rank. The assertion uses no finiteness conjecture about $\Sha$.

## Why the moving primes must all be poles

For $q\mid m$, the definition gives $v_qJ\equiv-v_qm\not\equiv0\bmod3$. Suppose $v_qJ>0$. As $q\ge7$ is distinct from the coefficient prime $p$, the special fiber is potentially good of $j=0$. Nondivisibility of $v_qJ=3v_q(c_4)-v_q\Delta$ by three forces geometric inertia to contain an element of order three; this also follows by going to an integral good model and comparing the change of discriminant. Wild inertia is trivial here since $q\ge7$. The sign of $E[2]$ is $[J-1728]$, which is locally $[-3]$ at this positive contact and therefore split since $q=1\bmod3$. The true $K$ then has the unramified inert class of $\delta$ at $q$. Its Frobenius acts on the tame order-three inertia by inversion, as the outside-normalizer element acts by $p=-1\bmod3$. Tame local Galois theory requires action by $q=1\bmod3$. This contradiction proves the pole assertion without any hypothesis on $\chi_K(q)$ at the outset.

At a pole the Tate representation, up to quadratic twist, is unipotent on inertia. The $p$-normalizer has order prime to $p$, so projective inertia is trivial, and $K$ is unramified. Since $\delta$ is also unramified at $q$, the sign class $[J-1728]=\delta d_K$ is unramified at this odd $q$; in particular $v_qJ=v_q(J-1728)$ is even. The actual Tate level gives $p\mid v_qJ$. Now $-p t_q\equiv-v_qm\bmod3$ and $p=-1\bmod3$, so $t_q\equiv-v_qm\bmod3$. Its even parity gives the congruence in (2), with least positive value 2 or 4. For the full $N$, each $v_qJ$ is divisible by $N$ and even, hence $-v_qJ\ge2N$. Using $q\ge2p-1>p(p+1)/(p-1)$ and any such genuine prime in the squared height bound gives (3). The two different conclusions use no lift of a denominator power to a Galois level.

At the coefficient prime itself, $p\nmid m$ gives the stated congruence $v_pJ\equiv j$, and the original curve has potentially good reduction there. Thus $d_{2,p}=[-3]$, the nonsquare unit for $p=2\bmod3$. The true $K$ is unramified inert at $p$, so $\delta$ is necessarily **split** at $p$. At 2, oddness of $m$ gives the valuation column of the table. The [original dyadic classification](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) forces inert $K_2$, with $v_2J=4$ or at least 13 in the last row and $v_2J=8$ or at least 14 in the other two rows (always with the specified congruence). In any of these high-valuation alternatives $d_{2,2}=[-3]$ since $v_2J\ge13$; then $\delta_2$ is split. At 3 all coefficients are units modulo cubes and the unramified condition is on the **product** $d_2d_K$; it prescribes no unconditional splitting of $K_3$.

## Simultaneous original local checks, including the new residue at eight modulo nine

For clarity one can realize every stated positive-sign row by a single set of original local data, including the sign-field and the proposed rotation-field constraints. This verifies that a forced dyadic or triadic phase does not empty (1). It does not prove existence of a global exceptional representation, nor a Hasse principle for prescribed global $d_2$ and $J$-cubeclass together.

Use a signed prime discriminant $\delta$ from the following list, according to its desired sign and three-symbol:

$$
 \begin{array}{c|cc}
 &(\delta/3)=-1&(\delta/3)=+1\\\hline
 \delta<0&-7&-47\\
 \delta>0&17&73
 \end{array}

$$
All are split at 2. The relevant imaginary discriminants are $-7,-47,-51,-219$, with class numbers $1,5,2,4$, respectively. For $-51$ the reduced forms are $(1,1,13),(3,3,5)$; for $-219$ they are $(1,1,55),(3,3,19),(5,\pm1,11)$. The first two are equally given by $(1,1,2)$ and $(1,1,12),(2,\pm1,6),(3,\pm1,4)$.

Write $\ell=|\delta|$. Choose a prime $d_0>73$, $d_0=11\bmod24$ and $d_0=1\bmod\ell$, and propose $K=\mathbf Q(\sqrt{-d_0})$. It is inert at 2, split at 3, and $(-d_0/\ell)=(-1/\ell)$. For any one table row choose large $p$ in that class modulo nine, with

$$
 p=7\bmod8,\quad (-11/p)=-1,\quad(-d_0/p)=-1,\quad(\delta/p)=+1.

$$
The three odd prime moduli are distinct, so reciprocity and Dirichlet's theorem give arbitrarily large choices, also ensuring $(-8/p)=-1$. Take $m=q$ prime of the required class modulo nine, $q=-1\bmod p$, with $(\delta/q)=(-d_0/q)=-1$. Choose $s/(4q)$ to be a unit cube at $\ell$ and at $d_0$. These requirements are compatible: in either residue field its quadratic and cubic labels can be prescribed independently, with the cubic requirement void when cubing is an automorphism. Use reciprocity and Dirichlet again.

We impose the local squareclass $d_2=[\delta(-d_0)]$ and cubeclass $[J]=[s/(4q)]$ on actual source models, together with the specified local quotient at the following places.

* At 2 start with $y^2=x^3+c$, where $c=4$ when $s=p^j$, and $c=1$ when $s=2p^j$. Its CM normalizer has the required unramified outer character since $\mathbf Q_2(\zeta_3)$ is unramified quadratic and $p$ is inert there globally in the CM field. Replace it by $y^2=x^3+2^k x+c$ for large $k$. Local constancy of the finite $p$-division preserves this module (equivalently use Hensel and Krasner on the distinct torsion points and group law). For $c=4,1$ the discriminant valuations are 8 and 4, respectively, hence $v_2J=4+3k,8+3k$ respectively. Every unit at 2 is a cube. For large $k$ the sign is $[J-1728]=[-3]$, as required since $\delta$ is split and $K$ inert.
* At 3 choose an ordinary good invariant $J_3$ of unit class $[s/(4q)]$ with $(J_3/3)=(\delta/3)$; the two choices of unit residue sign differ by the cube $-1$. For example the integral model $y^2+xy=x^3-36x/(J_3-1728)-1/(J_3-1728)$ is good at 3. Its sign field has the required class since $K$ is split there. For $J_3\bmod3=1,2$ the Frobenius trace is $\pm1,\pm2$, respectively. The two imposed discriminants $-11,-8$ ensure a nonsplit centralizer and inner Frobenius. Nothing here makes a source assertion merely from the sign of the Mordell target.
* At $p$, perturb $y^2=x^3+p^j$ to $y^2=x^3+A x+p^j$ with $A\ne0$ sufficiently small. The residual module still has its CM type over the unramified quadratic extension and outer Frobenius. Now $v_pJ=3v_p(A)-2j=j\bmod3$, and every local unit is a cube. The sign is $[-3]$, exactly the inert class since $\delta$ is split at $p$.
* At either $v=\ell,d_0$ take $y^2=x^3+v a x+v^2$ with $a$ a $v$-adic unit. After adjoining a fourth root of $v$ it has good reduction and tame inertia of exact order four; the discriminant has valuation three. The sign class is $[-v a]$, so choose $a$ for $[\delta(-d_0)]$. Its invariant is $1728\bmod v$, matching the prescribed cubeclass by the choice of $q$. For $v=\ell$ inertia $i$ has characteristic polynomial $X^2+1$, irreducible since $p=3\bmod4$. Frobenius preserves its nonsplit centralizer and acts inside for $v=1\bmod4$, outside for $v=3\bmod4$; these are precisely the prescribed classes of $K_v$. At $v=d_0=3\bmod4$ Frobenius inverts $i$ and has trace zero and determinant $d_0$. Both $F$ and $iF$ square to $-d_0$, a nonresidue modulo $p$. Their two nonsplit centralizers give two ramified quotient characters (inertia $i$ is outside both), differing on $F$; choose the one belonging to $K_v$.
* At $q$ take split Tate reduction with $v_qJ=-2p$, which is $-1\bmod3$, as required. Its unit can be chosen to have the required cubic class and square class $+1$ for $d_2$, since $\delta$ and $K$ are both unramified inert there. The Tate parameter is a $p$-th power because $p\mid2p$ and $(p,q-1)=1$. The matrix of Frobenius has eigenvalues $1,-1$ modulo $p$ and can be put in the outer coset of a nonsplit Cartan.

At the real place take the sign of $J-1728$ prescribed by $\delta(-d_0)$. Each finite local invariant is in the same prescribed cubeclass. Weak approximation on $u$ for $J=(s/(4q))u^3$, and on local quadratic twisting parameters, gives non-CM rational models with all these local properties. This last approximation prescribes the squareclass of $J-1728$ **at the indicated places**. It leaves open whether $d_2=\delta d_K$ globally and whether any source has a global exceptional prime of the proposed type.

## Reused inputs, the complementary signs, and the remaining quantifiers

The elementary two-field valuation argument is the descent already used in [the width-three result, §5](R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md). The new original consumer is the width-six field $\delta=d_2d_K$, its real as well as imaginary possibilities, both actual choices at $p\equiv8\bmod9$, and the automatically even reverse poles in (2). In particular no hypothesis of the form $\chi_K(q)=-1$ was added at these poles. The case $m=1$ can overlap the previously registered fixed $A_4$ tests and is not counted as a second proof of those cases.

For completeness, on the complementary negative-sign rows the same estimate and parity prove $\dim\operatorname{Sel}_3(B/\mathbf Q)=1$. This gives Selmer corank one, without by itself asserting positive Mordell–Weil rank. If $\log D_J>L(p)/2$, the [squared common-norm criterion](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md) rules out rank zero for this actual target. Hence its rational rank is exactly one. Its finite Cassels–Tate quotient has even 3-torsion dimension; the dimension-one Selmer group and rank one leave neither a divisible part nor a nontrivial finite 3-primary part of $\Sha$. Thus $\Sha(B/\mathbf Q)[3^\infty]=0$ under that additional actual-height hypothesis.

The complete height comparison used above is [the quarter-leading bound](R2119-the-quarter-leading-height-bound-for-a-specified-rank-zero-mordell-target.md), not merely a finite-place denominator estimate. It also makes $p$ the unique largest exceptional prime for sufficiently large $p$ here, since the parameter cancellation forces its own positive nontriple contact. Another exceptional prime $r$ satisfies $r\le(1/\sqrt2+o(1))p$ by that theorem. None of these statements bounds the remaining first layer uniformly in $\delta,m$ or handles all inputs with both specified targets of positive rank.

### Primary sources for the reused arithmetic theorems

- Henri Cohen and Fabien Pazuki, *Elementary 3-descent with a 3-isogeny*, arXiv:0903.4963, revised 2015, Definition 1.3 and §§1–2: [author paper](https://arxiv.org/pdf/0903.4963). The Selmer valuation argument is supplied above, including the split primes at 2 and 3.
- Arnold Scholz, *Über die Beziehung der Klassenzahlen quadratischer Körper zueinander*, J. Reine Angew. Math. **166** (1932), 201–203: [original article](https://doi.org/10.1515/crll.1932.166.201). Only the inequality $r_{\rm real}\le r_{\rm imaginary}$ for the specified mirror pair is used.
- Mark Watkins, *Rank distribution in a family of cubic twists*, 2004 preprint, published in *Ranks of Elliptic Curves and Random Matrix Theory* (2007), §1.1: [arXiv](https://arxiv.org/abs/math/0412427), [author text](https://magma.maths.usyd.edu.au/~watkins/papers/zk.pdf#page=2). The displayed formulas there give the conductor and global sign; the finite local factor at three must not be confused with a convention omitting the infinite sign.
- Tim Dokchitser and Vladimir Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Ann. Math. **172** (2010), Theorem 1.4: [journal article](https://annals.math.princeton.edu/2010/172-1/p11). The theorem concerns the $3^\infty$-Selmer corank, as used with the finite Cassels–Tate quotient above.
