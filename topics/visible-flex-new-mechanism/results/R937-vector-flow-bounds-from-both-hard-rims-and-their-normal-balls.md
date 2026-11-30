# R937. A common vector-flow bound for near-isometry and two signed hard-port balls

Consider a registered material annulus with its two physical hard circles at phase zero. Write $Y_h,N_h$ for the prescribed Cartesian position and a unit normal at a marked hard label $h$. Interior labels have unknown positions $Y_i$. Suppose $g$ is the single prescribed metric, the physical first fundamental form satisfies $h_X\preceq(1+\eta)g$, and both signed tangent balls of radius $r$ are empty at the hard points. A certified lower bound on required reach is sufficient for this choice of $r$. Put $c=\sqrt{1+\eta}$.

For any finite collection of material vertices and any edge $(i,j)$, a path on the actual material of length at most $U_{ij}$ implies
$$
 |Y_j-Y_i|\le cU_{ij}.
$$
The path can have any winding. For this scalar upper bound the least of several true path upper bounds is valid for each edge individually. If $i=h$ is hard, both tangent balls additionally give
$$
 |N_h\cdot(Y_j-Y_h)|\le |Y_j-Y_h|^2/(2r)\le c^2 U_{hj}^2/(2r).
$$
The same signed slab holds when the orientation of the edge is reversed. These bounds use neither the curvature of a proposed interpolant nor a derivative of the strain.

Give each oriented edge any number of directed rows. A chord row of rational force $z$ has support $Ac+Bc^2$ with $A=|z|U_{ij}$ and $B=0$. A row of rational force $n$ on an edge with hard endpoint has $A=\epsilon U_{ij}$ and $B=U_{ij}^2/(2r)$ provided $|n-N_h|\le\epsilon$. Its negative gets the same support. Thus true normals can be used to construct a rational equilibrium, with the normal approximation charged on that very edge. Any upper bounds on the two nonnegative support coefficients are legitimate.

Multiply the row inequalities by arbitrary nonnegative rational weights. Add their forces as incoming minus outgoing at each node. If the total free-node forces vanish exactly, then
$$
 \sum_{h\ {\rm hard}}Y_h\cdot f_h\ \le\ c\sum w_e A_e+c^2\sum w_e B_e.                 \tag{1}
$$
This follows by collecting the coefficients of the same unknown vector position each time it occurs. It also holds for graphs with cycles and several latent interior circles. A strict violation of (1) excludes every shape obeying the given upper strain and reach, including every allowable two-dimensional interior registration preserving the actual marked rims. It is enough for an outward lower bound on the left to exceed an outward upper bound on the right.

One may select the weights by a finite linear program with the three free coordinates at each vertex and one common additive slack. A floating-point dual certificate usually leaves small excesses. After rationalizing its nonnegative weights, compute each residual $f_i$ exactly. Choose an actual path from a hard point $h(i)$ to $i$ and put an extra chord force $-f_i$ on that edge. Add $|f_i|U_{h(i)i}$ to the coefficient of $c$ and $f_i$ to the hard-point force. This makes every free-node equilibrium exact. There is no inference from the numerical optimizer's feasibility status. For exact rational support coefficients and a directed boundary work bound, (1) is an ordinary scalar increasing quadratic test in $c$.

In the fixed rotational R937 material, write $g=m(t)^2dt^2+D(t)^2(d\phi+b(t)dt)^2$, with $m,D>0$. For $t_i<t_j$ set $H=\int_{t_i}^{t_j}m\,dt$, $J=\int_{t_i}^{t_j}m/D^2\,dt$ and $a=\phi_j-\phi_i+\int b\,dt+2\pi k$. In orthogonal angle take derivative $a m/(JD^2)$. This constructs a real path with those endpoints whose length is
$$
 U=\int_{t_i}^{t_j}m\sqrt{1+(a/(JD))^2}\,dt
 \ \le\ \sqrt{H^2+Ha^2/J}.
$$
The last inequality is Cauchy--Schwarz with positive weight $m$. At a common radial coordinate use the geometric arc length $D|\phi_j-\phi_i+2\pi k|$. The test only requires paths on the material; no graph edge is claimed to be a geodesic or a lower distance bound.

The same finite program has a constructive use. Project one of its common Cartesian vertex extensions into a hard-clamped spatial basis at the actual inverse registered labels of an existing shape. Recompute the complete nonlinear first fundamental form, the signed physical tests and the closed family after any such step. The minimum additive slack, including a nonpositive value, only describes the finite inequalities. No solved annulus, lower strain control, full reach or limiting isometry follows from that value.
