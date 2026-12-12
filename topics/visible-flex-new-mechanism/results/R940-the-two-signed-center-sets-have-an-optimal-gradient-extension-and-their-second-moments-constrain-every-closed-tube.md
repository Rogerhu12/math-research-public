# Signed normal centers, gradient extension and a second-moment condition for a closed tube

Let a bounded set of oriented surface data consist of points $p$ and unit normals $N_p$ in Euclidean three-space. Fix $R>0$, and write $C_\pm=\{p\pm RN_p\}$. In the closed-surface statements the positive sign denotes the exterior. Flipping every normal gives the same tests. All the tests below use the same physical time.

## What separation of opposite centers gives exactly

The following conditions are equivalent.

1. Every center in $C_+$ is at distance at least $2R$ from every center in $C_-$.
2. There is a globally $C^{1,1}$ function $F$ with $F(p)=0$, $\nabla F(p)=N_p$ and $\operatorname{Lip}(\nabla F)\le 1/R$.

Indeed the two Taylor bounds from given jets are
$$
 R/2-|x-(p+RN_p)|^2/(2R)\le F(x)\le -R/2+|x-(q-RN_q)|^2/(2R).
$$
Comparing at the midpoint of the displayed centers proves necessity. Conversely, define
$$
 l=\max\{-R/2,\ R/2-\mathrm{dist}(x,C_+)^2/(2R)\},\qquad
 u=\min\{R/2,\ -R/2+\mathrm{dist}(x,C_-)^2/(2R)\}.
$$
The two bounds overlap by center separation. The lower obstacle is $1/R$-semiconvex, the upper obstacle $1/R$-semiconcave. Put $F=\mathrm{conv}(u+|x|^2/(2R))-|x|^2/(2R)$, taking the greatest convex minorant. Convexity of $l+|x|^2/(2R)$ gives $l\le F\le u$. Translating every member of a nearly minimizing convex combination by the same $\pm h$ passes the semiconcavity constant $2/R$ of the function inside the convex envelope to the envelope. Thus $F$ has Hessian between $-I/R$ and $I/R$ in distributions, which gives the claimed sharp Lipschitz bound. The tangent quadratics at each $p$ prescribe the stated jet. At the centers, $F(p\pm RN_p)=\pm R/2$, with zero gradient there. Equality in the one-dimensional Lipschitz gradient bound between these end jets gives, for $|s|\le R$,
$$
 F(p+sN_p)=s-s|s|/(2R),\qquad \nabla F(p+sN_p)=(1-|s|/R)N_p .
$$
In particular any regular compact zero level of this extension with $m=\inf|\nabla F|>0$ has reach at least $mR$: Taylor's inequality bounds each ordered normal chord by $|p-q|^2/(2mR)$. The hypotheses on the complete zero level require separate verification. One can enforce $F=R/2$ far away by including all exterior centers outside a sufficiently large ball in $C_+$. Regularity of the resulting entire zero level, its material metric and its time registration are separate requirements.

In finite data the optimal gradient constant is the maximum over distinct ordered points of $\sqrt{A^2+B^2}+|A|$, where $A=(N_p+N_q)\cdot(q-p)/|q-p|^2$ and $B=|N_p-N_q|/|q-p|$. This follows by expanding the squared distances of both center pairs. These data are a special case of the sharp Whitney $C^{1,1}$ extension formula. [Azagra, Le Gruyer and Mudarra](https://carlosmu.folk.ntnu.no/FormulaeForC11Extension.pdf)

## A stronger test for any closed realization

Choose any two probability measures supported on the supplied positive and negative centers. Let $m_\pm$ be their respective means, $V_\pm=\int|c-m_\pm|^2$ their centered second moments, and $b_\pm=\sqrt{(4R^2-V_\pm)_+}$. Every compact embedded closed boundary of reach at least $R$ realizing these oriented data satisfies
$$
                 b_++b_-\ \le\ 2R+|m_+-m_-|.                 \tag{1}
$$
Neither measure has to correspond to a physical surface point. For specified means in finite clouds, minimizing each variance is a linear program with an optimum on at most four centers in three dimensions.

To prove (1), suppose it fails, put $x=m_+$, and write $d=|m_+-m_-|$. Since both $b_\pm\le2R$, we have $b_\pm>d$. The squared distances of centers to $x$ average to $V_+$ and $V_-+d^2$, both strictly below $4R^2$. There is a center of either sign less than $2R$ from $x$. Signed distance takes the two values $+R,-R$ on these centers, so its value $s$ at $x$ belongs to $(-R,R)$. If $N$ is the normal at the unique nearest surface point, the actual center on the negative side is $x-(R+s)N$. Its distance from every positive center is at least $2R$. Squaring and averaging gives $R+s\ge b_+$. Likewise the actual positive center $x+(R-s)N$ is at distance at least $b_-$ from $m_-$; hence $R-s\ge b_--d$. Addition contradicts the assumed strict violation. Point masses recover the ordinary two-center test as a special case.

There are oriented surface data for which $1$ adds a genuine obstruction. Take two small flat disks through $\pm a e_x$, with corresponding normals $\pm e_y$, for $R<a<\sqrt2 R$. All opposite-sign center pairs have distance at least $2R$. Across the two disks this holds strictly after reducing their radii, and within each disk it holds by orthogonality. Both signs have a two-center distribution with equal weights, mean zero and variance $a^2+R^2<3R^2$. Inequality (1) fails, excluding a closed realization at radius $R$ even though the bounded gradient extension exists. This example uses two open patches.

## The three-boundary physical movie

For a closed completion bounding a region $\Omega$, its initial diameter also satisfies
$$
 D_0\ge 2R+\mathrm{diam}\{p-RN_p:p\text{ is an initial retained foot}\}.
$$
Every interior closed radius-$R$ ball lies in $\overline\Omega$, whose diameter is attained on the boundary. The initial screw has two retained points with identical normal and chord $6.4$, so the full completed initial diameter is at least $6.4+2R$. The requirement $R\ge D_0/10$ already forces $D_0\ge8$ and $R\ge0.8$. This argument uses only the retained screw core.

For the connected screw and return surface there is also an obstruction from a single pair of opposite centers across the two pieces. At $R=.700$ the certified limiting center distance is in $[1.21026923932,1.21026923962]$. The limiting critical radius is below $.62642895775$, and sufficiently small positive-width realizations satisfy the strict bound $.627$. The latter bound conflicts even with $D_0\ge6.4$. It applies to every topology of a closed completion preserving these data. A redesigned return piece must be evaluated with its own orientation, all retained initial normals, new initial diameter, and the complete common metric. [Three-boundary movie](R940-one-connected-positive-width-surface-has-the-exact-common-metric-the-full-normal-ball-window-and-both-macroscopic-marked-motions.md) · [Two-foot interval certificate](R940-an-interior-and-an-exterior-rolling-ball-intersect-on-the-connected-screw-and-return-surface-before-any-filling.md)
