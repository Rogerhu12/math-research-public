# R1431 — 原偶奇对数矩的全部Gaussian环带与首物理数位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-entire-gaussian-annular-decomposition-of-the-two-physical-logarithmic-moments.md)。以下保留全部证明正文。

# The complete Gaussian annuli of the even and odd logarithmic moments

Use the unrotated Gaussian ray in [the odd-neighbour calculation](../notes/2026-12-08-an-odd-gaussian-neighbour-with-two-rank-one-old-completions-and-its-full-tame-logarithmic-test.md). Thus $K=\mathbf Q(\delta)$, $\delta^2=-3$, $j^2=-1$, and $\beta=a+bj$ is a rational quaternion of norm $p$, with $p\equiv5\bmod12$, $\beta$ congruent to $1+j$ at the fixed 3 and 5 levels and a unit at 2. Work in the true definite transfer of $E_{75}$. Let $f_0$ be its original $(225,25)$ vector. At the places away from $p$ put
$$
                        f_m=R((\beta^{-m})^{(p)})f_0\qquad(m\in\mathbf Z).
$$
The old vectors are taken together with their actual scalar at 2. The other good components are units. In particular $f_1$ is the inverse-translate convention of [the full nonzero odd moment](../notes/2026-12-08-the-nonzero-full-logarithmic-moment-on-the-odd-translate-with-both-rank-one-components.md), times a common nonzero dyadic scalar. All these vectors have the same spherical factor at $p$, and may be made integral by a fixed common normalization, outside fixed primes. Write $\mu_m=\mu_{\alpha,f_m}$ for their boundary distributions, $\alpha^2=-p$, and $M_m=\int\ell\,d\mu_m$ with $\ell(t)=\log_p(t/\bar t)$ on $Nt=-1$. Thus $M_0$ is the raw logarithmic moment for the even rank-two/zero row and $M_1$ is nonzero for every sufficiently large prime on this ray.

Choose the root $i^2=-1$ in $\mathbf Q_p$ for which $c=(a+bi)/(a-bi)$ has valuation one, and put
$$
 z=\frac{t-i}{t+i},\qquad v=z/\delta,\qquad
 L(z)=2\log_p\!\left(\frac{1+z}{1-z}\right).
$$
Indeed $t=i(1+z)/(1-z)$ and $Nt=-1$ gives $\bar z=-z$, thus $v\in\mathbf P^1(\mathbf Q_p)$. Direct substitution of $t\mapsto(b+at)/(a-bt)$ gives $z\mapsto c z$. In detail $b+at-i(a-bt)=(a+ib)(t-i)$ and $b+at+i(a-bt)=(a-ib)(t+i)$. The map to the $v$ coordinate identifies the base tree vertex with the usual integral vertex. One way to see this is to represent a slope $t=y/x$ in the split norm-zero conic of the integral maximal order: the Gaussian eigenlines at $t=i,-i$ are transverse on reduction, all the factors $2,i,\delta$ above are units, and this fractional coordinate and its inverse give the isomorphism of the smooth conic with the integral projective line. Equivalently the two eigensummands of $j$ in the standard lattice split there since $2i$ is a unit; the ratio coordinate is primitive on both summands. The affine coordinate $v$ and its reciprocal therefore give the ordinary depth-$m$ congruence disks. On this line the test is $L(z)$, including $L(0)=L(\infty)=0$, since $\log_p i=\log_p(-1)=0$.

Restrict $\mu_m$ to the central annulus $v\in\mathbf Z_p^\times$ and denote the distribution in that coordinate by $\nu_m$. For $n\in\mathbf Z$ define
$$
                m_{d,n}=\int_{\mathbf Z_p^\times}u^n\,d\nu_d(u),
                \qquad w_n=c^n/\alpha\quad(n\ge1).
$$
The entire two moments are
$$
 M_d=\int_{\mathbf Z_p^\times} L(\delta u)\,d\nu_d(u)
   +8\sum_{\substack{n\ge1\\n\ {\rm odd}}}
       \frac{\delta^n}{n}\,
       \frac{w_n m_{1-d,n}+w_n^2m_{d,n}}{1-w_n^2},
                     \qquad d=0,1.                                   \tag{1}
$$
Besides the first full annulus, the right side accounts for all positive and negative valuations of $v$, with the expansion on the actual Gaussian axis. We prove an explicit first physical residue below.

## The two symmetries and the endpoint tails

At the old places 3 and 5, $\beta^2$ acts projectively as $j$ on the finite models in use, since $(1+j)^2=2j$; these identifications also hold on the translates and under $j$. The 3-component is in a division group and the 5-component is the actual depth-zero finite model. At 2, $\beta$ is in the compact that preserves the sign line, so its square has scalar one. The rational $j$ has determinant one and acts on this dyadic line by minus one (its determinant $N(j-1)=2$ proves its reduction is a transposition). At other good places all these units fix the spherical line. Hence
$$
 f_{m+2}=-R(j^{(p)}) f_m .
$$
On the sphere at $p$ the rational $j$ acts by $t\mapsto-1/t$, equivalently $z\mapsto-z$, and fixes the base lattice. Thus $\nu_{m+2}$ is minus the pushforward of $\nu_m$ by $u\mapsto-u$: the integrals against any odd function agree at indices $m+2,m$. Similarly the full tuple $\delta^{(p)}$ fixes $f_0$ by its principal idele relation, and $\delta\beta\delta^{-1}=p\beta^{-1}$. Therefore $R(\delta^{(p)})f_m=f_{-m}$. On the boundary $\delta$ sends $t$ to $-t$ and $z$ to $1/z$. Consequently $\nu_{-m}$ is the pushforward of $\nu_m$ by $u\mapsto\delta^{-2}/u$. All these identifications are linear at the chosen physical embedding.

For each nonzero $k\in\mathbf Z$, parametrize its annulus by $v=c^k u$ with $u\in\mathbf Z_p^\times$. The image of a depth-$r$ cylinder in $u$ has depth $r+|k|$ at the original vertex. For $k>0$ this follows from the chart at zero; for $k<0$ take reciprocals, a unit coordinate change on each disk. Left invariance by rational $\beta^k$ converts the evaluation on the shifted vertex to that for $f_{d+k}$, and the same holds on its predecessor for $r\ge2$. Comparing the two stabilized masses gives exactly $\alpha^{-|k|}\nu_{d+k}$ on this annulus. This is an equality on arbitrarily fine disks, hence for the locally analytic test. The two small caps at the endpoints left after $|k|\le B$ have integral tending to zero. In a cap of depth $b$, the function has size at most $p^{-b}$ because its zero at the endpoint is simple and $2$ is a unit. Its successive depth increments have this same Lipschitz bound $O(p^{-r})$, while a stabilized depth-$r$ mass is $O_p(p^{r/2})$ for the finite integral class table. The resulting bound is $O_p(p^{-b/2})$ including all refinements. In particular no uncomputed atom or additive constant at the ends enters (1).

For $k>0$, $L(z)=4\sum_{n\ge1,\ {\rm odd}}z^n/n$ on the small annulus, and $L(z)=L(1/z)$ on the opposite one. The contribution of these paired annuli at odd $n$ is
$$
 \frac{4w_n^k}{n}
     \bigl(\delta^n m_{d+k,n}+\delta^{-n}m_{d-k,-n}\bigr).
$$
The $\delta$ relation identifies the second term in parentheses with $\delta^n m_{k-d,n}$. The two indices $k-d,k+d$ differ by $2d$, and $n$ is odd, so these terms are equal. Summing the resulting even and odd $k$ by geometric series proves (1). For convergence uniformly in $n$, $u^{\pm n}$ for integral $n$ is integral and Lipschitz on units, with a uniform Taylor bound on every disk of radius $1/p$. The refinement estimate gives $v_p(m_{m,\pm n})\ge -C_p$ uniformly in $m,n$ since on odd functions only two distributions occur. As $v_p(w_n)=n-1/2$, the two resulting series over the annuli and powers can be exchanged.

The unconditional zero on the first dyadic neighbour has a useful precise location. For $\gamma=1+j$ the coordinate changes by $z\mapsto i z$ or its inverse under the opposite convention. For the old vector $f_1$, the rational $\delta j$ acts away from $p$ by minus one and at $p$ by $z\mapsto-1/z$. Since $L(i(-1/z))=L(1/(iz))=L(iz)$, its integral is already zero by this involution, even while $M_1\ne0$. It gives no separate vanishing relation among the odd moments remaining in (1).

## The first residue with the two original finite tables

Scale once so the old tables are integral. Write $v_r(u)$ for the vertex cut out by the depth-$r$ unit disk with coordinate $u\bmod p^r$ on this very Gaussian annulus. Fix any lift $[a]\in\mathbf Z_p^\times$ of each $a\in\mathbf F_p^\times$. Define the two complete sums
$$
 S_0=\sum_{a\in\mathbf F_p^\times}\frac{1}{1+3a^2}
          \sum_{k\in\mathbf F_p} k\, f_0(v_2([a]+pk)),\qquad
 S_1=\sum_{a\in\mathbf F_p^\times} a\,f_1(v_1(a)).
$$
The denominator has no zero because $-3$ is a nonsquare at these inert primes. The first sum is independent of the chosen lifts: its unweighted depth-two sibling sum is $-f_0(o)=0$. Indeed the original maximal-order evaluation $f_0(o)$ vanishes by the full toric period with the rank-two central factor. The even original vector has zero values on odd vertices, and the changed vector $f_1$ has zero values on even vertices. To see the latter property also before decomposing it into characters, multiply the original automorphic vector by the quadratic norm-genus function $\epsilon_K\circ\operatorname{nrd}$. The original vector is on the plus component, as in the original mixed signed construction. The away-from-$p$ translate by $\beta^{-1}$ has norm-genus minus, because $\beta$ is rational and $v_p(N\beta)=1$ at the inert place. Hence the full translate is on the opposite component. In particular $f_1(o)=0$.

For integral $n$, the following reductions are valid with the same integral old normalization:
$$
 m_{0,n}\in\mathcal O,\qquad
 \alpha m_{1,n}\equiv\sum_{a\in\mathbf F_p^\times}a^n f_1(v_1(a))
                                                \pmod p.               \tag{2}
$$
For the first, the depth-one masses vanish. At depth two they are $\alpha^{-2} f_0(v_2)$ and the constant value on the parent sums to zero, so the $p$ from the variation of the function gives integrality. At depth three the stabilized mass is $-\alpha^{-4} f_0(v_2)$, constant on each sibling set. For any integral function used here, the linear increment of depth two sums an extra $p$ since $\sum_{k=0}^{p-1}k=p(p-1)/2$. Higher increments have valuation at least four before multiplication by this mass. Thus this refinement changes the integral by an element of $p\mathcal O$. From depth four onwards each single increment already has valuation at least one after stabilization. For the second formula the depth-one masses after multiplying by $\alpha$ are just $f_1(v_1)$. At depth two the scaled masses are $-\alpha^{-2}f_1(v_1)$, constant on siblings, so the same first-order summation gives the additional $p$. From depth three onwards the increments are individually in $p\mathcal O$. For negative powers only unit arguments are used, so these estimates are unchanged.

The same even-vector argument applies to $L(\delta u)$: near an integral unit $u$, its linear coefficient is $4\delta/(1+3u^2)$ and its terms of order $r\ge2$ on an increment $p^b v$ have valuation at least $rb-v_p(r)$. Its depth-one constant terms vanish against $\nu_0$ by the individual zero masses. Since $p/\alpha^2=-1$, the depth-two sum gives its exact residue $-4\delta S_0$. In (1) for $d=0$ the terms of odd degree $n\ge3$ have valuation at least $n-1-v_p(n)\ge2$, by (2). For $n=1$, $w_1^2m_{0,1}$ and the correction from replacing $(1-w_1^2)^{-1}$ by 1 are divisible by $p$. The only tail term left is $8\delta(c/\alpha)m_{1,1}$. Thus
$$
                  M_0\equiv -4\delta
                      \left(S_0+2(c/p)S_1\right)\pmod p.             \tag{3}
$$
In particular $c/p$ is the actual unit of the chosen Gaussian generator, including the orientation of the root $i$. The raw even moment has normalization $2(\log_p\gamma_0)/p$ times the native bounded signed derivative, up to the common fixed tame volume, by the same stabilized decomposition with the opposite genus. All such factors are units for large $p$. Hence a nonzero right side of (3) is sufficient for the original usual-primary conclusion on $E_{225}$. The term $S_1$ is a single split-Gaussian angular first-layer test on the whole changed vector. The known nonzero $M_1$ uses its own unit annulus and the other terms of (1). Establishing that $S_0+2(c/p)S_1$ is nonzero for infinitely many $p$, or that the characteristic-zero even quantity in (1) is nonzero, still requires an arithmetic comparison.

