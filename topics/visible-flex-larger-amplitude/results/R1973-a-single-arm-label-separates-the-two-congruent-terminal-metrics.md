# R1973 A single arm label separates the two congruent terminal metrics

The two ideal ends $k=\pm .67$ in R1925 have congruent images. After fixing just **one** of the actual arm labels, however, no intrinsic $1.0026$-bilipschitz homeomorphism takes one end to the other. This persists for all sufficiently close smoothings, in particular those of R1929, R1953 and R1961 with their terminal arms. It is independent of the chosen middle motion and does not require curvature-integral conservation.

## A flat neighborhood on the long side

Use the endpoint parameters of R1925 and R1949. The polar lid of the core is a rectangle with half-widths $m=.006$ and $1.64359<M<1.64360$. The terminal long and short directions exchange. On the same upper material arm, take the label at distance $s=M$ from the pole, where s is the prescribed meridian arclength. It is at the end of the flat on the short side of one sphere. On the other it is in the interior of the long straight. Call these points P and Q respectively.

In coordinates ordered by the long and short directions, write $\phi$ for the angular extent of the long upper bend. Then
$$
 \cos\phi=(A-m)/(L-a-m),\qquad
 \ell=\cot\phi,\qquad
 n_x=(\sin\phi,0,\cos\phi).
$$
The long wall of the core has the following patch for $|s-M|<.46,\ |y|<.46$,
$$
 (m+(s-m-\phi)\cos\phi,\ y,\ H-(s-m-\phi)\sin\phi).
$$
Here the s coordinate is that of the **physical** arm on the wall translated by $n_x$. The bend of length $\phi$ precedes this straight.

For detail, $.742<h<.743$, $.842<cS<.848$ and $2.30<a<2.31$ give $3.07<A<3.09$, $Y>1.06$ and $x_*>1.23$ for $R=2.01$. Hence $\cos\phi<.81$ and $.62<\phi<.67$. The displayed straight parameter stays strictly between zero and $L-a-m$. The x coordinate is below $.006+(2.104-.62)\cdot.81<1.21$. Thus the angular clipping test does not shorten this part of the wall by R1925. Also $y_0(z)\ge O-2>.54$ because the top short straight opens outward, $.50<T<.55$ by R1941. Therefore the translated wall contains the asserted Euclidean patch about Q. Every curve starting at Q and exiting the patch has length at least $.46$. Line segments within the patch realize their Euclidean distances.

## A spherical disk on the short side

Now work at P, using its own order of long and short directions. It is $(0,M,H+1)$. Use the top vertex $(m,M,H)$ of the core. Its three outer normal generators are $n_x$, $n_y=(0,\sin T,-\cos T)$ and $e_z$. The unit lift contains the spherical sector based at that vertex in directions
$$
 n=(\sin\alpha\cos\theta,\sin\alpha\sin\theta,\cos\alpha),
 \qquad 0\le\theta\le\pi/2,\quad 0\le\alpha<\phi.
$$
Indeed the coefficients of $n_x,n_y$ are nonnegative from the horizontal components. The remaining vertical coefficient is
$\cos\alpha-\sin\alpha\cos\theta\cot\phi+\sin\alpha\sin\theta\cot T>0$.
R1925 ensures that the whole lift is present.

Take the spherical disk of radius $b=.18$ about the direction $(\alpha,\theta)=(.26,\pi/4)$. It is strictly inside this patch since
$$
 .26+.18<\phi,\qquad
 \arcsin(\sin(.26)/\sqrt2)>.18.
$$
The second number is the distance to either side great circle. Its centre U is at intrinsic distance at most $.006+.26$ from P by going across the top and out on the spherical patch. The whole disk is thus within $.446$ of P. Its boundary circle has length $2\pi\sin b$, and its points have intrinsic distance b from U. In fact a path leaving the disk must already travel at least b before first exit.

## Circumference comparison

Let $K=1.0026$. If a K-bilipschitz map sends P to Q, it takes the closed disk into the flat patch because $.446K<.46$. Its boundary there is a Jordan curve enclosing the image of U, and lies at Euclidean distance at least $b/K$ from that point. By radial projection the length is at least $2\pi b/K$. But it is at most $2\pi K\sin b$. This contradicts
$$
 K^2\sin b\le K^2(b-b^3/6+b^5/120)<b .
$$
In fact the same inequalities permit moving the image of P by intrinsic distance $.01$ from Q.

For close smoothings the intrinsic spaces converge to these limiting spheres with distortion tending to one. For example use the short normal graph maps from R1929. The graph heights and normal errors go uniformly to zero. In local $C^{1,1}$ charts this gives almost everywhere derivatives differing from the reference derivatives by $o(1)$, using the bounded normal derivative. Equivalently the graph heights have Lipschitz norm tending to zero there, which gives the same length comparison along all rectifiable paths. The actual prescribed labels converge to P and Q. The strict circumference and containment inequalities therefore persist. The end variations of R1953 and R1961 vanish at the matched terminal times and the area registrations keep the arms fixed.

The obstruction also allows altering the complementary surfaces while retaining these local patches and the indicated short connecting paths. It forces a change in the endpoint geometry or its prescribed correspondence even if every intermediate area and curvature target could be met. A congruence exchanging the two spatial axes does not supply the required material map.
