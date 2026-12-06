# At the first edge of the natural stadium return, the intrinsic curvature already distinguishes two times

The geometrically constructed return with negative-belt parameter $d=.18$ cannot carry its initial metric throughout the motion by changing only the material coordinates. The obstruction holds on every positive-width exterior collar of the hard edge. It covers the shifted hard boundary and in fact any angular translation or reversal of the boundary. It applies to the prescribed spatial return. Changing its shape gives a new problem.

## The scalar determined by the intrinsic metric

Write $W=.30$, $\delta=.04$, $x=y-W$. The hypersurface over the hard edge has the form
$$
Y(s,y)=X(s,j(y))+(y-j(y))e_y.
$$
Here $X$ is the literal constant-negative-curvature Fermi strip, with $g_X=dv^2+P(v)^2ds^2$, $P=\cosh(dv)$. It extends to an open interval above $W$. The first polynomial clock segment gives exactly
$$
j(W+x)^2=(W+x)^2-x^4/\delta^2+2x^5/(5\delta^3).
$$
Thus $c=1/(2W\delta^2)$ satisfies $y-j(y)=cx^4+O(x^5)$. Subtraction from the true Fermi extension gives
$$
Y(s,y)-X(s,y)=cx^4(e_y-X_v(s,y))+O(x^5).
$$
These one-sided expansions can be differentiated in the smooth exterior collar. The tangent metric changes first at order $x^3$. To order $x^2$ the only changing entry of the second form is the radial entry, which acquires $12cx^2 N_y$. We use $N=E\times V$, the inward normal, and $k=II(E,E)$ with $E=X_s/P$, $V=X_v$, $II_{ij}=N\cdot X_{ij}$. It follows that
$$
K_Y(s,W+x)=-d^2+12c\,k(s,W)N_y(s,W)x^2+O(x^3).
$$
The outward intrinsic unit conormal to this edge is $\partial_y$ at $x=0$. In its short Fermi collar the intrinsic outward distance $t$ satisfies $x/t\to1$, and the native $s$ converges to the foot label. Consequently $kN_y$ is determined on the entire rim by the intrinsic metric. Even a smooth rigid motion of the time frames leaves this coefficient intact. An isometry of the material edge can only translate or reverse $s$ because $P(W)$ is the same constant at every time.

At time $1/2$ the waist radius of curvature is $1+11(\cos^{64}\theta+\sin^{64}\theta)$. A quarter-turn advances $s$ by $L/4$ and preserves its planar data. Uniqueness of the smooth periodic hard-belt solution transports that symmetry to $v=W$. Therefore its $kN_y$ is $L/4$-periodic. An angular translation or reversal preserves this periodicity. We now separate the two initial axes.

## The initial positive and negative characteristic speeds

For the two positive Riemann variables $p,q$ write $a=\arctan p$, $b=\arctan q$. They satisfy
$$
a_v+(q/P)a_s=\alpha q,\qquad b_v-(p/P)b_s=\alpha p,\qquad
\alpha=d\tanh(dv).
$$
Initially $p=q=d\rho$ with $\rho=1+22\cos^{64}\theta$ and $ds=\rho\,d\theta$. The source is nonnegative. An upper bound $A$ on initial $p,q$ gives the characteristic comparison
$$
p,q\le M_A(v)=\frac{A\cosh(dv)}{\sqrt{1-A^2\sinh^2(dv)}}.
$$
Indeed $(\arctan M_A)'=\alpha M_A$. The same argument holds inside a shrinking backwards cone whenever its edge speed exceeds $M_A/P$ there. One may first use a strict supersolution and then pass to the displayed bound.

At either mirror axis $p=q$, the mixed curvature is zero, the azimuthal curvature is $d/p$ and the radial curvature is $-dp$. The vertical frame components satisfy $V_y'=-dpN_y$, $N_y'=dpV_y$, with initial values $V_y=1,N_y=0$. Hence the coefficient at either initial axis is exactly
$$
kN_y=\frac{d}{p(W)}\sin\left(d\int_0^W p(v)\,dv\right).
$$

On the strong axis use $A=23d=4.14$, $M_A/P<4.25$ and $P<1.002$. Every initial influence lies within $1.275$ in $s$ of that axis. Since $\rho(\theta)\ge23-704\theta^2$ on the small angular interval, $s(\theta)\ge 23\theta-704\theta^3/3$, and $s(.058)>1.275$. Therefore all values in the cone obey $p,q\ge m=d(23-704(.058)^2)$. A positive characteristic arriving at the axis at $W$ has an initial foot at absolute arc distance at least $mW/1.002$. Its angle is at least $\theta_*=mW/(23\cdot1.002)$. The inequality $\cos^{64}\theta\le\exp(-32\theta^2)$ bounds its initial speed by
$$
U=d\left(1+\frac{22}{1+z+z^2/2}\right),\qquad z=32\theta_*^2.
$$
Integrating the source on that characteristic yields $p(W)\le\tan(\arctan U+\arctan M_A(W)-\arctan A)<3.95832$.

At each earlier $v$, the foot angle is bounded by $Cv$ where $C=4.25/(23-704(.058)^2/3)$. Dropping the nonnegative source gives $p(v)\ge d(23-704 C^2v^2)$. Integration gives $\int_0^W p(v)dv>1.20024$. The sine is increasing over the entire possible argument range. Using $\sin z\ge z-z^3/6$ gives the strict lower bound $kN_y>.0097478$.

At the weak axis the speed bound $.181$ closes on its own backwards cone. All its initial labels satisfy $|\theta-\pi/2|\le .181W$. Thus one can take $A_w=d(1+22(.181W)^{64})$. Direct substitution gives $M_{A_w}/P<.181$ and $M_{A_w}<.1803$, while $p(W)\ge d$. The weak-axis coefficient is less than $.0097363$.

The two bounds are disjoint. The initial scalar lacks the quarter-period which the middle time requires. This proves the obstruction using intrinsic curvature of the actual spatial return alone. It concerns exact metric equality and any sequence whose limiting geometry retains this return with the marked hard edge. A numerical one-part-per-million Gram error by itself does not control these curvature derivatives.

The arithmetic script uses only rational products, divisions and integer comparisons. Its bounds on the hyperbolic functions follow by bounding the remaining Taylor series by geometric series. All nine checks passed directly, without redeveloping any three-dimensional field or rerunning a previous global curvature audit.


## A finite metric tolerance forces the whole receiving circle to move down somewhere

There is also a test that allows the whole free return to change its spatial shape. Suppose that its upper receiving material circle remains in the half space $y\ge1.34$ at time $.5$. For the fixed hard-edge material point $s=L/4$, its initial path along the literal weak meridian to the receiving circle is shorter than $1.04023$.

Indeed $j\le .453$ and $|j'|\le1$ on the original return. For the last bound, on the three controlled segments write $q=j^2$. The quantity $q-(q')^2/4$ has derivative $q'(1-q''/2)$. It starts and ends at zero, $q''/2\le1$, and $q'$ changes sign once from positive to negative. The straight descent and the last polynomial segment also have $|j'|\le1$. On the weak axis the local characteristic cone of speed $.181$ remains valid all the way to $.453$ and gives $p,q<.181$. The true radial curvature consequently has magnitude below $.18\cdot.181$. Since $V'=nN$ and $V(0)=e_y$,
$$
1-V_y=\tfrac12|V-e_y|^2\le (.18\cdot.181\cdot.453)^2/2.
$$
The true squared speed is $1+2(1-V_y) j'(j'-1)$. Integrating its square root over $1.04$ in $y$ yields the stated strict bound.

At $.5$ the same hard point has label $L/4+16/95$ on the moving waist. Its initial radius of curvature there is close to the peak of $1+11(\sin^{64}\theta+\cos^{64}\theta)$. All characteristics reaching this particular point by $W$ stay within arc distance $16/95+2.18W$ of the strong axis at $L/4$. Here $2.18$ bounds the whole propagation speed for the middle-time initial bound $A=12d$. The inequality $s(\theta)\ge12\theta-352\theta^3/3$, applied relative to this axis, puts the contributing initial angles within $.08$. Throughout the backwards cone we have $p,q\ge d(12-352(.08)^2)$. Globally $p,q<2.19$, $|m|<d$ and $|n|<2.19d$.

At this shifted label $N_y'=-m E_y-nV_y$, $|E_y|\le dv$ and $V_y\ge1-(2.19dW)^2/2$. The lower bound on $|n|=2d pq/(p+q)$ then gives $N_y'>.30$. As $V,N$ are orthonormal, $V_y\le 1-N_y^2/2$. The height of the hard point is at most
$$
\int_0^W (1-.30^2v^2/2)\,dv=.299595 .
$$
Every point of the specified half space is at Euclidean distance at least $1.040405$ from it. Even if the initial and middle Gram matrices each have relative error $10^{-6}$ against the same fixed metric, a material path can grow by at most $\sqrt{(1+10^{-6})/(1-10^{-6})}$. Applying that factor to $1.04023$ gives a smaller number. In the chosen hard-belt frame, some point of the receiving material circle must therefore descend below $1.33983$. This conclusion leaves the other points, the upper cap and the entire free return free to move. A common rigid transformation of all the stated data transports the half space and the test together.

The exact arithmetic source now also verifies all seven additional comparisons. The curvature proof uses exact metric equality. The material path proof uses the finite tolerance directly.

[Exact checks for the axial bounds](../scripts/r940_separate_the_two_axis_values_of_the_outer_stadium_curvature_jet_with_rational_characteristic_bounds.mjs) · [Physical strong return and its clock](../scripts/r940_build_two_stronger_entire_negative_curvature_belts_and_their_controlled_return_closed_spheres.py) · [Actual hard-belt equations](../scripts/r940_transport_two_opposed_stadium_axes_through_an_entire_isometric_constant_negative_curvature_belt_in_all_phases.py)
