# R349. Radial metric variations in the strictly negative part detect every nonplanar periodic waist

For every actual nonplanar waist in [R347](R347-unconditional-whole-negative-continuation-of-the-genuine-positive-correspondence.md) there is a smooth radial metric variation supported strictly between the waist and the turning circle for which the physical $\lambda=-a_0/m(0)$ strictly decreases. The support may be chosen arbitrarily close to the waist. The positive solution, both true turning traces, the waist location and all endpoint metric jets stay fixed. The variation produces actual nearby periodic half-surfaces.

## The admissible perturbation

Divide all lengths by the original waist radius $a_0$. In dimensionless meridian arclength $s$, increasing from the waist toward the positive end, the metric is $ds^2+a(s)^2d\theta^2$. Thus $a(0)=1$, $a'(0)=0$, and $d=a''(0)>0$ by strict negative curvature. Put $e=a'''(0)$. Let $\langle\cdot\rangle$ denote the normalized material-angle integral over the quarter. Use the signed physical second form
$$
 l=\mathrm{II}_{ss},\qquad h=\mathrm{II}_{s\theta},\qquad c=\mathrm{II}_{\theta\theta}/a .
$$
Here $c=aC<0$ with the R345–347 normal convention. For R347's original moving variables $u,v,m=\Pi_\phi v$ one has $h/c=u\circ\Theta^{-1}$, $c=a(1/v)\circ\Theta^{-1}$, and $d\theta=(v/m)d\phi$. Consequently $\lambda(0)=-\langle c(0)\rangle$.

Choose $b>0$ in a smooth metric neighbourhood lying entirely in the strict negative part. Put $a_\tau=a+\tau\eta$ for $\eta\in C_c^\infty(0,b)$. This varies one metric profile, with curvature $-a_\tau''/a_\tau$, and keeps the true state and physical frame at $b$. The two Codazzi equations and the Gauss determinant for the warped metric give
$$
 l=(h^2-aa'')/(ac),\qquad c_s=h_\theta/a+a'l,\qquad h_s=l_\theta-a'h/a. \tag{1}
$$
The discriminant of the angular principal matrix in $(c,h)$ is $4a''/(a c^2)>0$. On a compact strictly negative interval the real characteristic construction from [R345](R345-real-turning-continuation-and-the-whole-waist-slope-test.md) and its original R150 Cauchy construction therefore applies to the backwards Cauchy problem, retaining $c<0$ for all sufficiently small $|\tau|$. The solution depends differentiably in $C^0$ on the scalar parameter at a $C^2$ solution. Indeed on a sufficiently short compact interval the differentiated transport estimates on the difference of the two solutions give $O(|\tau|)$ in $C^1$ using the reference second derivatives. The difference quotient in the original system then tends to the solution of the linearized equation in $C^0$ by the characteristic integral equation and continuity of the first derivatives. Finitely many intervals suffice.

The original waist has the regularity just used. R282's $H^5$ root gives four continuous angular derivatives. In the local R345 subtraction its differentiated estimates can thus be used at angular order three, with bounded fourth root derivatives. Compactness gives convergence in angular $C^2$ at a strict radius. Strict hyperbolic propagation preserves two angular derivatives down to the waist; (1) gives the corresponding mixed and radial derivatives of total order two. The positive angular Jacobian $v/m$ preserves this regularity in material coordinates. The flat Euclidean connection, with the given frame and position at $b$, propagates the actual spatial quarter rotation and position period throughout every varied half. Reflection parity is preserved. No differentiable choice from the positive correspondence is needed.

## The actual scalar variation

Solve on a short strict interval with $P(0,\theta)=1,\ T(0,\theta)=0$ and $W=a'P-T_\theta$:
$$
 P_s=(l/c)W,\qquad T_s=P_\theta/a-2hW/(ac)+a'T/a . \tag{2}
$$
This linear adjoint has real characteristics. The variation of (1) has
$$
 \dot l=\frac{2h}{ac}\dot h-\frac{l}{c}\dot c-\frac{h^2}{a^2c}\eta-\frac{\eta''}{c}.
$$
Differentiate $\langle P\dot c+T\dot h\rangle$ in $s$, use (1), and integrate by parts in $\theta$. The two unknown state variations cancel by (2). At $b$ they vanish, whereas the value of this pairing at $0$ is $-\dot\lambda(0)$. Hence
$$
 \dot\lambda(0)=\int_0^b(A\eta+B\eta'+C_*\eta'')\,ds,\qquad
 \begin{aligned}
 A&=\langle(P_\theta+a'T)h/a^2-Wh^2/(a^2c)\rangle,\\
 B&=\langle Pl-Th/a\rangle,\qquad C_*=-\langle W/c\rangle .
 \end{aligned} \tag{3}
$$
Thus the physical observation for this particular objective is $A-B'+C_*''$ in distributions.

## Its first two waist coefficients

Write $q=1/c<0$ and $U=h/c$ in material angle. Equation (1) gives
$$
 \begin{aligned}
 q_s&=(Uq_\theta-qU_\theta)/a-(a'/a)qU^2+a'a''q^3,\\
 U_s&=UU_\theta/a-a''q q_\theta-(a'/a)U(1+U^2)+a'a''Uq^2.
 \end{aligned} \tag{4}
$$
The three unaveraged coefficients in (3) are
$$
 \frac{P_\theta U+a'TU-WU^2}{a^2q},\qquad
 P\left(\frac{U^2}{aq}-a''q\right)-\frac{TU}{aq},\qquad -Wq .
$$
The constant and linear averaged coefficients of $\mathcal E=A-B'+C_*''$ are
$$
 \boxed{\mathcal E_0=2d\langle Uq_\theta\rangle,\qquad
 \mathcal E_1=2e\langle Uq_\theta\rangle+4d\langle q(U_\theta)^2\rangle.} \tag{5}
$$
To check the two jets, differentiate the three displayed integrands zero/one, one/two, and two/three times, respectively, with the signs of $\mathcal E$. Substitute (2), (4) and the initial data. At $s=0$ one has $W=P_s=T_s=0$, $W_s=d$, $P_{ss}=d(U^2-dq^2)$ and $T_{ss}=-2dU$. The resulting unaveraged constant coefficient is
$$
 d(-qU_\theta+q_\theta U)-\partial_\theta(U^3/q).
$$
The unaveraged linear coefficient is
$$
 \begin{aligned}
 &e(-qU_\theta+q_\theta U)
 +d(-4qU U_{\theta\theta}+2q_\theta U U_\theta+3q_{\theta\theta}U^2)\\
 &\qquad+\partial_\theta(-4U^3U_\theta/q+q_\theta U^4/q^2).
 \end{aligned}
$$
The fourth radial derivative of the metric cancels. The terms multiplying $d$ have average $4d\langle q(U_\theta)^2\rangle$, using $6\langle q_\theta U U_\theta\rangle+3\langle q_{\theta\theta}U^2\rangle=0$.

Only averaged one-sided Taylor expansions are needed for a $C^2$ state. Use $A$ to first order and $B$ to second order. For the third-order expansion of $C_*$ first write $C_*=-\langle a'Pq+Tq_\theta\rangle$. Here $a'(0)=0$ and $T(0)=T_s(0)=0$, so only two derivatives of the underlying physical data appear. In (2) the third coefficient of $T$ is obtained by putting $P=1+\tfrac12 d(U^2-dq^2)s^2+o(s^2)$ and $T=-dUs^2+o(s^2)$ in $C^1_\theta$ into its first-order equation. These two expansions follow by differentiating (2) from its constant initial data using the $C^2$ coefficients, or directly by its integral equations. The displayed angular integration by parts therefore justifies the same coefficients without imposing stronger global smoothness.

Take a nonnegative nonzero $\psi\in C_c^\infty(1,2)$, and set $\eta_\epsilon(s)=\psi(s/\epsilon)$ with $2\epsilon<b$. Integration of these expansions in (3) gives
$$
 \dot\lambda[\eta_\epsilon]
 =\epsilon\,\mathcal E_0\int\psi+
   \epsilon^2\,\mathcal E_1\int t\psi(t)\,dt+o(\epsilon^2).
$$
If $\mathcal E_0\ne0$, choose the sign of the bump to give strict decrease. If $\mathcal E_0=0$, the $e$ term in (5) vanishes. Nonzero reflected odd $U$ has $U_\theta\ne0$ somewhere. Since $q<0$ and $d>0$, one has $\mathcal E_1<0$, and the positive bump gives strict decrease. Fix the chosen sufficiently small $\epsilon$ before choosing the scale $\tau$. A small positive step in the chosen direction gives an actual strict decrease of $\lambda$ and of $m(0)=-a_0/\lambda$. Conversely, if every compactly supported radial variation is invisible, (5) forces $U$ to be constant and reflection gives $U=0$.

## Scope of the minimization

The compact graph in R347 fixes its negative metric. The variations in (3) enlarge that class. An attained interior minimum in an enlarged class admitting these perturbations would be planar. A compact control ball can place its minimum on its boundary, and the strict sign obtained for a state-dependent $\epsilon$ does not give an iteration of finite total $C^2$ cost. A nondegenerate limiting metric, the embedding of the doubled surface, held displacement and reach remain separate conditions.

## Independent exact jet audit

The [symbolic checker](../notes/astra-529dca28-waist-metric-jets.py), verified with SymPy 1.14.0, starts from (4) and (2), computes three radial Taylor coefficients at arbitrary angular functions, and forms the two coefficients of the actual observation. Subtracting the two displayed unaveraged formulas gives two exact symbolic zeros. An arbitrary fourth radial metric coefficient is retained until its cancellation. The complete 57-byte stdout has SHA-256 `7ce670a871e64a79088bbb93b9d8ae1ae1a72ca9b2c59fc4c42f3a6f7714d583`; source SHA-256 is `94c10fd745183696bff5f5a80539fd44feec7f5eafff270df85c844a2ba449d7`. No original scientific fields or old numerical certificates are read or rerun.

The metric profile is a search variable here. Each resulting half has its own radial metric. A final fixed-metric isometric bending family must be constructed after obtaining and fixing one complete closed solution.
