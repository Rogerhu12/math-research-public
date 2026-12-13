# R3303 — The exact distribution of the missing digits of one original graph point at a fixed split prime through the entire wild tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-distribution-of-the-missing-digits-of-one-original-graph-point-at-a-fixed-split-prime-through-the-entire-wild-tower.md)。以下保留全部证明正文。

# The exact distribution of the missing digits of one original graph point at a fixed split prime through the entire wild tower

Fix a sufficiently large strong-ray study prime $p=\pi\bar\pi$ and the original $A:y^2=x^3+225$. At each $b\ge1$ use the point $X_b$ of the [split Frobenius calculation](../notes/2026-12-13-one-unstabilized-point-on-the-original-curve-reads-every-strict-heegner-digit-at-a-full-order-split-frobenius.md). It is the fixed old toric image on $A$ of one graph vertex, before any tame projection or parent subtraction. We now keep the **same** split auxiliary prime through all levels. For relative density one in the open set below its point has order $p^{\max(0,b-C_{\mathfrak q})}$ at every $b$, with a finite integer $C_{\mathfrak q}$ independent of $b$. We compute the joint distribution of this integer and the $p$-adic Frobenius coordinates of $\mathfrak q$.

Use degree-one primes $\mathfrak q=(\lambda)$ of $K=\mathbf Q(\sqrt{-3})$, with $\lambda\equiv1\bmod M$ on the fixed old ray. Put $x=\lambda$, $y=\bar\lambda$ in the connected embedding. Require
$$
 \omega(y)=1,\qquad \omega(x)\text{ generates }\mu_{p-1},\qquad
 a=\frac{\log\langle x/y\rangle}{\log\gamma}\in\mathbf Z_p^\times,
 \qquad \gamma=1+p .                                                     \tag{1}
$$
These are congruences at fixed level $p^2$. The orientation above a split rational prime is unique on (1). Set
$$
       w=\frac{\log\langle x\rangle}{\log\langle x/y\rangle},
                  \qquad \xi=\gamma^w,\qquad D_b=(p-1)p^{b-1}.
$$
For the [integral Heegner orbit ideal](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md) $W=hJ\subset\Lambda=\mathbf Z_p[[s-1]]$, write
$$
     \delta(\xi)=v_p(W|_{s=\xi})
         =v_p(h|_{s=\xi})+\ell_{\mathbf Z_p}\bigl(\Lambda/(J,s-\xi)\bigr).
                                                                            \tag{2}
$$
An ideal's valuation is that of its generator after evaluation into $\mathbf Z_p$. Use $\infty$ if the ideal evaluates to zero.

There is an integer $C_{\mathfrak q}\in\mathbf Z_{\ge0}\cup\{\infty\}$ determined by the reductions such that
$$
   \operatorname{ord}\!\left(\operatorname{red}_{\mathfrak q}X_b
               \bmod\pi^b A(\mathbf F_{q^{D_b}})\right)
             =p^{\max(0,b-C_{\mathfrak q})}\qquad(b\ge1).                 \tag{3}
$$
Conditionally on the abelian Frobenius coordinates, for finite $\delta(\xi)$ the excess $C_{\mathfrak q}-\delta(\xi)$ has the law
$$
       \Pr(C_{\mathfrak q}-\delta(\xi)\ge k)=p^{-k}\qquad(k\ge0).         \tag{4}
$$
This is a Chebotarev distribution statement, made at finite precision by integration over abelian congruence classes. Equivalently, $w$ is Haar-uniform on $\mathbf Z_p$ and the joint distribution of $(w,C_{\mathfrak q})$ is that of $(w,\delta(\gamma^w)+L)$, where $L$ is independent and $\Pr(L=k)=(1-p^{-1})p^{-k}$. In particular $C_{\mathfrak q}<\infty$ with relative natural density one, whether or not the original usual primary at $p$ is finite.

## The moving specialization and the single point

For $t\in1+p\mathbf Z_p$ let $\kappa_t$ take the wild generator $s$ to $t$, and put $T_t=T_\Phi\otimes\kappa_t^{-1}$. Specialize the original integral norm-compatible system $z$ to $Z_t\in H^1(K,T_t)$. At $t=\xi$ the scalar on $T_\Phi$ at $\mathfrak q$ is $x/\omega(x/y)=\langle x\rangle=\xi^a$, hence Frobenius on $T_\xi$ is exactly one. The unramified localization of $Z_\xi$ at $\mathfrak q$ is consequently a scalar in a rank-one $\mathbf Z_p$-module. Let $C_{\mathfrak q}$ be its valuation. This definition is independent of bases; the Iwasawa-unit change to the direct point system multiplies the scalar by a unit.

For each $b$ write $n_b=p^{b-1}$. Modulo $p^b$ one has $\xi^{n_b}=1$, so finite Shapiro gives the specialization as wild corestriction of the original level-$b$ Kummer class with the coefficients identified over the wild layer. The wild residue degree at $\mathfrak q$ is $n_b$ and corestriction on unramified $H^1$ for $T_\xi/p^b$ is the identity on its Frobenius coinvariants. Restriction to the further tame extension multiplies this class by $p-1$, a unit. There the twisted line identifies with the $\pi$-Kummer line of the direct point. This gives the right side of (3) for the stabilized tame projection. The argument is the same finite corestriction as at the original character, with $s=\xi$ and with Frobenius on the coefficient now trivial at **every** precision.

There is one change in removing the projections. Put $v=v_p(x^{p-1}-1)\ge1$; it is finite since a generator of a prime ideal cannot be a root of unity. The $\pi$-primary group over $\mathbf F_{q^{D_b}}$ is cyclic of order $p^{v+b-1}$, so its quotient by $\pi^b$ has order $p^b$. Frobenius generates the full label group and its tame factor acts on that quotient by $\omega(x)=\omega(x/y)$. The normalized tame projector consequently preserves the point in the quotient. From $b-1$ to $b$ the cyclic primary group includes with index $p$, so the induced map from its quotient by $\pi^{b-1}$ to the new quotient by $\pi^b$ is injective and preserves orders. At level zero the $\pi$ component over $\mathbf F_q$ is zero since $\omega(x)\ne1$. The parent in the stabilized point thus has strictly smaller order whenever the stabilized reading is nonzero, and is zero when both successive readings vanish, by induction. This proves (3) for $X_b$.

## The content of the original class at every weight

The [coefficient-of-identity evaluation of the original orbit](../notes/2026-12-13-the-original-strict-heegner-class-has-exact-content-equal-to-the-usual-half-length-plus-the-rational-localization-index.md) works at any $t\in1+p\mathbf Z_p$. In fact for every $m$, $t^{p^{m-1}}\equiv1\bmod p^m$. Restricting the specialization back to level $m$ gives the Kummer class of $\sum_{j=0}^{p^{m-1}-1}t^{-j}s^jz_m$. This restriction is injective, since $T_t/p$ has a nontrivial residual tame character on the absolute group of the wild layer. Testing the point by all integral linear functionals on the level-$m$ point lattice is exact modulo $p^m$. Their values on this sum are precisely the evaluations modulo $p^m$ at $s=t$ of $W$: the coefficient of $s^j$ of the orbit functional is its value on $s^{-j}z_m$. The full image of $W$ in the finite group ring is the orbit evaluation ideal. This proves for all $m$
$$
     Z_t\in p^m H^1(K,T_t)\quad\Longleftrightarrow\quad
                         W|_{s=t}\subset p^m\mathbf Z_p.
$$
Here reduction from compact cohomology modulo $p^m$ is injective on its quotient by $p^m$. Therefore (2) is the exact global content of $Z_t$. As $J$ has finite colength and $h\ne0$, only finitely many $t$ in this disk have infinite content, by preparation. The function $\min(m,\delta(t))$ depends only on $t\bmod p^m$.

## Density in the abelian Frobenius fibers

One can work entirely at finite precision. Fix $m$ and a sufficiently fine abelian congruence class in (1) to fix $t=\xi\bmod p^m$. The coefficient $T_t/p^m$, specialized class modulo $p^m$ and its evaluation at Frobenius depend only on this residue of $t$. On the abelian class Frobenius acts as one on the coefficient. If $\delta(t)=d<m$, write $Z_t=p^d Z_t^0$ with $Z_t^0$ primitive in compact cohomology; the compact group is $p$-torsion-free since the residual invariants vanish. The reduction of $Z_t^0$ is a nonzero mod-$p$ class. It stays nonzero on the closed absolute commutator of $G_K$: the coefficient has trivial action there and nontrivial residual character on the abelian quotient, whose first cohomology vanishes by the scalar action of a central element. The restriction of $Z_t^0$ to the commutator is a homomorphism to $\mathbf Z_p$ surjective modulo $p$, hence surjective by compactness.

Right multiplication by this commutator on any lift of the abelian Frobenius class therefore distributes the localized value of $Z_t$ uniformly in $p^d\mathbf Z_p/p^m$. Indeed representative cocycles of the primitive integral class have values in $\mathbf Z_p$, so no additive translation outside $p^d$ occurs for the original class when the coefficient action is one modulo $p^m$. The order of the localized value is conjugacy-invariant. Finite Chebotarev now proves (4) up to the precision $m$. If $\delta(t)\ge m$ all localized values vanish at that precision. Taking all $m$ gives the displayed law, with no conditional density assertion on an individual infinite ray class.

Finally, ray reciprocity and the Chinese remainder theorem make $\log\langle x\rangle/\log\gamma$ and $\log\langle y\rangle/\log\gamma$ independent Haar coordinates before requiring that their difference $a$ be a unit. The linear change to the first coordinate and $a$ has unit determinant. Conditional on $a$, dividing the first coordinate by $a$ preserves Haar measure, proving the assertion about $w$. The finite zero set of $h$ has measure zero. The densities of the decreasing finite-precision events $C_{\mathfrak q}\ge m$ tend to zero by the joint law and bounded convergence. This also proves the density-one assertion for actual primes. The original specialization $s=\gamma$ is a single weight. Density one in (1) alone does not decide whether it is a zero of $h$.
