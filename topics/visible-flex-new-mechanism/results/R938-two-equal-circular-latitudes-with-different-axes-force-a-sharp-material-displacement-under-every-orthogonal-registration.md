# Two equal circular latitudes with different axes give a sharp material displacement bound against the full orthogonal group

**Status: proved.** Let two material circles on a surface have initial spatial positions
$$
 X_i(v)=C_i+Rv,\qquad v\in V_i=n_i^\perp,\quad |v|=1,\qquad i=1,2,
$$
where $R>0$ is common and the $n_i$ are unit vectors. Suppose that at another time their same material points have positions
$$
 Y_i(v)=C_i-Rv.
$$
Thus the two circles each undergo their true material half-turn; their actual rotation axes may be different. Put
$$
 l=|C_1-C_2|,\qquad
 \theta=\arccos|n_1\cdot n_2|\in[0,\pi/2].
$$
For the entire surface, after optimizing over **all** $Q\in O(3)$ and all translations $b$,
$$
 \boxed{\quad
 \delta_{\rm mat}\ \ge\ \min\{l,\ 2R\sin(\theta/2)\}.
 \quad} \tag{1}
$$
The circles need not lie on spatial mirror planes of the free bridge. The bridge need not have any spatial symmetry. The statement concerns the actual material correspondence at the two selected times; it does not assert that a complete common-metric bridge exists.

## 1. Paired points keep the translation in the correct place

Fix $Q,b$ and set $a_i=(Q-I)C_i+b$. The errors on antipodal material points of circle $i$ are
$$
 a_i+R(Q+I)v,\qquad a_i-R(Q+I)v .
$$
Their squared average is
$$
 |a_i|^2+R^2|(Q+I)v|^2. \tag{2}
$$
In particular, translation cannot remove the largest linear error on either circle. We use (2) again below on the same circle that has the large center error; the two contributions may not be assigned to different circles.

## 2. Proper orthogonal registrations

Let $\det Q=1$. Write $Q$ as rotation by $\psi\in[0,\pi]$ about a unit vector $a$. With $c=\cos(\psi/2)$ and $s=\sin(\psi/2)$,
$$
 (Q+I)^T(Q+I)=4(c^2 I+s^2aa^T).
$$
Its operator norm restricted to $V_i$ is therefore
$$
 \|(Q+I)|_{V_i}\|_{\rm op}
   =2\sqrt{1-s^2(a\cdot n_i)^2}.
$$
The largest eigenvalue of $n_1n_1^T+n_2n_2^T$ is $1+|n_1\cdot n_2|$. Consequently
$$
 \min_i(a\cdot n_i)^2
 \le\frac{(a\cdot n_1)^2+(a\cdot n_2)^2}{2}
 \le\frac{1+\cos\theta}{2}.
$$
Taking the larger of the two circle errors in (2) gives
$$
 \sup_{i,v}|QX_i(v)+b-Y_i(v)|
 \ge2R\sin(\theta/2). \tag{3}
$$
This lower bound also covers the identity rotation. The center errors were not needed for the proper part.

## 3. Improper orthogonal registrations

Let $\det Q=-1$ and write $Q=-U$, where $U$ is a proper rotation by $\psi$ about $a$. Now $Q+I=I-U$ has singular values $2s,2s,0$. Every two-dimensional circle plane intersects $a^\perp$ in at least a line. Thus
$$
 \|(Q+I)|_{V_i}\|_{\rm op}=2s
$$
for **each** $i$, regardless of either normal.

The center errors obey
$$
 |a_1-a_2|=|(Q-I)(C_1-C_2)|
           =|(U+I)(C_1-C_2)|\ge2lc.
$$
At least one of the two circles, say $i$, therefore has $|a_i|\ge lc$. On this same circle choose a unit direction in $V_i\cap a^\perp$ and use its antipodal mate. Formula (2) gives
$$
 \sup_{j,v}|QX_j(v)+b-Y_j(v)|^2
 \ge l^2c^2+4R^2s^2
 \ge\min\{l^2,4R^2\}. \tag{4}
$$
Combining (3) and (4), and observing $2R\sin(\theta/2)\le2R$, proves (1). No restriction to orientation-preserving ambient registrations has been made.

## 4. An even finite set of genuine material witnesses

Suppose each circle supplies $N$ equally spaced material points with $N$ even. The angular offsets of the two grids are arbitrary. Every unit direction in its circle plane has a grid direction within $\pi/N$, and its antipode also belongs to the grid. For any linear map $A$ from a plane, a nearest grid point to a largest right singular direction satisfies
$$
 |Av|\ge\|A\|_{\rm op}\cos(\pi/N).
$$
Repeating the two proper and improper arguments gives the finite-witness bound
$$
 \boxed{\quad
 \delta_{{\rm mat},N}\ge
 \min\{l,\ 2R\cos(\pi/N)\sin(\theta/2)\}.
 \quad} \tag{5}
$$
For the improper case the squared bound before minimization is
$l^2c^2+4R^2\cos^2(\pi/N)s^2$ on one and the same selected circle. Four equiangular points only give the weaker cosine factor $1/\sqrt2$; it is unnecessary to discard the remaining angular information when more real points are available.

If each initial and final witness has spatial error at most $\eta$ from its displayed ideal point, the corresponding actual lower bound loses at most $2\eta$. This follows uniformly in $Q,b$ from orthogonality and the triangle inequality. Directed position bounds may be inserted here without changing the registration argument.

## 5. A useful sharp arrangement

If the line $C_1C_2$ is an acute bisector of the two unoriented normal lines, rotate ambient space through $\pi$ around that center line. This fixes both centers and gives maximum error $2R\sin(\theta/2)$ on the union of the two circles. Whenever $l\ge2R\sin(\theta/2)$, (1) is therefore the exact best maximum error **on those two circles**. Additional surface points can increase the actual full-surface discrepancy.

In particular, orthogonal normals and $l\ge\sqrt2R$ give
$$
 \delta_{\rm mat}\ge\sqrt2R. \tag{6}
$$
For the proposed physical geometry $R=1$, $C_\pm=(0,0,\pm1.32)$ and
$n_\pm=(1,0,\pm1)/\sqrt2$, this is $\sqrt2$. If an actual complete carrier subsequently satisfies $D<4.64$, then
$$
 .3D<1.392<\sqrt2.
$$
There is also a finite robust witness: $N=32$ points on each genuine circle give
$\delta_{{\rm mat},32}\ge\sqrt2\cos(\pi/32)>1.4>1.392$.
The last strict comparison follows already from $\pi/32<.1$, $\cos x\ge1-x^2/2$ and $1.4^2<2(.99)^2$; it does not depend on a floating singular-value fit.

This implication pays the material amplitude only. A complete $C^2$ family, one fixed metric, the full normal tube, genuine image change and reproducible refinement remain separate obligations. A convex connecting body with these two circles cannot be used to bypass those obligations: its metric is not automatically rotational. The purpose of (1) is to permit genuinely different hard input, without requiring a strongly nonround northern donor merely to create the material amplitude.

## Relation to the ongoing construction

This result strengthens the two-circle second-moment argument by retaining the largest error around each actual circle and treating the improper group separately. It complements the [single-pole and movable-receiver theorem](R938-one-nonround-smyth-pole-and-a-round-receiving-cap-suffice-for-the-macroscopic-material-mark-and-a-changing-image.md), whose different hard hypotheses remain useful for its original carrier. The new circles impose no Smyth disk or nonumbilic-pole requirement for (1).

For a static carrier with a global intrinsic circle action, choosing material phase $\pi$ supplies exactly the correspondence above. A separate fixed mark may establish $\delta_{\rm E}>0$ at another phase in the same continuous family; that mark must retain its own common-metric and uniform-tube proof. The present theorem supplies no missing free annulus.
