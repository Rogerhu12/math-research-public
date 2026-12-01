# R1257. A two-height family crosses an entire critical line on both wings, and a separate metric design has moving principal directions

**Proved.** A rectangle with coordinates $(x,\phi)$ carries one fixed positive metric and a family of embedded patches for every $\pi/3\le t\le2\pi/3$. Its two material heights are $U=x$ and $V=y(x,\phi)$. The entire middle line is critical for $V$. Both wings, the physical tangent across that line, its two-jet, and the vertical tangencies at the other two edges come from the same explicit primitive. The reflection exchanging the wings is a true world reflection at every phase. A second construction gives an analytic metric on a separate open rectangle, also supporting this whole phase interval. Its coefficients depend on two independent spatial variables and have varying eigendirections in height coordinates. We give its full first-order design system and actual regular initial data. Neither rectangle has yet been closed to a surface.

## 1. Two wings in one regular material chart

Take $c=1/2$, $0\le\phi\le\pi$, $|x|\le1/100$, and set
$$
 b=\cos\phi,\quad p=\sin\phi,\quad A=(1+c^2p^2)^{-1/2},\quad
 I(\phi)=\int_\phi^{\pi/2}\sin^2 v\,A(v)\,dv,\quad
 m=2p/A+2c^2 b I .
$$
These functions are analytic past the ends. The functions $A,p,m$ are even under $\phi\mapsto\pi-\phi$, and $b,I$ are odd. Write $\gamma=\sqrt{1+c^2}$. On $[0,\pi/2]$,
$$
 m'=2b/A-2c^2p I,\qquad
 I\le\pi/2-\phi\le\pi b/2,\qquad
 \frac{d}{d\phi}(m/b)=2/(A b^2)\quad(b\ne0).
$$
The last equality follows also by differentiating $2\tan\phi/A+2c^2I$. The first two show that $m$ increases up to the middle. At the ends $m=2c^2 I(0)\ge\pi c^2/(2\gamma)>.35$, and its maximum is $2\gamma<2.24$.

Define the scalar fields and the one-form
$$
 z=xb/m,\qquad
 Y(\phi)=\int_{\pi/2}^{\phi} c^2 A(v)^3 b(v)m(v)\,dv,\qquad
 y=z^2+Y,\qquad
 \omega=\frac{2xb}{m^2}\,dx+H\,d\phi,\qquad
 H=c^2A^3m-\frac{4x^2}{A m^3}.
$$
In particular $z_\phi=-2x/(A m^2)$, $Y'=c^2 A^3 b m$, and $dy=b\omega$ identically, with no division at the middle. The fixed metric is
$$
 g=A^2 dx^2+\omega^2 .                                           \tag{1}
$$
Throughout the closed rectangle $A\ge1/\gamma>.894$ and
$$
 H>\tfrac14(.894)^3(.35)-.0004/(.894\cdot .35^3)>.05 .
$$
Its oriented material area density is $AH$. At $\phi=\pi/2$ both partial derivatives of $y$ vanish. The second normal-to-line derivative $y_{\phi\phi}=-H$ there is strictly negative. At either end $p=0$ the map $(x,\phi)\mapsto(x,y)$ is a regular chart; $y_\phi=bH$ has opposite signs on the two wings. For fixed $x$ each wing covers its height interval monotonically and both cover the same interval. Their two material points with the same heights will be kept distinct in the world.

On either open wing use $B=1/b$ with its actual sign; its square is the coefficient of $dy^2$ in (1). In $(x,y)$ derivatives, with the other coordinate fixed, one obtains
$$
 p_y=1/H,\qquad p_x=-2xb^2/(m^2H),\qquad
 z_y=-2x/(A b m^2 H),\qquad z_x=c^2 A^3 b/H .
$$
For example the last equality follows from $b/m+4x^2b/(A m^4H)=c^2A^3 b/H$. Thus $z_y=B^3p_x/A$ and $z_x=c^2A^3p_y/B$. These are the two stream equations of R1256. The same sign of $B$ must occur in both. The curvature on each wing and its continuous value at the middle are
$$
 K=-(B/A)^2p_x^2+c^2(A/B)^2p_y^2
   =\frac{b^2}{A m H}.                                            \tag{2}
$$
The first equality follows by differentiating the above stream equations in $K=-(\partial_x(B_x/A)+\partial_y(A_y/B))/(AB)$, or from R1256, §2. The quotient is unchanged if the local sign of $B$ is reversed in this curvature identity. At the middle (1) is positive analytic and its curvature is the continuous extension. The two wings are strictly positively curved and their common middle line has zero curvature.

## 2. One exact Cartesian primitive through the critical line

Throughout $\pi/3\le t\le2\pi/3$ put
$$
 C=\cos t,\quad S=\sin t,\quad d=\sqrt{S^2-c^2 C^2},\quad
 P=\sqrt{A^2-C^2},\quad Q=-CS/P,
$$
and form the actual smooth angle
$$
 L(\phi)=-\int_{\pi/2}^{\phi}
       \frac{c^2 C S\, A(v)^3 b(v)^2}{d\,P(v)^2}\,dv,\qquad
 \alpha=z/d+L.
$$
All the denominators have a positive uniform lower bound. Define the position by integration from $(0,\pi/2)$, where it is zero:
$$
 d(F_t^1+iF_t^2)=e^{i\alpha}
       \left(P\,dx+Q\,dy+i\frac{A p d}{P}\,\omega\right),\qquad
 dF_t^3=C\,dx+S\,dy .                                             \tag{3}
$$
Here and below $d$ as a scalar is the positive radical in the first display. On each wing (3) is the coframe in R1256 with $R=A Bp d/P$. Explicitly $Q_p/R=L_p=-c^2 C S A^3/(B d P^2)$ and $(R_p+Q L_p)/P=B^3/(Ad)$ by differentiating $P^2=A^2-C^2$ and $Q^2+R^2=B^2-S^2$. Also $-P_y/R=z_x/d$. Substitution gives $Q_x-R\alpha_x=P_y$, $R_x+Q\alpha_x=P\alpha_y$, the two real closure equations. Passing to the material chart makes every coefficient and derivative in (3) analytic at $b=0$ as well as at $p=0$. Hence its exterior derivative vanishes on the entire rectangle. Integration gives one position, is independent of the path, and gives zero period on every material loop. All first and second derivatives, including mixed ones, are the ordinary derivatives of (3) on the same chart.

The real length and orthogonality identities in R1256, or direct multiplication in (3) using $dy=b\omega$, give $F_t^*e=g$ everywhere, independently of $t$. The horizontal determinant in $(x,\phi)$ is $A H p d$, so the oriented unit normal satisfies $N_3=p d$. At each outer edge $p=0$ this is a vertical tangent plane with nonzero total area $AH$. At the middle $L=z=dy=0$ and $A d/P=1$. The two actual coordinate tangents there are
$$
 F_x=(P,0,C),\qquad F_\phi=(0,H,0).
$$
The function $y$ has lost both first derivatives while the position has two independent tangents. The family depends smoothly on $(x,\phi,t)$ through this entire line.

Under the material involution $\iota(x,\phi)=(x,\pi-\phi)$ one has $\iota^*dy=dy$, $\iota^*\omega=-\omega$, $\alpha\circ\iota=-\alpha$. Equations (3) and the shared anchor give the true world identity
$$
 F_t\circ\iota=(F_t^1,-F_t^2,F_t^3).
$$
The seam is the straight segment $x\mapsto(Px,0,Cx)$ with $P$ evaluated at the middle. At its center, $\Gamma^x_{\phi\phi}=\Gamma^\phi_{\phi\phi}=0$ in (1): at $x=0$ the mixed coefficient vanishes identically in $\phi$, $\partial_x H=0$, and $H_\phi=0$ at the middle by symmetry. The material unit direction $H^{-1}\partial_\phi$ therefore has signed normal curvature $-S/(Hd)$ there, since $Hess_g(F^3)_{\phi\phi}=-SH$ and $N_3=d$. Its absolute value changes between $t=\pi/2$ and $t=\pi/3$. Even an improper rigid motion preserving every material label could not produce that change.

## 3. Simultaneous embedding on a fixed nonzero width

First consider $x=0$. Then $y=Y$ increases strictly until $\pi/2$, and decreases strictly afterwards. As $S>0$, equal world heights of two distinct meridian points force them to be the reflected pair. They have distinct horizontal imaginary coordinates. Here are detailed uniform bounds proving this last assertion. At $x=0$, $H=c^2 A^3m$, $0<H<.56$, and
$$
 \partial_\phi F_t^2
     =H\big[ Q b\sin L+(A p d/P)\cos L\big].
$$
On the whole phase interval, $P^2\ge .8-.25=.55$, $d\ge\sqrt{11/16}>.829$, $|Q|<.68$ and $Ad/P>.73$. The integrand for $|L|$ is bounded by $.275 b^2$ since $|CS|\le\sqrt3/4$; hence $|L|\le .275\pi/4<.2161$ and $\cos L>.976$. On $\pi/4\le\phi\le\pi/2$, $H\ge\frac14(.894)^3\sqrt2>.252$, $b\le1/\sqrt2$, $p\ge1/\sqrt2$, and
$$
 \partial_\phi F_t^2>.252\big(.73\cdot .707\cdot .976-.68\cdot .708\cdot .2161\big)>.100.
$$
On $0\le\phi\le\pi/4$ its possible negative contribution to the integral is at most $.56\cdot .68\cdot .2161\cdot\pi/4<.065$. The middle is anchored at zero. Thus $F_t^2(0,\phi)<0$ at every point strictly before the middle, with opposite sign strictly after it. This proves injectivity on the entire physical meridian for all phases.

There exists one fixed $h\in(0,.01]$ on which the whole rectangle $[-h,h]\times[0,\pi]$ is embedded for every phase. To see this without selecting a different strip at every phase, suppose widths decreasing to zero gave distinct colliding pairs and phases. Compactness gives limit meridian points and a limiting phase. By meridian injectivity the two limits are one point. The map $(x,\phi,t)\mapsto(F_t(x,\phi),t)$ is an immersion there by (1), and a projection onto two independent position coordinates together with $t$ has nonsingular derivative. All formulas extend a little past the boundaries with $H>0$ locally. The inverse function theorem on this three-variable map rules out the two colliding sequences. The compact embedded rectangle with these jets is therefore a common-width, full finite-time result. We give no numerical lower bound for $h$ or a normalized tube radius. In particular the width $.01$ above is a quantitative immersion bound, while the asserted embedding uses a possibly smaller single width.

## 4. A determined design in general height coordinates

Here is a second independent input. On a regular height patch $U=x,V=y$ define
$$
 \mathcal G=\begin{pmatrix}E&F\\ F&G\end{pmatrix},\qquad n=(\cos t,\sin t)^T,\qquad
 g_t^{\rm hor}=\mathcal G-nn^T .
$$
When $g_t^{\rm hor}>0$, its flatness is the necessary and sufficient local condition. Its Euclidean development gives the first two coordinates and the third coordinate $n^T(x,y)$ restores $nn^T$. On a simply connected patch the parallel frame and the position are both single valued.

Write $P_1=E_x/2,\ M=F_x,\ R_1=G_x/2,\ Q_1=E_y/2$ and define
$$
 \rho=(P_1,M-Q_1)^T,\qquad \beta=(Q_1,R_1)^T,\qquad
 \Gamma=(F_y-R_1,G_y/2)^T.
$$
These vectors are the Christoffel symbols of the first kind, in their last index, for $xx,xy,yy$. They are identical for all the matrices $g_t^{\rm hor}$. Put
$$
 \kappa=F_{xy}-(E_{yy}+G_{xx})/2,\qquad
 \mathcal D=\beta\beta^T-\tfrac12(\rho\Gamma^T+\Gamma\rho^T).
$$
For any constant shift of the metric matrix to a positive matrix $T_0$, the numerator $K(T_0)(\det T_0)^2$ equals $\kappa\det T_0+\operatorname{adj}(T_0):\mathcal D$. Indeed $R_{1212}=\kappa+T_0^{-1}:\mathcal D$ by the coordinate curvature formula, and $R_{1212}=K\det T_0$. Let $J$ denote the positive right-angle rotation of coefficient vectors. With $\operatorname{adj}(nn^T)=Jn(Jn)^T$ and the rank-one determinant formula, flatness on an open interval of phases reads
$$
 \kappa\operatorname{adj}\mathcal G+J^T \mathcal D J
  =(\kappa\det\mathcal G+\operatorname{adj}\mathcal G:\mathcal D)I.
$$
A quadratic form constant on an open arc of the unit circle is the same constant times the identity. With $s=\operatorname{tr}\mathcal G-1$ the equivalent equation is
$$
 \mathcal D=\kappa T,\qquad T=\frac{\det\mathcal G}{s}I-\mathcal G.   \tag{4}
$$
To check the scalar factor, write $\mathcal D=d_0 I-\kappa\mathcal G$ and solve $d_0=\kappa\det\mathcal G+\operatorname{adj}\mathcal G:\mathcal D$. Positivity of $g_t^{\rm hor}$ at even one phase gives $s>0$.

If $\rho_\perp=J\rho$ and $\rho_\perp^T T\rho_\perp\ne0$, set
$$
 \kappa=\frac{(\rho_\perp\cdot\beta)^2}{\rho_\perp^TT\rho_\perp},\qquad
 D_0=\beta\beta^T-\kappa T,\qquad
 \Gamma=\frac{2D_0\rho}{|\rho|^2}
       -\frac{\rho^TD_0\rho}{|\rho|^4}\rho .                         \tag{5}
$$
Then $\rho_\perp^TD_0\rho_\perp=0$. In the basis $\rho,\rho_\perp$ this is the one constraint for $\operatorname{sym}(\rho\Gamma^T)=D_0$. Direct substitution gives its other two components. The full first-order system is
$$
 \begin{split}
 E_y&=2Q_1,\qquad F_y=\Gamma_1+R_1,\qquad G_y=2\Gamma_2,\\
 (P_1,M,R_1,Q_1)_y
   &=\big((Q_1)_x,\,(\Gamma_1+R_1)_x,\,(\Gamma_2)_x,\,
           (\Gamma_1)_x-\kappa\big).
 \end{split}                                                        \tag{6}
$$
The initial identities $2P_1=E_x,M=F_x,2R_1=G_x$ persist since their $y$ derivatives vanish. The last row recovers the definition of $\kappa$. Upon substitution of (5), system (6) is analytic in seven real variables and their first $x$ derivatives on the open denominator set. Cauchy--Kowalevski gives one analytic metric germ for analytic data on $y=0$ at a point in that set.

Choose the actual initial data
$$
 E=4/5+2x,\qquad F=0,\qquad G=2+2x,\qquad Q_1=0.
$$
Thus $P_1=R_1=1$ and $M=0$. At the center $\rho=(1,0)^T$, $\beta=(0,1)^T$ and $T=\operatorname{diag}(4/45,-10/9)$. Equations (5) yield $\kappa=-9/10$, $\Gamma=(2/25,0)^T$, $F_y=27/25$. The curvature there is
$$
 K(\mathcal G)=\frac{\kappa\det\mathcal G+\operatorname{adj}\mathcal G:\mathcal D}
      {(\det\mathcal G)^2}=\frac{\kappa}{s\det\mathcal G}=-5/16 .
$$
The derivative $\mathcal G_x=2I$ and the derivative $\mathcal G_y$ with zero diagonal and off-diagonal $27/25$ are independent. Thus the matrix cannot factor through one differentiable scalar on the patch. Its commutator has $[\mathcal G,\mathcal G_y]_{12}=(4/5-2)(27/25)\ne0$, so no fixed orthogonal rotation of height coordinates can simultaneously diagonalize all these matrices.

At the center $(g_t^{\rm hor})_{11}\ge .55$ and $\det(g_t^{\rm hor})=8/5-2C^2-(4/5)S^2\ge1/2$ throughout the phase interval. Compactness gives a common rectangle of positive flat matrices. To develop them, take the oriented orthonormal coframe from the positive Cholesky factor and compute its spin connection. Its exterior derivative is zero by (4). Choose the angle primitive on the rectangle with center value zero and sign to cancel the spin connection. The resulting rotated coframe is closed by the torsion equations. Its two primitives anchored at the center, together with $Cx+Sy$, give the actual position and its derivatives. Integration is smooth in phase. Every loop has zero period by use of the same primitive. Shrinking the rectangle once gives embeddings for all phases by the compactness and phase-inclusive local inverse argument of §3, here applied at a single center. There $\operatorname{Hess}_g(Cx+Sy)_{xx}=-5C/4$ and $N_3^2=1-(5/4)C^2-S^2/2>0$. Normal curvature in the material $x$ direction changes from zero at $\pi/2$ to nonzero at $\pi/3$.

## 5. The two outstanding joining conditions

The metrics of §§1 and 4 are different fixed inputs. Equations (4)--(6) apply in regular height coordinates. They do not propagate through the $\phi=\pi/2$ critical line, where $dy=0$, by an ordinary use of $(x,y)$ there. Equations (1)--(3) give a smooth position through that entire line. In both constructions $dU=dx$ is always nonzero. A smooth real function on a compact closed material surface has an extremum, so a complete construction with these global heights requires a further chart with a true $U$ critical point, or a change of family. Even at a proposed joining curve with regular heights, equality of three metric entries alone does not identify positions, tangent frames and second jets under one rigid motion per phase. The boundary match, closed-surface periods, a signed tube for the closed image, and both macroscopic quotients remain open. Runs 158 and 159 retain their original inputs and budgets.
