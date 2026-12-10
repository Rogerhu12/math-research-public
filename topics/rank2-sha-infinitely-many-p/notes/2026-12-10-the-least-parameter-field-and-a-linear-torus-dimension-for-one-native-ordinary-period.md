# The least parameter field and a linear torus dimension for one native ordinary period

Write $K=\mathbf Q(\sqrt{-3})$, $p=\pi\bar\pi$, $G=E_1[\bar\pi]$, $A=(\mathcal O_K/\bar\pi)^\times/\mu_6$ and $m=(p-1)/6$. At every sufficiently large ordinary prime, consider the one number
$$
          L_p=\sum_{P\in G\setminus\{O\}}s(P)\log_p t(P),\qquad
          t(P)=B(P)^{p-1}/\bar\pi .                                   \tag{1}
$$
The factors are the actual logarithmic part of the $E_{225}$ tangent from [the complete native formula](2026-12-10-the-complete-native-logarithmic-tangent-at-an-ordinary-prime-from-one-opposite-isogeny.md). Use $\log_p p=0$ on multiplicative arguments. Coefficients of linear combinations in this note can be arbitrary elements of $\overline{\mathbf Q}$. They and the arguments can vary with $p$.

* The least field over $K$ of multiplicative arguments in a representation of (1) by logarithms of algebraic numbers is exactly $K(G)^{\mu_6}$. This stays true after allowing additive constants and arbitrary logarithmic coordinates of algebraic points on abelian varieties and their extensions by vector groups. The points on those groups may be defined over arbitrary number fields.
* There is an absolute $c>0$ such that every such representation requires at least $c p$ rationally independent multiplicative classes modulo $\mu_\infty p^{\mathbf Q}$. On a relative density-one set of split primes the bound is $(1-o(1))m$. The given expression uses at most $m-1$ multiplicative directions, by the zero mass of the original theta section.
* More generally, permit logarithmic coordinates of an algebraic point $v$ on any commutative algebraic group, in the domain of the $p$-adic logarithm. Let $J$ be the connected component of the Zariski closure of its cyclic group. The number of independent external multiplicative arguments plus $\operatorname{rank} X^*(J)$ is at least the same bound, where $X^*(J)$ is the group of geometric algebraic characters. Several groups and points are covered by their product. This counts torus directions for the single scalar (1), without adjoining its Galois translates to the desired outputs.

## Many rational character components of both physical factors

For $d\mid m$ denote by $e_d\in\mathbf Q[A]$ the idempotent projecting onto characters of exact order $d$, and put $V_d=e_d\mathbf Q[A]\simeq\mathbf Q(\zeta_d)$. Choose a generator $P_*$ of the additive ray and define rational linear maps
$$
       S([a])=s(aP_*)\in\overline{\mathbf Q},\qquad
       T([a])=[t(aP_*)]\in
       \big(\overline{\mathbf Q}^{\,\times}/(\mu_\infty p^{\mathbf Q})\big)
                                  \otimes_{\mathbf Z}\mathbf Q .
$$
Quotienting by the rational powers of $p$ leaves all rational relations on the $t(aP_*)$ unchanged because these numbers are units at the study place. The opposite ray is totally ramified at $\bar\pi$ with full unit action, also after compositum with the fixed old field, which is unramified there. The actual theta rigidifications belong to the respective division fields. The two kernels are consequently $A$-stable, acting on the codomains through the Galois action on the two ray orbits. See [the opposite-ray descent](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

There exists an absolute $\gamma>0$ such that both maps are injective on $V_{m/h}$ for every $h\mid m$, $h\le(\log p)^\gamma$. For $S$, apply the [primitive tame positive-sign average, (1)](2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) with $g=6h$. This is within its range for every such $h$. The [physical square and nonzero epsilon factor](2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) identify a nonzero $s$-Mellin coefficient of exact order $m/h$, with the same fixed old target. If $S$ vanished on this rational component all such coefficients would vanish; simplicity gives injectivity.

For $T$ we give the required uniformity in the [additive Fourier estimate for the Green gradient](2026-12-10-the-faithful-energy-of-the-actual-division-logarithms-at-every-large-ordinary-prime.md). Use its rotation-invariant $f=\log|\zeta(z)-\bar z/A_\Lambda|$, which satisfies $\log|t(P)|=(p-1)f(P)+\mathrm{constant}$ off the origin. The order-$d$ projector has diagonal $\rho_d=\varphi(d)/m$ in the nonzero rotation-orbit frequency basis. When $d=m/h$, its off-diagonal entries divided by $\rho_d$ are $\mu(o')/\varphi(o')$, where $o'$ is the order of the frequency ratio in the quotient of $A$ by its subgroup of size $h$. This follows by averaging the primitive characters of that quotient. For distinct rotation orbits with frequencies of size at most $R$, the full order is $\gg\log p/\log(2R)$ by the norm comparison in the Fourier estimate. Thus $o'\gg \log p/(h\log(2R))$.

Choose $R=(\log p)^{1/16}$. Let $C_1\ge1$ bound the growth of the fourth derivatives of the cutoff at distance $\eta$ by $O(\eta^{-C_1})$, as in the Fourier estimate. Set $a=1/(100(1+C_1))$, $\eta=(\log p)^{-a}$ and $\gamma=a/2$. The discrete norm error from cutting off and truncating is
$$
 O\big(\eta(1+|\log\eta|)+(\log p)^{3/2}/\sqrt p+
                          R^{-2}\eta^{-C_1}\big)=o(\sqrt{\rho_d})
$$
uniformly over the claimed range, since $\rho_d\gg 1/(h\log\log p)$. The continuous norm error also tends to zero. The relative off-diagonal error for the trigonometric polynomial is
$$
           O\!\left(R^2\sqrt{h\log(2R)/\log p}\right)=o(1).
$$
In particular $\|e_d f_p\|_2^2/\rho_d$ tends to the same strictly positive torus variance, uniformly in $h$. Hence $T$ is nonzero and therefore injective on each indicated simple summand.

## The dimension of the one tensor

In $\overline{\mathbf Q}\otimes_{\mathbf Q}(\overline{\mathbf Q}^{\,\times}/(\mu_\infty p^{\mathbf Q})\otimes_{\mathbf Z}\mathbf Q)$ form the tensor
$$
                           \tau=6\sum_{a\in A} S([a])\otimes T([a]).
$$
Its value under multiplication of the coefficients by $p$-adic logarithms is (1). The direct sum of the summands just proved injective remains injective under each map: the summands are nonisomorphic simple $\mathbf Q[A]$-modules, and the kernel is a submodule. In the standard rational orthonormal group basis the tensor $\sum_a[a]\otimes[a]$ represents the identity. The projections $e_d$ are self-adjoint since their character sets are invariant under inversion. Applying them splits this identity into mutually orthogonal summands, the $d$th of rank $\varphi(d)$. The images of distinct surviving summands are direct on each side. Equivalently choose a rational projection on the image of $T$ to discard the unwanted summands, followed by the analogous projection on the image of $S$. Thus the rational tensor rank of $\tau$ is at least
$$
                     D_p=\sum_{\substack{h\mid m\\h\le(\log p)^\gamma}}
                                                        \varphi(m/h). \tag{2}
$$
The actual expression also bounds it above by $m-1$: by zero mass $\sum_as(aP_*)=0$, so a common base argument can be divided out of every $t(aP_*)$.

Here are uniform and typical estimates for (2). For uniform $k$ modulo $m$, $D_p/m$ is the probability that $\gcd(k,m)\le Y=(\log p)^\gamma$. Choose $y=(\log p)^{c_1\gamma}$ for a sufficiently small absolute $c_1>0$. The probability of avoiding every prime $\ell\mid m$ with $\ell>y$ is $\gg_\gamma1$: Mertens' product between $y$ and $(\log p)^2$ has a positive lower bound depending on $\gamma$, while the reciprocal sum of prime divisors above $(\log p)^2$ is $O(1/\log p)$. Conditional on that avoidance the primary coordinates for $\ell\le y$ retain their original uniform distributions by CRT. The expected logarithm of their gcd contribution is at most $\sum_{\ell\le y}\log\ell/(\ell-1)\ll\log y$. Choose $c_1$ to make this less than $(\log Y)/2$; Markov's inequality gives $D_p\gg_\gamma m$. Since $\gamma$ is fixed, this is an absolute linear bound.

For the typical refinement, average $\sum_{\ell\mid m}\log\ell/(\ell-1)$ over split primes in $[X,2X]$. Its mean is bounded uniformly. Indeed $\ell\mid m$ implies $p\equiv1\bmod\ell$. Brun–Titchmarsh for $\ell\le\sqrt X$ bounds the mean by a constant times $\sum_{\ell}\log\ell/(\ell-1)^2<\infty$, using the prime number theorem modulo three for the size of the split family. The prime divisors $\ell>\sqrt X$ contribute $O(\log X/\sqrt X)$ per $p$. Consequently the mean of the proportion of $k$ with $\log\gcd(k,m)>\gamma\log\log p$ is $O_\gamma(1/\log\log X)$. A second application of Markov, with threshold $(\log\log X)^{-1/2}$, gives the density-one assertion.

## Passing to numerical periods

For algebraic multiplicative arguments the branch $\log_p p=0$ kills precisely $\mu_\infty p^{\mathbf Q}$: raise to a common power to make the valuation integral, remove that power of $p$, and raise the residue unit to a power in $1+\mathfrak m$; on algebraic principal units the logarithm kernel is torsion. For any finite rationally independent classes choose representatives of powers normalized to principal units without altering their rational directions. By the multiplicative $p$-adic analytic subgroup theorem their logarithms are linearly independent over $\overline{\mathbf Q}$. Thus equality of algebraic linear forms in these logarithms is exactly equality of rational tensors with algebraic coefficients. In particular (2) bounds the number of independent arguments in an expression for the *number* $L_p$.

For clarity, allow an arbitrary commutative algebraic group and point $v$ as in the statement, including a factor $\mathbf G_a$ at $1$ for additive constants. Take a basis of the multiplicative input classes from both sides of a proposed equality and let $g$ be the point in the resulting split torus $T_0$ with those independent coordinates, normalizing as above. Subtract the proposed external multiplicative terms from the left. The resulting toric vector of coefficients is the linear form $\lambda$ on $\operatorname{Lie}T_0$. The equality of numerical periods is a hyperplane equation $\lambda(\log g)=\ell(\log v)$ with algebraic coefficients. Raise both points to the same power if needed to ensure their joint cyclic closure is connected. Its projections onto $T_0$ and $J$ are surjective. The [$p$-adic analytic subgroup theorem, Fuchs and Pham, Theorem 1.1](https://hrcak.srce.hr/en/file/250856) puts the Lie algebra of this smallest algebraic subgroup inside the same hyperplane. A zero joint logarithm gives only zero multiplicative directions.

Let $T_1$ be the identity component of the kernel of projection of the joint closure onto $J$, regarded as a subtorus of $T_0$. Then $\lambda$ vanishes on $\operatorname{Lie}T_1$. The joint closure is a subdirect product, so $T_0/T_1$ up to finite isogeny is a torus quotient of $J$. Explicitly, after further dividing by the whole finite component of the kernel, projecting the joint group to that quotient of $T_0$ factors through $J$ and is surjective. Thus $\lambda$ belongs to the $\overline{\mathbf Q}$-span of at most $\operatorname{rank}X^*(J)$ rational character forms. Adding back the external multiplicative terms proves the dimension bound. Any connected subgroup of an extension of an abelian variety by a vector group has no nontrivial algebraic characters: its connected linear part is unipotent and its proper quotient has no characters. Such elliptic or second-kind logarithmic coordinates make no contribution to the required torus dimension. This assertion concerns algebraic linear combinations of Lie logarithms of algebraic points. Products of periods, arbitrary iterated integrals and arbitrary transcendental coefficients are outside it.

Finally, with only abelian and vector-group contributions allowed in addition to multiplicative logarithms, the same argument gives exact equality of the multiplicative tensor $\tau$ with a tensor supported on the classes of the proposed arguments. Write $F$ for $K$ adjoined all those algebraic arguments. For $\sigma\in\operatorname{Gal}(\overline{\mathbf Q}/F)$, act on the multiplicative factor of this tensor while keeping its coefficient factor fixed. This is a well-defined rational linear operation and fixes the proposed tensor, regardless of the field of its coefficients. On the opposite ray module it acts by the residue class $b_\sigma\in A$ on the right factor $T([a])$. Since $T$ is injective on the faithful summand and $s$ has a nonzero faithful-character coefficient, invariance of $\tau$ implies $\chi(b_\sigma)=1$ for a faithful $\chi$. Hence $b_\sigma=1$. This proves $K(G)^{\mu_6}\subset F$. Conversely all arguments $t(P)$ lie in precisely this allowed field collectively, by Galois covariance and six-fold invariance. It gives a representation by (1), proving minimality.

If the native tangent vanishes, its entire Hurwitz correction equals $L_p/(p-1)$. In that event this **same single correction** must carry the field and dimension just established. A representation of it by single logarithms whose available torus dimension is $o(p)$ along an infinite set of ordinary primes would prove nonvanishing of the original tangent there. An expression of this kind for the convergent correction is still needed.
