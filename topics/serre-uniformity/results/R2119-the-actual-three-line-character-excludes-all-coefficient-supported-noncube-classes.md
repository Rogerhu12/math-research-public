# The actual three-line character excludes all noncube classes supported on the coefficient primes on the Eisenstein comparison

**Proved.** Take a non-CM rational $E$ on the actual simultaneous Eisenstein comparison. Thus $k=\mathbf Q(\sqrt{-3})$ is the sign field of its full $S_3$ action on two-torsion and the rotation field of the attained primes in the comparison. A common rational Mordell companion $A_c$ supplies $E[2P]\simeq A_c[2P]$ at a product of attained powers with $p\mid P\Rightarrow p>37,\ p=2\bmod3$. Write

$$
        J=1728(1-y^2)=1728-3(M/N)^2,\quad y=M/(24N),\quad
        W=(1+y)/(1-y),\quad (M,N)=1,\quad N>0 .

$$
The [signed denominator](R2119-the-denominator-determines-the-oriented-square-class-on-a-wild-eisenstein-comparison.md) and the [dyadic three-line theorem](R2119-a-dyadic-three-isogeny-fixes-the-numerator-disk-and-the-signed-side-of-the-original-eisenstein-comparison.md) give $v_2J\ge13,\ (6P,N)=1$. These results concern the actual $J$; no independent parametrized companion is substituted here.

**The coefficient prime.** For every actual $p>37$ on this comparison,

$$
                         J\notin p\mathbf Q^{\times3}\ \cup\
                                     p^2\mathbf Q^{\times3}.                  \tag{1}

$$
This covers also $p=-1\bmod9$, arbitrarily deep genuine poles and an isolated coefficient prime at depth one. More generally a nontrivial cube class of the original invariant must have a prime outside the whole common product, as proved in (5) below. Every noncube $J$ whose rational cube class is supported entirely on $2,3$ is likewise excluded on this branch.

**The general character.** Suppose $J\notin\mathbf Q^{\times3}$. Put $t=\sqrt[3]{1-y^2}$ real, $F=\mathbf Q(t)=\mathbf Q(\sqrt[3]J)$. Then $F(\sqrt{1-t})/F$ is the nontrivial block character $\chi$ of the four actual three-lines. At every prime over $2$ and every prime over a pole or a positive-valuation prime of $J$ away from $2,3$ it splits. At the real place it splits. Its remaining local behavior is as follows.

* If $v_3 y\le0$, the character is everywhere unramified and split at every prime over three. In particular the ordinary class group of $F$ modulo the classes of all primes just proved split admits this nontrivial quadratic quotient. For any such common product $P$,

$$
          P^2\le \frac{128}{9\pi}\sqrt{|\operatorname{disc}F|}.              \tag{2}

$$
One can use the product of **all individually matched powers** when $W$ is a noncube at three or $3\nmid v_2W$, by the [wild-three](R2119-one-normalized-eisenstein-companion-for-all-matched-levels-at-a-wild-three.md) and dyadic uniqueness theorems.

* If $v_3 y>0$, write $F\otimes\mathbf Q_3=\mathbf Q_3\times\mathbf Q_3(\sqrt{-3})$, with primes $\mathfrak t_1,\mathfrak t_2$ in this order. The exact conductor is $\mathfrak t_1\mathfrak t_2$. Every global unit has the same residue at the two primes (both residue fields are $\mathbf F_3$). If $b>1$ is any positive cube-free integer defining $F$ by $\theta=\sqrt[3]b$, one necessarily has $b=\epsilon\bmod9,\ \epsilon=\pm1$. For every $A=4\bmod9,\ A\in\mathbf Z$,

$$
       P^2 \le {16\over27}\left| b^2+(1-3A)\epsilon b+A^3\right|.           \tag{3}

$$
Here the same $P$ may again be the full matched product whenever the cited uniqueness applies.

## The real partition of the four three-lines

The [dyadic three-line proof](R2119-a-dyadic-three-isogeny-fixes-the-numerator-disk-and-the-signed-side-of-the-original-eisenstein-comparison.md), using the rational three-point flex normal form and $J-1728=-1728y^2$, identifies the four actual lines in $E[3]$, equivariantly over $\mathbf Q$, with the four roots of

$$
                  f(U)=U^4-6U^2-8yU-3 .

$$
Indeed $z=-3U^2$ is the $X_0(3)$ parameter and $U$'s sign is uniquely determined by the given rational $y$. The sign determines $U$ over the field of definition of $z$ since $8yU=U^4-6U^2-3$. Distinctness follows from $J\ne0,1728$.

For a pair partition $\{\{u_1,u_2\},\{u_3,u_4\}\}$ write $R=u_1u_2+u_3u_4$. The three possible values satisfy

$$
                    (R+2)^3=64(y^2-1),\qquad (u_1+u_2)^2=R+6 .

$$
The first equation follows from the cubic resolvent of the displayed quartic by expansion, the second from its quadratic coefficient and the vanishing sum of its roots. At the real $R=-2-4t$ the two block sums are therefore $\pm 2\sqrt{1-t}$. The projective three-line group is full $S_4$: [R2040 §1](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) derives $S_4$ or $D_8$ on a true original input, using Lemos's small-level theorems, and the latter has a rational pair partition, impossible here by the irreducible cubic resolvent. The stabilizer of our partition interchanges its two blocks. This proves nontriviality and identifies the actual character, not just some quadratic extension of this field.

## All local conductors and the split primes

The norm of $1-t$ is $y^2$, and its unique real value is positive. In every completion at two, with the valuation of $2$ normalized to one, $v(t)=(v_2J-6)/3>2$. Hensel gives that $1-t$ is square. For any odd $q$ at which $v_q y<0$, one has $v(t)<0$ and $1-t=(-t)(1-1/t)$. Both factors are local squares, since the second is a principal unit and $-t=(y^2-1)/t^2=(y/t)^2(1-y^{-2})$. When $v_q(1-y^2)>0$, $t$ has positive valuation and $1-t$ is a square. This proves every claimed splitting at a pole or at a positive $J$-valuation away from $2,3$. It also proves splitting at three when $v_3y=-1$ or $0$; in the latter case a three-adic unit has square one modulo three. The condition $(N,3)=1$ ensures $v_3y\ge-1$.

At other $q\ge5$, $t$ is integral and a unit. A prime where $1-t$ vanishes lies over a divisor of $y$. There $X^3-(1-y^2)$ is étale, and $X=1$ is a simple root modulo $q$. There is exactly one such prime, of degree one. Its valuation of $1-t$ equals $2v_qy$ by the norm, so it is even. Everywhere else the valuation is zero. A quadratic extension given by this square class is unramified at all these odd primes.

When $v_3y=d>0$, $1-y^2=1\bmod9$ is a local cube. Its rational local cube root $t_0$ is $1\bmod3$ and satisfies $v_3(1-t_0)=2d-1$ since $1+t_0+t_0^2$ has valuation one. In the quadratic slot $t=\zeta_3 t_0$ or its conjugate. The valuation of $1-\zeta_3t_0$, normalized by $v(3)=2$, is one, since $1-\zeta_3$ has valuation one and $1-t_0$ has valuation at least two in that normalization. Thus both primes are tamely ramified with exponent one. For any unit $\alpha$ at both primes, the product of the two local characters on $\alpha$ equals the product of the two residue signs in $\mathbf F_3^\times$, by the odd-residue quadratic Hilbert-symbol formula. Principal reciprocity, all other finite primes unramified and the real place split, gives the unit assertion.

## A negative ideal tests the whole actual common product

Let $\mathfrak q\mid q$ be any unramified prime on which $\chi$ is negative. We use such ideals away from three; in the first case three is split, and in the second the ideals we construct are prime to three. The preceding splitting implies $q\ge5,\ v_qJ=0$. Use the common rational twist from the dyadic theorem, with target coefficient $W^{4s}$ for one $s=\pm1$. The target is good at $q$, since $v_qW=0$. The source is also good, including if $q$ is a prospective coefficient prime: relative discriminant $D_*^2$ has valuation divisible by four as the square class of $D_*$ is $\delta N$ and $q\nmid N$; thus $4\mid v_q\Delta_{E'}$. Since $v_qJ=0$, also $3\mid v_q\Delta_{E'}$. The potentially good $q\ge5$ source has good reduction if this valuation is $0\bmod12$; directly, from $c_4^3=J\Delta$ and $c_6^2=(J-1728)\Delta$ a short integral equation scales down to discriminant valuation zero.

The projective three-line field is now unramified at $q$. If $g$ is Frobenius compatible with $\mathfrak q$, its power $g^{f(\mathfrak q/q)}$ exchanges the two blocks, so $g$ fixes no line. No eigenvalue of $g$ on $E'[3]$ can be one. The prime $q$ cannot divide $P$: good reduction at an attained coefficient is supersingular (ordinary inertia would have projective ratio of order $q-1$, impossible in the nonsplit normalizer). Its trace would then be zero, whereas $q=2\bmod3$ would make the polynomial $X^2+q$ split with distinct roots modulo three.

The target has the rational three-torsion point $(0,W^{2s})$. Hence the two genuine integer Frobenius traces differ modulo three since both determinants are $q$, while the $P$-marking gives congruence modulo $P$. Hasse gives

$$
                               P\le4\sqrt q.                                 \tag{4}

$$
This works for every residue degree. In the everywhere unramified case choose a negative ordinary ideal class and represent it by an integral ideal of norm at most $(4/\pi)(3!/3^3)\sqrt{|\operatorname{disc}F|}$ by Minkowski. Some prime factor is negative, proving (2).

In the ramified case $b=\epsilon\bmod9$, since $b$ is a rational local cube at three. This follows from the linear completion of $F$, irrespective of the chosen one of its two complementary pure cubic classes. Put

$$
 \lambda={\theta^2+\epsilon\theta+1\over3}
         ={b-\epsilon\over3(\theta-\epsilon)},\qquad
 \alpha=\lambda+{A-1\over3}.

$$
Away from three $\lambda$ is integral. At the linear prime write $\theta=\epsilon+3v$; then $\lambda=1+3\epsilon v+3v^2=1\bmod3$. At the quadratic prime $v(\theta-\epsilon)=1$ with $v(3)=2$, as for $\zeta_3t_0$ above. Thus the quotient expression gives $v(\lambda)=2v_3(b-\epsilon)-3\ge1$. Consequently $\alpha$ is an algebraic integer and is a unit at both three-adic primes with opposite residues $-1,+1$. Reciprocity makes the ideal $(\alpha)$ negative for the unramified-prime part of $\chi$. It has at least one negative prime factor, over a rational $q\le|N\alpha|$; this cannot be any of the already split primes. From $\theta^3=b$,

$$
                       N\alpha={A^3+(1-3A)\epsilon b+b^2\over27}.

$$
Combining with (4) proves (3) for every $A$; these norms are nonzero since $\alpha$ is a three-adic unit.

## Excluding the original coefficient and the small cube classes

If $J\in p\mathbf Q^{\times3}\cup p^2\mathbf Q^{\times3}$, use $F=\mathbf Q(\sqrt[3]p)$ and the attained coefficient $p$. In the unramified case $|\operatorname{disc}F|\le27p^2$ by the power basis, so (2) gives $p\le128\sqrt3/(3\pi)<24$. In the ramified case $p=2\bmod3$ forces $\epsilon=-1,\ p=-1\bmod9$. Set $A=4$ in (3) to get $27p^2\le16(p^2+11p+64)$. The reverse strict inequality holds for every $p>37$. This proves (1), including either defining cube class and either three-adic conductor.

If $J$'s nontrivial cube class is supported on $2,3$, the four possible fields are represented by $b=2,3,6,12$. Each has class number one by the [four-field ideal certificates](R2119-one-four-cycle-test-for-each-nontrivial-rational-cubic-class-supported-on-two-and-three.md). None has a linear completion at three: its defining cubic for $3,6,12$ is Eisenstein there, and $X^3-2$ becomes Eisenstein on translation by $-1$. The ramified case of our character is therefore impossible, and the unramified case contradicts class number one.

## All nontrivial cube classes supported on the common product

Write the positive cube-free representative of the class of $J$ as $uv^2$ with $u,v$ relatively prime squarefree positive integers. Put $S=uv>1$. The sign does not matter because $-1$ is a cube. We now show
$$
                           S\nmid \operatorname{rad}(P).                  \tag{5}
$$
In fact for $v_3y\le0$ the integral independent elements $1,\theta,\theta'$ with
$$
           \theta=\sqrt[3]{uv^2},\qquad\theta'=\theta^2/v=\sqrt[3]{u^2v}
$$
have discriminant $-27S^2$, by the determinant change from the power basis. Thus (2) gives $P^2\le128\sqrt3\,S/(3\pi)<24S$.

In the remaining case $v_3y>0$, set $b=uv^2$ and choose $\eta=\pm1$ congruent to $v\bmod3$ (three is prime to $b$). Replace $\lambda$ in the proof of (3) by
$$
             \lambda'=(1+\epsilon\theta+\eta\theta')/3
                      =\lambda+((\eta-v)/3)\theta' .
$$
This is integral. Since $\theta'$ has the same residue at both primes over three, the new two residues still differ. There is a residue class of rational integers $z\bmod3$ such that $\lambda'+z$ has both residues nonzero and opposite. Pick $z$ in this class with $|\lambda'+z|\le3/2$ at the real embedding.

Each complex conjugate differs from that real number by at most $(\theta+\theta')/\sqrt3$. Also $\theta+\theta'\le S^{2/3}+S^{1/3}$ since $u^{1/3}+v^{1/3}\le1+(uv)^{1/3}$. The negative principal ideal argument applies without change to $\lambda'+z$. It gives
$$
            P^2\le24\left(\tfrac32+
                       (S^{2/3}+S^{1/3})/\sqrt3\right)^2.              \tag{6}
$$
If $S\mid\operatorname{rad}(P)$ and $S$ is prime, (1) already excludes the input. Otherwise $S>1000$, since all primes of $P$ exceed 37. Now the parenthesis is less than $S^{2/3}$, as seen by dividing by $S^{2/3}$ and using $S^{1/3}>10$. Thus the right side is less than $S^2\le P^2$, a contradiction. This proves (5) in both cases. Where the common companion is supplied by the uniqueness results above, (5) tests the union of the matched primes at once.

[R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) already gives an effective product bound with a logarithmic factor for the entire Eisenstein rotation field. [R2112 §6](R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md) gives the ordinary-class constant in (2) for one coefficient on a specific negative-square family. Here the dyadic disk supplies the local square for the full simultaneous branch, the two possible three-adic behaviors are computed, and a principal ideal with prescribed three-adic residues handles the ramified case of (1). The actual simultaneous $2,P$ markings remain hypotheses for every exclusion asserted here.
