# R398. The actual fractional incoming front and the exact simple-root height operator

For the [finite folded waist](../notes/2026-12-05-a95a6ced-finite-order-waist-control-input.md) use its [proved material-angle coverage](../notes/2026-12-05-a95a6ced-true-characteristic-coverage-of-the-material-grip.md). All statements below are local to the negative incoming front from the positive fold, before any other signal enters its clean side. They do not establish the full boundary control operator or a positive-cap match.

## Physical incoming front

Use material theta at the waist and optical time $x=X(s)=\int_0^s(e_0/a)\,ds$. Write $P=R$ and $Q=S_1$ for the two normalized R388 negative invariants, initially equal to the material-coordinate curvature radius. They obey
$$
 (\partial_x+Q\partial_\theta)P=d_1(Q-P)+d_2(P^2Q-P),\qquad
 (\partial_x-P\partial_\theta)Q=d_1(P-Q)+d_2(Q^2P-Q).
$$
Here $d_j=B_j ds/dx$. In the original radial variable $z=t^{2/3}$ one has $x=\sqrt c\,z^{3/2}(1+O(z^3))$ and $dx/dz=(3/2)\sqrt{z(c-z^3)}$. Also $B_1 ds/dz=1/(4z)-3z^2/[4(c-z^3)]-B_2 ds/dz$ and $B_2 ds/dz=VV_z/(H^2+V^2)=O(z^3)$. Thus $d_1=\gamma/x+O(x)$, $\gamma=1/6$, and $d_2=O(x^{5/3})$. On any compact interval before the outer root the negative part of $d_1$ is integrable. The term $d_1(Q-P,P-Q)$ with $d_1\ge0$ cannot enlarge the joint absolute supremum.

Let $\bar P,\bar Q$ be the smooth seven-angle background, $b=\theta(.65)$ its unchanged material fold label and $p=\rho_{\rm frozen}(.65)>0$. In the initial *material* coordinate, the difference from the third actual waist is zero immediately left of $b$ and is
$$
                    k(\theta-b)^5+O((\theta-b)^6)
$$
on the right, with $k=42\epsilon/(240d^5p^5)>0$ where $d=.05$. The integral giving the physical clock changes only in order six there, so it cannot modify this coefficient. All one-sided derivatives of this local difference exist. The other folded supports are disjoint.

Denote by $h_-(x,b)$ the negative characteristic of the smooth background, whose equation is $h'_-= -\bar P(x,h_-)$. In the time section used to convert it into positive feet in $[0,.54165]$, the initial dependence interval on its left lies in the region with unchanged data, including a neighborhood of its left endpoint. This follows from the established strict lens crossing and the monotonicity of the two-foot map. In detail at any such time the other (positive) foot is in $[0,.54165]$ and the negative foot is $b$; on a slightly enlarged compact time interval the opposite foot stays larger than the negative folded support. In the region on the clean side, uniqueness and finite dependence identify the true and frozen solutions. Their traces and that front characteristic consequently agree.

For a fixed $x>0$ on this section, evaluate at $\theta=h_-(x,b+\eta)$, $\eta>0$ small. Constants in the following estimates can be kept uniform on a compact subinterval of the clean section. The actual upper dependence foot of this point differs from $b$ by at most $C\eta$. Indeed the front itself is common and the scalar characteristic flows and their inverses are uniformly Lipschitz on this strict interval including the initial tip. In the $x$ equations this uses the bounded angular derivatives of $P,Q$; these follow from the waist regularity and the differentiated max estimate with integrable negative $d_1$, initially near zero, and ordinary continuation on compact strict intervals. The lower foot is separated from the other folded support. One can therefore replace the initial difference by a short pulse $f_\eta$, equal to the actual difference up to $b+C\eta$ and cut off outside $[b,b+2C\eta]$. Both the smooth linearized solution and the nonlinear solution agree at the evaluation point with those obtained from this replacement. The constants may be enlarged to obtain agreement on its angular neighborhood as well. Local, rather than spatially periodic, curvature prescriptions suffice here; the comparison can be performed on the universal cover.

For $j=0,1,2$ the pulse obeys $\|\partial_\theta^j f_\eta\|_\infty\le C_j\eta^{5-j}$. Let $Z$ be its nonlinear difference from the background. Subtraction of the two diagonal transport equations, using the full perturbed speeds on the left and the derivatives of the smooth background on the right, gives $\|Z\|_\infty\le C\eta^5$. One and then two angular differentiations give $\|Z_\theta\|_\infty\le C\eta^4$ and $\|Z_{\theta\theta}\|_\infty\le C\eta^3$. Specifically the singular term always remains $d_1$ times the difference of the differentiated components. All other linear coefficients are bounded by a constant times $1+|d_2|$, using the bounded background derivatives. The first derivative also has a quadratic term in $Z_\theta$, controlled by a short-pulse bootstrap and Gronwall on the fixed time interval. The second derivative has coefficients involving the already bounded $Z_\theta$. These estimates give continuation of the pulse solution on the entire interval in question. They follow first on a strict initial truncation and pass to the finite waist limit, since the nonpositive contribution from the positive singular part of $d_1$ was not integrated in absolute value.

Let $(u,v)$ be the linearized response to that pulse in the $(P,Q)$ variables. After subtracting it from $Z$ and using the *background* transport on the left, the extra sources have size $O(|Z||Z_\theta|+|d_2||Z|^2)$. Their first angular derivatives are $O(|Z_\theta|^2+|Z||Z_{\theta\theta}|+|d_2|(|Z|^2+|Z||Z_\theta|))$. The same max inequality gives
$$
       \|Z-(u,v)\|_\infty\le C\eta^9,\qquad
       \|\partial_\theta[Z-(u,v)]\|_\infty\le C\eta^8.
$$
In particular the leading values and first angular derivatives at this one-sided front may be found on a fully smooth background.

## Nonzero linear coefficients from the actual two transport equations

The linearization has the form
$$
 D_+u=(-d_1+b_{11})u+(d_1+b_{12})v,\qquad
 D_-v=(d_1+b_{21})u+(-d_1+b_{22})v ,
$$
where $D_+=\partial_x+\bar Q\partial_\theta,\ D_-=\partial_x-\bar P\partial_\theta$. The remaining $b_{ij}$ and their first angular derivatives are bounded on the chosen time interval, including the waist: they consist of terms in $d_2$ with smooth background fields and the angular derivatives of those fields. The strict speed gap $\bar P+\bar Q$ has a positive lower bound on a neighborhood of this compact incoming segment, including $x=0$.

At $(x,h_-(x,b+\eta))$ the distance to the common front is $O(\eta)$. For $x\ge L\eta$ with $L$ a sufficiently large fixed number, the backward positive characteristic crosses the clean front within time $C\eta$ by the strict speed gap. Its $u$ datum at that crossing is zero. Along this short piece the linear max bound is $|u|+|v|\le C\eta^5$. Integration of the first equation, retaining its diagonal integrating factor, yields
$$
                 |u(x,h_-(x,b+\eta))|\le C\eta^6/x .
$$
The bound uses $x-C\eta\ge x/2$ and $|d_1|\le C/x$ on the fixed interval. For the second equation use the integrating factor $x^\gamma I(x,\eta)$ along this negative ray, where
$$
 I(x,\eta)=\exp\int_0^x[d_1(t)-\gamma/t-b_{22}(t,h_-(t,b+\eta))]\,dt.
$$
It is uniformly bounded above and below, is continuous down to the front, and tends to one at the waist. The accumulated crossed term between $L\eta$ and the chosen exit obeys
$$
 \left|\int_{L\eta}^x t^\gamma I(d_1+b_{21})u(t,h_-(t,b+\eta))\,dt\right|
        \le C\eta^6(L\eta)^{\gamma-1}.
$$
The constant is independent of large $L$. This is small relative to $\eta^{5+\gamma}$ as $L\to\infty$.

At $x=L\eta$ first keep $L$ fixed and scale to $(t,y)=(x/\eta,(\theta-b)/\eta)$. On its backwards dependence region the initial profile divided by $\eta^5$ tends to $k y_+^5$; for this evaluation the rightmost initial scaled foot is $1+o(1)$, so the short-pulse cutoff can be placed beyond it. Smooth background speeds tend to $\pm p$, $\eta b_{ij}$ tends uniformly to zero, and $\eta d_1(\eta t)=\gamma/t+O(\eta^2t)$. Convergence of the solution to the frozen system on the bounded backwards region follows by subtraction and the same dissipative max inequality: the smooth frozen model and its first spatial derivative are bounded there, and the coefficient errors are uniformly small and integrable on each $0\le t\le L$. One may extend the scaled model data smoothly away from this bounded region. At the indicated evaluation the scaled spatial point tends to $1-pL$.

The frozen negative component for common initial data $f$ is exactly
$$
 v_0(t,y)=c_\gamma\int_{-1}^{1}(1+z)(1-z^2)^{\gamma-1}f(y+ptz)\,dz,\qquad
 c_\gamma^{-1}=\int_{-1}^{1}(1-z^2)^{\gamma-1}\,dz .
$$
The positive component has $1-z$ in place of $1+z$. To check this put $m=(u_0+v_0)/2$ and $j=(u_0-v_0)/2$. Their integrands multiply $f$ by $1$ and $-z$ respectively. Differentiation and integration by parts using $(1-z^2)^\gamma=0$ at the endpoints give $m_t+p j_y=0$, $j_t+p m_y=-2\gamma j/t$ and the required waist values. For $f=k y_+^5$, at $(L,1-pL)$ substitute $z=1-w/(pL)$. Dominated convergence gives
$$
 \lim_{L\to\infty} L^\gamma v_0(L,1-pL)
             =k c_\gamma 2^\gamma p^{-\gamma}\operatorname{B}(\gamma,6)>0 .
$$
Combining the two limiting steps, first $\eta\downarrow0$ at fixed $L$ and then $L\to\infty$, proves the actual limit
$$
 \lim_{\eta\downarrow0}\eta^{-5-\gamma}
    [Q-\bar Q](x,h_-(x,b+\eta))
    =\frac{k c_\gamma 2^\gamma p^{-\gamma}\operatorname{B}(\gamma,6)}
            {x^\gamma I(x,0)} >0.
$$
Here the $O(\eta^9)$ nonlinear remainder is already controlled. Differentiating the linear equations in $\theta$ gives the identical argument with initial coefficient $5k y_+^4$, with an extra bounded diagonal coefficient $-\partial_\theta c_-$ on the negative ray and analogous positive-speed term. The new inhomogeneous terms involve bounded angular derivatives of $b_{ij}$ times $u,v=O(\eta^5)$, which are $o(\eta^{4+\gamma})$ after the fixed-time integration. The derivative integrating factor equals $I(x,0)\partial_b h_-(x,b)$, since $\partial_x\log\partial_b h_-=\partial_\theta c_-$ on that ray. Also $5\operatorname{B}(\gamma,5)=(5+\gamma)\operatorname{B}(\gamma,6)$. Consequently the coefficient of $\eta^{4+\gamma}$ in the physical angular derivative $\partial_\theta(Q-\bar Q)$ is precisely the value coefficient above times $(5+\gamma)/\partial_b h_-(x,b)$, strictly positive. The other component and its first derivative are lower order on this front ($O(\eta^6)$ and $O(\eta^5)$ suffice on compact positive times). This establishes the leading one-sided value and derivative, not a full classical conormal expansion of all orders.

In these normalized variables the incoming physical invariant is $L=e_0 Q$. Its angular derivative at the fold has the same leading nonzero coefficient times $e_0>0$. In the true radial linearization with $q=\delta(n^2)$ the direct converted source on this branch has coefficient $+v_{\rm phys}/(2an)$ times $q\,\partial_\theta L$, where $v_{\rm phys}=1/C<0$. This coefficient is therefore genuinely nonzero in the open conversion interval of the third finite waist. The direct term's one-sided fractional kernel has order $5+1/6$ in the change-of-branch angle variable. This last statement concerns the local direct source only. Return through the final simple negative root, the positive chart, nonlocal and low-order terms, and any quantitative nonlinear inverse remain to be paid.

## Exact smooth-height reduction at either simple root

For a genuine smooth local embedding, choose a fixed Cartesian unit vector $e$ with $d=N\cdot e\ne0$ in the patch and put $z=F\cdot e$. The metric Hessian is $\nabla^2z=d\,II$ and $\det_g\nabla^2z=K(1-|\nabla z|_g^2)$. A fixed-metric height variation $h$ therefore satisfies $(\operatorname{cof}_g\nabla^2z):\nabla^2h+2K\langle\nabla z,\nabla h\rangle_g=0$. Let $v=1/C,\ u=B/C,\ U=u/a,\ D=\partial_s-U\partial_\theta,\ b=a'/a,\ H=A/C=u^2+Kv^2$. Where $C\ne0$, division by $dC$ gives exactly
$$
 D^2h+pDh+K\left[\frac{v^2}{a^2}h_{\theta\theta}+
  \left(\frac{v v_\theta}{a^2}+\frac{2v}{d}(U z_s+z_\theta/a^2)\right)h_\theta\right]=0,\qquad
 p=bH+2Kv z_s/d .
$$
Directly, the mixed metric Hessian contributes $2bU h_\theta$, converting its principal derivatives to $D^2$ contributes $(DU)h_\theta$, and writing $h_s=Dh+U h_\theta$ adds $pU h_\theta$. The background Codazzi identity
$$
           DU=K v v_\theta/a^2-bU(2+H)
$$
cancels all angular first-order terms without a factor of $K$. In the central physical flow $\Theta_s=-U(s,\Theta)$ with $\Theta_\xi>0$, the $\theta$-drift from transforming $h_{\theta\theta}$ also has a factor $K$. The angular second-order coefficient before this factor is $v^2/(a^2\Theta_\xi^2)>0$. Thus the true smooth background has the strengthened Levi structure $\partial_s^2+p\partial_s+K(A_2\partial_\xi^2+A_1\partial_\xi)$ at either simple root if the required $C,d$ remain separated there. A smooth scalar conjugation eliminating $p\partial_s$ adds a zero-order term and angular terms still multiplied by $K$.

This identity is local to the specified true embedding; the smooth finite negative body supplies its own coefficients. A positive truncated sequence does not inherit the negative coefficients or their lower bound on $C$. A uniform positive rim map for this sequence has not been derived. The incoming value and derivative proof above uses only the displayed characteristic equations and their explicit frozen model. In applying its short-pulse comparison, the $O(\eta^5)$ change in the two background speeds gives an $O(\eta^5)$ displacement of each characteristic on the fixed belt by Gronwall; this is smaller than the retained $C\eta$ margin of the cutoff. Equivalently the separate bounded inverse flow Lipschitz constants already control the two domains.
