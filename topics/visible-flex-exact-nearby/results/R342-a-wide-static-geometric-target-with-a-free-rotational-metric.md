# R342. A wide static geometric target with a freely chosen rotational metric

**A proved sufficient condition, with one existence hypothesis still open.** The target need not retain the original bf5e metric or its microscopic markers. A static exact realization in a position window of radius $3/50$ suffices, provided it has the stated curvature, support and genuinely flat fixed collars. This conclusion does not assert that such a realization has been found.

## 1. The precise remaining static hypothesis

Let $M=S^2$ carry the smooth material circle action $P_\alpha$ used for the unmarked bf5e sphere $Y$ of held10/R298--300, and let $R_\alpha$ be spatial rotation around its vertical axis. The reference is fixed by the immutable input links in [R340](R340-bf5e-held-Hausdorff-and-fixed-grip-transfer.md). Suppose there is a $C^2$ immersion $X:M\to\mathbb R^3$ with all of the following properties:

1. Its actual first fundamental form $g_0=X^*e$ is a positive $C^2$ metric and $P_\alpha^*g_0=g_0$ for every $\alpha$. This metric may be chosen together with $X$.
2. In invariant polar material disks at the two poles, with the same horizontal coordinates $q$ as the reference, $X(q)=(q,Z_+)$ and $X(q)=(q,Z_-)$, respectively. Each disk has positive radius, and $P_\alpha$ acts there by $q\mapsto R_\alpha q$.
3. On all of $M$, $|X-Y|\le3/50$. With a continuous unit normal $n$, the support and actual principal curvatures satisfy
   $$X\cdot n>11/100,\qquad |\kappa_i(X)|<8.$$

The positive support condition itself proves that $X$ is an embedding, as shown below. The hypotheses allow changes in the entire shoulder and cap, in the radial metric, and in every original field parameter. They require an exact tensor symmetry on the complete material surface; closeness of Gram matrices is insufficient.

**Conclusion.** From this one $X$ one can construct a fixed positive $C^2$ metric $g$ and a $C^2$-continuous family of $C^2$ embeddings $F_t:(M,g)\to\mathbb R^3$, $0\le t\le1$, satisfying
$$
\operatorname{diam}F_0(M)<3.10,\qquad
\delta_{\rm hold}>.1795,\qquad
\operatorname{reach}F_t(M)\ge4/39,
$$
with an explicitly placed closed, pointwise fixed grip $H$ having nonempty interior and $\operatorname{diam}F_0(H)>2.24$. In particular
$$
\delta_{\rm hold}>.05D,\quad
\operatorname{diam}F_0(H)>.2D,\quad
\operatorname{reach}F_t(M)>.03D,\quad \delta_E>0.
$$
The last inequality includes all Euclidean motions and reflections.

## 2. The global support and normal-layer lemma

Here is the complete geometric implication used in this result. If $Z:S^2\to\mathbb R^3$ is a $C^2$ immersion with continuous unit normal $N$, $Z\cdot N>\sigma>0$, and $|\kappa_i|\le K$, then $Z$ is embedded and
$$\operatorname{reach}Z(S^2)\ge\min\{\sigma,1/K\}.$$

For $|s|<r:=\min\{\sigma,1/K\}$ put $Z_s=Z+sN$. The map $dZ_s$ has two nonzero principal factors $1\pm s\kappa_i$ (the sign depends on the convention for the shape operator). Its normal can still be chosen as $N$, and $Z_s\cdot N>\sigma-|s|>0$. Therefore the radial map $p\mapsto Z_s(p)/|Z_s(p)|$ is a local diffeomorphism. Its compact image is both open and closed in $S^2$, so it is a covering onto $S^2$. The connected domain and simple connectedness of the target make this a one-sheeted covering. Thus each $Z_s$ is an embedded radial graph.

For a fixed direction $\omega\in S^2$, write $Z_s(p(s,\omega))=a(s,\omega)\omega$. The implicit function theorem gives the required $C^1$ dependence, since the radial map is a local diffeomorphism. Differentiating and taking the scalar product with $N$ gives
$$\partial_s a(s,\omega)=\frac1{\omega\cdot N(p(s,\omega))}>0.$$
Hence the images at distinct values of $s$ are disjoint. The full map $(p,s)\mapsto Z(p)+sN(p)$ is injective on $S^2\times(-r,r)$. Every point whose distance from the compact surface is less than $r$ has a nearest point, and its displacement is normal there. Two nearest points would contradict this injectivity. This proves the claimed reach and, at $s=0$, the original embedding. The argument applies at $C^2$ regularity and controls global nearest points, not only focal radii.

## 3. Four fresh fixed markers

Choose $a>0$ so small that the two flat disks in hypothesis 2 contain $|q|\le a$ and these coordinates lie in the reference polar charts. Since the reference flat heights satisfy $Z_Y>1.18$ by R340 and its input R300, the position hypothesis gives
$$Z_+>1.12,\qquad Z_-<-1.12.$$
Take three north centers $(a/4,0),(0,a/4),(-a/4,0)$ and one south center $(0,0)$. Set
$$k_1=9,\quad k_2=37/4,\quad k_3=19/2,\quad k_4=39/4.$$
Choose a common height $h>0$, and define
$$r_j^2=8h/k_j,\qquad b_j(q)=h\left(1-|q-p_j|^2/r_j^2\right)_+^4.$$
Require $h<10^{-4}$ and $r_j<a/32$. The supports are disjoint, lie within the flat disks, and leave positive-width flat neighborhoods of the grip chosen below. All three derivatives of $b_j$ vanish at its support boundary, so these are $C^3$ functions on $M$ by zero extension.

For $u=|q-p_j|^2/r_j^2$, direct differentiation gives $b_j'=-k_j\rho(1-u)^3$ and $b_j''=-k_j(1-u)^2(1-7u)$. Since $|(1-u)^2(1-7u)|\le1$ on $[0,1]$, both absolute principal curvatures of the graph of $b_j$ are at most $k_j$. Its slope is at most $k_jr_j=\sqrt{8hk_j}$. As $h\downarrow0$, this slope and its height tend uniformly to zero. The graph's outward support, on the north disk, is
$$\frac{Z_++b_j-q\cdot\nabla b_j}{\sqrt{1+|\nabla b_j|^2}}.$$
The analogous south expression has $-Z_-$ in place of $Z_+$. Both limits exceed $1.12$, uniformly on the shrinking supports. We therefore fix one sufficiently small $h$ satisfying the previous bounds and making every modified support greater than $.11$. This is an ordinary explicit limiting choice for four elementary graphs on already flat disks; it uses no existence theorem for the unknown $X$.

Let $\eta_j=1$ for the north markers and $\eta_4=-1$. Define, with $\alpha=\pi t/2$,
$$
F_t=R_\alpha X\circ P_{-\alpha}+\sum_j\eta_jb_j e_z,
\qquad g=g_0+\sum_jdb_j\otimes db_j.
$$
On a flat disk the two rotations cancel exactly, so every marker is fixed in material and spatial coordinates. There $dX$ is horizontal and orthogonal to $db_j e_z$; disjointness removes all cross terms between markers. On their complement the actual rotational invariance of $g_0$ applies. Consequently, on the entire closed material sphere,
$$F_t^*e=g\quad\hbox{for every }t\in[0,1].$$
The metric $g$ is fixed, positive and $C^2$. It need not be preserved by $P_\alpha$. The family is continuous in $C^2$ by continuity of composition of a fixed $C^2$ map with this smooth circle action. The support is greater than $.11$ and every principal curvature has absolute value at most $39/4$ at every time. Section 2 gives embeddings and the full bound $\operatorname{reach}F_t(M)\ge4/39$.

## 4. The actual image distance and the grip

Let $Y_t^\dagger$ be exactly the marked R300 reference used in R340. Its original marker height is less than $10^{-70}$. Rotations preserve the position bound, and both sets of markers are fixed. Thus, at every material point and time,
$$|F_t-Y_t^\dagger|<.06+.0001+.000001=.060101.$$
R340 gives the complete reference-image distance at the endpoints at least
$$d_*=.299771200788193418520782$$
and initial reference diameter at most $D_*=2.979727742894692521814109$. Applying the Hausdorff triangle inequality to the full compact images, and the elementary diameter perturbation bound, gives
$$
d_H(F_0(M),F_1(M))>d_*-2(.060101)>.1795,
$$
$$D<D_*+2(.060101)<3.10.$$
All short decimals here are exact rational comparison constants. The image distance is measured without rigid alignment. It is the required held witness once the fixed grip is specified.

In each flat material disk take the closed disk of radius $a/16$ centered at $(a/2,0)$, and let $H$ be their union. These disks miss all marker supports: their distance from the axis is at least $7a/16$, whereas the north supports lie within $9a/32$ and the south one within $a/32$. Every point of $H$ is fixed for the whole family. Corresponding horizontal coordinates on its north and south pieces are separated by $Z_+-Z_->2.24$, so $\operatorname{diam}F_0(H)>2.24$. The numerical inequalities follow from $.05(3.10)=.155<.1795$, $.2(3.10)=.62<2.24$ and $.03(3.10)=.093<4/39$.

## 5. Strict noncongruence under the full Euclidean group

Outside the four marker disks the Gaussian curvature satisfies $|K_G|<64$. In a marker disk its Gaussian curvature is
$$
K_G(u)=\frac{k_j^2(1-u)^5(1-7u)}{[1+k_j^2r_j^2u(1-u)^6]^2}.
$$
For $0<u<1/7$, the numerator is strictly decreasing and positive, and the denominator is increasing: their derivatives have signs determined respectively by $(1-u)^4(42u-12)<0$ and $(1-u)^5(1-7u)>0$. For $u\ge1/7$ the Gaussian curvature is nonpositive. Each disk therefore has exactly one positive local maximum, at its center, of value $k_j^2>64$. These four values are pairwise distinct. Every ambient congruence between two family members must fix the four corresponding spatial peak points individually, even if it reverses orientation.

The three north peaks are noncollinear and lie in the horizontal plane of height $Z_++h$; the south peak has height $Z_--h$. The four points are noncoplanar and fixed throughout the family. Their pointwise stabilizer in the entire Euclidean group is the identity. Section 4 shows that the endpoint images are distinct, so they are not congruent. Finally the infimum Hausdorff distance over Euclidean motions is attained: any minimizing sequence has bounded translations because its Hausdorff distances are bounded, and its orthogonal parts have a convergent subsequence. A zero infimum would give a congruence. Hence the endpoint quotient distance, and therefore $\delta_E$, is strictly positive.

This proves the sufficient condition. What remains is to construct the static $X$ in section 1; the reference bf5e formula is not such an $X$, and this result does not turn its small nonzero metric error into an exact solution.
