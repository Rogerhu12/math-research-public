# The true initial distance passes both chord tests on an entire connected disk from one radial tip to the other

**Proved.** Use the shorter clock $0\le q\le .63$ of the [tip-to-tip installation](R940-one-fixed-disk-from-tip-to-tip-of-the-long-radial-arms-with-a-saddle-strip-through-the-pinched-core.md). It gives a $C^2$ motion of embedded spheres with
$$
 D_0<9.9304,\qquad \inf\operatorname{reach}>1,\qquad
               \delta_{\rm mat}>3.052,\qquad \delta_{\rm E}>.487.
$$
The rigid ends and the saddle strip can be retained on a connected closed disk $D$ with both tips inside. Write $d_0$ for intrinsic distance on the **whole actual initial sphere**, and $c_q(P,Q)$ for the Euclidean chord of the given marked motion. For **all** $P,Q\in D$ and **all** $q$,
$$
 c_q(P,Q)\le d_0(P,Q),\qquad
 d_0(P,Q)\le 2\arcsin(c_q(P,Q)/2)\quad\text{if }c_q(P,Q)<2 .             \tag{1}
$$
The disk has exactly the same metric throughout the motion. Thus even chains of arbitrary hard points obey the comparisons with this one distance. In particular the proposed distance comes from the actual initial surface across the remaining region. This is a necessary test for a replacement using the initial metric. We have no bound on its actual strain in the free disk.

## 1. An initial distance estimate for the two long rigid passages

First use the limiting [radial arms](R940-a-twisted-strip-with-two-long-radial-ends-and-a-true-tube-has-over-six-units-of-tip-chord-gain.md), with $b=1.005,H=2.4,L=6.30$. At the two ends use the curves (2) of the installation. Write a point as $x n_{\pm q}\pm y E$, with $y$ positive. Its outward normal is $\sin T\,n_{\pm q}\pm\cos T\,E$. In coordinates $(x,y,T)$ these curves consist of
$$
\begin{array}{ll}
 (b+b\sin T,H+b\cos T,T),&-\pi/2\le T\le0,\\
 (x,H+b,0),& b\le x\le b+L,\\
 (b+L+b\sin T,H+b\cos T,T),&0\le T\le\pi/2.
\end{array}                                                             \tag{2}
$$
For an opposite pair $(x,y,T),(x',y',T')$, the largest squared chord over the clock is
$$
            d^2=(y+y')^2+(x-x')^2+4xx'\sin^2(.63).
$$
We show that the initial distance is **strictly greater** than $d$ unless $x=x'=0$.

Take an initial shortest path and split it at a crossing of axial coordinate zero. The radial coordinate of this crossing projected on $n_0$ is a number $\rho\le 2b$, by the true waist bound of the radial arms proof. Each portion has length at least $H>\pi/2$. With $a\in[-\pi/2,\pi/2]$, project the portion from this crossing to the upper endpoint onto $\sin a\, n_0+\cos a\,E$, and analogously with $-E$ at the lower endpoint. The tangent at the endpoint must make angle at least
$$
             g(T,a)=\big|\pi/2-|T-a|\big|
$$
with that projecting direction. Its curvature is bounded by one, so the length exceeds or equals
$$
                y\cos a+(x-\rho)\sin a+f(g(T,a)),\qquad
                     f(u)=u-\sin u .
$$
Indeed integrate the cosine bound over the last arclength $g$. One can use this argument first on the smooth initial approximations of the installation, with their actual normals and crossing points. The estimates then pass to the limit since the surfaces converge in $C^1$ charts, with the waist bound holding up to $o(1)$ by compactness. This avoids any regularity assumption on shortest curves on a nonsmooth join.

Define
$$
 J_a(x,y,T)=y\cos a+(x-2b)\sin a+f(g(T,a)).
$$
For any $a,a'\in[-\pi/2,\pi/2]$ with $a+a'\ge0$, the sum of the sines is nonnegative. The initial distance is therefore at least $J_a+J_{a'}'$.

When both horizontal coordinates are at most $2.5$, take both angles zero. On the first arc put $t=T+\pi/2$. Then $x=b(1-\cos t)$ and $g=t$. For $t>0$ we have
$$
       x^2\le b^2t^4/4<9.6 f(t),
$$
by $f(t)\ge t^3/6-t^5/120$. On the straight part $2(y+y')f(\pi/2)\ge 2(2H+b)(\pi/2-1)>2.5^2$. Since $(x-x')^2+4xx'\sin^2(.63)\le x^2+x'^2$, squaring $J_0+J_0'$ proves the strict assertion except at the two axis endpoints.

For the rest, divide the arcs into eight equal angular intervals each and the straight interval into 48 equal parts. Use angles $a=k\pi/36$ with $-18\le k\le18$. On every rectangle of intervals needed, one pair of angles with $k+k'\ge0$ gives
$$
               J_a+J_{a'}'-d>.035
$$
at all four corners. For fixed angles this expression is concave in each straight coordinate. Along a circular coordinate its second derivative is at most $2b+1$ in distributions. The projected term costs at most $b$, and the negative chord norm at most $b$ by convexity of the norm and the acceleration bound. The $f$ term costs at most one. At $T=a$ it has a downward corner, and where $g=0$ its derivative is continuous. Thus linear interpolation along the two coordinates costs at most $2(2b+1)(\pi/16)^2/8<.030$, giving strict slack throughout.

Here is a complete rational check of the finite step. Number vertices from zero. Rectangles with larger interval index below 19 are already covered by the $2.5$ comparison. Trigonometric arguments have absolute value at most $\pi/2$. Use $\pi$ to within $10^{-15}$ and alternating series through degree 20 or 21. The errors in the computed coordinates and each $J$ before rounding are below $10^{-12}$ by the next term and the elementary derivative bounds. Round each $J$ down by at least one additional unit of $10^{-8}$. For the chord, coordinate errors after flooring are less than two such units each. Moving both endpoints costs less than six units in the chord. The sine in the squared chord formula is bounded above after adding two units. Clamp the floored horizontal coordinates to zero in the product if necessary. Flooring the product term and then its square root costs less than two further units. The displayed twelve-unit allowance suffices.

```python
from fractions import Fraction as F
from math import factorial as fact, isqrt
pi = F(3141592653589793,10**15)
H, L, b = F(12,5), F(63,10), F(201,200)
M = 10**8
def trig(x,j):
    return sum((-1)**k*x**(2*k+j)/fact(2*k+j) for k in range(11))
def sn(x):
    return trig(x,1)
def cs(x):
    return trig(x,0)
def floor8(x):
    return (M*x)//1
vx, vy, bounds = [], [], []
for i in range(65):
    if i <= 8:
        t = (i-8)*pi/16
        x, y = b+b*sn(t), H+b*cs(t)
    elif i < 56:
        t = F(0)
        x, y = b+L*(i-8)/48, H+b
    else:
        t = (i-56)*pi/16
        x, y = b+L+b*sn(t), H+b*cs(t)
    vx.append(floor8(x))
    vy.append(floor8(y))
    row = {}
    for k in range(-18,19):
        a = pi*k/36
        g = abs(pi/2-abs(t-a))
        row[k] = floor8(y*cs(a)+(x-2*b)*sn(a)+g-sn(g))-1
    bounds.append(row)
def chord(i,j):
    s = floor8(sn(F(63,100)))+2
    D = (vy[i]+vy[j])**2+(vx[i]-vx[j])**2
    D += (4*max(vx[i],0)*max(vx[j],0)*s*s)//(M*M)
    return isqrt(D)+12
def passes(i,j):
    tests = [(u,v,chord(u,v)) for u in [i,i+1] for v in [j,j+1]]
    for k in range(-18,19):
        for l in range(-k,19):
            if all(bounds[u][k]+bounds[v][l]-d > 3500000 for u,v,d in tests):
                return True
    return False
count = 0
for j in range(19,64):
    for i in range(j+1):
        assert passes(i,j)
        count += 1
assert count == 1890
```

## 2. The center line is an initial geodesic

Use the actual assembly at fixed sufficiently large $N$, writing $\epsilon=2H/N$. The tip-to-tip center line consists of (2) with the smoothing and flat entrances of the installation, joined by the middle path of the longitudinal strip. It is a single initial unit speed geodesic in arclength. On the rigid arms this follows from reflection across the initial plane of the two arms. The original distance, radial convolution, terminal spherical graphs and center cutoff on the rigid side have that symmetry in a neighborhood of the center line. In the flat channel the center is straight. On each axial piece it is the unit speed geodesic of the [longitudinal joint](R940-a-longitudinal-twist-between-two-flat-seats-has-sharp-unit-curvature-cost.md). The ends agree on flat open sets.

Every center subarc of length $s<\pi$ uniquely minimizes on the whole initial surface. Here is a useful direct verification. Write $\gamma$ for this unit speed subarc and $\eta$ for a competitor on the same interval with constant speed and length $l$. By the normal ball inequality and the Dirichlet inequality on an interval,
$$
 \frac{l^2-s^2}{s}
 =\int|\eta'-\gamma'|^2-2\int\gamma''\cdot(\eta-\gamma)
 \ \ge\ ((\pi/s)^2-1)\int|\eta-\gamma|^2 .
$$
In the second term use normal acceleration of norm at most one. Consequently nearby pairs have all shortest paths inside the open common-metric region. Otherwise shortest paths for convergent endpoints would have a limit outside that region somewhere, by compactness, contradicting uniqueness. The diagonal has this property as well. The open region here and below includes an extension past each tip and on either side of the entire center line.

We will use the following alternative for an initial center pair $P,Q$.

* Either $d_0(P,Q)>\max_q c_q(P,Q)$,
* or every initial shortest path between them lies in the open common-metric region,
* or they belong to an open piece carried by a single rigid motion.

Each property persists on an open neighborhood of the pair in that region. For the first property use compactness of the clock, and for the second use the shortest path compactness just described. All imply the first part of (1), since a shortest path in that region is carried with its full length.

## 3. Long center pairs

We prove this alternative for every center pair for all sufficiently large $N$. Otherwise take a sequence of exceptions with $N\to\infty$, passing to limiting locations on the carrier. By Section 2 the center subarc lengths can be taken at least $\pi$. Center lines and their arclengths converge to the limiting paths through the straight axis. This follows on the joint from its length $\epsilon(1+O(\epsilon^2))$ and the scaled first jet bounds, and on the rigid portions from the graph construction. Intrinsic distances converge by the uniform $C^1$ graph convergence.

For points in a single rigid arm use the third property. Take the arm and joint pieces with overlap on open planar continuations at the two junctions.

For opposite arms, Section 1 excludes exceptions unless both limits are axis endpoints. For one point limiting to a point of an arm of strictly positive radial coordinate and the other to the axis, the limiting chord is independent of the clock. At the axis in the initial pose the surface normal is $-n_0$, which is not perpendicular to this chord. Thus the limiting distance strictly exceeds that chord. This also covers a positive-radius point whose partner limits to the opposite axis endpoint.

It remains to check two points limiting to the axis, a case in which strict chord margins need not be uniform. Their limiting axial separation is at least $\pi$ by the center length bound. The following estimates apply.

1. On an axial joint cell the center has transverse position $O(\epsilon^2)$ and axial position $y_j+\epsilon S+O(\epsilon^3)$ in every pose, with $0\le S\le1$ a fixed material fraction of that cell. Indeed its speed is one, its starting tangent axial and its curvature uniformly bounded, and the actual start of **every** cell is fixed at $y_j$. Thus the error in the axial position does not accumulate.
2. On the rigid side let $Y$ denote axial distance beyond the exit $|y|=H$. Near the axis the transverse size is $O(Y^2)$ by the spherical formula and (3) of the installation. For $Y>C_1\epsilon$ the cap is the exact spherical arc, for some fixed $C_1$ which may be large. In particular all rigid center heights are independent of the clock.

Let $D$ be the initial axial separation and $Y_*$ the largest outward distance of either endpoint, taking zero on the axial portion. Every moved chord has length at most
$$
             D+O(\epsilon^3+Y_*^4),
$$
by the two estimates and the positive limiting separation. If $Y_*/\epsilon$ tends to infinity, the outermost point is on the spherical arc of parameter $t$ near the axis, $Y_*=b\sin t$. Every initial shortest path has vertical projection loss at least $f(t)$ by the end angle estimate. This is bounded below by a positive constant times $Y_*^3$, contradicting the assumed absence of strict slack. We may therefore suppose $Y_*=O(\epsilon)$.

In this case any competing shortest path of length at most the maximum moved chord has length at most $D+O(\epsilon^3)$. Its total transverse variation is $O(\epsilon^{3/2})$ by Cauchy-Schwarz applied to the unit tangent, using $|T_{\rm transverse}|^2\le2(1-T_{\rm axial})$ in traversal order. It overshoots the endpoint heights by at most $O(\epsilon^3)$. It is therefore inside the open common-metric strip throughout. To detail this last inclusion, in each axial cell a uniform scaled width around the material center is retained and the transverse graph projection has derivative tending to the identity in the fixed cell frame. In physical coordinates this includes all shell points in a transverse $o(\epsilon)$ window about the axis. Uniform first jet convergence to the embedded carrier rules out any second sheet there. On bounded scaled outward intervals the affine center continues with a fixed positive scaled width until the outer radial cutoff, and the latter has a rigid passage $Y>3|\xi|$ through and past the transition. For $Y=O(\epsilon)$ the center position in this passage is $O(\epsilon^2)$. The same $o(\epsilon)$ inclusion follows. The constants in these statements are fixed before $N$ tends to infinity. Thus every shortest path in question lies inside the common region. This contradicts exception to the second property, and finishes the first chord test on a neighborhood of the whole center-pair set.

## 4. Short moved chords

For all sufficiently large $N$, a center subarc of length at least $\pi$ has chord strictly greater than two in every pose. It suffices by compactness to show this on the limiting curves. If both arms are used, the axial separation alone is at least $2H$. Otherwise the limiting path lies on one side, possibly including a straight section of the axis. Its total turning is at most $\pi$ and its curvature is bounded by $1/b$. For any such arc with length $s\ge\pi$ write the total turning as $2t$. Project onto the tangent at half of that turning. On each side of the selected point the projection of the unit tangent is at least $\cos(\min(u/b,t))$ at distance $u$ from that point, and each side has length at least $bt$. The chord therefore has length at least
$$
   2b\sin t+(s-2bt)\cos t\ge 2b\sin(\pi/(2b))>2 .
$$
For the inequality, first minimize at fixed $t$ over $s\ge\max(\pi,2bt)$, then over $0\le t\le\pi/2$.

For the remaining center pairs the initial shortest path is unique and of length less than $\pi$ by Section 2. On a neighborhood all initial shortest paths stay in the common region and have length less than $\pi$. Each becomes a true geodesic of the moved surface, with curvature at most one. Its chord is at least $2\sin(d_0/2)$ by projection onto the tangent at its midpoint, proving the second part of (1).

Finally fix one sufficiently large $N$. The good neighborhoods for both tests cover the compact square of the center curve. A sufficiently narrow positive-width closed disk around the curve inside the common region has its entire square in their union, using the intersection of the two good open sets. The tips remain interior. This gives (1) for one actual disk, with a single unchanged initial distance. The proof concerns this smaller disk. In particular it does not prescribe the inward faces of both long cylinders.
