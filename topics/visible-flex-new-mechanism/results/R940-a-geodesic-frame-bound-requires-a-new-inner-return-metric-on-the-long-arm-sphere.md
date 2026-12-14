# A geodesic frame bound requires a new inner return metric on the long-arm sphere

**Proved.** The two chord tests on the common disk of the [symmetric plates](R940-complete-round-sleeves-from-590-and-two-variable-width-plates-leave-one-disk-to-fill-on-the-long-arm-sphere.md) do not suffice. With two small rectangles kept on the facing plates, a completion at the last pose must change one of **three intrinsic distances** by more than the relative length allowance corresponding to $20$ ppm of common metric error. This holds for the actual initial spheres, also after [fixing both Gauss curvature masses](R940-both-Gauss-curvature-masses-and-all-parallel-volumes-are-fixed-on-the-long-arm-sphere.md). The obstruction allows an arbitrary last surface off those two rectangles. It concerns the particular initial metric and the specified registration of the rectangles.

A useful additional term comes from keeping track of the tangent **perpendicular** to the geodesic. Merely requiring space curvature at most the inverse tube radius would miss this term.

## 1. Paying for a turn of the whole frame

On a closed $C^2$ surface of reach at least $R$, take a unit speed shortest geodesic $\gamma$ of length $l$ between two points with chord length $d>0$. Let $e$ be its unit chord direction. Use the unit tangent $T$, a continuous unit normal $N$ and the perpendicular tangent $B=N\times T$. Set
$$
            u=e\cdot T,\qquad v=e\cdot N,\qquad w=e\cdot B .
$$
The frame equations along the geodesic give
$$
          \sqrt{(u')^2+(w')^2}\le |v|/R ,
$$
because $T',B'$ are normal with squared lengths summing to $|N'|^2$. Write $f(A)=A-\sin A$. Where $|v|>0$,
$$
 \frac{1-u}{|v|}\ge\sqrt{\frac{1-u}{1+u}},
 \qquad
 \frac{1-u}{|v|}\ge\frac{|w|}{\sqrt{1-w^2}} .
$$
The second inequality follows by squaring, with residual $(1-u-w^2)^2$ after clearing the denominators. Thus
$$
       l-d=\int(1-u)\,ds
       \ \ge\ R\, \operatorname{length}\left(s\mapsto
             (f(\arccos u),\sqrt{1-w^2})\right).                          \tag{1}
$$
The formula also holds at degenerate angles. For example truncate both scalar derivatives at a finite threshold, integrate the resulting vector bound, and let the truncation grow. At $v=0$ both $u',w'$ vanish. The truncated primitives converge uniformly.

Split at a maximum of $u$, where $u\ge d/l$ and $\sqrt{1-w^2}\ge d/l$. At each endpoint measure the angle $\alpha$ of the tangent with $e$ and set $\beta=\arccos |w|$. Equivalently, use the inward path tangent and the inward chord at each end. With $p=d/l$, (1) gives
$$
 l-d\ \ge\ R\!\sum_{\rm ends}
     \sqrt{\big(f(\alpha)-f(\arccos p)\big)_+^2+
                                  (p-\sin\beta)_+^2}.                     \tag{2}
$$

## 2. Three distances at the inner return

Use the coordinates of the symmetric plates. Set
$$
   x=4.29,\quad h=H-b=1.395,\quad c=3.405,\quad t=.65,\quad s=.049,
   \qquad L_*=2(x-c)+\pi h .
$$
In each end frame keep the closed rectangle
$$
         4.24\le x'\le5.00,\qquad |u'|\le .05,\qquad y=h
$$
of the limiting inside face, using the actual rigidly transported smoothed patch for each finite construction. These rectangles fit strictly within the available flat widths in Section 3 of the symmetric plates proof. Take the trims there outside these rectangles. In the limiting first pose their central marks $P,Q$ at $(x,0)$ and extensions $P',Q'$ at $(x+t,0)$ have distances
$$
        d_0(P,Q)=L_*,\qquad d_0(P',Q)=d_0(P,Q')=L_*+t .                   \tag{3}
$$
Indeed the slot projection (3) of the [inner-return comparison](R940-a-common-disk-of-area-over-28-on-the-long-arms-with-both-inner-returns-and-all-parallel-volumes.md) with $a=\pi/2$ on both sides gives the lower bounds. These are attained on the plane $u'=0$ by the inside straight portions and the semicircle of radius $h$ centered at $(c,0)$ in the initial radial and axial coordinates. This path belongs to the limiting sphere because its feet are the corresponding straight and circular slot edges of the center set. The added plates stay at the same axial heights and do not shorten any of these normal segments. The actual first distances converge to (3) by first jet convergence in transverse charts.

At the last pose $q=.63$ consider any replacement surface that preserves the two marked rectangles and has reach at least $.992$. We show that for all sufficiently accurate constructions its intrinsic distances must violate at least one inequality in
$$
 \begin{split}
 l=d_1(P,Q)&\le L_*+.000130,\\
 d_1(P',Q),\ d_1(P,Q')&\ge L_*+t-.000141 .                              \tag{4}
 \end{split}
$$
Here and below the second line constrains each of the two distances.

The actual rectangles tend to the limiting planes in $C^2$. In fact they are in compact subsets of the plane interiors, and the taper adjustment near $u'=0$ changes a constant plane height discrepancy $o(\epsilon^4)$ over width at least $\epsilon^2$ with the derivative bounds there. The two marked geodesic segments of length $s$ from the ends of a minimizing path from $P$ to $Q$ therefore stay in these patches. This uses the margin $.05>s$ from each base point to the nearest boundary. They are straight up to $o(1)$ in the end frames.

Write $\omega$ for the initial angle of this path with the **negative** radial direction of the upper arm. By (4) the distance from $P'$ to $\gamma(s)$ is at least $s+t-.000271$. A straight parameter segment in the rectangle has actual length at most
$$
              \sqrt{s^2+t^2+2st\cos\omega}+o(1).
$$
The entire parameter segment stays in the rectangle by convexity. Thus
$$
       \omega\le\arccos\!\left(1-
              \frac{.000271(2(s+t)-.000271)}{2st}\right)+o(1)<.110 .
$$
The same applies at the other end with the path reversed.

The limiting chord and the reference angles with respect to the negative radial tangent are
$$
 \begin{aligned}
 d_*&=2\sqrt{h^2+x^2\sin^2 q},\\
 \alpha_*&=\arccos(2x\sin^2 q/d_*),\\
 \beta_*&=\arccos(2x\sin q\cos q/d_*).
 \end{aligned}
$$
Here $5.77370<d_*<5.77372$, $\alpha_*>1.0288$, $\beta_*<.7851$ and $6.15252<L_*<6.15253$. Consequently in (2) one has $\alpha>.918$, $\beta<.896$, $p>.938$, $\arccos p<.354$, and $l-d<.380$. The right hand side of (2) exceeds
$$
       2(.992)\sqrt{.116^2+.157^2}>.387 ,
$$
since $f(.918)-f(.354)>.116$ and $.938-\sin(.896)>.157$. These numerical comparisons follow by direct substitution using the alternating series for sine and cosine through degree 16 with next-term bounds. The resulting contradiction proves the claim with strict margins.

## 3. Implication for the degree of accuracy

If the actual initial and last metrics lie within relative error $e$ of a single common metric, their distances differ by factors at most $\lambda=\sqrt{(1+e)/(1-e)}$ in both directions. For $e\le .000020$,
$$
       (\lambda-1)L_*<.000124,\qquad
        (1-1/\lambda)(L_*+t)<.000137 .
$$
Taking the previous construction sufficiently accurate, (3) would imply (4). Its actual diameter tends to $2b+\sqrt{6.30^2+4H^2}>9.92$, so the requested tenth-diameter tube at the last pose also suffices. In particular neither an exact completion nor one at one ppm can retain this initial sphere and both rectangles. The common disk itself has its exact metric throughout. The freedom that matters lies in the initial distances **through its complement**, or in releasing the inward portions near $x=4.29$.
