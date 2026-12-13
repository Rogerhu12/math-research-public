# A nonzero optical derivative on the actual alternating-height spheres

**Proved.** On the [genuine nonplanar-waist spheres](./R940-a-genuine-nonplanar-waist-on-a-thick-rotational-metric.md), choose the fixed smoothing width sufficiently small and then $e\ne0$ sufficiently small. Work with physical variations of the shape at fixed metric, **before** imposing the optical condition for the assignment. Use the even mirror class and allow the auxiliary scalar forcing on the positive side as there. On the one-dimensional homogeneous shot corresponding to a unit change of the waist mixed amplitude, the optical row is nonzero. In particular one can prescribe this row instead of the waist amplitude, while retaining the one scalar forcing.

Here is a quantitative version. In the original coordinates of the rotational profile let $\mathcal D$ be the variation of the full positive-slope characteristic map from the lower to the upper parabolic boundary after a quarter shift, averaged in the fixed computing angles of the actual sphere. Then on that shot
$$
              \mathcal D=2e\,C_\epsilon+o(|e|),\qquad
            -.084678<C_\epsilon<-.084677 .                               \tag{1}
$$
Here $\epsilon$ is the fixed smoothing width. In the zero-width limit the narrower certificate below applies. The averaged variation is minus twice the optical functional of the nonplanar registration. We use both halves and the longitudinally varying waist height in computing this constant. A computation that treats the actual material waist as the computational seam would not give the same test.

## The shot and its first-order data

Use $x,\theta$ for physical material coordinates, $k=k_{\rm mat}$, $f''=kf$, $G=1+f'^2$, $D=f f'$, and
$$
       u=(\sqrt G f B_{\theta\theta}-1)/G,\qquad v=f B_{x\theta}/\sqrt G .
$$
The exact equations on the full negative region, by (2) of the [physical variation calculation](./R940-a-certified-cubic-coefficient-removes-the-even-obstruction-on-the-exact-Airy-sphere.md) at scale one, are
$$
 u_x=v_\theta-D W,\qquad v_x=-k u_\theta+G W_\theta,\qquad
                   W=\frac{k u^2+v^2}{1+Gu}.                            \tag{2}
$$
At $x=0$ the longitudinal variable is the material waist; this need not be $t=0$ of the assignment. Fix the actual computation chart when taking the geometric variation. Impose the true terminal differential and allow the second-equation auxiliary scalar forcing, but do not solve the angle equations yet. Prescribe $q_2(0)=1$ on the computational circle. This shot exists uniquely by the geometric part of the nonplanar sphere proof, since we are at a true solution, so both omitted residuals vanish. The physical variations $P=\dot u,Q=\dot v$ obey the differential of (2) on the whole negative band with no forcing there. They extend with the correct symmetry through the moving interface by the jet calculation.

Use the rotational quantities of the fixed smoothed reference, denoted below by subscript zero when needed. Put $Y''=4k_0 Y,\ Y(0)=0,\ Y'(0)=2,\ R=Y'/2$. Uniformly in the negative band and with any fixed small number of derivatives,
$$
 \begin{aligned}
 u&=eY\cos(2\theta)+o(|e|),& v&=eR\sin(2\theta)+o(|e|),\\
 P&=Y\cos(2\theta)+o(1),& Q&=R\sin(2\theta)+o(1).
 \end{aligned}                                                           \tag{3}
$$
The first line follows from the actual nonlinear construction in material coordinates. The second follows from continuity of the augmented inverse at the reference, including reconstruction in the actual chart. The fields have the quarter-shift parity under $x\mapsto-x$. The negative coefficient $k$ differs from $k_0$ by $O(|e|^{3/2})$ away from both endpoints and the middle, since the pure linear shot uses zero $\beta$ variation. In particular the parabolic stations $\pm x_*$ are unchanged.

We will need
$$
             \langle P\rangle=2e Z+o(|e|),\qquad
      Z'=-D_0(k_0 Y^2+R^2)/2,\qquad Z(0)=1/12 .                          \tag{4}
$$
The derivative follows from (2)–(3), while $\langle Q\rangle=0$ by angular mirror. To check the initial constant without assuming the **varied** strip has closed periods, integrate from the pole. Denote by $W_0^{(2)}=(k_0 Y^2+R^2)/2$ the quadratic mean, continuing $Y$ with its regular decaying solution past the turn. The true and varied mean equations can be integrated on $x\ge0$, including the positive side and cap. On that side the auxiliary forcing of the variation is in the second equation only, on a region of identity assignment. At the cap pole $u,P$ tend to zero, by the bounded Cartesian second forms and $f\to\infty$, $G$ comparable to $f^2$. In the cap $|u|+|v|\le C |e|/f^2$, $|P|+|Q|\le C/f^2$ by the bounded polar forms and their changes. In fact both angular and longitudinal coordinate fields have length $O(1/f)$ there, and the first ratio in $u$ uses $\sqrt G f=O(f^2)$. For the first bound subtract the rotational form at the same metric, using the uniform $O(|e|)$ field estimate of the construction. Similarly $|D|=O(f^2)$ and $f$ grows uniformly exponentially. This gives integrable domination of the mean integrands divided by $e^2$ and $2e$, respectively. The first-order pair (3) extends on compact portions by the same first differential solve, with the reference regular polar continuation. Consequently
$$
     \lim_{e\to0}\frac{\langle P(0)\rangle}{2e}
       =\int_0^\infty D_0 W_0^{(2)}\,dx
       =\lim_{e\to0}\frac{\langle u(0)\rangle}{e^2}.                      \tag{5}
$$
These limits use no differentiation of the selected nonlinear root.

Compute the last limit on the true closed waist. Write $T,S,N$ for its unit tangent, unit meridian and outward normal, with $T\times S=N$. Its unit-speed tangent obeys $T'=-(1+u)N$ along the geodesic. Use subscript $3$ for the height component. From the height expansion in that construction including two angular derivatives,
$$
         T_3=(e/3)\sin(2\theta)+o(|e|),\qquad
         N_3=-(2e/3)\cos(2\theta)+o(|e|).
$$
The angle of the horizontal tangent projection has derivative $(1+u)S_3/(1-T_3^2)$ and mean derivative one by closeness to the circle. Expanding $S_3=\sqrt{1-T_3^2-N_3^2}$ gives
$$
       \langle u(0)\rangle=\tfrac12\langle N_3^2-T_3^2\rangle+o(e^2)
                              =e^2/12+o(e^2).
$$
This proves (4).

## The full circuit

Let $b=\sqrt{-k}$, $b_0=\sqrt{-k_0}$, $\tau(x)=\int_0^x b_0$, $\gamma=\tau(x_*)$ and $\alpha_0=\pi/2+2\gamma$. Use the lift $M$ which takes an upper-end angle $\theta$ to the lower by (1) of the registration proof, then follows the positive family to the upper boundary. In material coordinates the differential equation is
$$
                     \theta'=\frac{b-Gv}{1+Gu}.
$$
Indeed the numerator follows by solving the null quadratic of the second form using Gauss. The terminal computing angle $\psi$, the inverse of the material angle assignment there, satisfies
$$
              \psi(M(\theta))=\psi(\theta)+\alpha_0
$$
exactly, by the constant principal chart on the doubled negative strip. Hold this $\psi$ fixed when varying the characteristic. By definition
$$
 \mathcal D=\langle\psi'(\theta)\psi'(M(\theta))\dot M(\theta)\rangle .
$$
In the doubled computing coordinates the positive slope is $\sqrt{-k_0}$ and its variation is $-(s/\rho)(q+\sqrt{-k_0}p)$ from the geometric second form. The mixed means cancel by the quarter-shift exchange and the two diagonal contributions agree. Hence $\mathcal D=-2\int_0^{x_*}\sqrt{-k_0}\langle(s/\rho)p\rangle\,dt$ in the computing parameter. This explains the relation to the optical row and why the variation must use a density at each end.

Use the following quantities on the doubled material interval:
$$
 \begin{split}
 L(x)&=G_0(b_0Y-iR)e^{2i\tau(x)},\qquad
 J(x)=\int_{-x_*}^x L,\\
 H&=\int_{-x_*}^{x_*}
    \{b_0G_0(G_0Y^2/2-Z)-\Im(L\bar J)\}\,dx,\qquad
 c=e^{2i\gamma}J(x_*).
 \end{split}
$$
The lift is $M=\theta+\alpha_0+e\Re(c e^{2i\theta})+o(|e|)$ and $\dot M=\Re(c e^{2i\theta})+o(1)$. At intermediate $x$ replace $J(x_*)$ by $J(x)$. The positive sign of $L$ uses the initial shift by $\pi/2$, which reverses the second harmonic. Also
$$
                        \langle\dot M\rangle=2eH+o(|e|).
$$
Indeed at fixed angle the differential of the velocity is
$$
    -G(Q+bP)+G^2\{P(v+bu)+u(Q+bP)\}+O(e^2).
$$
Its mean divided by $2e$ tends to $b_0G_0(G_0Y^2/2-Z)$ by (3)–(4). In composing the first term with the moved angle there is the product of the first-order angular derivative and the accumulated first-order displacement. The linearized path equation has the same product in reverse roles. Each contributes $-e\Im(L\bar J)+o(|e|)$ to the mean by averaging the two harmonics. All expansions follow by the integral equations with bounded angular derivatives, including at $b=0$.

Write $\psi=\mathrm{id}+e\psi_1+o(|e|)$ through one derivative, by the first variation of the assignment. Its nonconstant part at first order must be $\Re(c e^{2i\theta}/(1-e^{2i\alpha_0}))$, by differentiating the conjugacy to first order and irrationality. The two factors $\psi'$ add equal means since
$$
 \Re\frac{i}{1-e^{2i\alpha_0}}
       =\Re\frac{i e^{2i\alpha_0}}{1-e^{2i\alpha_0}}
       =-\tfrac12\cot\alpha_0 .
$$
Thus $C_\epsilon=H-|c|^2\cot\alpha_0/2$ as in (1).

## Evaluation and stability through the smoothing

Write $X+iJ_+=\int_0^{x_*} L$ and let $H_+$ denote the integral for $H$ restricted to this half with primitive starting at zero. By $L(-x)=-\overline{L(x)}$ and evenness of $Z$, the formula becomes
$$
 C_\epsilon=2H_++2X J_+-2 J_+^2\cot\alpha_0.                             \tag{6}
$$
Both one-sided double integrals contribute equally by exchanging their variables under $x\mapsto-x$. The cross term is $-\Im(-(X+iJ_+)^2)=2X J_+$. The quantities in (6) converge to the zero-width values as the fixed width is reduced. In the [reference construction](./R940-a-waist-resonance-with-alternating-heights-and-two-arithmetic-gaps-on-a-thick-Airy-sphere.md) the coefficient in optical coordinates changes only on an initial segment of length $\epsilon$, stays bounded and bounded away from zero there in absolute value, and the rest is translated in $x$ by a distance tending to zero. Thus the solutions for $f,f',Y,R$ differ at the end of this segment by $o(1)$ and converge uniformly on the remaining translated intervals by ordinary linear ODE dependence. The integrals for $Z,L$ and $H_+$ converge by the displayed equations. The positive tuning of the resonance does not enter these negative initial value problems.

Run [the enclosure script](../scripts/r940_certify_the_two_sided_waist_optical_coefficient.js) with no arguments. It gives at zero width
$$
 \begin{split}
 .01644598447&<X<.01644598449,\qquad
 .44647203633<J_+<.44647203635,\\
 .21218316301&<H_+<.21218316304,\qquad
           -.08467741238<C_0<-.08467741230 .
 \end{split}
$$
Here are the certification details. Set $v=1-\sqrt{-t/a}$ in the reference's projective variable. Use $a=(3\gamma/2)^{2/3}$,
$M_0=1+2a(1-(1-v)^2)$, $dx/dv=2a(1-v)/(.3M_0^2)$ and $b_0=.3 M_0^2\sqrt a(1-v)$. Integrate $f,f',Y,R,Z$ and the two real primitives of $L$ and $H_+$ by their stated derivatives times $dx/dv$. Add the cosine and sine of $2\tau=2\gamma(1-(1-v)^3)$ by the rotation equation, giving $\cot\alpha_0=-\sin(2\gamma)/\cos(2\gamma)$ at the end. Initial conditions are $(1,0,0,1,1/12,0,0,0,1,0)$.

Bisect the two positive roots with endpoint verification; $\pi$ uses Machin's identity with alternating-series tails. For 512 equal steps the code checks that the initial box plus all first increments on the box enlarged by $.5$ in each direction lies strictly in that enlargement. The solution cannot leave by first exit. Compute Taylor coefficients by convolution and division of the right-hand sides through degree nine, integrating by division by the new index. Use the tenth coefficient evaluated with the enclosing state and argument intervals for the whole-step remainder, valid by Taylor's theorem at the intermediate point. Binary64 addition, multiplication and division expand the raw interval endpoints by $2^{-49}$ times their maximum absolute value plus $10^{-200}$, exceeding the operation and endpoint rounding including in the subnormal range. All divisions exclude zero. This proves the enclosures and then (1) by continuity.

The nonzero slope removes one unknown and one row in a linear solve. The scalar forcing is still present, and neither its removal at every phase nor any increase in amplitude follows from this slope alone.
