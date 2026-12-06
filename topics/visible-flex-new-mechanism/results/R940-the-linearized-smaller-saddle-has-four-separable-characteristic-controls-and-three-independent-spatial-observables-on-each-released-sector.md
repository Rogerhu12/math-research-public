# The spatial differential of four arbitrary characteristic traces on the marked Enneper disk

Use two horizontal unit vectors $e,f$ obtained by rotating the original $x,y$ axes by $-\pi/4$, and $k=e\times f$. With the pole as spatial origin the original immersion in this basis is
$$
 F(X,Y)=(X+X^3/3-XY^2,\ Y+Y^3/3-X^2Y,\ 2XY),\qquad D=1+X^2+Y^2.
$$
Its metric is $D^2(dX^2+dY^2)$ and the coordinate second form has $L=N=0,M=2$ with the upward normal. Consider the full space of small smooth signed data $a(X),b(Y)$ on the two characteristic axes in the [actual fixed-metric Goursat system](R940-a-wide-characteristic-square-preserves-four-endpoint-marks-and-a-complete-normal-strip-on-an-exactly-isometric-saddle-disk.md). Horizontal and vertical traces are prescribed on label axes. At the zero solution the Eulerian and label-coordinate first variations of $A,B$ agree since the unperturbed fields vanish identically. For the local statements we may take any positive fixed support onset; the zero solution on a slightly larger compact label disk has positive invertible chart and bounded values, so small smooth perturbations give full-disk solutions by continuous dependence of the same Volterra equations on a finite cover. Their developed positions, frames and jets depend smoothly on each finite set of scalar controls. This argument applies as well when the onset is well inside .60.

Writing the infinitesimal fields again as $A,B$, their equations reduce to
$$ A_Y=(D_Y/D)(A+B),\qquad B_X=(D_X/D)(A+B).$$
Both sources and the actual space bending have an integral evaluation without a linearized surface solve. Put $J=(A+B)/D$. The equations say $A_Y=D_Y J,\ B_X=D_XJ$. Differentiate their sum once in each direction and use $D_{XY}=0$. The two first-derivative terms on the left cancel those on the right and $DJ_{XY}=0$. Consequently $J=f(X)+g(Y)$. With
$$ f(X)=a(0)+\int_0^X \frac{a'(t)}{1+t^2}\,dt,\qquad
 g(Y)=b(0)+\int_0^Y \frac{b'(t)}{1+t^2}\,dt $$
and $I_f(X)=\int_0^X2t f(t)\,dt,\ I_g(Y)=\int_0^Y2t g(t)\,dt$, the completed solution is
$$ A=a(X)+Y^2f(X)+I_g(Y),\qquad B=b(Y)+X^2g(Y)+I_f(X). $$
Indeed $a=(1+X^2)f-I_f,\ b=(1+Y^2)g-I_g$. Substitution gives both differential equations and the two original axis data. With these gauges $\delta(L,M,N)=(4A,0,4B)$ and $\delta H=2(A+B)/D^2$. The exact finite relation on the same metric is $H=2(A+B)/(D^2(1-AB))$. In particular the bound on both absolute curvatures at a point is equivalent to $|H|\le(B_0^2-4/D^4)/(2B_0)$ for the chosen curvature cap $B_0>0$, since the principal product stays $-4/D^4$.

## The actual ambient rotation and position

With the initial frame fixed at the pole, let $W$ be the axial vector of the spatial differential of the orthonormal material frame, and $V$ the differential of position. Then
$$ W_X=-4A F_Y/D^2,\quad W_Y=4B F_X/D^2,\quad
 V_X=W\times F_X,\quad V_Y=W\times F_Y,\quad \delta N=W\times N. $$
For verification, the differentiated unit-tangent equations have normal components $\delta(L,M)/D$ in the first coordinate and $\delta(M,N)/D$ in the second; their tangential connection is the one fixed by the common metric. These components yield the two displayed vector formulas in the positively oriented material frame. Integration along a single straight material radius $\zeta(s)$ gives true vectors
$$ W(p)=\int_0^p W'(s)\,ds,\qquad
 V(p)=\int_0^p W'(s)\times[F(\zeta(p))-F(\zeta(s))]\,ds .$$
An arbitrary initial rigid velocity can be added afterwards. The formula computes the derivative of the three-dimensional positions and normals, including their signs at quartet phases.

## Three independent controls of one released sector

Choose $g=0$ and $f$ supported inside a compact interval $0<c_1<X<c_2<q$, with $a=(1+X^2)f-I_f$. Require $\int Xf\,dX=0$. The actual prescribed trace $a$ is then also compact there. On the whole spatial region $X>c_2$, $A=B=0$, so its first variation is one infinitesimal rigid motion although the strip has bent. Write $J_i=\int X^i f(X)\,dX$. In the convention above the rigid motion on that sector is exactly
$$ W=-4J_0 f_{\rm axis},\qquad V=W\times F+8J_2 f_{\rm axis}+\tfrac83 J_3 k, $$
where $f_{\rm axis}$ is the horizontal unit vector denoted by $f$ in the opening sentence. To derive it, on $Y=0$ put $K(X)=X+X^3/3$. Then $F=K e$ and $F_Y=(1-X^2)f_{\rm axis}+2Xk$. One integration by parts in $W_X$ gives horizontal $f_{\rm axis}$ component $4X I_f/(1+X^2)-4\int_0^X f$ and vertical component $-4I_f/(1+X^2)$. Integrating $V_X=(1+X^2) W\times e$ yields the asserted two translations using $I_f=0$ beyond the support and $J_1=0$. On the entire sector the second form variation vanishes, so the same translation and rotation apply there.

At any four distinct positive sites in $(c_1,c_2)$ choose four sufficiently narrow smooth unit-mass bumps. Their first four moment columns tend to the four Vandermonde columns, so their $4\times4$ moment matrix is invertible for an actual choice of positive widths. Impose $J_1=0$. The remaining three controls can prescribe $J_0,J_2,J_3$ independently. At a chosen real material label $(t,0)$ with $c_2<t<q<1$, the three finite measurements consisting of the $e$ component of its normal and the $f_{\rm axis},k$ components of its position have differential
$$ \left(-4J_0\frac{1-t^2}{1+t^2},\quad8J_2,\quad4K(t)J_0+\tfrac83J_3\right).$$
The finite-dimensional inverse function theorem gives an open neighborhood of attainable triples on exact isometric disks. This last conclusion specifies three genuine measurements at the one label. The infinitesimal rigid-field formula on the entire remote sector is a first-order conclusion. The support and norm of the finite controls determine the size of that neighborhood. Reflecting or interchanging the two material axes gives the corresponding four half-axis constructions.

## First variation of the alternating marked height

Let $d=q/\sqrt2$. The original four axial material marks are the four corners $(\pm d,\pm d)$ in the natural coordinates. The mixed alternating sum of the vertical components of $V$ at these four corners vanishes for arbitrary smooth axis data. For a single $X$ input, reflection $Y\mapsto-Y$ and the physical half-turn about $e$ preserve the original immersion. They reverse the sign of the directed coordinate-normal variation $4A$ in the $XX$ entry and $4B$ in the $YY$ entry. The explicit formulas above also show that $A,B$ are even in $Y$. By uniqueness of the zero-pole-frame linear development, $V(X,-Y)=-R_e V(X,Y)$, so $V_z$ is even in $Y$. A single $Y$ input is even in $X$ in its vertical component by the same argument. Superposition proves the claim. The vertical part of an additional rigid velocity is affine in the horizontal coordinates of the four corners; these coordinates have zero mixed alternating sum. This proves stationarity of this one height measurement, without identifying it with the perturbed finite rigid-quotient displacement.

Temporal control functions can be varied inside the motion while vanishing at the two endpoint phases. In the regime where their coupled characteristic solutions remain regular, the disk metric is still exactly fixed at all times, and taking zero endpoint controls recovers the original four spatial material markers there. A suitable free annulus and a closed initial shape supporting the terminal intrinsic distances remain necessary.

The [physical inverse program](../scripts/r940_match_the_actual_middle_saddle_to_its_full_material_distance_window_using_four_independent_characteristic_trace_functions.py) builds the Cartesian derivatives on all 73 upper labels, the complete angular mean-curvature test cloud and the ten types of pose residual against the 646 true lower labels. It uses the [nonlinear four-axis integrator](../scripts/r940_integrate_signed_axis_control_functions_on_the_full_smaller_negative_saddle_disk.cpp) for finite trial amplitudes.
