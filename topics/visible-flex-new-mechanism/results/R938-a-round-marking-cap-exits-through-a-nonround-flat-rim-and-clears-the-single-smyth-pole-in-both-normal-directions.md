# A round marking cap can leave its circle through a flat annulus and meet a single Smyth donor's hard geometry budget

With only the [nonround north polar disk used for the six-point material bound](R938-one-nonround-smyth-pole-and-a-round-receiving-cap-suffice-for-the-macroscopic-material-mark-and-a-changing-image.md), one can choose an explicit southern receiver with a sphere at its pole, a planar open ring, and a nonround rolled outer boundary. The full hard disks have disjoint signed normal fibers through radius $.30$. Their positional diameter is below $2.75$ and the diameter of all their inward $.30$-centers plus $.60$ is below $2.90$. Their two poles are $1.58$ apart on one axis. A full connecting annulus with the common metric and tube remains to be constructed.

## The exact lower position

Let $z_s=-.52$, $s_0=.12$, $s_1=.36$, $a=.40$, $b=.75$, and $S=2$. Write $W(t)=10t^3-15t^4+6t^5$ on $[0,1]$ and extend by its endpoint constants. Define a radial dome by $F(0)=0$ and
$$
 F'(s)=\frac{s}{\sqrt{4-s^2}}[1-W((s-s_0)/(s_1-s_0))]\quad(s<s_1),\qquad F'(s)=0\quad(s\ge s_1).
$$
On $s<s_0$ this is the true southern sphere of radius $2$ centered at height $z_s+2$. The surface is horizontal on $s>s_1$ until the rolled annulus begins. Its reference metric up to that annulus is $(1+F'^2)ds^2+s^2du^2$, regular at the pole.

Put $(x,y)=(s\cos u,s\sin u)$ and choose
$$
 \beta(x)=.25\operatorname{sgn}(x)W((|x|-a)/(b-a)),\quad
 A(x)=\int_0^x\cos\beta(v)\,dv,\quad C(x)=\int_0^x\sin\beta(v)\,dv .
$$
The **single position** $X(s,u)=(A(x),y,z_s+F(s)+C(x))$ is defined on the whole disk $0\le s\le b$. On the support of $dC$, the radial dome is already constant. The outer region is the generalized cylinder obtained by bending a Euclidean sheet: at every point it has first form $dx^2+dy^2=ds^2+s^2du^2$. At the outer cut the sector $|x|<a$ stays flat, while the two $x$ lobes have risen by a strictly positive amount. Both a genuine nonround latitude and open sets of zero second form are present in the receiver itself. The exact reference, the two-dimensional position and the pole's mark all belong to this same disk.

This construction addresses a Cauchy restriction on round boundary data. Wherever the Gauss–Codazzi initial problem is uniquely solvable in the chosen smoothness and type class along the complete latitude, rotating its circular initial data gives the same solution. One cannot obtain a nonround continuation there simply by assigning different data at a second rim. Here the change takes place inside a genuinely flat material annulus. Its angular normal curvature vanishes on an open circle; the reduction $n=(K+m^2)/\ell$ has no division available there. The explicit position provides the continuation without a uniqueness assertion for arbitrary mixed-type equations. The unknown bridge may have both signs of curvature and can start at the already nonround outlet.

## Both hard normal maps and diameters

Because $A'(x)=\cos\beta(x)>0$, the southern disk is part of a single global graph over the horizontal plane. Extend the terminal $\beta$ constantly on either ray and keep the dome flat outside its support. In its rolled portions this graph is one-dimensional in the horizontal coordinate $A$ with second derivative $\beta'/\cos^3\beta$. In the compact dome its Hessian eigenvalues are $F''$ and $F'/s$. The supports of the two Hessians are disjoint. Hence the global Euclidean horizontal Hessian norm is at most
$$
 \max\left\{\frac4{(4-.36^2)^{3/2}}+
 \frac{1.875\cdot .36}{.24\sqrt{4-.36^2}}, \frac{1.875\cdot .25}{.35\cos^3(.25)}\right\}<2 .
$$
Here $1.875$ is the exact maximum of $W'$. Taylor's theorem along a horizontal line gives $2|N_X\cdot(Y-X)|\le 2|Y-X|^2$ globally. A point of any signed normal through $|d|\le.30$ is strictly closer to its own base than to any other base: expand the squared distances and use $2|d|<1$. Thus unequal signed offsets are included. The [true upper Smyth disk](R938-two-moderately-curved-smyth-poles-leave-a-certified-diameter-budget-for-their-entire-inward-ball-centers.md) already has its own closed $.30$ normal map and satisfies $z>.30393005$. The south has
$$
 -.52\le z\le-.52+\frac{.36^2}{2\sqrt{4-.36^2}}+.35\sin(.25)<-.400 .
$$
The gap exceeds $.7039$, so fibers based on different components cannot meet. All inequalities have room for sufficiently short smooth actual extensions.

The southern horizontal radius is at most $.75$. Each upper point is within one of the northern pole $1.06e_z$ by its true meridian length. Cross distances are at most $1+\sqrt{.75^2+1.58^2}<2.75$; the two single-component diameter bounds are smaller. The upper positive shape has eigenvalues below $2.34$, so its inward $.30$ normal-offset map has tangential norm at most one. All upper centers therefore lie within one of $.76e_z$. On the south the normal's angle to the downward vertical is at most $.25$, since the dome slope is at most $.36/\sqrt{4-.36^2}<\tan(.25)$. The southern inward centers have horizontal radius below $.825$ and heights in $[-.52+.30\cos(.25),-.400+.30]$. Each is less than $1.29$ from $.76e_z$. The union of inward centers has diameter less than $2.29$ (on the south alone use twice $.825$ plus the height spread), proving the stated $2.90$ budget.

The strict separations and smooth exact donors allow this lower cap to be kept fixed during interior refinements. The six hard material labels still give $>.90666$ throughout any completed quarter family with the stated axial pole layout. An open round part of the south permits a fixed moving dent. Neither the assembly of the two disconnected disks nor their diameter bound is the sought closed surface: the remaining annulus must pay the actual metric, two-rim physical registration, thickness and diameter at the same time. [Implemented receiver and its derivative formulas](../scripts/r938_construct_a_round_southern_marking_cap_with_an_exact_nonrotational_developable_outer_rim.py)
