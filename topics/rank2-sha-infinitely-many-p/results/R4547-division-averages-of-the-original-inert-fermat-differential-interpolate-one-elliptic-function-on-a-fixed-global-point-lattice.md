# R4547 — Division averages of the original inert Fermat differential interpolate one elliptic function on a fixed global point lattice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-division-averages-of-the-original-inert-fermat-differential-interpolate-one-elliptic-function-on-a-fixed-global-point-lattice.md)。以下保留全部证明正文。

# Division averages of the original inert Fermat differential interpolate one elliptic function on a fixed global point lattice

Let $q=19$ or $37$ and $p$ be a sufficiently large prime inert in $K=\mathbf Q(\sqrt{-3})$. Use the [proper modular trace](../notes/2026-12-14-a-single-fixed-proper-modular-parametrization-traces-the-true-inert-fermat-differential-to-its-original-rubin-derivative.md) and the [fixed second-kind differential](../notes/2026-12-14-half-loss-for-a-fixed-second-kind-fermat-primitive-and-rational-residue-approximants-to-the-entire-original-inert-derivative.md) on $E=X_0(27):y^2=x^3-432$. The cusp $\infty$ is $O$; $\omega=dx/(2y)$, $\xi=x\omega$. On the modular ordinary part of $E$, form the differential and function
$$
 \beta=\sum_{d=1,q,q^2} e_d(\pi_d)_*
           \left(\frac{\mathcal H_{q,p}}{p\delta}\frac{dQ}{Q}\right),
 \qquad f=\beta/\omega,\qquad (e_1,e_q,e_{q^2})=(q,-a_q(f_0),1).
$$
All three degeneracies are finite tame maps from the fixed modular curve in the trace formula. They take the ordinary and supersingular parts to the respective parts. Trace preserves regular differentials at the cusps, including the ramified ones, and gives an overconvergent differential on the ordinary part. Its supersingular annular residues are zero, by trace of residues. The class on the proper elliptic curve is
$$
 [\beta]=\lambda[\omega],\qquad
 \lambda=-\frac{288\deg\Phi}{qc_M}\frac{\log_p\gamma}{p^2\delta^2}B'_q(0).
                                                                        \tag{1}
$$
Indeed the sum of the three proper pushforwards on $H^1$ agrees with the trace of their sum in the elliptic curve group law, by duality to the corresponding formula for pullbacks. It is important to trace the actual differential by the three modular maps before evaluating $f$.

Let $S\subset E[p+1]$ consist of the unique prime-to-$p$ torsion lifts of the supersingular *moduli points* of $X_0(27)$ in the special fibre. They are rational over $\mathbf F_{p^2}$: supersingular elliptic curves have a model there with scalar $p^2$-Frobenius and every cyclic subgroup of order $27$ is stable. On the target elliptic curve $E$ itself, $a_p(E)=0$ gives $\operatorname{Frob}_p^2=[-p]$ and $E(\mathbf F_{p^2})=\widetilde E[p+1]$. Prime-to-$p$ torsion reduction is bijective on these labels. In particular $O\notin S$, and $|S|\ll p$ by the supersingular mass bound and bounded level.

For every integral point $P$ whose reduction belongs to $E(\mathbf F_{p^2})$ outside the supersingular moduli points, denote its torsion lift by $P^*$. The point $P$ itself need not be torsion. There exist constants $c_s$, one for each $s\in S$, independent of $P$, with
$$
 \boxed{\quad
 \lim_{j\to\infty}\frac1{p^{2j}}\sum_{R\in E[p^j]} f(P+R)
      =\lambda+\sum_{s\in S}c_s\,x(s-P^*).\quad}                      \tag{2}
$$
All terms on the left are values of the original differential at ordinary points, as $E[p^j]$ reduces to $O$. At each fixed $p,P$ the error has valuation at least $j-O_{p,q,P}(1)$. One has $\sum_s c_s=0$. The right side is a rational function of the elliptic point $P^*$ over the local coefficient field, with at most double poles at the displayed points. Its constant coefficient in the displayed basis is exactly the original scalar (1).

## One multiplication function and its residual differential

Put $m=(-p)^j$. The classes $[m]^*[\xi]=m[\xi]$ imply the existence over $\mathbf Q$ of a rational function $D_m$, unique modulo constants, satisfying
$$
                          dD_m=\xi-\frac1m[m]^*\xi .
$$
This is exactness of a zero-class differential of the second kind on a smooth proper curve in characteristic zero, equivalently the multiplication formula for the Weierstrass zeta function. At $R\in E[m]$ use the translated parameter $u$ for which $\omega=(1+O(u^6))\,du$. A local primitive of $\xi$ at $O$ has principal part $-u^{-1}$; the derivative of $[m]$ at every point is $m$. Thus the only poles of $D_m$ are simple poles among the $m$-division points. For a regular differential $h\omega$ there the sum of the residues of its product with $D_m$ is
$$
                -h(O)+m^{-2}\sum_{R\in E[m]}h(R).                      \tag{3}
$$

Apply this to $\beta_P=\tau_P^*\beta$, with $\tau_P(V)=V+P$. Its omitted discs have centres $s-P^*$ in the reduction sense, none reducing to $O$. Translation identifies their boundary annuli with those of $\beta$. It acts trivially on proper $H^1$ and $\beta_P$ has zero residues on every end. Consequently its proper pairing with $\xi$, with the residue orientation of the fixed-primitive formula, is $-\lambda$. The cusp term is $-f(P)$. At each omitted end choose any local primitive $I_s^P$ of $\xi$. Subtract $D_m$ there. The residue theorem on the ordinary wide open, using (3) on the entire division fibre, gives
$$
 -\lambda=-m^{-2}\sum_{R\in E[m]}f(P+R)
       +\sum_{s\in S}\operatorname{Res}_{s-P^*}
                              ((I_s^P-D_m)\,\beta_P).                 \tag{4}
$$
The last residues mean boundary residues; the centres only specify the ends. In particular this identity does not require the meromorphic continuation of $\beta$ through a supersingular disc.

The derivative left in each local primitive in (4) is exactly $x([m]V)\omega$. Write $V=s-P^*+W$ in its formal disc. Since $[-p]$ fixes $s-P^*$, one has $[m]V=s-P^*+[m]W$. On any fixed closed subdisc of radius strictly less than one, $[m]W$ has norm $O(p^{-j})$ in the real-valued $p$-adic norm. Indeed $[-p](u)\equiv u^{p^2}\bmod p$, in the displayed parameter defined over $\mathbf F_p$, and $[-p](0)=0$. If $v(u)\ge b>0$, one iteration has valuation at least $\min(1+b,p^2b)$. After a number of iterations depending only on the initial radius the bound improves by one on every iteration. The expansion of $x(s-P^*+W)$ at the nonzero reduced point is integral. Hence the differential $x([m]V)\omega-x(s-P^*)\omega$ is $O(p^{-j})$ on that same closed disc.

For each end choose two fixed radii $r'<r<1$ inside the actual annulus of definition of $\beta_P$. A primitive with specified zero constant of the last error has norm $O(p^{-j})$ on the disc of radius $r'$: the loss on integrating is bounded by a constant depending on the two radii since $\sup_{n\ge1}|1/n|_p(r'/r)^n<\infty$. Consequently pairing with $\beta_P$ on that boundary preserves the valuation bound $j-O(1)$. Additive constants in the primitives pair with zero. If $\ell$ is the formal logarithm of $\omega$ with zero constant, define
$$
                  c_s=\operatorname{Res}_s(\ell(V-s)\,\beta(V)).
$$
After translating back by $P$, the centred logarithm differs from this one only by the constant $\ell(P^*-P)$. Passing to the limit in (4) gives (2). Applying the same residue pairing with the holomorphic test differential $\omega$ gives $\sum c_s=0$ since $[\beta]=\lambda[\omega]$. This proof uses a fixed annulus for the given genuine overconvergent differential at each $p$.

## Recovering the constant without loss of local precision

For $s\in S$ the functions $x(s-P^*)$ in the variable $P^*$ are integral away from their distinct double poles at $s$. Their leading pole coefficients in integral translated parameters are units. Over the residue field each of these functions thus has a pole missed by every other one. They and $1$ are linearly independent after reduction. Any nonzero combination on the elliptic curve has at most $2|S|$ zeros, counted with multiplicities. Therefore for **any** $2|S|+1$ distinct ordinary labels in $E(\mathbf F_{p^2})$, the evaluation matrix of the displayed functions and the constant column has full column rank modulo $p$. It has a left inverse over the unramified integers. The same conclusion holds for the actual lifted matrix, by its unit minor. A row of this left inverse gives weights of sum one, integral at $p$, that kill every pole column and give exactly $\lambda$ when applied to the limits (2). In particular finite division averages on such a set measure $\lambda$ with error of valuation at least $j-O(1)$, with the constant depending on the chosen data. This interpolation loses no further $p$-adic digit. The weights can depend on $p$ and the labels. Their integrality here refers to the study place.

There is a second way to cancel the pole columns using two entire division fibres. With $\zeta$ a primitive cubic root in $K$, put $a=1+(p+1)\zeta$, $v=a/\bar a$. Both $a$ and $v-1$ are $p$-units. The $a$-division points have ordinary modular reduction: otherwise a nonzero member of $\widetilde E[p+1]$ would be killed by $a$, which acts identically there. In (2) for the translate by a member $U\in E[a]$, its reduction need not be $\mathbf F_{p^2}$-rational. For this reason it is preferable to use the multiplication functions directly. Choose $D_{a,m}$ with $dD_{a,m}=\xi-[am]^*\xi/(\bar a m)$. The class of $\xi$ is the anti-CM class: $[\zeta]^*\xi=\bar\zeta\xi$, so the indicated difference is exact. Its residue formula (3) has the average over $E[am]$ divided by $Na\,m^2$. In the linear combination of $D_m,D_{a,m}$ with weights $v/(v-1),-1/(v-1)$, the residual differential at every end is
$$
                  \frac{v}{v-1}\{x([m]V)-x([am]V)\}\omega .
$$
Here $[a]$ fixes the centre $s-P^*$ exactly. The same two-radius proof makes all residual pairings tend to zero at speed $p^{-j}$. This proves directly, with no interpolation, that
$$
 \lambda=\lim_{j\to\infty}\left\{
 \frac{v}{v-1}\frac{\sum_{R\in E[p^j]} f(P+R)}{p^{2j}}
 -\frac{1}{v-1}\frac{\sum_{R\in E[ap^j]} f(P+R)}{Na\,p^{2j}}\right\}.   \tag{5}
$$
For every $P$ as in (2) all points evaluated in (5) lie in the ordinary locus: a collision on reduction would put a member of $E[a]$ in $E[p+1]$, hence that member would be zero and $P$ would already reduce to the supersingular locus. No division by a potentially vanishing regulator is involved.

## Uniform precision, including the first division layer

For $P$ defined over an unramified extension at the study place the error in (2), with $m=(-p)^j$, has valuation at least $j-1$, uniformly in the indicated data outside the fixed exceptional primes. The same estimate holds directly in (5). We prove it at the moving end and keep the normalizing factor $1/m$.

Write $T=s-P^*$ and use $u$ centered at $T$. The coefficient of $u^{-n-1}du$ in the actual $\beta_P$ satisfies
$$
             v_p\bigl([u^{-n-1}du]\beta_P\bigr)
                        \ge\lfloor\log_p n\rfloor-1\qquad (n\ge1).      \tag{6}
$$
Indeed use the finite harmonic approximants of the fixed-primitive formula. The first is integral, and the $l$th increment (the first approximant for $l=1$) is divisible by $p^{l-1}$ after clearing a pole of order $M_l=2(p+1)p^{l-1}$. The degeneracy maps are étale on the noncuspidal formal branches here, since they change only the level prime to $p$ and the level $27$ base has no elliptic stabilizers modulo the centre. Compute each trace a branch at a time. The actual lifted Hasse zero on that branch, transported by the degeneracy and the unramified translation, has coordinate $d\in p\mathcal O$ in $u$. Expanding $(u-d)^{-M_l}$ times an integral power series gives valuation at least $l-1+\max(0,n+1-M_l)$ for the indicated polar term. This is at least $\lfloor\log_p n\rfloor-1$: for $n\le M_l$ use $M_l<p^{l+1}$, and above $M_l$ the linear lower bound increases at least as quickly as the integral logarithm. Sum over branches and pass to the coefficientwise limit in the completed ordinary open. This proves (6) even when distinct characteristic-zero poles have the same reduction.

Let $I_T$ denote the regular primitive of $\tau_T^*\xi$ centred at $O$. The series
$$
                  G_T(u)=I_T(u)-x(T)\ell(u)=\sum_{r\ge2}g_r u^r
$$
has no constant or linear term. One has $v_p(g_r)\ge-\lceil\lfloor\log_p r\rfloor/2\rceil$. For $I_T$ this was proved directly by the binomial expansion of the second-kind form. For $\ell$ the coefficient at $u^{6i+1}$ is $C^i(2/3)_i/(i!(6i+1))$, $C=-432$. If $p^h\mid6i+1$ with $h$ odd, the last partial block in $3l+2$, $0\le l<i$, contains its root $(p^h-2)/3$ because the residue of $i$ is $(5p^h-1)/6$. Each such $h$ contributes an extra factor beyond $i!$. This gives even the loss $\lfloor v_p(6i+1)/2\rfloor$. Subtracting preserves the asserted bound.

The error primitive in (4), after subtracting the limiting logarithm and an irrelevant constant, is exactly $m^{-1}G_T([m]u)$. This identity follows by pulling back $I_T$ and using $\ell([m]u)=m\ell(u)$. Put $F(u)=[-p]u$. Since $F(0)=0$ and $F(u)\equiv u^{p^2}\bmod p$, the coefficient of $u^i$ in $F^{\circ j}$ has valuation at least $\max(0,j-\lfloor\log_{p^2}i\rfloor)$. Induct by substituting $F$ in the previous iterate: a term of degree $l$ either has $p^2l\le i$, or the coefficient of $u^i$ in $F^l$ (ordinary product power) is divisible by $p$. This proves the bound in both cases. For $[am]u$ the same bound holds: compose with the integral, zero-constant formal endomorphism $[a]$ commuting with $F$.

For a product of $r$ coefficients whose positive indices sum to $n$, the arithmetic-geometric mean inequality therefore gives valuation at least
$$
              \max\{0,\,r(j-\tfrac12\log_p(n/r))\}.
$$
Writing $A_0=\log_p r$, $B_0=\log_p n$, this integer valuation plus $\lfloor B_0\rfloor$ is at least $2j+\lfloor A_0\rfloor$. For $n\ge rp^{2j}$ this is immediate. Otherwise use $r\ge2$ to bound the integer valuation below by $\lceil 2j-B_0+A_0\rceil$. Combining with (6), the bound for $g_r$ and the division by $m$ shows that every term in the error residue has valuation at least
$$
           j-1+\lfloor A_0\rfloor-\lceil\lfloor A_0\rfloor/2\rceil
                       \ \ge\ j-1.                                    \tag{7}
$$
For fixed $j$ the residue sums converge on the two radii already used above. In the $a$-term the error primitive has $[am]u$ in the argument and the additional unit $1/\bar a$. Thus (7) applies to both terms of (5). In particular the two genuine **first-layer** averages ($j=1$) alone determine $p\lambda\bmod p$.

In fact $c_s$ is integral. The coefficient of $u^n$ in the formal logarithm has loss at most $\lfloor v_p(n)/2\rfloor$, as shown above (and it is zero outside degrees $1\bmod6$). In (6) the polar coefficient has the stronger lower bound $\max(0,\lfloor\log_p n\rfloor-1)$, since all the approximants are integral on the ordinary open. This dominates the logarithmic loss at every $n$. All the differences $s-P^*$ have nonzero reduction. Thus (2) and (7) give the first digit using the single unabbreviated division fibre
$$
                     p\lambda\equiv
                  p^{-1}\sum_{R\in E[p]} f(P+R)\pmod p.                \tag{8}
$$
No second multiplier or interpolation is needed for (8).

One can make all the numbers in this calculation algebraic. Replace $\beta$ by the sum of the three traces of the $k$th rational harmonic approximant and call the resulting rational function $f_k=\beta_k/\omega$. Its difference from $f$ is uniformly in $p^k$ on the integral ordinary open, by the integral section comparison and regularity of trace at tame cusps. The normalized division average loses at most $j$ digits. Indeed for $b=m$ or $am$, the average of a function $g$ over the $b$-division translates of $P$ is the value at $[b]P$ of
$$
                       \frac{1}{\bar b}\,
                           \frac{[b]_*(g\omega)}{\omega}.
$$
All branches over this residue disc are ordinary. The finite flat map of smooth curves has integral dualizing trace on regular relative differentials: locally its target is the evaluation-at-one map from the dual module of the finite free source algebra. On the generic fibre this is the ordinary differential trace just displayed. Completion on the residue disc preserves it. Thus only the explicit scalar $1/\bar b$ loses precision, with valuation $-j$.

For any $h\ge0$, take $j=h+1$, $k=j+h$. At $P=O$ the finite expression on the right of (5) using $f_k$ differs from $\lambda$ by an element of $p^h\mathcal O$. It lies in $K$, since both complete kernels and their weights are defined over $K$. Averaging with its conjugate gives a rational approximant of the same precision: $\beta$ is rational over $\mathbf Q_p$ by its Fourier expansion and the previous estimate also applies to $\bar a$. In (8) one can already take $j=k=1$, using the rational harmonic weight with exponent $p^2-1$ and Hasse denominator exponent $2(p+1)$. At the original cusp the resulting single full division trace is rational over $\mathbf Q$. These local bounds do not estimate archimedean heights of the readings.

## A fixed arithmetic supply of low-height translates

For each $\epsilon>0$ there is a fixed number field $F K$ with $F$ totally real multiquadratic, and a fixed finitely generated subgroup of $E(F K)$, with the following property. On a positive-density set of inert study primes the labels needed for the integral interpolation can all be represented by actual points $P$ of this group with canonical height $O_\epsilon(p^\epsilon)$. In (2) the left side evaluates at these points translated by $p$-power torsion, without first replacing them by their prime-to-$p$ lifts.

Fix $r>\max(2,1/\epsilon)$. Choose $r$ independent non-torsion points $P_i$ by taking rational integers $x_i$ with $x_i^3-432>0$ in independent quadratic square classes and $P_i=(x_i,\sqrt{x_i^3-432})$. Such choices follow, for example, by successively imposing an odd valuation at a fresh prime: the nonconstant polynomial has infinitely many prime divisors of its integral values (Schur); outside its discriminant a root lifts to an integer with valuation exactly one. Taking that integer sufficiently large in its progression gives positive real value and avoids the finite set of torsion points of degree at most two by Northcott. At each step a prime avoiding all previous values gives a new independent square class. Independent sign changes of the resulting real quadratic fields prove independence of the $P_i$. Let $F$ be their compositum. The set of $p$ splitting in $F$ and inert in $K$ has positive density since $F$ is totally real.

In $X\le p\le2X$ in that set, take positive integer $L$ comparable to $c X^{1/(2r)}$ for a sufficiently large fixed $c$. For all but $O_F(L^{r+2}/\log X)$ such primes, the points in
$$
          \mathcal U=\left\{\sum_i t_iP_i:\ 0\le t_i\le L\right\}
$$
reduce distinctly. In fact a collision gives a nonzero point of the difference box reducing to $O$ at a prime over $p$. Each of the $O(L^r)$ possible points has canonical height $O_F(L^2)$ and its affine denominator has logarithmic norm $O_F(L^2+1)$ by comparison with the height of $x$. Counting divisors over $p\ge X$ proves the bound. Because $r>2$ this is $o(X/\log X)$.

All these reduced points are rational over $\mathbf F_p$. The intersection of $E(\mathbf F_p)$ with $[\zeta]E(\mathbf F_p)$ has at most three points, since rationality of $[\zeta]V$ for rational $V$ forces $[\zeta-\bar\zeta]V=0$. Therefore the set of $U+[\zeta]V$ for $U,V\in\mathcal U$ gives at least $|\mathcal U|^2/3$ distinct reductions. Taking $c$ large compared with the fixed supersingular mass constant leaves at least $2|S|+1$ ordinary ones, after deletion of $S$. Each such actual global point has height $O_F(L^2)=O_\epsilon(p^\epsilon)$. This proves the claim, and supplies the noncentral samples using only the original fixed elliptic curve and one fixed global group. The height assertion concerns the translating points. An archimedean estimate for the overconvergent readings at their division translates, or nonvanishing of the recovered constant at infinitely many primes, would require additional arithmetic input.
