# R1430. An exact negative-curvature receiver with positive charge for every pair of times

Use the outward convention $S=dN$ in the tangent plane. Use the common material orthonormal frame induced by the positively oriented coordinate axes when comparing shape operators. A fixed orthogonal placement transforms the normal along with the frame. Let $\mu>0$, $E=\operatorname{diag}(a,-a^{-1})$ for $a>0$, and put
$$
d=x^Tx,\quad t=Ex,\quad h=x^TEx,\quad c=\operatorname{tr}E,\quad k=1+d,\quad W=k-|t|^2=1-ch .
$$
On $W>0$ the following spatial disk and normal are real analytic in the parameter and the material point, including $a=1$:
$$
 F_h=2[(1+d/3)x-2ht/3]/\mu,\quad
 F_z=-{4h\over3\mu}{1+\sqrt W+W\over1+\sqrt W},\qquad
 N=(2\sqrt W\,t/k,1-2|t|^2/k).
$$
For $c\ne0$, $F_z=4(W^{3/2}-1)/(3\mu c)$. The identity
$xx^T+tt^T-hE=dI$ follows by multiplying the two diagonal entries of $E$, whose product is $-1$. Hence
$$
 dF={2\over\mu}\binom{kI-2tt^T}{-2\sqrt W\,t^T},\qquad
 (dF)^T dF=4k^2I/\mu^2 .
$$
Here and below $dF$ is the actual spatial differential. Direct differentiation of $N$, using $E^2=I+cE$, gives
$$
 S={\mu\over k^2\sqrt W}(WE+ctt^T),\qquad K=-\mu^2/k^4.
$$
Equivalently the second formula follows by conformal curvature. At the pole the eigenvalues are $\mu a,-\mu/a$. A material circle of Euclidean radius $y$ has proper radius $s=2(y+y^3/3)/\mu$, circumferential radius $r=2y(1+y^2)/\mu$, and $dr/ds=(1+3y^2)/(1+y^2)$. In the orthonormal polar frame write the entries of $S$ as $\ell,m,n$ and $p=dr/ds$. Then $F_{ss}=-\ell N,\ F_{sq}=pT-rmN,\ F_{qq}=-rpU-r^2nN$. These formulas supply both full boundary jets on every actual circle.

**All two-state differences.** Let $v=(-x_2,x_1)$, $P=e_1e_1^T+vv^T,\ Q=e_2e_2^T+vv^T$. Since $tt^T-hE=vv^T$, $M=WE+ctt^T=aP-a^{-1}Q$, with $\det M=-W$. At a fixed material point simultaneously diagonalize $P,Q$ by a fixed congruence: whiten $P+Q>0$, then orthogonally diagonalize $P$. On every connected positive-$W$ parameter interval the diagonal entries $u>0>v_2$ of the image of $M$ satisfy $u',v_2'>0$ in log parameter $\xi=\log a$, because $M'=aP+a^{-1}Q>0$. After dividing by $\sqrt W$ the entries are a common positive constant times $\sqrt{u/(-v_2)},-\sqrt{(-v_2)/u}$. Each has strictly positive derivative. Thus $\partial_\xi S>0$. The determinant of this derivative follows by polarizing the two-by-two determinant and using $(\det M)'=-W'$:
$$
 \det(\partial_\xi S)={\mu^2\over k^4}
 \left({\det M'\over W}+{(W')^2\over4W^2}\right)
 \ \ge {\mu^2\over k^5}.
$$
Indeed $M'\ge\operatorname{diag}(a,a^{-1})$, so $\det M'\ge1$, and $W\le k$. For any $b>a$ with $W>0$ throughout, integration in $\xi$ gives
$$
 S_b-S_a>0,\qquad \det(S_b-S_a)\ \ge\ {\mu^2\over k^5}\log^2(b/a).
$$
For completeness, $\sqrt{\det T}=\frac12\inf_{B>0,\det B=1}\operatorname{tr}(BT)$ on positive matrices by arithmetic-geometric mean and the attaining $B=\sqrt{\det T}\,T^{-1}$; thus the square root of the determinant is superadditive under this integral.

**A simultaneous north/south input.** Keep the R1426 northern disks with parameter $a\in[10/17,17/10]$, radius $13/30$, and set the southern parameter $b=a^2$ in the present disk, $\mu=7/5,\ y\le4/25$. Place the southern disk by $\widetilde F=(0,0,-1.03)-F,\ \widetilde N=-N$, with common support center $o=(0,0,-.37)$. Each of these material patches has a single metric throughout this entire motion. The intermediate annulus is free. The following bounds include every parameter and point of the patches. They use only rational outward comparisons and the already proved northern R1426 bounds.

For the southern patch $\|E\|\le2.89,\ |t|^2<.214,\ |c|<2.55,\ |h|<.074,\ 1\le k<1.026,\ .786<W<1.026$, hence $.886<\sqrt W<1.013$. The shape formula gives $\|S\|\le1.4(1.013\cdot2.89+2.55\cdot.214/.886)<5$. The horizontal Jacobian is positive definite, with eigenvalues $>(2/1.4)(1-2\cdot.214)>.81$, so the horizontal projection is injective by integration along line segments. The formulas give $|F_h|<.265,\ |F_z|<.107$. Thus the whole southern patch lies in $B(o,.813)$, and has world height below $-.923$. The north has height above $-.535$ and lies in $B(o,.87)$. Cross-patch distances exceed $.388>2\cdot.18$.

To check physical support use
$$
 F\cdot N={4h\over3\mu}
 \left[{\sqrt W(3+d-2|t|^2)\over k}
 -{1+\sqrt W+W\over1+\sqrt W}(1-2|t|^2/k)\right].
$$
The first term in brackets is between $2.21$ and $3.066$, and the second between $1.40\cdot.572$ and $1.511$. The absolute value of the bracket is less than $2.27$. Here $(1+w+w^2)/(1+w)=w+1/(1+w)$ and $N_z>.572$. Consequently $|F\cdot N|<.161$ and $(\widetilde F-o)\cdot\widetilde N=F\cdot N+.66N_z>.21$.

For any two points of the southern disk, take a minimizing geodesic of the complete plane metric $4(1+|x|^2)^2|dx|^2/\mu^2$. It stays in the material disk: in proper polar distance the metric is $ds^2+r(s)^2dq^2$ with $r'>0$; $s$ cannot have an interior positive maximum along a nonconstant geodesic by its geodesic equation. The path through the pole bounds its length by $2s(4/25)<.462<\pi/5$. Its unit speed image $\gamma$ has acceleration bounded by $5$. For either tangent ball with center $O=\gamma(0)\pm N(0)/5$, set $H=(|\gamma-O|^2-1/25)/2$. Then $H(0)=H'(0)=0$, and $H''\ge 1-5|\gamma-O|\ge-25H$. Convolution with $\sin(5t)/5\ge0$ on this length yields $H\ge0$. Thus both tangent-ball inequalities of radius $1/5$ hold throughout this disk. The R1426 north radius is $.18$; mixed pairs have distance exceeding twice this radius. This proves both-point inequalities of radius $.18$ on the union of the two specified patches. Any completed shoulder must also control its own and its mixed pairs.

The R1427 southern scalar contribution is positive for *every* unequal pair of times. Pointwise support, area and the determinant inequality give
$$
 \int_{\rm S}(\sigma_0+\sigma_1)\det(S_1-S_0)\,dA
 \ \ge\ 1.68\,{\pi\over2}\,[1-(1+(4/25)^2)^{-2}]\log^2(b_1/b_0).
$$
At the extreme northern pair $10/17,17/10$, the two real patches' contributions at the fixed center sampled by $128\times128$ polar midpoint quadrature are about $-5.05632,+2.56132$. This last numerical measurement identifies the remaining scalar demand; in addition the two vector conditions and all collar jets still have to match. The theorem constructs an embedded common-metric moving receiver disk, together with rigorous two-patch geometry and strictly positive supplied charge, without asserting a closed joint metric on the remaining annulus.

The file `explicit_negative_flexible_cap.js` returns $F,N,dF,d^2F,dN,S$, the full rim and an independent floating spatial Gram/shape/Gauss scan. For example `node explicit_negative_flexible_cap.js 2.89 .16 64 128 1.96` uses the compass endpoint of the particular southern disk above.

## Complete independent physical execution

Root independently verified the differential identity, the simultaneous-congruence order proof, determinant derivative, rational geometry bounds and the short-geodesic two-ball argument. Root also executed every original quadrature at32/64/128 with both the extreme and the nearby parameter pair, together with full64×128 Cartesian/second-form scans at b=100/289,1,289/100, using K0=49/25. The source `explicit_negative_receiver_comparison.js` contains this complete cold budget and imports only this negative cap and the unchanged R1421 `explicit_flexible_cap.js`.

|Polar quadrature in each quadrant|Northern parameters|North charge|South charge|Positive/negative ratio|
|---:|---|---:|---:|---:|
|32×32|10/17 →17/10|−5.052406443753593|2.561405954887305|.5069675180337144|
|64×64|10/17 →17/10|−5.055533707911022|2.561335691783913|.5066400185950443|
|128×128|10/17 →17/10|−5.056317296349427|2.561318125684051|.5065580294047761|
|32×32|1 →1.02|−.0014913282200849619|.0006497100282997434|.43565864277866945|
|64×64|1 →1.02|−.0014919829940288868|.0006497041204976672|.43546348926084877|
|128×128|1 →1.02|−.001492146826310583|.000649702643563547|.43541468715245224|

The two reciprocal extreme scans gave sampled C4.2692246789234085, Gram discrepancy≤6.661338147750939e−16, Gauss discrepancy≤1.7763568394002505e−15 and actual-second-form discrepancy≤2.6645352591003757e−15. At b=1 these were C1.4,6.661338147750939e−16,1.9984014443252818e−15 and6.661338147750939e−16. The first scan's signed reciprocal-pair eigenvalue is negative because b<1; the theorem orders the parameters before taking S_b−S_a. This is not an exception to the positive-order result.

All vector and trace receipts also return from the same cold comparison. At the finest extreme pair, northern z moments are−3.027656748213715 and−3.027656748213714, southern z moments−1.9403925194576241 and−1.9403925194576244, and the southern trace integral1.2107810852183871. Thus the single proposed south disk does **not** meet the closed moment identities, in addition to its insufficient scalar contribution. The lower analytic charge bound is a theorem; the listed quadratures are finite measurements and do not certify equality of charges.

The entire cold closure is `computations/reverse_6b811939/circle_front/explicit_negative_flexible_cap.js`, `explicit_negative_receiver_comparison.js`, and the unchanged positive-cap parent. Run `node explicit_negative_receiver_comparison.js` in that directory. The independent execution completed all six original integral cases and all three scans in1.810seconds. No saved numerical state is needed. A larger or differently placed receiver is a new input and cannot inherit these particular two-patch bounds without its own proof.
