# A four-cycle test and an absolute 37 criterion in every noncubic class

Fix a positive cube-free integer $a>1$, put $b=\sqrt[3]a>0,\ F=\mathbf Q(b)$, and allow either class $J=(bt)^3$ or $J=(b^2t)^3,\ t\in\mathbf Q^\times$. Let

$$
 V=\{q\ge5:v_q(J-1728)>0\text{ is odd}\}.

$$
The primes dividing $a$ do not belong to $V$: at them $v_q(J)$ is nonzero modulo three. For $q\in V$ mark the unique degree-one prime $\mathfrak p_q$ where $s=\sqrt[3]J$ reduces to 12.

**The field-dependent test.** One can choose a prime $r=r(F)\equiv23\bmod24$, unramified in $F$ and not dividing $a$, as follows. Suppose that all marked prime ideals are principal with positive generators $\pi_q$, that every $q\in V$ is a nonzero quadratic residue at $r$, and that

$$
               \prod_{q\in V}(\pi_q/\mathfrak r)=-1,\qquad
               \mathfrak r=\text{the unique degree-one prime above }r.            \tag{1}

$$
The sign in (1) is independent of the positive generators. Every non-CM $E/\mathbf Q$ realizing these data has surjective mod-$p$ representation for every $p>\max(37,2\sqrt r)$. If all $q\in V$ are $2\bmod3$, (1) is a condition on the support alone. Apart from finitely many such supports, the assertion on the entire support holds for every $p>37$.

**An absolute criterion at the same prime.** One can choose a single $j_0\in\mathbf F_r$, depending only on $r$, such that every non-CM $J$ on a tested support with $J\equiv j_0\bmod r$ has surjective image for **every** $p>37$. Within **every realized global block squareclass** above any tested marked support, in its original cubic class, there are infinitely many $J$ with this prescribed residue and identical support and markings. For every odd $n\ge1$ there are supports of $n$ arbitrarily large primes $q\equiv11\bmod12$ for which **both** cubic classes have infinitely many such $J$. The constructed curves have full projective three-division group $S_4$.

**One small prime for varying $a$.** Fix instead any prime $r_0\equiv23\bmod24$ with $2\sqrt{r_0}\le37$, for example $r_0=23$. Simultaneously for every noncubic $a$ with $r_0\nmid a$, the conics specified below give full families of rational $J$ with the same absolute conclusion, including both inverse cubic classes, arbitrary odd $n$, and arbitrarily large shifted primes. For these specified conics every non-CM original point works.  This uniform small-prime construction specifies a global squareclass on the conic; the first assertion applies to every possible class above the marked support.

## Killing the finite ambiguity at a degree-one prime

Use the three-division resolvent of [the two four-cycle tests](R2119-two-four-cycle-tests-for-moving-odd-valuations-of-the-original-j-minus-1728.md). For either choice $b_*=b,b^2$, $s=t b_*$, and a signed squarefree representative $d$ of $J-1728$, the actual block squareclass for the real partition is

$$
                w=d(s-12),\qquad Nw=d^3(J-1728)\in\mathbf Q^{\times2}.

$$
For completeness the squared pair-sums of the original three-division quartic of a short equation have the three values $(c_4-12\delta)/36$ with $\delta^3=\Delta$. The real value has class $w$ since $s=c_4/\sqrt[3]\Delta$ and $[\sqrt[3]\Delta]=[\Delta]=[d]$. Over the normal closure $F\mathbf Q(\zeta_3)$ of the partition field, adjoining the three square roots recovers all four lines by taking sums and differences.

For $q\nmid6a$, the algebra $\mathcal O_F\otimes\mathbf Z_q$ is étale with generator $b_*$. If $v_q(t)<0$, $v(s-12)=v_q(t)$ and $v_q(d)\equiv3v_q(t)\bmod2$. If $v_q(t)>0$, $w$ is a unit. For $t$ a unit, separability of $X^3-J$ shows that positive $v_q(J-1728)$ occurs in the factor $s\equiv12$ alone, of degree one. Its valuation in $s-12$ is $v_q(J-1728)$ by the norm. Thus $w$ has even valuations at $q$ unless $q\in V$, when the odd valuations are exactly at all factors except $\mathfrak p_q$. For $q\ge5$ dividing $a$, the prime is totally ramified, since $v_q(a)=1$ or 2. The sole residue degree is one, so the square norm of $w$ forces even valuation there.

Let $H$ be the group of classes in $F^\times/F^{\times2}$ of square rational norm having even valuations away from primes over 2 and 3. Its finiteness follows from the $S$-unit theorem and finiteness of the $S$-ideal class group. Every such class is positive at the unique real place because the complex factors in the norm have positive product. Under the principality hypothesis the preceding computation gives

$$
                  [w]=[\beta\prod_{q\in V}q/\pi_q],\qquad \beta\in H,              \tag{2}

$$
since $N(q/\pi_q)=q^2$. Positive units also belong to $H$.

Form the Galois closure of the compositum of $F(\sqrt\beta:\beta\in H)$, taken in the real embedding with positive radicands, and $\mathbf Q(\zeta_{24})$. Select, by Chebotarev, an unramified rational prime $r$ with Frobenius conjugate to complex conjugation, avoiding all prime divisors of $6a$ and the finitely many representative numerators and denominators for $H$. Choose a prime upstairs realizing that element for the indicated embedding. Complex conjugation fixes $F$ and each indicated real square root and inverts the cyclotomic factor. Hence $r\equiv23\bmod24$; it factors $(1,2)$ in $F$, and every $\beta$ has positive quadratic symbol at its unique degree-one factor. This makes (1) independent of the positive generators and (2) a nonsquare at that factor.

Now the action of Frobenius on the three partitions is a transposition. The fixed partition has its two blocks exchanged by the sign just obtained. The original four-line field is unramified because the conjugate block squareclasses have even valuations and the partition field is unramified at $r$. The permutation on the four lines is a four-cycle, so it has nonzero trace modulo three. On the original curve the potential Tate alternative would have trace $\pm(1+r)=0\bmod3$. At potentially good reduction projective unramifiedness at three implies finite scalar inertia, by torsion-freeness of the level-three principal congruence kernel. A local quadratic twist has good reduction at this odd place and a nonzero integer trace of absolute value at most $2\sqrt r$.

If an exceptional $p>37$ exists, its rotation field is imaginary and is ramified only at primes in $\{2,3\}\cup V$ by [R1](R1-exact-remaining-image.md), [R5](R5-quadratic-self-twist-and-inertness.md) and [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Since 2, 3 and all $q\in V$ are squares at $r$, while $-1$ is not, $r$ is inert. For $p\ne r$ the trace of the good twist is therefore zero modulo $p$. For $p=r$, good ordinary reduction has split inertia of projective order $p-1>2$, impossible, and supersingular reduction gives the same trace divisibility. This proves the bound. For each of the finitely many remaining $37<p\le2\sqrt r$, Faltings on $X_{\rm ns}^+(p)$ gives only finitely many rational $J$ and therefore finitely many support exceptions. This does not require finding those points.

## A trace-one residue on every realized conic of the test

By [Waterhouse, Theorem 4.1(1)](https://www.numdam.org/item/ASENS_1969_4_2_4_521_0.pdf), there exists an ordinary elliptic curve over $\mathbf F_r$ of trace one. Its $j$-invariant $j_0$ is different from $0,1728$: at $r\equiv11\bmod12$ these two invariants are supersingular. Alternatively all their models there have trace zero, as follows by summing the quadratic character in the equations $y^2=x^3+B$ (cubing is bijective) and $y^2=x^3+Ax$ (pair $x,-x$). At every rational lift $J\equiv j_0\bmod r$, both $J$ and $J-1728$ are units. A good model is the short equation with coefficients $-3c,-2c$, $c=J/(J-1728)$, whose discriminant is a unit. Elliptic curves with the same nonspecial $j$ over $\mathbf F_r$ differ by at most a quadratic twist, hence the good model has trace $\pm1$. Its $r$-adic reduction is ordinary. On a tested support the original rotation field is inert at $r$, so the trace $\pm1$ excludes each $p\ne r$; if $p=r>37$, ordinary split inertia already excludes it. Projective Frobenius at other characteristics is unchanged by twisting.

We prove that every realized conic above the marked support actually has infinitely many points in this residue disk. Fix $b_*=b$ or $b^2$ and let $\ell_*$ denote the coefficient of $b^2$ or $b$, respectively, in $1,b,b^2$; its kernel is spanned by $1,b_*$. For a representative $W$ of an attained block squareclass, consider

$$
                        C_{*,W}:\ell_*(Wx^2)=0\quad\text{in }\mathbf P(F).

$$
Here $\ell_*(y)=\mathrm{Tr}(k_*y)$ with $k_*=1/(3b^2)$ or $1/(3b)$, so the conic is smooth. A realizing $J$ supplies a rational point by the identity $Wx^2=d(tb_*-12)$ for some $x\in F^\times$. Conversely, writing $Wx^2=u+vb_*$ and $t=-12v/u$ gives $Wx^2=(-u/12)(tb_*-12)$. Since $NW$ is square, norms show that $[-u/12]=[J-1728]$ for $J=(tb_*)^3\ne1728$. Thus the true block class is $W$ and the valuations previously determined recover exactly the same support and its degree-one markings. The map to $t$ is finite and nonconstant: over $\overline{\mathbf Q}$ it is the restriction to the inverse image of a line of coordinatewise squaring on $\mathbf P^2$ followed by diagonal multiplication by $W$.

At $r$, $W$ has even valuations at the two étale factors of $F\otimes\mathbf Q_r$. The signs of its unit parts at those two factors agree: the finite-field norm from the degree-two residue field takes squares to squares and nonsquares to nonsquares, while $NW$ is square. By the test the two signs are both negative. To obtain a local point above $j_0$, choose any $t_r\in\mathbf Z_r^\times$ such that $J_r=(b_*t_r)^3\equiv j_0\bmod r$, using the bijectivity of cubing on $\mathbf F_r^\times$. Put $w_r=(J_r-1728)(b_*t_r-12)$ in the full étale algebra. This is a unit at both factors, with norm $(J_r-1728)^4$. The trace $\pm1$ on a good elliptic lift implies the real-partition factor of $w_r$, namely its degree-one factor at $r$, is nonsquare. Indeed the determinant modulo three is $-1$, and a projective involution has trace zero. On the partitions Frobenius is a transposition, so a nonzero mod-three trace makes it a four-cycle on the lines, exchanging the two blocks of the fixed partition. The pair-sum resolvent identifies its block class with $w_r$ at that factor. The norm again forces the degree-two sign to be negative. Hensel's lemma for unit squareclasses over these odd local fields gives $w_r/W=x_r^2$ in $F\otimes\mathbf Q_r$. This is the required local point of $C_{*,W}$ above $J_r$. Weak approximation on the rational conic now gives infinitely many distinct rational $J\equiv j_0\bmod r$ after removal of the finite degenerate and CM values. This proves attainability for each realized $W$.

## Realizing all conditions on the same original curves

Start with $W=1$. For each new degree-one prime $(\pi)$ of $F$, with positive generator and $q=N\pi$, impose the following residues on $\pi$ by the narrow ray class theorem.

* At all factors over $6a$ prescribe $-1$ modulo a sufficiently high rational power of $6a$, and at all factors over every previously chosen $q'$ prescribe $1$ modulo the rational prime.
* At the probe $r$, prescribe a nonsquare at the degree-one factor and an element of nonsquare norm at the degree-two factor.

The CRT gives a positive element with these residues by adding a positive integer multiple of the modulus. Its narrow ray class has positive density among prime ideals. Degree-one prime ideals exhaust these ideals up to density zero, so arbitrarily large such $q$ exist. The residue norm gives $q\equiv11\bmod12$, $q$ square at $r$, and $q/\pi$ a local square at all factors over $6a$ and the old $q'$'s. It is positive at the real place. Replace $W$ by $Wq/\pi$; after any odd number $n$ of steps (1) holds. Each $q$ has only one degree-one factor, so the markings agree for both cubic classes.

The conic $C_{*,W}:\ell_*(Wx^2)=0$ has rational points at every step. Indeed $\ell_*(y)=\mathrm{Tr}(k_*y)$ with $k_*=1/(3b^2)$ or $1/(3b)$, respectively. These are units outside $6a$, where the power-basis order is étale. At $6a$, infinity and all previous $q'$, the new conic has the same local class as the preceding one by the square condition. Outside these places and the new $q$, its integral trace form is unimodular and the nonzero smooth point of a ternary quadratic form over the odd finite field lifts. Thus the only remaining possible local obstruction is $q$, which is also soluble by Hilbert reciprocity applied to the quaternion algebra of the conic. Hasse–Minkowski gives a rational point. This proves the induction from $x=1$ at $W=1$. See [Milne, Class Field Theory, Chapters V and VIII](https://www.jmilne.org/math/CourseNotes/CFTc.pdf).

On each rational conic just obtained, take the trace-one residue disk at $r$ by the preceding section. Its infinitely many non-CM $J$ have the desired exact support and markings by the same norm and valuation identities. Finally $W$ has odd valuation at the degree-two factor at every new $q$. The partition field $F\mathbf Q(\zeta_3)$ is unramified there, so $W$ remains nonsquare in it. The kernel of the projective four-line action on partitions is a nontrivial subgroup of the Klein four group stable under the full $S_3$ action on its three nonidentity elements. It is the whole Klein four group. Hence the constructed original curves have projective group $S_4$.

For the small fixed $r_0$ assertion, take $r=r_0$ in this construction for each $a$ prime to it; no additional residue condition on the original point is needed. On every point of the constructed $C_{*,W}$ the norm identity specifies $[w]=[W]$ itself. At $r_0$, each $q$ is a square and the product of the $\pi$-signs is negative, so the block test succeeds regardless of the other elements of $H$. The same support computation and quadratic rotation argument show that every original $p>37$ is excluded. No uniform choice of $r$ killing all of $H$ across all $F$ is claimed.

The unrestricted problem also includes conics whose actual block class is square at these tests, nonprincipal marked prime ideals, the rational-cube branch and arbitrary varying fields.

The weak-approximation step produces new points in a specified residue disk. It does not transport surjectivity back to an original point outside that disk. The first criterion, in contrast, applies to every original point whose actual marked support satisfies (1), with its stated field-dependent cutoff. The finite-window claim uses only finitely many rational points for each fixed $p$; for example the congruence index $p(p-1)/2$ and [Abramovich's gonality bound](https://arxiv.org/pdf/alg-geom/9609012) give gonality greater than two for $p>37$, so [Faltings's theorem](https://doi.org/10.1007/BF01388432) applies. It supplies no effective list of those exceptional supports.
