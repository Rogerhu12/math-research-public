# R4559 — A convergent elliptic partial fraction expansion of the original inert differential and almost a prime of digits on one wild fibre

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-convergent-elliptic-partial-fraction-expansion-of-the-original-inert-differential-and-almost-a-prime-of-digits-on-one-wild-fibre.md)。以下保留全部证明正文。

# A convergent elliptic partial fraction expansion of the original inert differential and almost a prime of digits on one wild fibre

Let $q=19,37$ and $p\ge11$ be a sufficiently large inert study prime. On $E=X_0(27):y^2=x^3-432$ take $\omega=dx/(2y)$ and $D=d/\omega$. Keep the actual $f=\beta/\omega$ and the set $S$ of supersingular moduli points lifted to $E[p+1]$ as in the [division trace theorem](../notes/2026-12-14-division-averages-of-the-original-inert-fermat-differential-interpolate-one-elliptic-function-on-a-fixed-global-point-lattice.md). The modular ordinary domain is denoted $Y$. The underlying elliptic curve $E$ is supersingular at $p$. Let
$$
 \lambda=-\frac{288\deg\Phi}{qc_M}\frac{\log_p\gamma}{p^2\delta^2}B'_q(0),
 \qquad
 X_n=\frac{(-1)^n}{(n+1)!}D^n x \quad (n\ge0).
$$
The entire function of the point on the ordinary domain has the following convergent expansion, not just an identity of classes:
$$
         f(P)=\lambda+\sum_{s\in S}\sum_{n\ge0}d_{s,n}X_n(P-s),
 \qquad d_{s,n}=\operatorname{Res}_s\big(\ell(P-s)^{n+1}\beta(P)\big). \tag{1}
$$
Here $\ell$ is the formal elliptic logarithm and the residue is taken on an annulus where $\ell$ is an analytic coordinate. The series converges on a strict neighbourhood of $Y$. With $\theta=1/(3(p+1))$, each whole summand on $Y$ has Gauss valuation at least
$$
                  (\theta-1/(p^2-1))n+2\theta-2-v_p(n+1)>-3.           \tag{2}
$$
In particular the estimate applies also at $n=p-1$. We give explicit integral combinations of at most $p$ prime-to-$p$ traces which discard the terms $n<p-1$ and preserve $\lambda$. With just one additional $p$-division trace they read $\lambda$ modulo $p^{p-4}$ on the entire ordinary domain. The same operations with $j$ wild layers read it modulo $p^{j(p-1)-3}$. The quantities in (1) are the original signed Fermat data.

## An annulus on which the elliptic logarithm is a coordinate

The [linear pole bound for the original source](../notes/2026-12-14-linear-pole-growth-at-all-precisions-for-the-actual-inert-fermat-differential-by-two-ended-logarithmic-interpolation.md) supplies rational forms of pole order $M_H=2(p+1)(H-1+\lceil H/(p^2-1)\rceil)$ at the lifted Hasse zeros. Their successive increments are globally divisible, after clearing those poles, by $p^{s_H}$, $s_H=H-\lfloor\log_p H\rfloor-1$. Thus at $v_p(t)=\theta$ in an integral uniformizer on a supersingular residue disc the actual differential has valuation at least $-2$ in an integral differential frame. Indeed the integral initial numerator for $H=2$ costs $M_2\theta=4/3$; for the increments one has
$$
       s_H-\theta M_{H+1}\ \ge\
       H/3-\lfloor\log_p H\rfloor-1
                     -\tfrac23\lceil(H+1)/(p^2-1)\rceil\ \ge -2
                \quad (H\ge2,\ p\ge11).
$$
For the last bound one may use $\lfloor\log_p H\rfloor\le H/6$ and $p^2-1\ge120$. The same bound holds for $f$: each degeneracy is étale at these geometric noncuspidal points, the tame integral Kodaira–Spencer and elliptic differential frames are units there, and summing the branches of a trace costs no denominator. The actual Hasse zero on a branch and the unramified torsion centre can differ by an element of $p\mathcal O$, which does not change a radius with $0<\theta<1$. The convergence holds on both sides of this circle because $\theta$ is strictly below the slope obtained in that theorem. The discussion of Gauss norms may be made after a finite ramified scalar extension realizing the indicated circle.

At $O$ use the parameter $u$ with $y=-u^{-3}$. The coefficient $\ell_k$ of $u^k$ in $\ell$ has valuation at least $-\lfloor v_p(k)/2\rfloor$, by the direct binomial calculation for $\omega$ in the division trace theorem. For $k>1$ one has
$$
                    \lfloor v_p(k)/2\rfloor/(k-1)\le1/(p^2-1).
$$
Consequently $\ell(u)=u+\cdots$ is an isometry with analytic inverse on every closed disc of positive valuation strictly greater than $1/(p^2-1)$. On each such disc the nonlinear part is strictly contracting, as follows term by term from this bound. This proves the radius assertion for the actual height-two group law. Since $1/(p^2-1)<\theta$, the translated coordinate $z=\ell(P-s)$ is valid on an annulus meeting $v_p(z)=\theta$, with $\omega=dz$. There the residue formula in (1) is precisely the coefficient of $z^{-n-2}$ in $f$. Cauchy's coefficient estimate gives
$$
                       v_p(d_{s,n})\ge(n+2)\theta-2.                    \tag{3}
$$
The coefficient of $z^{-1}$ vanishes since the original differential has zero annular residue at each end.

## Convergence and identification of the constant

In the logarithm coordinate $x=z^{-2}+$ a regular series, with leading coefficient one and no simple-pole term; this follows also from inversion symmetry. Thus $X_n=z^{-n-2}+$ a regular series, with no other negative terms. On $Y$ the function $x(P-s+\ell^{-1}(z))$ is bounded by one for $v_p(z)>1/(p^2-1)$, since $P-s$ has nonzero reduction. Its Taylor coefficient of degree $n$ is $D^n x(P-s)/n!$. Taking the limiting Cauchy estimate over these radii gives
$$
           v_Y(X_n(P-s))\ge -n/(p^2-1)-v_p(n+1).                       \tag{4}
$$
Together with (3) this gives (2). For its last inequality, set $b=v_p(n+1)$; if $b\ge2$ use $n\ge p^b-1$ and $(\theta-1/(p^2-1))(p^b-1)\ge b$ for $p\ge11$. For $b=0,1$ the inequality follows immediately. In particular (3) exceeds the exponential loss in (4).

Here are details that distinguish a global expansion from separately prescribed principal parts. Choose $1/(p^2-1)<b_0<b_1<\theta$. On a slightly enlarged ordinary affinoid with $v_p(u_s(P))\le b_0$ near its ends, translation by $\ell^{-1}(z)$, $v_p(z)\ge b_1$, never meets a pole of $x(P-s)$ and stays uniformly away from it. Cauchy's estimate gives loss at most $n b_1+v_p(n+1)+O(1)$ there, strictly less in exponential rate than (3). In the logarithm disc at $s$, the regular part of $x(z)$ after subtracting $z^{-2}$ is analytic for $v_p(z)>1/(p^2-1)$. Its divided derivatives on smaller discs satisfy the same $n b_1+v_p(n+1)+O(1)$ bound, by translation in $z$ and the Cauchy estimate. The terms belonging to other $s'$ are regular there with that bound as well. Hence the sum in (1) converges on a strict neighbourhood of $Y$; its regular remainders converge across the centres on smaller discs. On the intervening annuli $b_0\le v_p(z)<\theta$ the polar parts themselves converge by (3). After subtracting them from $f$, the remainder extends across the centre by the Laurent expansion. The resulting global holomorphic function on the proper elliptic curve is a constant.

For $n\ge1$, $X_n(P-s)\omega$ has a global rational primitive proportional to $D^{n-1}x(P-s)/(n+1)!$. The same estimates, with only polynomial extra loss from the integer factors, make the sum of these primitives converge on a strict neighbourhood of $Y$. All $n=0$ classes are translates of $[x\omega]$. Thus the class of the whole expansion is the constant times $[\omega]$ plus $\sum_s d_{s,0}[x\omega]$. The two classes are independent (their residue pairing at $O$ is nonzero). The proper trace theorem gives $[\beta]=\lambda[\omega]$. This proves the constant and $\sum_s d_{s,0}=0$ in (1).

## The actual normalized trace and its eigenfunctions

For $a\in\mathcal O_K$ define the operator with the **output point fixed** by
$$
                    (\mathcal B_a g)(P)=\frac1{Na}
                                     \sum_{[a]R=P}g(R).                  \tag{5}
$$
Thus the average used at an input point $Q$ in the division trace formula is $(\mathcal B_a g)([a]Q)$. For $a\equiv1\bmod(p+1)$ prime to $p$, every $s\in S$ is fixed, so every preimage of an ordinary target point has ordinary reduction. The same assertion for $a=-p$ follows from its radicial reduction, the square of Frobenius, fixing all members of $S$. The operator is defined on the ordinary completed function ring after inverting $p$. For prime-to-$p$ $a$ it is integral there. On functions the operators commute and compose by multiplication of the indices.

For any nonzero CM multiplier $a$ one has the exact rational identity
$$
                     \sum_{U\in E[a]}x(Q+U)=a^2 x([a]Q).
$$
The two sides have the same double principal parts in the formal logarithm coordinate at every kernel point and no simple poles. Their difference is constant. Multiplication of $Q$ by $\zeta$, a primitive cubic root in $K$, preserves $E[a]$ and scales $x$ by $\zeta^{-2}\ne1$. This forces the constant to vanish, including for nonreal $a$. Differentiation $n$ times and division by $(n+1)!$ therefore gives
$$
   \mathcal B_a X_n(P-s)=\frac{a^{n+1}}{\bar a}\,X_n(P-[a]s).
                                                                         \tag{6}
$$
In particular the eigenvalue of $\mathcal B_{-p}$ on this column is $(-p)^n$, whereas constants have eigenvalue one.

Fix $1\le R\le p-1$. Put $a_t=1+(p+1)\zeta t$ for $0\le t\le R$. They are $p$-units, have distinct reductions, and act identically on $S$. With $k=\bar\zeta/\zeta$ one has $\bar a_t=1-k+k a_t$. Let
$$
 b_t=\frac1{1-k}
       \prod_{\substack{0\le u\le R\\u\ne t}}\frac{-a_u}{a_t-a_u},
                    \qquad c_t=b_t\bar a_t,\qquad
                       \mathcal P_R=\sum_{t=0}^R c_t\mathcal B_{a_t}.
$$
All these coefficients are $p$-integral. Polynomial interpolation at zero gives $\sum b_t=1/(1-k)$ and $\sum b_t a_t^i=0$ for $1\le i\le R$. Consequently $\sum c_t=1$ and $\sum c_t a_t^{n+1}/\bar a_t=0$ for $0\le n<R$. Equations (1), (2) and (6) give the ordinary-domain norm estimate
$$
               v_Y\big(\mathcal P_R\mathcal B_{-p}^{\,j} f
                                      -\lambda\big)\ge jR-3
                                  \qquad (j\ge1).                        \tag{7}
$$
One can apply the traces to the convergent expansion since at fixed $j$ only the fixed normalizing denominator $p^{2j}$ occurs in the finite sum. For each surviving column (6) then gives the gain $jn$ exactly, not a bound for an arbitrary Laurent primitive. The choice $R=p-1$, $j=1$ gives the claimed $p-4$ digits of the actual $\lambda$, while allowing $v_p(\lambda)=-1$.

All kernel entries on the left at $P=O$ use at most the first $j$ wild layers and one of the prime-to-$p$ indices $a_t$, with $Na_t\ll p^2(R+1)^2$. The global coefficient field is $K$. Apart from fixed factors, a simultaneous denominator for $c_t$ divides $(p+1)^R R!$ in $\mathcal O_K$; including the normalized tame averages adds at most $\prod_{t=0}^R Na_t$. The logarithmic norm of this external common denominator is $O((R+1)\log(p(R+1)))$. For an entirely algebraic finite evaluation, replace $f$ by the rational harmonic approximation of prescribed precision $s$ from the linear pole theorem. The loss is at most $j$ at the study place: its normalized kernel trace equals $1/\overline{(-p)^ja_t}$ times the regular dualizing trace on differentials divided by $\omega$, as proved in the division trace theorem. Hence $s\ge j+jR-3$ suffices for (7). At the cusp one may also average conjugate choices to obtain a rational reading. The displayed external budget controls the multipliers and trace normalizations alone. Values of the rational harmonic approximant on those torsion points can have additional external denominators at its lifted Hasse poles. No bound for those denominators, or horizontal nonvanishing of $\lambda$, is inferred from (7).
