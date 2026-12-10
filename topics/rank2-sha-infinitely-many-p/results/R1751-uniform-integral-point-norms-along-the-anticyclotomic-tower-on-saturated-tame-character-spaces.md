# R1751 — Uniform integral point norms along the anticyclotomic tower on saturated tame character spaces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-uniform-integral-point-norms-along-the-anticyclotomic-tower-on-saturated-tame-character-spaces.md)。以下保留全部证明正文。

# Uniform integral point norms along the anticyclotomic tower on saturated tame character spaces

Take $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, and a sufficiently large ordinary prime $p$ split in $F$. Let $F_m$ be the degree-$p^m$ anticyclotomic layer. For a tame split auxiliary field $D/F$ disjoint from the wild tower write $M(D)=E(D)^\wedge_p$ and $\mathcal N(D)=\operatorname{im}(\varprojlim_m M(DF_m)\to M(D))$ with point traces. In the bicyclic construction disjointness follows since the tame inertia directions generate the full group.

## The two split Euler factors on the integral lattice

Let $\alpha$ be the unit root of $X^2-a_pX+p$. Then $1-\alpha^{-1}$ is a unit. Indeed $p\equiv1\bmod3$ and $(0,15)$ has order three, so $a_p\equiv2\bmod3$. For large $p$, Hasse's bound implies $a_p=1$ if $a_p\equiv1\bmod p$, which is impossible.

Fix the old CM marking and conductor $f$ prime to $p$, including the fixed old conductor in this notation. In the full ring-class fields $H_{fp^j}$ take the actual CM images $P_j$ on a ray away from the split apartment. The Hecke correspondence gives
$$
 \operatorname{Tr}_{j+1/j}P_{j+1}=a_pP_j-P_{j-1}\quad(j\ge1),\qquad
 \operatorname{Tr}_{1/0}P_1=(a_p-\tau-\tau^{-1})P_0.
$$
There are two horizontal primes above $p$ with inverse ideal classes, $p-1$ initial off-apartment neighbors and $p$ forward neighbors subsequently. The units of $F$ are $\{\pm1\}$. The fixed cusp torsion disappears in the completion. Thus $\alpha^{-j}(P_j-\alpha^{-1}P_{j-1})$ are norm compatible for $j\ge1$. The trace of the first one to level zero is $(1-\tau/\alpha)(1-\tau^{-1}/\alpha)P_0$.

For a tame $p$-quotient $D$ trace these points from ring conductor $fp^{m+1}$ to $DF_m$. The displayed Euler factors act as units in $\mathbf Z_p[\operatorname{Gal}(D/F)]$, by their augmentation and the nilpotence of the residual augmentation ideal. Applying their common inverse throughout gives the actual old trace $R_D=\operatorname{Tr}_{H_f/D}P_0$ as a universal norm. In particular for a minimal cyclic line $B_s$, all of $\lambda_s^b\mathcal O Q_s$ consists of universal norms, with $\mathcal O=\mathbf Z_p[\zeta_p]$, $\lambda_s=\sigma_s-1$, primitive norm-kernel point $Q_s$, and $b=d-2+e$. Here $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $e$ is the excess of the first split moment. To have lifts which themselves belong to the exact tame norm kernel throughout the tower, multiplication by $\sigma_s-1$ gives $\lambda_s^{b+1}\mathcal OQ_s$.

## The saturated common point lattice

Use the [rational normal pencil](../notes/2026-12-10-a-rational-normal-curve-of-actual-split-kummer-directions-in-one-bicyclic-field.md) with $G=\operatorname{Gal}(D/F)\simeq\mathbf F_p^2$. For any set $I$ of $g$ distinct minimal directions, let $M_I$ be the intersection of $M(D)$ with the rational direct sum of those nontrivial character spaces. Exclude the trivial component. If $\mathfrak a$ is the augmentation ideal in $\mathbf Z_p[G]$, then
$$
 p\,\mathfrak a^{\max(0,e-(p+1-g))}M_I\subseteq\mathcal N(D)\quad(g\ge d+1),
 \qquad p^2M_I\subseteq\mathcal N(D)
$$
where the second assertion holds for every $g$.

Remove one direction $t$, put $r=g-1$, and identify the remaining directions with distinct $s\in\mathbf F_p$. A generator $\sigma$ of $\operatorname{Gal}(D/B_t)$ equips $M_{I-\{t\}}$ with a torsion-free $\mathcal O$-module structure. Put $\lambda=\sigma-1$ and choose the complementary generator $\tau$ so that on line $s$ it acts as $\sigma^s$. Let $U=\bigoplus_s\mathcal OQ_s$. The original relative $\lambda$-Kummer injection identifies the residues of $Q_s$ in the saturated norm kernel with $c_s(1,s,\ldots,s^{d-1})$, $c_s\ne0$, by [the closed-pencil calculation](../notes/2026-12-10-the-actual-common-heegner-trace-gives-the-sharp-elementary-divisors-of-the-points-in-every-direction-of-the-closed-pencil.md). Intersecting with a rational direct summand preserves saturation.

If $u=\sum_s a_sQ_s\in U\cap\lambda^jM_{I-\{t\}}$, then for $0\le k<j$ one has $\lambda^{-k}(\tau-1)^ku\in\lambda M_{I-\{t\}}$. Reducing gives $\sum_s c_s\bar a_s s^{k+i}=0$ for $0\le i<d$. Indeed $((1+\lambda)^s-1)/\lambda$ reduces to $s$. The Vandermonde matrix therefore bounds the dimension of the image of $U\cap\lambda^j M_{I-\{t\}}$ in $U/\lambda U$ by $\max(0,r-d-j+1)$ for $j\ge1$. At $r\ge d$ the largest Smith exponent of $U\subset M_{I-\{t\}}$ is at most $r-d$.

For $x\in M_I$, $(\sigma-1)x\in M_{I-\{t\}}$ and its $s$-component, $s\ne t$, is a uniformizer times that of $x$. Hence the $s$-component of $x$ is in $\lambda_s^{-(g-d)}\mathcal OQ_s$. We may choose $t$ different from any given $s$. Multiplying by $p$ therefore gives content $p-1-g+d=d-2+(p+1-g)$ on every line. Each augmentation factor raises this by one or kills the component. At content $b$ the individual lines have compatible point lifts. These lifts pass from $B_sF_m$ to $DF_m$ with the same traces, since the wild degrees remain unchanged. Adding the lifts proves the first inclusion. For the second, the relative norms to $B_s$ show that each component of $px$ is already in $\mathcal OQ_s$. The second $p$ gives content $p-1\ge b$, since $b+1\le(p-1)/2$.