# A fixed five-isogeny and the fourth-power bound for each original pole factor

Let $p>37$ be an original exceptional prime with signed Cartan field and two-division field $K=k=M=\mathbf Q(\sqrt{-3})$ on the negative-square family. Suppose $u=a^{2p},v=b^{2p}$ with distinct positive coprime $a,b$ prime to six. Let $S=u^2-v^2$. Suppose the point $P_-=(-S,2uS)$ has a rational half on $C:y^2=x^3-3S^2x+2(u^2+v^2)S^2$. The result for $P_+=(S,2vS)$ exchanges $a,b$. The conclusions apply to every index of the half.

The actual coprime factors $XY=b$ from the two-isogeny of the fixed point satisfy
$$
3^jX^{4p}-Y^{4p}=2z^2,\qquad j\in\{1,5\},\quad X,Y>1,\quad (z,6XY)=1.
$$
Write $\operatorname{sf}(n)$ for the product of primes of odd valuation. Then
$$
 \operatorname{sf}(X),\ \operatorname{sf}(Y)\gg_\epsilon p^{4-\epsilon},
 \qquad \operatorname{sf}(b)\gg_\epsilon p^{8-\epsilon}.                  \tag{1}
$$
Constants in (1) may be ineffective. For a half of index $N=3r$, let $b_0$ be the part of $b$ supported on primes where the order of the reduction of $G=(1,2)$ on $y^2=x^3+3x$ is prime to three, and $b_1=b/b_0$. Then $\operatorname{sf}(b_0)\gg_\epsilon p^{8-\epsilon}$, $\operatorname{sf}(b)\gg_\epsilon p^{16-\epsilon}$, and $\max(a,b)\gg_\epsilon p^{72-\epsilon}$. Each of these bounds is a necessary condition on the actual half. The following fixed residual congruence is valid for **every** $p>37$ in the statement.

## The reference curve and its actual twist

Set $E:y^2=x^3+4zx^2+2\cdot3^jX^{4p}x$ and let $E'$ be its quotient by $(0,0)$, with equation $y^2=x^3-8zx^2-8Y^{4p}x$. Set
$$
 E_*:y^2=x^3+4x^2+6x,\qquad e=(z/3)\in\{1,-1\}.
$$
Then $E[p]^{\rm ss}\simeq E_*^{(e)}[p]^{\rm ss}$ over $\mathbf Q$. In particular the reference in this congruence is determined by the original parameter.

Indeed the primitive Bennett–Skinner equation gives a weight-two newform of trivial character at exact level $768$ as in the [trace calculation](2026-12-08-the-two-squarefree-pole-factors-detected-by-traces-modulo-sixteen.md). At $5$, the two original terms $X^{4p},Y^{4p}$ both equal one and $3^j=3$ modulo five. Thus $z=\pm1$ modulo five and $E$ reduces to $E_*$ or its twist by $-1$, which is a local square. Direct counting gives $a_5(E)=-2$.

The complete level-$768$ calculation at $T_5$ was performed in the [fourth-power contact certificate, JavaScript section at commit 67cf74ea4cf85b607407c1bdfb48e9397399ffe8](2026-12-07-the-fourth-power-contact-at-either-end-of-the-square-c4-parameter.md). It computes the norm-five Brandt operator with discriminant three, divides out the two-adic old spaces via the characteristic-polynomial quotient $P_8P_6/P_7^2$, and removes the eight distinct rational systems. A fresh run of its integer JavaScript gave the coefficients $1,0,-40,0,592,0,-3840,0,9216$ at five and at seven. On the remaining degree-eight space the characteristic polynomial is $(T^2-8)^2(T^2-12)^2$. At $T=-2$ it has prime support only at two. Therefore no nonrational system occurs here, including at $p=41$. In order of the LMFDB class letters $a,\ldots,h$, the eight rational traces at five are $-2,0,0,2,-2,0,0,2$. The four classes $a,d,e,h$ contain, respectively, the following representatives of $j=64/9$:
$$
 [0,-1,0,1,3],\quad[0,-1,0,3,-27],\quad
 [0,1,0,1,-3],\quad[0,1,0,3,27].
$$
Translating the rational two-point to the origin gives $E_*^{(d)}$ for $d=-1,2,1,-2$ in that order. Only the two twists $d=\pm1$ have trace $-2$. At three the nodal reduction of $E$ is $y^2=x^2(x+4z)$, of splitting sign $(z/3)$, and $E_*$ is split. The discriminant valuations there are $2j$ and $2$, respectively, both prime to $p$. The one-dimensional inertia invariants, with Frobenius equal to the splitting sign times $3$ in the cyclotomic-line convention, distinguish the signs modulo $p$. Equivalently one can use the two Frobenius eigenvalues $\varepsilon,\varepsilon 3$ of the local semisimplification. This gives $d=e$. The same residual comparison holds for the two rational two-isogenous quotients. [Conductor 768 rational elliptic curves](https://www.lmfdb.org/EllipticCurve/Q/768/)

For any prime $q\mid b$, put $t_q=a_q(E_*)$. The original Tate sign gives $q\equiv(-3/q)\pmod p$, with $q\ge2p-1$. At $q$ the semisimplification on the Frey curve has traces $\pm(q+1)$ modulo $p$. Thus the **same** prime $p$ divides the gcd of $t_q$ for all $M$-inert poles and $t_q^2-4$ for all $M$-split poles, interpreted as one combined list. If $q\equiv5,17\bmod24$, then $q\ge p^2$. Indeed $q\equiv1\bmod4$ and it splits in one of $\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt6)$. Either $E_*$ or its rational two-isogenous quotient has full two-torsion modulo $q$, so $t_q\equiv 2\bmod4$. It is a nonzero even multiple of $p$ and Hasse gives the stated bound.

The rational cyclic five-kernel on $E_*$ is also explicit. Let $\tau=\zeta_{16}-\zeta_{16}^{-1}$ with $\tau^2=-2+\sqrt2$. The point $P=(\tau^2,2\tau)$ lies on $E_*$. Its doubling has coordinates $(-2-\sqrt2,-2(1+\sqrt2)\tau)$, giving $2P=-\sigma_3P$, where $\sigma_a(\zeta_{16})=\zeta_{16}^a$. As $\sigma_3^2P=-P$, this implies $4P=-P$. Also $\sigma_7P=P$. Thus if $c(q)$ takes the respective values $1,3,4,2$ modulo five on the residue pairs $\{1,7\},\{3,5\},\{9,15\},\{11,13\}$ modulo sixteen, then
$$
        t_q\equiv c(q)+q/c(q)\pmod5,\qquad q\nmid30 .
$$
For example an inert pole $q<p^2$ must have $q\equiv-c(q)^2\bmod5$. A split pole $q<(p-1)^2$ must satisfy $c(q)+q/c(q)=\pm2\bmod5$. These tests on the given divisor of $b$ use no search over possible exceptional primes.

## The two fourth-division comparisons

Put $J=\mathbf Q(\theta)$ with $\theta^2=-2$. The roots of the cubic of $E$ are $0,-2z\pm\theta Y^{2p}$. In the norm-Euclidean ring $\mathbf Z[\theta]$ put $\alpha=Y^{2p}+\theta z$. Its norm is $3^jX^{4p}$. Its conjugate is coprime to it: away from two a common prime must divide both $Y$ and $z$, and the norm is odd. At three, reduction at $\theta=-e$ reads $1-ez=0$. All other exponents are multiples of $4p$. Hence
$$
                    \alpha=(1+e\theta)^j\gamma^{4p}.
$$
For the unit sign here, a generator $\gamma=A+B\theta$ has odd norm and odd $A$. The real coefficient of $\gamma^4$ is $1\bmod8$ and its $\theta$ coefficient is zero modulo four; the same holds for $\gamma^{4p}$. The real coefficients of $(1\pm\theta)^j$ are one for $j=1,5$ (the fifth powers are $1\mp11\theta$). Therefore the positive sign is forced by $Y^{2p}=1\bmod8$.

The first nonzero root $\theta\alpha$ and its conjugate now have the squareclasses of the two corresponding nonzero roots of $E_*^{(e)}$, taken in opposite order if $e=-1$. Indeed $j-1$ is even and the corresponding reference root is $\theta(1+e\theta)=-2e+\theta$. Their ordered difference on the two curves has ratio $Y^{2p}$, a rational square.

For $E'$ take $J=\mathbf Q(\theta)$ with $\theta^2=6$, $\theta>0$, and $\beta=2z+3^{(j-1)/2}\theta X^{2p}$. Its norm is $-2Y^{4p}$. The only common prime with its conjugate is the unique one above two, with valuation one. In fact an odd common prime would divide $4z$ and $2\cdot3^{(j-1)/2}\theta X^{2p}$, excluded by the primitive equation, including at three. The class number of $\mathbf Q(\sqrt6)$ is one by the Minkowski bound $\sqrt{24}/2$ and the principal ideal of norm two generated by $2+\theta$. Its unit group is $\{\pm(5+2\theta)^k\}$: norm minus one is impossible modulo three, and $5+2\theta$ is the smallest unit exceeding one under the first embedding (check the coefficient of $\theta$ equal to one; larger positive coefficients start at two). Thus
$$
             \beta=(2+\theta)(5+2\theta)^k\gamma^{4p},\qquad
             (-1)^k=e .
$$
Here $\beta>0>\bar\beta$ since its norm is negative and $\beta-\bar\beta>0$. This fixes the unit sign. Modulo the prime over three the equality gives $z=(-1)^k$ in $\mathbf F_3$. As $(2+\theta)/(-2+\theta)=5+2\theta$, the squareclass of $\beta$ is that of $2e+\theta$. The two roots $2\beta,2\bar\beta$ therefore match those of $(E_*')^{(e)}$ in the same convention, and their ordered difference has ratio $3^{(j-1)/2}X^{2p}$, also a rational square.

In both cases label the roots so that zero is matched and so that the three ordered differences are in the same squareclasses. These identities give the **same fourth-division representation in corresponding bases on $G_J$**. To see the marked assertion, write the roots as $x_1,x_2,x_3$. A half of $(x_i,0)$ is obtained using square roots of $x_i-x_k$ for $k\ne i$; changing one radical sign translates that half by a two-point identified by its root label. This follows either from the chord group law or the usual halving formula with $x$-coordinate $x_i+\sqrt{x_i-x_j}\sqrt{x_i-x_k}$. Fix one $i=\sqrt{-1}$ for opposite ordered differences. The ratios of the three paired radicals may be taken from $J^\times$, so every element of $G_J$ changes the same signs for the two curves. Apply this to halves of the first two labelled two-points. These form bases modulo four and the sign actions just described identify their actual matrices, including the action on $i$. This avoids the ambiguity between conjugation and transposition that would remain if one used only the unordered fields or characteristic polynomials.

## A fixed correction character over the original quadratic field

Take $(A,A_0,J,J',Z)=(E,E_*^{(e)},\mathbf Q(\sqrt{-2}),\mathbf Q(\sqrt6),Y)$ or $(E',(E_*')^{(e)},\mathbf Q(\sqrt6),\mathbf Q(\sqrt{-2}),X)$. Let $s=\operatorname{sf}(Z)$. We recall the trace formula from the [modulo-sixteen calculation](2026-12-08-the-two-squarefree-pole-factors-detected-by-traces-modulo-sixteen.md). In a frame with $(0,0)$ as first two-point there is a fixed-list representation $U:G_{\mathbf Q}\longrightarrow{\rm GL}_2(\mathbf Z/8)$ unramified outside six, obtained from $\rho_{A,8}$ by the central correction $(1+4e_{12})^{e_s}$, where $e_s$ is the additive quadratic character of $\sqrt s$. For $h\in G_J$ write $\eta=e_{J'}$ in additive notation. Then
$$
 \operatorname{tr}\rho_{A,16}(h)=t(h)+8\eta(h)e_s(h),\quad
 t(h)=1+\chi_{16}(h)-4\det\big((U(h)-I)/2\big)\pmod {16}.          \tag{2}
$$
All possible bases and their comparison maps at this finite level add only finitely many choices. In particular the choices of square roots above do not create an unbounded family of reference representations.

Use the marked identification on $G_J$ to put
$$
 m=(U-I)/2\bmod2=(\rho_{A_0}-I)/2\bmod2,\qquad
 B=(U-\rho_{A_0,8})/4\bmod2 .
$$
Both are additive matrix functions on $G_J$ because both residual matrices are the identity there and the matrices agree modulo four. The determinants modulo eight coincide, so $B$ is traceless. Expanding the determinant of the two matrices $(U-I)/2$ and $(\rho_{A_0,8}-I)/2$ modulo four shows that
$$
             (t-\operatorname{tr}\rho_{A_0})/8
                      =\operatorname{tr}(\operatorname{adj}(m)B)=L
                   \quad\text{in }\mathbf F_2.                     \tag{3}
$$
The fixed function $L$ is a polynomial of degree at most two in additive characters.

For all sufficiently large $p$ one must have $L=0$ on $\ker\eta\subset G_J$. Indeed a failure for a fixed pair is seen at a fixed unramified rational prime splitting in both quadratic fields, by Chebotarev; a conjugate of the witnessing Frobenius has the same trace discrepancy. Once $p$ is sufficiently large that prime is good for $A$ (all bad primes outside six are at least $2p-1$) and residual equality plus Hasse gives equality of the integral traces. This contradicts (2)–(3). There are only finitely many fixed pairs.

On the elementary abelian image of the combined additive character map, take coordinates with first coordinate $\eta$. This is nonzero since $J'\ne J$. The reduced polynomial representing $L$ vanishes on $\eta=0$. Every monomial is consequently divisible by $\eta$, and $L=\eta(c+\beta_0)$ for a linear function $\beta_0$. Replacing a possible constant $c$ by $c\eta$ gives $L=\eta\beta$ with $\beta$ additive. Thus for one of finitely many fixed quadratic characters $\beta$ of $G_J$ unramified outside six,
$$
        \operatorname{tr}\rho_{A,16}-\operatorname{tr}\rho_{A_0,16}
                    =8\eta(e_s+\beta)\quad\text{on }G_J.           \tag{4}
$$
Here an additive character is allowed to be zero.

## A two-factor ideal sum over each field

We give the estimate because the real quadratic field and a possible bad prime of $A$ matter. If $s=1$ along an infinite sequence of original $p$, the fixed squarefree-parameter finiteness in the [trace calculation](2026-12-08-the-two-squarefree-pole-factors-detected-by-traces-modulo-sixteen.md) is contradicted. Therefore $s>1$ for all sufficiently large $p$, and $s\ge 2p-1$ by the original Tate congruence. In multiplicative notation put
$$
 \eta_J=(-1)^\eta,\qquad \lambda=(-1)^\beta(\chi_s\circ N_{J/\mathbf Q}).
$$
The conductor norms of $\lambda,\eta_J\lambda$ are $\asymp s^2$: outside six each prime of $J$ above $s$ has conductor exponent one. This uses the residue norm at an inert rational prime and the quadratic character on both factors at a split prime. The bounded factors and the real signs belong to a fixed finite list.

Remove Euler factors above $6ps$, denoting this by a star. Compare
$$
  L_+=\zeta_J^* L^*(\eta_J\lambda),\qquad
  L_-=L^*(\eta_J)L^*(\lambda).
$$
Their local power-sum traces differ precisely on $\eta_J=\lambda=-1$ at odd powers. Any prime ideal of this type has rational prime norm $q$ since $\eta_J$ comes from a rational quadratic field and is trivial on the square norm of an inert prime. In particular $q$ splits in $J$, is inert in $J'$, and is inert in $M$. Formula (4) at a prime of good reduction gives a nonzero integral trace difference that is $8\bmod16$ and divisible by $p$, so $q\ge4p^2$. If $q$ is bad, the only general rational condition needed is $q=-1\bmod p$.

For clarity the short-sum estimates used here are the fixed-lattice estimates of [the Eisenstein ideal-sum calculation, §§2–3](2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md), applied to squarefree quadratic characters of conductor norm $\asymp s^2$. For any fixed $\delta>0$, put $Y_0=s^{1/2+\delta}$. For either varying character all partial ideal sums up to $y\ge Y_0$ are $O_\delta(y s^{-c_\delta})$ for some $c_\delta>0$; the truncated value at one differs from its infinite series by $O_\delta(s^{-c'_\delta})$. Both estimates hold after deletion of the indicated Euler factors, with a possibly smaller exponent. Here are details of the geometry and uniformity:
 
* For $\mathbf Q(\sqrt{-2})$ the norm region is a fixed ellipse dilated by $\sqrt y$. For $\mathbf Q(\sqrt6)$ take generators in the two sign sectors up to overall sign, and a half-open fundamental interval for the ratio of the absolute real embeddings under multiplication by the totally positive unit $5+2\sqrt6$. Each norm region is then $\sqrt y$ times a bounded planar domain with piecewise Lipschitz boundary. In particular both embedding sizes are $O(\sqrt y)$. The signs of a fixed Hecke character are fixed on each sector. Congruence classes modulo a fixed multiple of six handle the finite fixed characters. Edges shared by sectors are assigned only once.
* Both fields have class number one. Balanced generators of fixed principal ideals act by linear maps of distortion bounded independently of the ideal (choose a unit translate in the real case). This includes the short shift multipliers of norm $O(U)$. Lattice point counts in the dilation have error $O(1+\sqrt y)$, and a translation by a lattice vector of length $w\le\sqrt y$ changes $O((1+w)\sqrt y+w^2)$ lattice points. These replace the disk bounds in the averaging argument. In the multiplicative energy comparison, whenever two products are congruent and their difference has norm smaller in absolute value than the norm of the modulus ideal, they are exactly equal. Divisor counts are ideal divisor counts; fixing the balanced representative of each generator adds at most a bounded number of unit choices in a product of two such regions. The other embedding or the absolute norm may be small; the bounds here only require upper bounds for both embedding sizes.
* The complete moment for the rational shifts is unchanged. At a singleton shift the quadratic character has a simple zero or pole, so Weil's bound applies. At every split prime there are two nontrivial residue characters and at an inert prime one character over the quadratic residue field. A bad rational prime therefore costs at most that rational prime beyond the generic square-root contribution, as in the squarefree divisor allocation of the cited calculation. With $Q=s^2,V=Q^{1/(2r)}$ and $U$ limited by both the boundary criterion and $yU<cQ$, its proof gives the saving at $y>Q^{1/4}s^\delta$ on these domains. At $y$ above a fixed large power of $s$ tile by congruence parallelograms of size $O(s)$: the full varying character sums vanish and the boundary error is $O(s\sqrt y+s^2)$ with bounded fixed factors. This supplies the summable tail at one. Deleting the primes above $p$ costs at most four divisor terms with squared norm up to $p^2$ in their shift (or delete each such Euler factor once). Large deletion divisors contribute $s^{o(1)} y/D$ per divisor to an ideal sum and small ones use the same saving, starting the undeleted estimate with a smaller $\delta$. At $6,s$ use the original zero extension and fixed residue classes. The same deletion argument for the fixed terms costs $s^{o(1)}$ from their squarefree ideal divisor counts.

Put $X_0=s^{1/2+3\delta}$. The fixed coefficients of $\zeta_J^*$ have sum $\rho y+O(s^{o(1)}(1+\sqrt y))$ for $y\ge1$, with $\rho\gg_\delta s^{-\delta}$ and in fact $\rho\gg_\epsilon s^{-\epsilon}$ for every $\epsilon>0$; the coefficients of $L^*(\eta_J)$ have just the error term. Use the hyperbola with the varying variable cut at $Y_0$. The small-variable fixed error is $O(s^{o(1)}(\sqrt{X_0Y_0}+Y_0))$. For the larger variable, fix the small complementary ideal and apply the varying short bound at the two endpoints. The total is $O(s^{-c}X_0\log(2X_0))$. On the positive side the main term is $\rho X_0 L^*(1,\eta_J\lambda)$ up to the truncated-tail error already bounded. The quadratic residue bound for this fixed base field gives $L^*(1,\eta_J\lambda)\gg_\epsilon s^{-\epsilon}$, ineffectively, by Brauer–Siegel on the quadratic extension of the fixed field (or Hecke–Siegel); the deleted factors lose $s^{o(1)}$. These extensions are normal over $\mathbf Q$: the product $\eta\beta$ in (3) and $\eta$ are invariant under rational conjugation on $G_J$. Thus $\beta^g-\beta$ vanishes on the coset $\eta=1$, which generates $G_J$, proving invariance. Consequently the main term exceeds $X_0s^{-\epsilon}$ for arbitrarily small fixed $\epsilon$ and sufficiently large $s$.

If $X_0<4p^2$ then the coefficient sums can differ only on ideals divisible by a prime above a bad rational prime $q\equiv-1\bmod p$. The two products have coefficients bounded by the ideal divisor function. The number of ideals in such a multiple of a fixed prime ideal is $O(X_0/q)$ uniformly, since the fixed-field ideal count is $O(y)$ for $y\ge1$. The rational primes in this progression, even counted among **all integers** in the progression, satisfy
$$
  \sum_{q\le X_0,\ q=-1\ (p)}q^{-1}\ll \frac{1+\log(2X_0)}p .
$$
The resulting difference is $O_\epsilon(X_0^{1+\epsilon}(1+\log(2X_0))/p)$. To prove (1), suppose $s\le p^{4-\epsilon_0}$ with $\epsilon_0>0$ fixed. Choose $\delta>0$ small enough that $X_0<4p^2$ with a fixed power margin. All the power-saving errors above, including the progression error, are then smaller than the main term, using Brauer–Siegel with a sufficiently small positive exponent. This is impossible for sufficiently large $p$. The finitely many smaller $p$ can be included in (1) by decreasing the constants. Multiplying the two disjoint squarefree factors proves the assertion for $b$.

Finally for $3\mid N$ the [tripling identities and the second-block estimate](2026-12-08-the-two-pole-products-in-the-tripling-at-an-original-half.md) give the genuine first-block scaled denominator $b_0^p$ at $r=N/3$. The [fixed-point factorization](2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) applies at that index: $r$ is odd, $3\nmid r$, and $r\notin\{\pm1,\pm2,\pm3\}$ as explained in the [preceding two-block theorem](2026-12-08-a-quadratic-hecke-character-for-each-of-the-two-pole-factors-of-an-original-half.md). Its two factors are both bigger than one, and each actual prime is still a pole of the original $b$ with the same Tate sign. The proof above needs only that signature equation and the original pole congruences. It therefore gives $\operatorname{sf}(b_0)\gg_\epsilon p^{8-\epsilon}$. Use $\operatorname{sf}(b_1)\gg_\epsilon p^{8-\epsilon}$ and $b_0\ll\max(a,b)^{1/9}\exp(O(1)/p)$ from tripling, allowing a smaller $\epsilon$ at intermediate steps, to obtain the stated exponents $16$ and $72$.

## The actual Frobenius, Tate period and symplectic sign at the two endpoints

The reference above supplies local information on both endpoints for every $p>37$. Let $B:y^2=x^3+8x^2-2x$ and put $s_q=a_q(B)$. At every $q\mid a$ one has
$$
                p\mid t_q^2-s_q^2,\qquad
                q<p^2\ \Longrightarrow\ t_q^2=s_q^2.               \tag{5}
$$
In particular, if $q<p^2$ and $s_q^2-4q$ is a nonsquare modulo five, a half of $P_-$ is impossible. This tests the other endpoint in the same fixed comparison. At every $M$-split $q\mid b$ the fixed $E_*[p]$ has scalar Frobenius if and only if two is a $p$th power in $\mathbf F_q^\times$. In that case $q\ge (2p-1)^2$. Even without that power condition, a prime $q\mid b$ congruent to $19\bmod24$ satisfies $q\ge(p-1)^2$. There is a further sign when the Frobenius is nonscalar.

To prove (5), put $x_0=X([N]G)$ on $y^2=x^3+3x$ in the unscaled coordinates. In the coprime chord parameters $c,d$ of the [opposite-endpoint calculation](2026-12-08-a-quartic-residue-at-the-other-endpoint-of-an-original-half-point.md), a prime $q\mid a$ has $d$ a unit, $(c/d)^2=3$ modulo $q$. Its abscissa is
$$
 x_0=\frac{(c^2+4cd+d^2)^2}
 {(c^2+2cd+3d^2)(c^2-2cd-5d^2)}
       \equiv-\frac4{c/d}\pmod q ,
$$
so $x_0^2=16/3$. The [fixed-point factorization, (3)–(4)](2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) on the model scaled by $(9,27)$ writes $9x_0=A^2/B_N^{*2}$, $C_0^2=A^4+243B_N^{*4}$, $z=A/3^\nu$, and $3^jX^{4p}=(C_0+A^2)/3^{2\nu}$. Hence with $t=C_0/A^2$ the coefficient ratio on the Frey equation is
$$
             t^2=1+3/x_0^2,\qquad a_2(E)^2/a_4(E)=8/(1+t).
$$
At $q\mid a$ this gives $t=\pm5/4$ and ratio $32/9$ or $-32$. These are the two ratios on the rational quotient $B':y^2=x^3-16x^2+72x$ and $B$, respectively. All relevant coefficients are units since $q\ge2p-1>73$. Matching $a_2$ by a quadratic twist matches $a_4$ as well. The curves $B,B'$ are two-isogenous, so the local curve has trace $\pm s_q$. After this twist and possible isogeny, its entire unramified $p$-torsion Frobenius is identified; squaring the traces gives (5)'s congruence.

For the stronger small-prime conclusion observe that $(3/q)=1$. The pairs of full-two-torsion fields of $E_*,E_*'$ and $B,B'$ are respectively $(\sqrt{-2},\sqrt6)$ and $(\sqrt2,\sqrt{-2})$, so existence of a split field in the pair is the same at this $q$. For curves related by a degree-two isogeny over an odd finite field, with rational two-kernel, their common group order is a multiple of four exactly when one curve has full rational two-torsion. Indeed if the source has just one nonzero two-point but its group order is divisible by four, a rational point of order four maps to a two-point outside the dual kernel (composing back gives its nonzero double). Thus $t_q,s_q$ have the same residue modulo four and are even. Both choices of the trace sign give this same residue. Their actual difference for the congruent sign is a multiple of $4p$. Hasse proves the equality if $q<p^2$. The five-isogeny on $E_*$ makes its discriminant $t_q^2-4q$ a square modulo five, including zero, proving the indicated exclusion.

For the split primes of $b$ it is important to keep the input $q\mid XY$. At $q\mid X$ reduction of the primitive equation gives $(-2/q)=1$, and at $q\mid Y$ it gives $(6/q)=1$. These characters agree when $q$ splits in $M$, so both are $+1$ in the split case. In particular these actual split poles have residues $1,19\bmod24$, the full two-torsion of $E_*$ is rational modulo $q$, and $q=1\bmod p$ by the original Tate congruence. At $19\bmod24$ the full two-torsion gives $t_q=0\bmod4$. The congruence $t_q=\pm2\bmod p$ cannot have the even representative $\pm2$. Thus $|t_q|\ge 2p-2$ and Hasse gives the bound at $19\bmod24$.

For the finer assertion use additive notation $[\,\cdot\,]$ in $\mathbf F_q^\times/\mathbf F_q^{\times p}$ and remove uniformizer powers divisible by $p$ before reduction. A Tate period $w$ satisfies $w=j^{-1}(1+O(j^{-1}))$; at this $q\ne p$ the principal units are $p$th powers. The original $j$-invariant is $-432(u^2-v^2)^2/(uv)^2$, hence its Tate period has class $-[432]$. On a split prime of the original Cartan field the decomposition group lies in the nonsplit Cartan. A repeated Frobenius eigenvalue in that Cartan is scalar. Since $q=1\bmod p$, the Tate representation on the original curve therefore has trivial projective Frobenius (and its inertia is projectively trivial). The unramified and possibly ramified quadratic twist to the Tate curve does not change that assertion. Consequently $[432]=4[2]+3[3]=0$.

The Frey discriminant is $-2^9 3^{2j}X^{8p}Y^{4p}$ and $c_4=16(16z^2-6\cdot3^jX^{4p})$. Reducing $\Delta/c_4^3$ after removing powers divisible by $p$ gives the following representatives of the Frey Tate class:
$$
 \begin{array}{c|c|c}
 &\text{representative}&\text{class as a multiple of }[2]\\\hline
 q\mid X & 3^{2j}2^{-12}& k_X=-(36+8j)/3\\
 q\mid Y & -2^{-6}3^{-j}& k_Y=(4j-18)/3 .
 \end{array}                                                       \tag{6}
$$
For example at $X=0\bmod q$ substitute $z^2=-Y^{4p}/2$ into $c_4^3$; at $Y=0\bmod q$ one has $c_4=32\cdot3^j X^{4p}$ modulo $q$. All the discarded endpoint factors are actual $p$th powers. The nonzero numerators in (6) for $j=1,5$ have no prime factor bigger than $19$. Thus in both columns the period class is zero exactly when $[2]=0$.

Here one uses the actual $p$-module congruence, rather than just equality at one good trace. The residual representation in the irreducible Bennett–Skinner lowering is irreducible, so its global semisimplification identifies the actual two-dimensional modules. One may also use the absence of a rational isogeny of prime degree $p>37$ on the non-CM curve $E_*$ (its $j=64/9$ is nonintegral). At a split pole of $b$ the twist to multiplicative reduction and the twist by $e$ both change Frobenius only by a scalar sign. For a Tate period of valuation divisible by $p$ and $q=1\bmod p$ the residual action is unramified, and its Frobenius is scalar precisely when the remaining unit is a $p$th power. This proves the equivalence on $E_*$. If scalar, twisting $E_*$ over $\mathbf F_q$ by the appropriate quadratic character makes its whole $p$-torsion rational. Its two-torsion remains rational since $(-2/q)=1$ as proved above. The group then contains the entire $(2p)$-torsion, so Hasse gives $(\sqrt q+1)^2\ge4p^2$.

When $[2]\ne0$, define a sign $\epsilon_q$ entirely from $E_*,q,p$. Twist its unramified residual module over $\mathbf Q_q$ by the unique unramified sign that makes the Frobenius eigenvalue one. Compare with the split Tate curve of period $2q^p$: both unramified Frobenii are nonidentity unipotents. Set $\epsilon_q$ equal to the Legendre symbol of the Weil-pairing multiplier of an intertwiner of these two residual modules. This is independent of the intertwiner because the centralizer of a single nontrivial Jordan block has square determinant. The direction of this comparison does not change the symbol.

At three the split signs on $E,E_*^{(e)}$ match. In Tate bases with the same Weil pairing, their tame inertia transvections have coefficients in ratio $2j/2=j$, since $v_3(\Delta_E)=2j$ and $v_3(\Delta_{E_*})=2$. These displayed models are minimal at three ($c_4$ is a unit). The determinant of every global comparison thus has squareclass $j$: an intertwiner between two upper unipotents with parameters $x,y\ne0$ has determinant in the squareclass of $x/y$. At $q$ choose the same primitive root in the two local Tate bases. The Frobenius parameter is the discrete logarithm of the residue class raised to $(q-1)/p$; (6) multiplies the parameter for $2q^p$ by $k_X$ or $k_Y$. Quadratic twisting uses isometries on the geometric modules and the normalized unipotent removes the scalar sign. Combining the local comparison with the determinant fixed at three yields
$$
\begin{array}{c|cc}
 & q\mid X & q\mid Y\\\hline
 j=1 & \epsilon_q=(-33/p)&\epsilon_q=(-42/p)\\
 j=5 & \epsilon_q=(-285/p)&\epsilon_q=(30/p).
\end{array}                                                       \tag{7}
$$
Thus at a fixed original endpoint, any two $M$-split primes with two a non-$p$th power and in the same order-parity block must give the same sign. The blocks can be computed without taking a half by comparing the reduction order of $(6,12)$ on $y^2=x^3-12x$ with that of $(1,2)$ on $y^2=x^3+3x$, as in (8) of the fixed-point factorization. One discrepant pair in a block excludes that half at arbitrary pole sizes.

Finally, the reference congruence would supply a curve $E^{(e)}$ congruent to the single fixed $E_*$ modulo $p$ but geometrically nonisogenous to it: a prime of the nonempty product $XY$ gives potentially multiplicative reduction for one and good reduction for the other. This implication uses the original half as a hypothesis. In particular it does not require a uniform Frey–Mazur statement as an input.

There is also a test on the same ordinary cubic field. Suppose $F_C=\mathbf Q\sqrt[3]{(u+v)/(u-v)}$ has degree three and $a$ has an $M$-split prime at which two is a non-$p$th power. If $p\nmid h(F_C)$, two is a $p$th power at every $M$-split prime $q\mid b$: a second witness at $b$ would give an ideal class of order $p$ by the two-endpoint virtual-unit calculation. Thus the scalar case of (6) applies to every such $q$, giving $q\ge(2p-1)^2$ for a half, with no bound on the remaining poles. [The two endpoint ideal classes in the actual pure cubic](../results/R2114-p-primary-ideal-classes-and-weighted-contact.md)

## The fifth-power condition on the factor $X$

In the notation above, a rational half with $3\mid N$ forces $X$ to have a prime whose exponent is not divisible by five. This conclusion uses the factor $X$ selected by the two-isogeny at the original endpoint.

To see the exact role of three, write the abscissa of $NG$ on the scaled equation $y^2=x^3+243x$ as $9x(NG)=A^2/(B_N^*)^2$ in lowest terms. The factorization uses $t=v_3(A)\in\{0,1\}$ and $j=5-4t$. On $y^2=x^3+3x$, $G$ has order three on the nonsingular part of the reduction at three. The point $3G$ has abscissa $121/9$ and formal depth one. For odd $N$ divisible by three, the formal logarithm gives $v_3(B_N)=v_3(N)$ in the unscaled denominator. The original half has $B_N^*=b^p$ prime to three, so $v_3(N)=1$, $t=0$ and $j=5$. For $3\nmid N$, reduction to $G$ or $-G$ gives unit abscissa, $t=1$ and $j=1$.

If $X=W^5$ and $3\mid N$, the original fixed-point equation then reads
$$
 (Y^p)^4+2z^2=(3W^{4p})^5 .
$$
This is a primitive nonzero integral solution, since $(z,6XY)=1$, $(X,Y)=1$ and $3\nmid Y$. The unique primitive nonzero solution at exponent five in absolute values has first entry $1$, whereas $Y>1$. The theorem therefore excludes the half. [Bennett, Ellenberg and Ng, Theorem 1, equation (2), author version p. 1](https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1)

For a test on the given curve, put $S=u^2-v^2$. If $3\nmid v_3(S)$, or $3\nmid v_p(S)$, or $v_p(S)<6$, the actual first-layer conditions force $3\mid N$ for every half. Indeed the complementary branch in the three-form parametrization gives $3\mid v_3(S)$, $3\mid v_p(S)$ and $v_p(S)\ge6$. Here the branch label in the three-form parametrization is separate from $j$ above. Consequently $b$ a fifth power excludes $P_-/2$ under any one of the three tests, since the coprime factors $X,Y$ are then fifth powers. Exchange $a,b$ for $P_+/2$. If both roots are fifth powers and one test holds, both halves are excluded at arbitrary endpoint size and support. At $v_2(S)\ge8$ their two distinct unramified classes give $4\mid h(F_C)$ when $F_C$ is the actual cubic field. If the comparison two-division fields match and $v_2(S)\ge9$, they give two independent elements of the two-Selmer group of the comparison curve. This application uses the nonzero product class of R2095. [Three-form parametrization and residual-prime branch](2026-12-08-the-three-quadratic-forms-at-an-original-half-point.md)


### An arbitrary fifth-power endpoint, including indices prime to three

For every $p>37$ under the hypotheses of this note, if $b$ is a fifth power then $P_-$ has no rational half. There is no condition on the valuations of $S$ or on the size of either endpoint. For $P_+$ exchange $a$ and $b$.

Indeed, in the presence of the half the coprime positive factors $XY=b$ must have $X=x^5$, $Y=y^5$, where $(x,y)=1$ and $x,y>1$. For $t=(y/x)^{4p}>0$ and $w=z/X^{2p}\ne0$ the equation reads
$$
 2w^2=3^j-t^5,\qquad (8w)^2=(-2t)^5+2^5 3^j.
$$
Mulholland's Theorem 5.1 and Table 5.1 give the complete lists of finite rational points on these two genus-two curves. For $j=1$ the list is $(-2,\pm8)$. For $j=5$ it is $(-2,\pm88),(-6,0)$. The two equations each force $t=1$ because $w\ne0$. This contradicts coprimality and $x,y>1$. As a result, if both $a,b$ are fifth powers the two halves are excluded without the three-adic or residual-prime tests in the preceding paragraph. Its ordinary class-group and matched two-Selmer consequences apply with their respective dyadic hypotheses.

The classification concerns rational points, including those with denominators. The excluded coefficient in Mulholland's theorem is $-2^3 3^9$. His positive $(5,5)$ row has Jacobian rank one and lists the Chabauty prime $11$. For positive $(5,1)$ the Jacobian has rank two; §5.5.4 attributes the elliptic-cover computations for this row to Nils Bruin (private communication [12]). The unconditional assertion used here is Mulholland's exact Theorem 5.1; the rank-two computation is not reproduced here. The preceding Bennett–Ellenberg–Ng argument also handles the $j=5$ case assuming only that $X$ is a fifth power. [J. T. Mulholland, *Elliptic curves with rational 2-torsion and related ternary Diophantine equations*, UBC doctoral thesis (2006), Theorem 5.1 and Table 5.1, printed pp. 177–178](https://www.sfu.ca/~jtmulhol/papers/Mulholland-phd-thesis.pdf#page=185) [Rank-two computation, §5.5.4, printed pp. 207–208](https://www.sfu.ca/~jtmulhol/papers/Mulholland-phd-thesis.pdf#page=215)


There is also a test confined to one of the three-primary order blocks. If $3\mid N$, put $r=N/3$ and let $b_0$ be the part of $b$ supported on primes where the reduction of $G$ has order prime to three. The tripling factorization gives $3\nmid r$, $B_r^*=b_0^p$, and its coprime factors $X_0Y_0=b_0$ are both greater than one and satisfy the same equation with $j=1$. Applying the row $A=96$ to this equation excludes $b_0$ a fifth power independently of the exponents in $b/b_0$. The restrictions on $r$ and nontriviality of its two factors are established in the index-three argument of this note.


### A square endpoint at a tripled index

When $3\mid N$, the weaker requirement that $b$ be a square already excludes the half for every $p>37$. Indeed $j=5$. Write $X=x^2,Y=y^2$, put $t=(y/x)^p>0$, and $w=z/X^{2p}\ne0$. Thus $2w^2=3^5-t^8$. The point
$$
              (X_c,Y_c)=(-2t^2,8tw)
$$
satisfies $Y_c^2=X_c^5-3888X_c$. Bruin proves that the only finite rational points on this curve are $(0,0)$ and $(-2,\pm88)$. Our point therefore has $t=1$, contradicting $(x,y)=1$ and $x,y>1$. This also applies whenever the original half-index tests force $3\mid N$. The corresponding $j=1$ curve has coefficient $-48$; the cited proposition is specifically for coefficient $-3888$. [N. Bruin, *The Diophantine equations $x^2\pm y^4=\pm z^6$ and $x^2+y^8=z^3$*, Compositio Mathematica 118 (1999), §5 p. 315 and Proposition 5 p. 319](https://doi.org/10.1023/A:1001529706709)
