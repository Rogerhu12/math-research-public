# Six sliding saddles exactly realize the end frames of a variable circular arc at unit limiting curvature cost

**Proved.** Put $T_\theta=\operatorname{Rot}_{e_2}(-\theta)e_1$, $V_\theta=T_\theta'$, and $\operatorname{sinc}(z)=\sin(z)/z$ with value one at zero. Prescribe a length $l>0$, half-width $W>0$, turn range $|\theta|\le A<\infty$ and any $\delta>0$. Consider the cylindrical strip
$$
             Z_\theta(u,x)=\int_0^u T_{\theta v/l}\,dv+x e_2,\qquad
                       0\le u\le l,\quad |x|\le W .
$$
There are $C^2$ continuous families of $C^2$ immersions $F_\theta$ on this rectangle, arbitrarily close to $Z_\theta$ uniformly in $C^1$, with the following properties.

* The induced metric is **exactly independent of $\theta$**. On both end edges the position and full first derivative are **exactly those of $Z_\theta$**, and the material extends on either side as a rigid flat plate. On small one-sided neighborhoods of the two edges the actual maps are already planar affine. Thus the last end edge is
$$
              l\,\operatorname{sinc}(\theta/2)\, T_{\theta/2}+x e_2 ,
$$
  with outgoing direction $T_\theta$. The central path $x=0$ has unit speed everywhere. At $\theta=0$ it is exactly straight.
* For all real unit material vectors $v$ the second derivatives satisfy
$$
             |D^2F_\theta[v,v]|\le \frac{(1+\delta)|\theta|+\delta}{l}.
                                                                            \tag{1}
$$
  The same bound holds for absolute principal curvatures. More than $1-\delta$ of the area is in strictly negative curvature strips. On each such strip the central longitudinal path straightens at zero turn and its normal curvature changes sign at ordinary interior stations. Both signs of the turn use the same family.
* If $A<2\pi$ these can be taken to be embeddings. The geometric limit and (1) also allow any uniform positive lower bound on reach strictly below that of the reference family when $\delta$ and the approximation error are sufficiently small.

In particular one may join any finite number of such variable arcs and rigid panels in series, with **exact** closure whenever the corresponding planar end poses close. This also holds when arcs become straight. Embeddedness and thickness of the assembled object have to be checked for its geometry. This solves the end-pose and curvature problems for a class of open strips and entire equatorial annuli. The lateral sides still require separate treatment in a closed surface.

## 1. A constant receiver with an unconstrained limiting profile

We use the [four-function receiver](R940-four-free-functions-for-a-rigid-ruled-receiver-of-a-sliding-straight-station.md) and the uniform rescaling in the [exact hinge](R940-an-exact-fixed-axis-hinge-at-any-interior-station-between-two-flat-plates-with-a-strict-saddle-transition.md). In particular the hatted quantities and the unknowns $\widehat A,\widehat C$ below are those of Sections 3 and 4 of the latter proof. The four functions of the receiver will be constant in the transverse variable. The metric **inside** the transition is allowed to depend on that variable.

Choose a real analytic $B=s^4 B_0$ with $B_0>0$ on $[0,1]$, $B(1)=1$, $B'(1)=0$. Write
$$
        I_1=\int_0^1 B,\quad I_2=\int_0^1 B^2,\quad
        J=\int_0^1(1-s)B^2,\qquad  U_*=\sqrt B .
$$
For small $\epsilon>0$ prescribe
$$
             r=1+\epsilon^2 J,\quad p=\epsilon^2 I_2,\quad
             b_1=\epsilon,\quad \chi=\epsilon I_1 .                          \tag{2}
$$
On $0\le s\le1$ with $y=\epsilon x$ take $R_{ss}=\epsilon^2 U^4 R$, starting with $R=1,R_s=0$, and solve the seven equations (5) of the exact hinge with the constants (2). The regularized first five targets at $\epsilon=0$ are precisely $J,I_2,1,0,I_1$. They are met by $U_*$. The proof of independence and the two ordinary differential equations in $y$ there apply verbatim. Indeed the independence uses the endpoint functionals and the orders of the integral weights near $s=0$, with $U_*/s^2$ analytic and strictly positive. No relation between $J,I_2,I_1$ is used in those steps. We may vary $B$ analytically within a sufficiently small neighborhood in any fixed finite-dimensional family with these properties. The coefficient derivatives at zero in $y$ vanish as the targets are constant.

The sliding equations there then have a uniform analytic solution in $y$ and $z=\epsilon(x-\alpha)$ close to zero. With shape components measured as entries of $dN$, the [uniform rate calculation](R940-a-2632-curvature-factor-for-the-exact-fixed-axis-plate-hinge.md) gives
$$
      k=z\big(B'(s)+O(\epsilon^2+y^2+|z|)\big),\qquad
                  |m|=O(\epsilon),\quad |n|=O(\epsilon^2).                  \tag{3}
$$
The proof only used $\widehat A=z R^2\partial_s\log(RU)+O(z^2/s)$, $\widehat C=O(s)$ and $U/s^2=U_*/s^2+O(y^2+\epsilon^2)$ including the first radial derivative in the last estimate. All these hold here. Also $R-1,R_s=O(\epsilon^2)$, $R_x=O(\epsilon^3)$ and $K=-\epsilon^2 U^4<0$ for $0<s\le1$. Thus on a straight station $x=\alpha$ the longitudinal tangent is $e_1$ and the terminal frame has $E=e_2\cos\chi-e_3\sin\chi$, $N=e_2\sin\chi+e_3\cos\chi$.

By the receiver edge equations the rigid terminal piece is the helicoid
$$
                       H_{x-\alpha}(s e_1)+\alpha e_2 .
$$
Here $H$ is the screw group whose angular velocity at the frame just given is
$$
      \Omega=(\epsilon/r)E+pN,\qquad
      \omega=|\Omega|,\qquad
      \widehat\Omega=\Omega/\omega=e_2\cos\psi+e_3\sin\psi,\qquad
      \psi=\arctan(pr/\epsilon)-\chi .
$$
Its axial speed is $\epsilon/\omega$ and its axis passes through $a_0 e_1$, where $a_0=1-pr/\omega^2$. Indeed $\Omega$ is constant along the terminal edge by its frame equations. At the contact position $e_1$ of the initial edge, the velocity $rE$ has dot product $\epsilon$ with $\Omega$ and $\Omega\times(rE)=-pr e_1$, giving the claimed axis. Straight unit rulings complete the formula. This uses only the constant receiver data. There is no translation symmetry assumption on the intervening saddle metric.

## 2. Aligning the axis and reversing a copy

Set $\beta=\omega\alpha$, so $\omega/\epsilon=1+O(\epsilon^2)$. Before attaching the pieces rotate the entire transition and its adjacent receiver by the fixed rotation $D$ about $e_1$ through $-\psi$. This takes $\widehat\Omega$ to $e_2$. Introduce two short rigid connectors of length $\eta>0$ on $[-\eta,0]$ and $[1,1+\eta]$. At the initial pose the left one interpolates between $s e_1+x e_2$ and $D(s e_1+x e_2)$. The right one interpolates between $DH_x(s e_1)$ and $s e_1+x e_2$. Use smooth scalar cutoffs constant near both ends of each interval. Keep the first connector fixed, and move the second by the exact rigid pose
$$
                      P\longmapsto D H_{-\alpha}(D^{-1}P)+\alpha D e_2 .
$$
These joins agree through two derivatives by the flat and ruled continuations. At $x=0$ each connector in the initial pose is $s e_1$, so its center line has unit speed throughout. On each fixed finite $x$ window the connectors at zero converge in $C^2$ to the standard plane as $\epsilon\downarrow0$ with error $O(\epsilon)$ for fixed $\eta$. For the right connector this follows directly from $\omega=O(\epsilon)$, the axis formula, $\epsilon/\omega=1+O(\epsilon^2)$ and $\psi=O(\epsilon)$.

Write $L=1+2\eta$, $a=\eta+a_0$ and
$$
                q=\sin\psi/\omega,\qquad
                \gamma=(\cos\psi-\epsilon/\omega)/\omega .
$$
The single piece has outgoing rotation $\mathcal R_\beta=\operatorname{Rot}_{e_2}(-\beta)$ and displacement of the center of the terminal edge from the center of the initial edge
$$
           d(\beta)=a T_0+(L-a)T_\beta-q\beta V_0+\gamma\beta e_2.           \tag{4}
$$
Indeed $D e_2=e_2\cos\psi-e_3\sin\psi$. In particular
$$
      a=\eta+1-I_2+O(\epsilon^2),\qquad
      q=I_2-I_1+O(\epsilon^2),\qquad \gamma=O(\epsilon).                      \tag{5}
$$
The translation perpendicular to the rotation axis in (4) need not be small relative to the assigned turn.

Reverse a second copy in its length coordinate and reflect space by $Q=\operatorname{diag}(-1,1,1)$. Place the new input plane at the standard frame. Its end data are $\mathcal R_\beta$ and $-Q\mathcal R_\beta^{-1}d(\beta)$, since the input and output frames of the old copy are exchanged. In more detail, one can take $Q\mathcal R_\beta^{-1}$ of the old image translated to put its terminal center at zero, reading the old labels in reverse longitudinal order. The output displacement is
$$
                      (L-a)T_0+a T_\beta+q\beta V_\beta-\gamma\beta e_2 .
$$
Compose the original and reversed copies with the same $\beta$. The outgoing angle is $2\beta$, and the axial translations cancel **exactly**. Since $V_{2\beta}-V_0=-2\sin\beta\,T_\beta$, the net displacement is
$$
              2L f(\beta)T_\beta,\qquad
              f(\beta)=1+\frac aL(\cos\beta-1)-\frac qL\beta\sin\beta .      \tag{6}
$$
Every operation after choosing the single joint uses rigid placements, fixed coordinate reversals and affine plate seams. Hence all the composed metrics remain fixed.

## 3. Matching the quadratic coefficient without a curvature penalty

We can impose
$$
                           \frac{a/2+q}{L}=\frac16                           \tag{7}
$$
for all sufficiently small positive $\epsilon$, and keep $\|B'\|_\infty$ arbitrarily close to one with $\eta$ arbitrarily small. To see this take a large fixed degree $j$ and the Bernstein polynomial $B_j$ with coefficients
$$
                       c_i=\max(0,\min(1,(i-3)/(j-4))) .
$$
These polynomials converge uniformly to $s$. They satisfy the two terminal conditions, have order four at zero with a strictly positive remaining factor, and $0\le B_j'\le j/(j-4)$. Use
$$
                         B=B_j+h s^4(1-s)^2.
$$
For small $|h|$ positivity is uniform in the following sense. The Bernstein coefficients dominate those of $s^4$ for all $j\ge5$, since for $4\le i\le j$ the coefficient of $s^4$ is $i(i-1)(i-2)(i-3)/(j(j-1)(j-2)(j-3))\le(i-3)/(j-3)$. Thus $B/s^4$ stays positive for $|h|<1/2$.

By (5) the left side of (7) extends analytically in $\epsilon^2$ to
$$
             \frac{\eta+\int_0^1(1-B)^2}{2(1+2\eta)} .
$$
At $h=0$ this tends to $1/6$ as $j\to\infty$, $\eta\to0$. The limiting derivative in $h$ is $-\int_0^1 s^4(1-s)^3\,ds<0$ and the second derivative remains bounded. Thus we can fix $j$ large and $\eta$ small, solving (7) with arbitrarily small $h$ at $\epsilon=0$ and continuing analytically by local inversion. Apply Section 1 on a fixed neighborhood of this chosen profile, on which $\|B'\|_\infty$ remains as close to one as desired. This proves (7).

## 4. Three pairs have the exact arc poses

Put a pair with parameter $\lambda t$ at each end of a pair with parameter $(3-2\lambda)t$. The total length is $6L$ and the total turn $6t$. By (6) the displacement is in direction $T_{3t}$. The exact scalar condition for it to equal the chord of the circular arc is
$$
         2f(\lambda t)\cos((3-\lambda)t)+f((3-2\lambda)t)
                          -3\operatorname{sinc}(3t)=0.                     \tag{8}
$$
Divide by $t^2$. The result is analytic in $t^2,\epsilon^2,\lambda$ and at $t=0$ equals
$$
                  \frac92-\frac{2\lambda^2+(3-2\lambda)^2}{6}
                                      -(3-\lambda)^2 .
$$
It vanishes at $\lambda=1$ with derivative four. Thus there is a solution $\lambda=1+O(t^2)$ analytic in $t^2,\epsilon^2$ on a common small neighborhood of zero. Equation (8) holds also at zero. There is no dependence of the intrinsic metric on this angle adjustment. The three prescribed joint parameters all equal $t+O(t^3)$, with first derivative one at zero.

## 5. Rescaling and the whole angle interval

Subdivide the desired circular arc into $N$ cells each of length $l/N$. In each cell scale the six pieces of Section 4 by
$$
                   \sigma=\frac l{6LN},\qquad t=\frac{\theta}{6N}.
$$
Use material width parameter $x/\sigma$ in the unscaled pieces. Choose $N$ sufficiently large and then $\epsilon>0$ sufficiently small for that **fixed** $N$. Each cell has exactly the position and frame of the prescribed arc at both ends, hence the same is true after any number of cells. Every output plate and following input plate agree on planar affine extensions. The induced metric is fixed for the entire real turn interval.

Here are explicit uniform estimates for the choices. Each unscaled $x$ window is finite once $N$ is fixed. On that window $y$ tends to zero uniformly with $\epsilon$ and $z=y-\epsilon\beta/\omega$ remains in the common convergence disk by taking $N$ large first. On the transition the metric is $ds^2+R^2 dx^2$ and the frame equations give
$$
        |D^2F[v,v]|\le |k|+O(\epsilon)
$$
in unscaled coordinates for a unit vector, by the bounds on $m,n$ and the connection from Section 1. The connector second derivatives are $O_N(\epsilon)$. Thus on a scaled cell, uniformly over the turn interval,
$$
    |D^2 F_\theta[v,v]|
          \le \frac{L\|B'\|_\infty |\theta|}{l}
                     +O(1/N)+O_N(\epsilon).
$$
Here the $O(1/N)$ follows by dividing the quadratic remainder in (3) and the cubic turn adjustment by $\sigma$. All coefficients governing that remainder are fixed before increasing $N$. Since $L\|B'\|_\infty$ can be made arbitrarily close to one, and the metric tends to the identity as $\epsilon$ decreases at fixed $N$, this proves (1) and its principal curvature version with room to spare. The area fraction follows in the same way from $1/L$ tending to one. At $x=0$ and $\theta=0$ each meridian is exactly straight and $k$ has nonzero turn derivative wherever $B'$ is bounded away from zero, by (3) and its analytic derivative. For example one can ensure this on a compact interior interval by the convergence of $B_j'$ there to one, which follows from the Bernstein derivative coefficients. All six pieces pass through zero with the same nonzero angular derivative in the cell.

Every label lies within longitudinal distance $l/N$ of a cell endpoint at its own transverse coordinate. Integrating the uniform second derivative bound from the exact edge frames proves uniform $C^1$ closeness, with derivative error $O(1/N)$ and position error $O(1/N^2)$. This applies without any comparison of second derivatives to those of the circular arc. The sequence chooses different intrinsic metrics only to prove the approximation and the cost bound. Each individual assembled motion already gives an exact solution of its own metric.

If $A<2\pi$, the reference strips are embedded with uniform separation away from the material diagonal by compactness. Near the diagonal the uniform second derivative estimates and near-orthonormal first derivatives give a uniform lower chord bound. Thus sufficiently close approximants are embedded. For the reach assertion fix a radius $r$ strictly below the uniform reference reach. When $A>0$ the reference at $|\theta|=A$ has reach at most $l/A$, by its center of curvature. Choose $\delta$ with $r((1+\delta)A+\delta)/l<1$. If there are two nearest points to a center at distance below $r$ along a sequence converging as above, distinct limiting feet are impossible by the reference reach. Centers are bounded, and compactness and injectivity give vanishing material separation. Taylor's formula along the joining material segment and the one-sided derivative condition then give
$$
      \limsup\frac{|F_\theta(p)-F_\theta(q)|^2}{|p-q|^2}
                          \le r((1+\delta)A+\delta)/l<1 .
$$
The ratio tends to one by the first derivative convergence and the vanishing separation. This contradiction handles edges and corners as well. The case $A=0$ follows from the same argument with arbitrarily small $\delta$.

The use of six pieces specifically removes the axial drift, centers the chord, and solves its length with a regular equation through zero turn. A prescribed arc may therefore be replaced independently of the neighboring turns and without a correction of any other panel pose.
