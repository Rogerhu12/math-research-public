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
