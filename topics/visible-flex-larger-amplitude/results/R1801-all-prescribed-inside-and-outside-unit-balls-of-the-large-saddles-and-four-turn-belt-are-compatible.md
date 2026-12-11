# R1801. All prescribed inside and outside unit balls of the large saddle disks and the four-turn belt are compatible

**A full-domain geometric check on the prescribed pieces.** Use the entire enlarged R1777 belt, including $|Y|\le1.043$, and the two true radius-$6/5$ saddle disks of R1799. Place their centers at heights $\pm H(t)$ with the upper disk pointing upward. If
$$
 H(t)\ge4.35+.45t,\qquad 0\le t\le1,                    \tag{1}
$$
then every prescribed open inside unit ball is disjoint from every prescribed open outside unit ball. In particular this holds for R1799's higher choice $H(t)=4.35+.77t$. The lower terminal height $4.80$ is allowed by this geometric test.

The proof uses all material points of both disks and of the belt, including their boundaries, and the whole continuous time interval. It is independent of the disks' allowed intrinsic clocks, vertical rotations and shape parameter functions.

This checks a necessary compatibility condition for a closed reach-one completion. The free annuli have not been supplied with such balls or a common first form. The result supplies neither their existence nor a global reach assertion.

## Disk bounds with correlated height and horizontal radius

For the upper disk use the R1799 parameters
$$
 \kappa=\frac1{36},\quad R=\frac65,\quad
 \frac18\le a\le\frac29,\quad b=-\kappa/a .
$$
Thus $a>0>b$ and $a,|b|\le M=2/9$. At material point $(x,y)$ put
$$
 \begin{split}
 A&=\sqrt{1-(\kappa+a^2)x^2},\qquad
 B=\sqrt{1-(\kappa+b^2)y^2},\\
 Q&=1-\kappa(x^2+y^2),\qquad
 f=\tfrac12(ax^2+by^2),\\
 P&=({\cal A}_{\kappa+a^2}(x),{\cal A}_{\kappa+b^2}(y),H+f),\\
 n&=(-axB,-byA,AB)/\sqrt Q .
 \end{split}                                           \tag{2}
$$
Here $\mathcal A_c$ is the integral in R1789, and $n$ is the upward outward unit normal. The elementary bounds
$$
 A^2,B^2\ge\frac89,\quad Q\ge\frac{24}{25},\quad |f|\le\frac4{25},
 \quad |\nabla f|^2\le\frac2{25}
$$
give
$$
 n_z\ge\frac5{3\sqrt3}>.962,\quad
 |n_h|^2\le\frac2{27},\quad
 Q^{-1/2}-1<.021,\quad 1-n_z<.038 .                    \tag{3}
$$
The gradient is in the actual horizontal graph coordinates. All inequalities are uniform on the complete disk.

Let $C=P-n$ be its inside unit-ball center and $\rho=|C_h|$. A useful bound keeps its height and horizontal radius linked,
$$
 \rho^2<1.54+4f,\qquad
 C_z\ge H-1.385+\rho^2/4 .                             \tag{4}
$$
To prove it, write $I_a={\cal A}_{\kappa+a^2}(x)$ and
$I_b={\cal A}_{\kappa+b^2}(y)$. Since $I_a/x\le1$ and
$I_b/y\ge B$, with the continuous interpretation at zero, the signs of $a,b$ give
$$
 \begin{split}
 \rho^2
 &\le x^2+y^2+\frac{2ax^2}{\sqrt Q}
             +2by^2 n_z+|n_h|^2\\
 &=x^2+y^2+4f
   +2ax^2(Q^{-1/2}-1)+2|b|y^2(1-n_z)+|n_h|^2\\
 &\le \frac{36}{25}+4f+
        2\frac29(.038)\frac{36}{25}+\frac2{27}
 <1.54+4f .
 \end{split}
$$
The height statement follows from $C_z=H+f-n_z\ge H+f-1$.

We will also use
$$
 |C_h|,\ |(P+n)_h|
 \le\frac65+\sqrt{\frac2{27}}<1.473 .                  \tag{5}
$$
This latter independent bound alone gives a weaker height requirement. Estimate (4) captures the favorable relation between the expanding positive-curvature direction and the disk's upward height.

## Bounds for the belt's outside ball centers

Use all R1777 notation and its inward unit normal $N$. The inside and outside centers of the belt are
$$
 U=F+N,\qquad O=F-N.
$$
Put $\alpha=|k|=|\sin\gamma|$ and $h=\sqrt{1-\alpha^2}$. The exact identity
$c=1/(\sqrt2\sin B)$ and monotonicity of $B/\sin B$ on
$[\pi/4,\pi/2]$ show that
$$
 cS\ge cB\ge\pi/4>.785,\qquad cS<1.571.                \tag{6}
$$

On a panel the outside center has height $hY+Z+k$. The R1777 error
$0\le M-\sin B\le.0001$ gives
$$
 O_z\le2\alpha+h(1.043-.785\alpha)+.0001 .              \tag{7}
$$
This also holds in every turn. Indeed its height as a function of the turn parameter is
$$
 s h u+hY-\sqrt2s\{m(u)+\sin\phi(u)\}.
$$
The derivative has the sign of
$s\{h-\sqrt2(1+\phi')\cos\phi\}$, which is nonpositive for $s>0$ and nonnegative for $s<0$, because
$\cos\phi\ge\cos B=h/\sqrt2$. Its maximum is attained at the appropriate panel endpoint, yielding the same bound.

The panel's horizontal radius is at least $A-\alpha(1.043)+h$. Hence
$$
 |O_h|\ge3.27-1.571h^2+2h-1.043\alpha .                \tag{8}
$$
On a turn its horizontal $p$ coordinate is at least
$P+\cos B$, so that
$$
 |O_h|>2.4+\sqrt2h .                                  \tag{9}
$$
This follows from $a(u)\ge0$, $\cos\phi\ge\cos B$ and
$$
 P+\cos B\ge(d-2cS)/\sqrt2+\sqrt2h>2.4+\sqrt2h .
$$

The following rounded bounds follow from (7)--(9).

| Range of $\alpha$ | Lower bound for $|O_h|$ | Upper bound for $O_z$ |
|---|---|---|
| $[0,.8]$ | $3.07$ | $1.850$ |
| $(.8,.95]$ | $2.698$ | $2.044$ |
| $(.95,.99]$ | $2.477$ | $2.023$ |
| $(.99,1]$ | $2.227$ | $2.019$ |

Here are direct checks of the bounds. On $[0,.8]$ the right side of (8) decreases, since its derivative is at most
$1.142\alpha-1.043<0$. At $.8$ it exceeds $3.07$.
The non-error part of (7) increases on this interval. Its derivative is
$$
 2-.785h-\frac{\alpha(1.043-.785\alpha)}h>0,
$$
using $h\ge.6$ and
$\alpha(1.043-.785\alpha)\le1.043^2/(4\cdot.785)<.347$.
Its endpoint value is $1.849$.

For the second and third rows use respectively $h>.312$ and $h>.141$, and the fact that $2h-1.571h^2$ is increasing on the relevant range. The fourth row follows from $2h-1.571h^2\ge0$. For the upper heights in those three rows, Cauchy--Schwarz gives respectively
$$
 \sqrt{4+.415^2}+.0001<2.044,\quad
 \sqrt{4+.29725^2}+.0001<2.023,\quad
 \sqrt{4+.26585^2}+.0001<2.019 .
$$
The turn estimate (9) is stronger than each corresponding radius entry.

## Continuous time and the four rational separation checks

The original affine clock implies that the last three ranges of $\alpha$ can only occur at
$$
 t>.7,\qquad t>.85,\qquad t>.93,
$$
respectively. The initial negative value is only $k=-.7$. To check the positive branches, use $\arcsin(.7)>.77$ and $\pi/2<1.571$. They bound the angles at those three times by $.9$, $1.22$ and $1.41$. The degree-five upper Taylor polynomial for sine is below $.8$, $.95$ and $.99$ at those three respective arguments. These are rational comparisons.

Combine (1), (4) and the table. At every time one of the following pairs $(A_*,B_*)$ applies,
$$
 (3.07,1.115),\quad
 (2.698,1.236),\quad
 (2.477,1.3245),\quad
 (2.227,1.3645).                                      \tag{10}
$$
It has the properties
$$
 |O_h|\ge A_*,\qquad C_z-O_z\ge B_*+\rho^2/4 .
$$
Also $\rho<1.473<A_*$ by (5). Therefore
$$
 \begin{split}
 |C-O|^2
 &\ge(A_*-\rho)^2+(B_*+\rho^2/4)^2\\
 &\ge A_*^2+B_*^2-.1296-2A_*\rho+
                  (1.18+B_*/2)\rho^2\\
 &\ge A_*^2+B_*^2-.1296-
             \frac{A_*^2}{1.18+B_*/2}>4 .             \tag{11}
 \end{split}
$$
The second line uses $(\rho^2-1.44)^2\ge0$. The last strict inequality holds for each of the four rational pairs (10) and can be checked by multiplying by its positive denominator. This proves separation of every upper-disk inside ball from every belt outside ball. Reflection gives the lower-disk assertion. No nearest-point pairing, common radial direction or boundary-only reduction is used.

## All the other opposite-side ball pairs

For the belt alone, R1777 proves
$$
 (U_i-U_j)\cdot N_j\ge0
$$
for any two inside centers. Since $O_j=U_j-2N_j$, projection onto $N_j$ gives $|U_i-O_j|\ge2$. Thus every inside belt ball is disjoint from every outside belt ball.

On one polar disk, use the actual graph on its containing horizontal rectangle. Its Hessian is diagonal and has norm at most
$$
 \frac{2/9}{(8/9)^2}=\frac9{32}<1 .
$$
Each of its two one-variable summands extends to the real line by continuing its second derivative constantly beyond the two endpoints. This gives a global $C^2$ graph with the same Hessian bound. Taylor's theorem shows that every open unit tangent ball avoids this global graph. An inside ball lies entirely below it, and an outside ball entirely above it, since each ball is connected and the graph separates space. All inside and outside ball pairs based on that disk are therefore disjoint. The extension is used for this proof only and adds no material to the retained disk.

Upper and lower polar opposite-side balls are separated by their vertical ranges, since $H\ge4.35$, $|f|\le.16$ and $n_z>.962$.

An upper polar outside center has height greater than
$$
 H-.16+.962\ge5.152 .
$$
Every belt inside center has height below
$$
 h(1.043+\alpha cS)+.0001
 \le1.043+1.571/\sqrt2+.0001<2.16 .
$$
Thus these centers differ vertically by more than two. Reflection handles the lower polar outside centers. These comparisons, together with (11), exhaust all opposite-side pairs among the three prescribed pieces.

## What the height reduction permits

The height profile $H(t)=4.35+.45t$ keeps the complete prescribed unit-ball data compatible while ending at $H(1)=4.80$. The original R1799 initial disk and belt placements are unchanged. Its endpoint diameter witness based on the larger terminal height does not transfer to this choice. A separate whole-image argument is needed for a future completion.

The inequalities concern the actual large disks and the entire belt. They do not control normal balls based on a connecting annulus, nor the annulus's fixed material metric. Those remain part of the complete construction.
