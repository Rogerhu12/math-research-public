# R4400 — A signed comparison of the quadratic midpoint with the original Fermat orbit on the identical primitive quaternion shell

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-signed-comparison-of-the-quadratic-midpoint-with-the-original-fermat-orbit-on-the-identical-primitive-quaternion-shell.md)。以下保留全部证明正文。

# A signed comparison of the quadratic midpoint with the original Fermat orbit on the identical primitive quaternion shell

Let $p$ be a sufficiently large inert prime of $K=\mathbf Q(\sqrt{-3})$, $q=19,37$, $k=(p+1)/2$ and $h=k-1$. Use the physical real cubic origin, with weight $\xi_q(g)=1,-1/2$ on the off-horizontal cubes and noncubes and zero on the horizontal directions. Let $V_{q,k}=W_q(b_d)/W_0(b_d)$ be the ratio of averages at the negative midpoint in [the return-edge formula](../notes/2026-12-14-the-original-quadratic-midpoint-digit-on-any-lift-of-the-return-edge-function-and-a-signed-sum-of-first-neighbor-fermat-quotients.md). Let $U_{q,p}$ be the original unnormalized first-orbit period of [the depth-zero realization](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md). Then
$$
 \frac{V_{q,k}}p\equiv
       \left(\frac qp\right)\frac{3k}{q-1}\frac{U_{q,p}}p\pmod p.       \tag{1}
$$
We obtain the oriented relation by identifying individual terms with the norm-$qp^2$ primitive shell used at the first inverse weight, and using the passive normalization of the marked weight-$2p$ operator. In particular this uses no choice of a square root across the two weights.

## A compatible integral interpolation

Write the maximal definite order as $\mathcal O_K+\mathcal O_KJ$, $J^2=-1$. At $p$ choose a Teichmüller unit $j\in\mathbf Z_{p^2}^\times$ of norm $-1$, so $a+bJ$ acts by $X\mapsto aX+bj\bar X$. For each left-unit class of norm-$p$ neighbors $l$, its reduction has image line $I_l$. Choose a Teichmüller unit $\gamma_l$ with $\gamma_l I_l=\mathbf F_p$ on reduction. Then
$$
          L_l(X)=\tfrac12\operatorname{Tr}_{K_p/\mathbf Q_p}(\gamma_l lX)
$$
is integral, primitive, and has reduced kernel $\ker l$. Changing $\gamma_l$ multiplies $L_l$ by a Teichmüller unit of $\mathbf Z_p^\times$ and preserves $L_l^{p-1}$. For a raw representative $i$ supported at $3$, use the following return-edge lift:
$$
       -\chi_3(Ni)\sum_{Nl=p\ {\rm left\ classes}}\phi_0(l_3i)L_l(X)^{p-1},
                                                                         \tag{2}
$$
where $\chi=\chi_{p^*}$ and $\phi_0(i)=\ell\rho(i)v$ is the old vertex function with $\phi_0(1)=1$. Its right type and toric line at $3$ have exactly the old quadratic twist.

For a left unit in $\mu_6$ or $\mu_6J$, transporting the trace replaces $\gamma_l$ by another aligned Teichmüller unit, since conjugation inside the trace is harmless and $j,\bar j$ are Teichmüller. This also gives covariance under the global units at the raw representative by reindexing $l$. The other global generator modulo center is $\delta=\sqrt{-3}$, which normalizes the order, by [the one-sphere old model](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md). Write $\delta=\hat\delta b$ with $\hat\delta$ Teichmüller and $b\in\mathbf Z_p^\times$, because both $\delta$ and $\hat\delta$ are anti-invariant under conjugation. Passing $\delta$ through the trace by $l\delta=\delta(\delta^{-1}l\delta)$ multiplies its $(p-1)$-st power by $b^{p-1}$. The determinant weight $3^{-h}$ leaves $\widehat3^{-h}=(3/p)$, canceled by $\chi_3(3)$. Thus old averaging preserves (2). Its reduction is the prescribed return-edge function by the old integral adjacency identity.

## The two directions of each primitive path

Represent a pair of off-horizontal $q$ and first $p$ neighbors by $m=Hg$, with $Ng=q$ and $NH=p$, using left-unit classes. Its source line at $p$ is $\ker(m\bmod p)=g^{-1}\ker(H\bmod p)$. Write $\lambda(e)=(Nt/p)$ on $e=t\mathbf F_p$, with origin $\mathbf F_p$.

In the incoming toric transport the factor from $m$ is $q^{-h}$ and the argument of $L_l$ is $mX$. Indeed in a left automorphic quotient the rational quaternion giving the image lattices is $m^\#$ (quaternionic adjugate); its image modulo $p$ is the indicated kernel. Undoing the integral right frame in $\rho(v)P(X)=(Nv)^{-h}P(v^\# X)$ gives $p^h\rho(m^\#)P(X)=q^{-h}P(mX)$. The new raw $3$-component is $(m^\#)^{-1}$, or $m$ modulo center. The old scalar is $\phi_0(l_3m_3)$. On the degree $qp^2$ shell it equals $\phi_0((lm)_3^{-1})$: the two are conjugates by the positive Hermitian realization, and the matrix coefficient at norm $1\bmod3$ is real by the fixed old norm-shape calculation. The $3$-norm twist is one on these units. The toric quadratic sign is $\lambda(\ker m)$ since the unramified quadratic at $q$ is trivial on torus units.

Put $\beta=lm=A+BJ$. A forward path gives a primitive $\beta$ of norm $qp^2$ and both $A,B$ are units at $p$. Its residue image is $I_l$. In CM coordinates $L_l(mX)=aX+\bar a\bar X$, where
$$
                    a=\tfrac12(\gamma_l A+\overline{\gamma_l Bj}).
$$
Since $\gamma_l\beta X$ has rational residue for all $X$, the quotient $w=\overline{\gamma_l Bj}/(\gamma_l A)$ is $1$ modulo $p$. Moreover
$$
      Nw=-NB/NA=1-qp^2/NA,\qquad
      N(1+w)=2(1+Nw)-N(1-w)\equiv4\bmod p^2 .
$$
Thus the invariant covector of the normalized transport of $L_l^{2h}$ is
$$
            (N(a)/q)^h\equiv(N\gamma_l)^h(NA/q)^h\bmod p^2 .           \tag{3}
$$
At a reverse path both coordinates of $lm$ are $p$-divisible and the covector vanishes at this precision. The Teichmüller norm has zero Fermat quotient. The sign of $N(a)/q$ is $(q/p)(3/p)\lambda(\ker m)$ because the reduced form $L_l(mX)$ has kernel $\ker m$ and the pure imaginary line has norm square class $3$. The source toric sign cancels the varying sign on every forward term.

## The common shell and the independent passive scale

Let $Q_p(n)=(n^{p-1}-1)/p\bmod p$. The torus averages run over $q-1$ off-horizontal directions and $p+1$ first $p$-directions; diagonal old-unit multiplicity cancels against class cardinality. The minus sign in (2) stays in the sum. After removing the quadratic sign in (3), each forward term has factor $1+\tfrac p2(Q_p(NA)-Q_p(q))$ modulo $p^2$. Both the constant and the $Q_p(q)$ term drop out exactly. For fixed $g$, summing old values over forward $l,H$ gives $-(p+1)\phi_0(g_3^{-1})$ by zero adjacency followed by subtracting one return for each $H$. The remaining signed $g$-sum is the zero old period of the rank-two cubic color. The passive average reduces to $(3/p)$. Thus
$$
 \frac{V_{q,k}}p\equiv-\frac{3(q/p)}{2(q-1)(p+1)}
           S^*_{q,p^2}(Q_p(NA))\pmod p,                                 \tag{4}
$$
where $S^*$ uses these very $g,H,l$ with weight $\xi_q(g)\phi_0((lHg)_3^{-1})/3$. Changing left unit by $J$ exchanges $NA,NB$ and preserves the quotient because $NB\equiv-NA\bmod p^2$. Taking the real cubic weight on the edge lift is valid at this precision by congruence with the primitive real eigenline.

[The first-orbit zonal comparison, (2)](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md) gives $S^*_{q,p^2}(Q_p(NA))=-u_p U_{q,p}/p$ for the unit $u_p=T_p^2/p$ on the marked weight-$2p$ block. For clarity, [the independent passive normalization obtained from the undivided zonal form](../notes/2026-12-14-the-passive-zonal-theta-series-calibrates-the-ramified-hecke-generator-and-both-signed-fermat-digits.md) gives $u_p\equiv1\bmod p$. Use the undivided zonal series $H_0$ with both old endpoints passive and the same degree $p-1$ Legendre coefficient. Its Fourier expansion reduces to the marked Hasse form $A_{\rm H}^2 f_0$: the zeroth polynomial term gives $m^{p-1}a_m(f_0)$ and all other terms have a factor $p$, also when written homogeneously at $p\mid m$. The $p$-multiple coefficients of $f_0$ vanish modulo $p$ by $a_p(f_0)=0$. The complement of the marked summand of $H_0$ is therefore $p$-divisible. On the ordinary complement $T_p^2-1$ kills the reduction and on the nonordinary unmarked complement $T_p$ kills the reduction, by [the full-lattice Hecke and Cartier comparison](../notes/2026-12-14-two-primitive-quaternion-norm-shells-read-the-original-fermat-first-digit-through-the-ramified-quadratic-hecke-block.md). Hence $(T_p^2-T_p^4)H_0/p\bmod p=u_p A_{\rm H}^2 f_0$. On the first Fourier coefficient, the corrections from the classical Hecke recursion contain $p^{2p-1}$. At $m=p^2,p^4$, only the last homogeneous coefficient of the Legendre polynomial can contribute modulo $p^2$, and its coefficient divided by $p$ reduces to $-1$. Its remaining norm power selects the primitive quaternions. The scalar primitive total is $a_m(f_0)-a_{m/p^2}(f_0)$, giving $-p-1,p^2+p$, respectively. Consequently the first coefficient after division by $p$ reduces to $1$, as asserted. This calibration uses no information about either active period.

Now $1/(2(p+1))\equiv k\bmod p$ gives (1) with the specified orientation. The identity compares two complete readings and their actual signs. Proving that either side is nonzero for infinitely many study primes remains necessary for this use of the original finiteness criterion.
