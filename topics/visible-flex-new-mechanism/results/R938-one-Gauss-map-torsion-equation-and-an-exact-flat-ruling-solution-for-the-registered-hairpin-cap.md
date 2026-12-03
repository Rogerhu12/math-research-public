# A registered Gauss map, its one remaining closure equation, and exact flat ruling transport for the complete hairpin cap

Use the [true periodic material belt](R938-a-periodic-shared-metric-hairpin-belt-and-two-closed-polar-receivers-preserve-all-intrinsic-distances-of-the-belt.md). At each phase its full embedded open collar, all original angular labels, and its outward Gauss map are prescribed. The narrow receiving metric in that result has already been excluded. The formulas below apply to a new smooth fixed receiving metric, and separate its pointwise Gaussian area equation from its independent spatial closure condition. They also solve that latter condition exactly on a flat open extension. No spherical completion or normal-tube certificate for its free portion is assumed.

## One scalar closure test for a prescribed full-sphere Gauss map

Let $(M,g)$ be an oriented smooth metric sphere. Denote its tangent area form by $dA$ and the unit sphere area form by $\omega$. Suppose a smooth map $N:M\to S^2$ has
\[
                  N^*\omega=K_g\,dA.
\]
Suppose in addition that on the entire connected true belt it agrees with its oriented spatial Gauss map. Use the orientation for which an ordered positive tangent frame followed by $N$ is a positive world frame.

The bundle of orientation-preserving linear isometries $TM\to N^\perp$ is a circle bundle with the connection induced by the two Levi-Civita connections, the second one pulled back from the unit sphere. The curvature difference vanishes by the displayed equation. Starting with the actual differentiated embedding on the belt at one point, parallel translation on this flat circle bundle gives a smooth global section $U$ since $M$ is simply connected. This elementary construction also proves the assertion in regions with $K_g=0$ or $dN=0$: it does not divide by curvature. The original differential is parallel as a map into $N^\perp$ with its projected connection, so the new $U$ agrees with it on the entire connected belt. On an annulus, the same conclusion requires its circle holonomy to be trivial; a parallel reference on a generator suffices.

Use ordinary world differentiation on the $\mathbb R^3$-valued one-form $\mathcal E(X)=U(X)$. Its exterior derivative has vanishing projection into $N^\perp$, by the torsion-free connection of $g$ and parallelism. With $A=U^{-1}dN$, in an oriented orthonormal pair $(e_1,e_2)$ the normal coefficient is
\[
 d\mathcal E(e_1,e_2)\cdot N
   =-\langle A e_1,e_2\rangle+\langle A e_2,e_1\rangle .
\]
Thus $A$ is symmetric if and only if $\mathcal E$ is closed. On the sphere all its periods then vanish and $X=X_0+\int\mathcal E$ is a single spatial immersion with induced metric exactly $g$ and prescribed oriented Gauss map $N$. The additive constant is fixed on the true belt. On an annulus the three translational periods are separately checked on a generator; they vanish if the form is closed and the original belt is kept. The principal curvatures are exactly the two signed eigenvalues of $A$, and $\|S\|=\|dN\|_{g,\mathrm{op}}$. Spatial injectivity, the far pairs of the signed normal tube, and diameter still require the developed $X$. If $N_\lambda$ varies continuously in sufficient spatial differentiability, the normalized parallel transport and the path integrals give $C^2$ continuity of these immersions. This is an equivalence for a whole field, not a pointwise criterion on a finite list of normals.

A useful exact linearization also holds before the final scalar vanishes. Put $d\mathcal E=\tau N\,dA$ and choose a variation of the frame with world infinitesimal rotation $\Omega=aN+U v$. The fixed-connection condition is
\[
       da=A^\top v,\qquad
       \dot\tau=\operatorname{div}_g v+a\,\operatorname{tr} A.          \tag{1}
\]
To see the first identity, variation of the tangential spin connection gives $d\Omega\cdot N=0$, and its scalar normal component is $da-\langle v,A\,\cdot\rangle$. For the second, differentiate $d\mathcal E$: the term $\Omega\times d\mathcal E$ exactly cancels the change $\tau\dot N\,dA$, while the remaining cross products of $d\Omega$ with the two tangents give their tangential trace. The projected derivative of $Uv$ is $U\nabla v$. In an invertible patch one may therefore use $\operatorname{div}_g(A^{-\top}\nabla a)+(\operatorname{tr}A)a$ as the true scalar derivative, with the three rigid world rotations in its kernel. At zero curvature retain (1) in its mixed form. No ellipticity or global inverse follows just from the area equation.

## An explicit angle equation with genuine spatial periods

In a ring use Fermi metric $ds^2+H(s,x)^2dx^2$ with orientation $dx\wedge ds$. Choose $e_{\rm up}$ to point from the waist into this half, and an oriented horizontal basis with that upward cross product. Orient the periodic material label so the waist is traversed counterclockwise in that horizontal basis; this may mean using the explicit reversal $x\mapsto-x$ of the original labels. All comparisons use the same reversal and translate back to the same marked points. Then the outward normal is $e\times f$ and its longitude increases along the original oval in the selected orientation. Write $Y=N\cdot e_{\rm up}$, let $\alpha$ be the longitude about this axis, and put $r=(1-Y^2)^{1/2}$. In the formulas here $|Y|<1$ and $\alpha$ increases once around the material circle. Denote the unit longitude and increasing-height tangents of the sphere by $e_\alpha,e_Y$, oriented so $e_\alpha\times e_Y=N$. Then
\[
 dN=r\,e_\alpha\,d\alpha+r^{-1}e_Y\,dY,\qquad
 \langle de_\alpha,e_Y\rangle=Y\,d\alpha.
\]
The source spin form in $(H^{-1}\partial_x,\partial_s)$ is $-H_s dx$. Consequently
\[
 e=U(H^{-1}\partial_x)=\cos\phi\,e_\alpha+\sin\phi\,e_Y,\quad
 f=U\partial_s=-\sin\phi\,e_\alpha+\cos\phi\,e_Y,\quad
 d\phi=-H_s\,dx-Y\,d\alpha .
\]
Equality of the two curvature forms is precisely $d\alpha\wedge dY=-H_{ss}\,dx\wedge ds$. At the planar waist take the positive horizontal orientation consistent with the outward oval normal, $e=e_\alpha$ and $f=e_Y$. On its solved hyperbolic outgoing rim the angle chart persists for sufficiently small $\varepsilon$: at $\varepsilon=0$ the derivative of the longitude is the strictly positive minimum curvature of the prescribed smooth compact family, and the actual solved map converges in $C^2$.

Pass to the inverse physical label $x=x(s,\alpha)$, of degree one, taking every $s$ derivative below at fixed $\alpha$. Write
\[
 Y_s=-H_{ss}(s,x)x_\alpha,\quad
 \phi_\alpha=-H_s(s,x)x_\alpha-Y,\qquad
 \phi_s=-H_s(s,x)x_s.                                              \tag{2}
\]
The equations for $\phi$ are compatible by the first equation. In particular the winding of its circle-valued primitive is inherited from the real initial frame. Set
\[
 A_1=r\cos\phi+(Y_\alpha/r)\sin\phi,\qquad
 B_1=-r\sin\phi+(Y_\alpha/r)\cos\phi .
\]
For $d\mathcal E=0$ one needs $\langle N_x,f\rangle=H\langle N_s|_x,e\rangle$. Here $N_x=N_\alpha/x_\alpha$ and $N_s|_x=(Y_s/r)e_Y-(x_s/x_\alpha)N_\alpha$. Therefore this independent equation is exactly
\[
           H A_1 x_s=H x_\alpha\,(\sin\phi/r)Y_s-B_1.                \tag{3}
\]
There is no arbitrary angular re-registration after imposing (3). Keeping its undivided version avoids calling a zero of $A_1$ a geometric singularity. The six physical jets, when (2)–(3) hold, follow either from $dX=He\,dx+f\,ds$ and differentiation, or from its two fundamental forms. In particular this representation can be checked against both physical rim functions at their original labels. A polar chart or a different nonsingular longitude is required where $|Y|=1$.

## Exact continuation through a flat annulus

Suppose the incoming actual data are given at $s=0$ and the selected free part is intrinsically flat, $H=a(x)+s\,b(x)>0$. Its curvature vanishes even when $b$ depends on $x$. Equation (2) makes $Y=Y_0(\alpha)$ constant along each normal longitude. For $x_0=x(0,\alpha)$ write
\[
       \phi(x,\alpha)=\phi_0(\alpha)-\int_{x_0}^x b(\xi)\,d\xi .
\]
Use this angle in $A_1,B_1$. The complete solution of (3) is given by a single scalar root for each longitude:
\[
 \int_{x_0}^x a(\xi)A_1(\xi,\alpha)\,d\xi+s\,B_1(x,\alpha)=0.       \tag{4}
\]
Indeed $\partial_x B_1=b A_1$, so the derivative of the left-hand side with respect to $x$ is $(a+s b)A_1$. When this is nonzero the implicit derivative in $s$ is exactly $-B_1/(H A_1)$. This argument includes $B_1=0$ and does not divide by it. Together with $x_\alpha>0$, it gives a unique smooth, single-valued physical map as long as those regularity conditions hold on its continued branch. Its position at fixed normal angle is
\[
 X(s,\alpha)=X(0,\alpha)+
 \left[-(Y_{0,\alpha}/r)e_\alpha+r e_Y\right]
             \int_0^s\frac{d\sigma}{A_1(x(\sigma,\alpha),\alpha)} .
\]
This follows from $X_s|_\alpha=f+H x_s e=f-(B_1/A_1)e$ and the rotation identity $A_1 f-B_1e=-(Y_{0,\alpha}/r)e_\alpha+r e_Y$. The generators are genuine straight lines in space. The formulas use the same initial labels and therefore preserve the spatial period automatically. Positions, signed curvature and far normal pairs on a proposed finite interval are testable, without any extrapolated positive-curvature solution.

For example at the exact cylindrical limit $a=1,b=Y_0=\phi_0=0$, $x=x_0(\alpha)$ is the inverse turning angle of the actual closed curve, $A_1=1$ and the rulings are vertical. On every *fixed* finite flat extension the roots and their first two angular derivatives are continuous in sufficiently many derivatives of incoming data and of $a,b$. Positivity of $x_{0,\alpha}$, $A_1$ and $H$ is uniform for the compact waist family. Thus a true sufficiently close flat inlet can be transported at all phases on that fixed interval. A flat inlet must first be genuinely reached at an intervening metric with $H_{ss}=0$; simply replacing the old negative outlet by it discards its prescribed second jet. Long extensions need fresh diameter and all-pairs tube estimates.

## A genuine common shutdown for the periodic smooth hairpin

Here is one way to produce the missing flat inlet in this example. Return to the upper half of the strictly positive $\varepsilon$ material at $v=h=.13$. The notation $s$ in this paragraph is outward physical meridional distance from this rim. In its already constructed physical extension $H_{ss}/\varepsilon$ is positive with a uniform lower bound for small $s\ge0$ on the *whole* circle. Fix $s_0>0$ small enough for that open strip, with $2s_0<.015$. Extend the positive function $J_{\rm old}=HH_{ss}/\varepsilon$ smoothly to a bounded positive function $j(s,x)$ for $0\le s\le 2s_0$, equal to $J_{\rm old}$ near zero, by interpolating to a fixed positive constant inside the old open strip. All its angular and radial derivatives of each fixed order have bounds independent of small $\varepsilon$. Choose $\chi(s)$ identically one on an initial subinterval, strictly positive up to $s_*=2s_0$, nonincreasing, and identically zero from $s_*$ onward, with a smooth flat endpoint. Freeze the new material there by
\[
       H_{ss}=\frac{\varepsilon\,j(s,x)\chi(s)^2}{H},
       \qquad H(0,x),H_s(0,x)\ \text{from the old material}.
\]
The scalar ordinary equation gives positive smooth $H=1+O(\varepsilon)$, $H_s,H_x=O(\varepsilon)$ with all required finite derivatives on this interval, agrees exactly with the old metric near zero, and is linear in $s$ after $s_*$. This changes the cap design only outside the solved period; in particular it is the same new material for all motion parameters.

The following estimate treats even the nonanalytic smooth angle transitions of our oval. Write $L,M,N_2$ for the coefficients $II_{xx},II_{xs},II_{ss}$ with the original sign of positive waist bending. Let $q=\sqrt{HH_{ss}}=\sqrt\varepsilon\,j^{1/2}\chi$, $N_2=(M^2-q^2)/L$, $V=-M/L$, and let $x=y(s,z)$ follow $y_s=V$ from $y(0,z)=z$. In this paragraph all fields below are composed with that map when differentiated at fixed $z$. Put
\[
 G=L y_z,\quad P=1/L,\quad Q=qP,\qquad
 c_1=H_s/H,\ c_2=H_x/H,\ c_3=HH_s,\quad
 C=c_1+c_2V+c_3(V^2-Q^2).
\]
Direct substitution of the two Codazzi equations gives for $s<s_*$,
\[
 \begin{aligned}
 G_s&=CG, & y_s&=V,\\
 V_s&=(q/G)Q_z+(q q_x)P^2-(c_1+C)V,\\
 Q_s&=(q/G)V_z+
 \left[\frac{\chi'}{\chi}+
   \frac{j_s+Vj_x}{2j}-C\right]Q,\\
 P_s&=V_z/G-CP.                                             \tag{5}
 \end{aligned}
\]
In the $V$ equation $q q_xP^2=(j_x/(2j))Q^2$ extends without any division by $\chi$ or $q$. The principal two-by-two block in $(V,Q)$ is symmetric. Differentiating $y$ and $G$ shows $(y_z/G)_s=V_z/G-C y_z/G$, so the last equation preserves $P=y_z/G$. Multiplying it by $q$ gives exactly the displayed $Q$ equation. The equalities hold from the initial data for all $s<s_*$ by scalar uniqueness. At $s=0$ one has $G=L=\widetilde k_\lambda+o(1)>0$, and $(V,Q)=O(\sqrt\varepsilon)$ in each required finite angular norm. These follow from the already solved outgoing strip and the original Gauss formula; a change of sign of the world normal only changes the simultaneous two-form convention.

For detail on regularity, fix an integer $m\ge4$. First solve the symmetric system for $(V,Q,G,y)$ on truncated intervals $s<s_*$. For $G,y$ compare to their initial values (using a lift of $y-z$ on the circle). When $|G|$ is separated from zero and these fields have bounded $H^m$ norms, the usual differentiated periodic energies for the first two equations have no top-order derivative loss: the mixed principal parts $(q/G)\partial_z$ have equal coefficients, while all $z$-derivatives of $j(s,y),q/G,c_i,C$ are bounded by ordinary one-dimensional product estimates. The coefficient $\chi'/\chi$ is independent of $z$ and contributes $(\chi'/\chi)\|\partial_z^i Q\|_2^2\le0$ at every order. Its unbounded absolute value near the cutoff is never placed in an upper energy coefficient. In particular the $V,Q$ norm has derivative at most a fixed multiple of itself in such a bounded neighborhood, since every remaining source has at least one $V$ or $Q$. The $G$ equation changes its own $H^m$ norm by $O(\varepsilon)$ on the fixed interval, with its coefficients depending on bounded $V,Q,y$. The change of $y$ is bounded by the integral of $\|V\|_{H^m}$. Gronwall and the $O(\sqrt\varepsilon)$ inlet therefore close this neighborhood uniformly right up to $s_*$. Taking successively higher orders gives the same conclusions in every prescribed finite derivative order; after the basic $C^1$ bounds close, the higher-order estimates are linear in the highest-order norm. The constants may depend on $m,s_0$ and the frozen cutoff. They are uniform across the compact set of motion parameters.

The equation for $P$ now bounds it and keeps it close to $P(0)$ in any fixed lower derivative norm. Thus $y_z=G P>0$. At the endpoint use $Q=qP$ in the $V$ equation:
\[
 (q/G)Q_z=(q/G)\partial_z(qP),\quad
 (q q_x)P^2=\varepsilon \chi^2(j_x/2)P^2 .
\]
These expressions and the equations for $P,G,y$ are smooth up to and through $q=0$ without a singular source. One more bounded angular derivative at a time gives endpoint limits of $y,G,V,P$ and their spatial derivatives, then time derivatives from these regular equations. The endpoint data are actual positive-$L$ Cauchy data, with $N_2=M^2/L$ and all jets matching a *true* following flat region. Smooth flatness of $\chi$ makes the derivatives of the terms containing $q$ vanish at $s_*$. Periodic Gauss–Weingarten integration has the initial spatial monodromy from the closed real rim, so this entire shutdown and its exit have actual periodic frame and position. This is a true transition for $(x,s)$-dependent $H$, not a substitution of the incoming $N_2$ by its flat value. Smooth dependence of the solution on $\lambda$ follows from the same difference energy one order lower; compactness gives a common small $\varepsilon$.

Apply (4) to these exact data for the following flat sleeve out to the fixed absolute waist distance $.18$. The assumed signs in (4) now hold by the uniform $C^2$ convergence to the original cylindrical solution and the positive minimum curvature of the waist. The identical construction is reflected for the lower side. The full genuine belt out to these two new rims has
\[
 D_{\rm solved}<2.31,\qquad
 (X-O_\lambda)\cdot n_{\rm out}>.24,\qquad
 |X-O_\lambda|<1.155,\qquad r_{\rm normal}\ge .24.
\]
Indeed its limiting cylinder has diameter at most $\sqrt{2.275^2+.36^2}<2.304$, maximal radius half of that about $O_\lambda$, both ordered surface-normal balls of radius $.25$, and absolute curvature below $3.96$. Apply the compact all-pairs argument of the preceding periodic-belt result on a fixed small enlargement. This whole extension pays the original metric on the retained belt, the same new $(x,s)$-dependent metric at every phase thereafter, and the full two physical jets at both exits. It still leaves one genuine free cap beyond the two reflected exits. In particular the width of this exact flat piece does not constitute the order-one projected curvature payment excluded for the narrow polar receiver.

## The opposite material tips of the new full oval give more room for the free cap

The original disk could observe only the points $x=\pm1$. The **periodic** solution also contains the two actual opposite horizontal tips $x=\pm d/2=\pm1.28$ on the original waist. Evenness and the half-period integral $\pi$ give the same vertical coordinate there and horizontal coordinates $\pm C_\lambda$, where
\[
       C_\lambda=\int_0^{d/2}\cos\theta_\lambda(x)\,dx .
\]
Reversing the angular convention of the normal formulas leaves this pair unchanged. The initial tangent angle is $x/2$ to $1.005$. Through $1.01$ it is at most $.5025+.005\cdot3.96<.523$. On $[1.01,1.28]$ use $\theta'\le3.96$ and integrate $(\sin\theta)'$ up to $\theta(1.28)=\pi/2$ to obtain
\[
 C_0\ \ge\ 2\sin(.5025)+.005\cos(.523)
              +\frac{1-\sin(.523)}{3.96}>1.093 .
\]
The numerical lower bound follows already using $\sin(.5025)\ge .5025-.5025^3/6$, $\cos(.523)\ge 1-.523^2/2$, and $\sin(.523)\le .523-.523^3/6+.523^5/120$. The terminal half chord at $x=1$ is $<.263$ while $\theta_1(1)>1.567$ and $\theta_1$ increases to $\pi/2$. Thus $C_1<.263+.28\cos(1.567)<.265$. Subtracting the two true chords and dividing by two gives
\[
                  \delta_{\rm mat}\ge C_0-C_1>.828
\]
for every extension of these material waist points, including after optimizing over the full Euclidean group. This is a stronger conclusion than the older observed pair. In particular, an initial diameter $D\le2.50$ and an all-phase normal radius at least $.25$ would now suffice.

These stronger budgets hold on a longer actual solved strip if that geometry is wanted. In the limiting cylindrical family the inward parallel body may be taken at radius $.251<1/3.96$ uniformly in phase. Its circumference gives $D(\gamma)\le d-(\pi-2)(.251)<2.274$. Thus on the two cylinders through $|v|\le .49$, both ordered surface-normal balls and the signed normal map have a strict margin at $.25$, and the actual geometric diameter is bounded in the limit by $\sqrt{2.274^2+.98^2}<2.478$. About the same center the maximal radius is at most half this bound and the greatest support minimum is bounded below by $.251$. The true periodic shutdown followed by formula (4) on this fixed larger flat interval converges in $C^2$ on a slight enlargement to those cylinders, for all phases, after one sufficiently small choice of the same positive $\varepsilon$. Hence the **actual** solved interval $|v|\le .49$ has $D_{\rm solved}<2.49$, $|X-O_\lambda|<1.245$, positive support $>.25$, and full signed normal radius at least $.25$ with all belt points included. The transported genuine original waist and both exact exit jets are kept. One may instead retain its earlier $.18$ rim to leave more area and radial travel for a new free cap. The larger allowed whole diameter follows from the fixed waist labels and does not depend on retaining a longer sleeve.

## The complete area budget and a global shape residual

There is an inexpensive independent limit on the allowed size of any new receiver. In a closed sphere of area $\mathcal A$ and reach at least $\rho$, its embedded open normal tube out to distance $r<\rho$ has volume
\[
 2r\,\mathcal A+(2/3)r^3\int_M K\,dA
       =2r\,\mathcal A+\frac{8\pi r^3}{3}.
\]
This follows by the normal Jacobian $(1+t\kappa_1)(1+t\kappa_2)$ and Gauss–Bonnet. At the initial time its diameter is at most $D+2r$, so the Euclidean isodiametric inequality bounds that volume by $\pi(D+2r)^3/6$. On taking $r\uparrow D/10$ one obtains $\mathcal A\le(107\pi/75)D^2$. At $D\le2.31$ this is below $24$. At the newly allowed $D\le2.50$ it is below $28.02$, hence less than $14.01$ per reflected half. An arbitrarily long annulus with finite angular radius can violate this bound even if it formally pays the signed area moment.

A direct cap design should check four separate quantities on the same objects: (i) $N^*\omega=K_gdA$ including end data, (ii) the scalar above giving spatial integrability and all periods, (iii) $\|dN\|_g$ and the diameter and global normal fibers of the developed map, and (iv) the Steiner projected-area coefficients of that map. As a consistency check, at every physical intermediate rim the derivative of the projected area of its Gaussian image equals $\int K_gY H\,dx$ in the outward increasing orientation, while that of its physical projected area equals $\int YH\,dx$ with the same sign. Where $K_g$ is independent of $x$ these two derivatives are in the ratio $K_g$. Orientation reversal reverses both signs. The three global moments for the upper half are those already proved in the periodic belt result. Neither a formal angular redistribution on a flat cone nor an area-preserving spherical diffeomorphism on its own supplies (3).
