# R1179. Exact material area, the normalized two-sided tube and free spatial shape controls on the macroscopic R1165 sphere

Fix the initial $F_0$, marking and $g_*=F_0^*e$ of R1165. There is a strongly continuous $C^2$ movie of complete three-dimensional embedded spheres having **exactly the original area form at every material point and phase**. Its initial diameter is below $9.90$, its two-sided reach exceeds $.9938$, its pointwise fixed open grip has diameter at least $2$, its whole-image held displacement exceeds $1.9855$, and its terminal image has positive distance from the initial one modulo all Euclidean isometries. The physical outer return and both end caps are free to change. A neighborhood of three-component shape perturbations with fixed initial field and grip retains the required geometric ratios and exact material area after a scalar transverse stretch and a compact material correction. We give the actual scalar derivative and the divergence correction with the grip present.

This removes the whole-image area floor of R1177 by changing the spatial shape. The construction imposes one scalar metric equation on the closed sphere. The remaining two relative-metric eigenvalues are positive reciprocals; their actual uniform proximity to one is still required. The small pre-registration Cartesian metric estimate below is separate from the post-registration shear.

## 1. The signed physical area budget in every longitude

Use the raw R1175 moving-front positions (its equation (1), before meridian registration) and both caps and the turning piece of that construction. Denote this embedding by $Y_t$ and its area by $\mathcal A(t)$. Re-registration would leave the same images and the same total areas. In this natural chart the incoming metric is exactly $g_*$. Recall
$$
 S=2.85,\quad A=1.37,\quad a=.32,\quad R=1.05,\quad
 k_x=1.003,\quad k_y=.997,\quad c_0=2.51,\quad
 Y_c(S)-Y_{c_0}(S)=t^2 .
$$
In channel formulas $Y_c$ denotes the axial primitive. Write $s=\sin\alpha_c$, $C=\cos\alpha_c$, $\alpha_c=\Theta(l-c)+\delta(2P_7(l/S)-1)$ and $\widehat r=r_c-E(c)P_7((l-.60)/1.4)$ as in R1175. At fixed true material angle the lower graph is $(k_x\widehat r\cos\phi,k_y\widehat r\sin\phi,Y_c-g(V))$, $V=k_y\widehat r\sin\phi$. Reflection gives equal area for the other channel. The caps and turn still have their original area at this stage. The area per $dl\,d\phi$ in one channel is
$$
 k_xk_y\widehat r\,n,\qquad
 n^2=(\widehat r')^2+s^2\cos^2\phi/k_x^2+
                  (s\sin\phi/k_y-\widehat r'g'(V))^2.             \tag{1}
$$
Primes on $\widehat r$ are material $l$ derivatives.

Put $M=\int_{\mathbb R}(\cos\Theta(w)-\cos a)\,dw$. Before smoothing this is $2R(\sin a-a\cos a)=2R\int_0^a x\sin x\,dx$. The smoothed excess is supported within $[-Ra-\eta,Ra+\eta]$, and its integrand changes from the uncluttered one by at most $\eta/R$ with $\eta=10^{-6}$. Hence $.0224<M<.0230$. The whole changing front lies within $[0,S]$. Omitting temporarily the weak background $\delta=10^{-7}$ and endpoint correction gives the exact relations
$$
 \partial_c r_c(l)=\cos a-\cos\Theta(l-c),\qquad
                     \partial_c\int_0^S r_c=-M.                   \tag{2}
$$
The weak angle and endpoint correction cost below $.000001$ in the second formula: their pointwise contributions to the first are bounded by $2a\delta$ each. Also $|\partial_c\widehat r|<.052$, $|\widehat r'-C|<2\,10^{-7}$, $|E'|\le2a\delta$. Throughout, $t^2/(2a)\le c_0-c<(5/3)t^2$.

With $\widehat r'=C$ and $g'=0$ the multiplier in (1) is $n_e=(1+\beta s^2)^{1/2}$, $|\beta|=|\cos^2\phi/k_x^2+\sin^2\phi/k_y^2-1|<.0061$. Thus $|n_e-1|<.00031$, $|\partial_\alpha n_e|<.00194$. When $g'$ is included, $|n-1|<.00034$ and at fixed $g'$ the additional angle derivative costs below $.00005$: differentiate the length of $(C,s\cos\phi/k_x,s\sin\phi/k_y-Cg')$ with $|g'|<.000022$ and length $>.996$. The product rule and the unit-vector derivative give the displayed bound. The resulting angle variation in $\partial_c\int\widehat r(n-1)$ costs below $4.11(2a)(.00199)$. The undifferentiated multiplier times $\partial_c\widehat r$ costs below $S(.052)(.00034)$. The sharp spatial strips contribute through
$$
 \int |\partial_c g'(V)|\,dl \le
       (.052/.948)\int |g''| < .00000121 ,
$$
by changing to the monotone $V$ on a ray; the zero-sine case follows by continuity. Here $|\partial_{g'}n|<.321$. The endpoint-velocity adjustment adds below $.000004$ on the differentiated integral: $\int|\partial_c(\widehat r'-C)|\le2a\delta$, and differentiating the coefficient of that increment costs at most $3(2a+.000002)\sup|\widehat r'-C|$ before multiplication by $4.11$. The costs together are below $.0055$. Including $k_xk_y=.999991$, (1),(2) now give the angular and global inequalities
$$
 .016<-\partial_c\int_0^S k_xk_y\widehat r\,n\,dl<.029,\qquad
       .31t^2<\mathcal A(t)-\mathcal A(0)<.608t^2\quad(t>0).      \tag{3}
$$
Both channels are counted in (3). Also $\mathcal A(0)>200$: the two channels give more than $4\pi(.993)\int_0^S(A+.948l)\,dl$, the turn more than $2\pi(.993)(4.07)(3.711)$ by its true axial rise, and the two caps at least $2\pi(.993)A^2$.

## 2. A transverse area root, all normal chords and whole-image separation

Fix the world line $(X,V_g,h)$, $X\in\mathbb R$, with $V_g=-.125$ and $h$ the original lower planar grip height. Relative to this line let $B_\lambda$ act by $X'=X$, $V'=V_g+\lambda(V-V_g)$, $Z'=h+\lambda(Z-h)$. For the actual unit normal $n$ and area of $Y_t$ the transformed total area is
$$
 \mathcal B(\lambda,t)=\int_{Y_t}
            \lambda\sqrt{1-(1-\lambda^2)n_X^2}\,dA.              \tag{4}
$$
It increases strictly from zero to $\mathcal A(t)$ for $0<\lambda\le1$, and its area multiplier is between $\lambda^2$ and $\lambda$. Choose the positive root $\mathcal B(\lambda(t),t)=\mathcal A(0)$. Equations (3),(4) prove uniqueness, $\lambda(0)=1$ and
$$
        1\ge\lambda(t)\ge\mathcal A(0)/\mathcal A(t)>.9969.
$$
For $t>0$, $\lambda(t)<1$. The derivative of (4) on the root interval exceeds $.9969\mathcal A(t)$: the first square root in the product derivative is at least $\lambda$, and the other term is nonnegative. The physical root therefore has uniform transversality also at phase zero.

Set $G_t=B_{\lambda(t)}Y_t$. Its complete unregistered area is $\mathcal A(0)$. Before the affine change every R1175 image, including the raw one, had both ordered signed tangent-chord ratios bounded by $1$. Under an invertible linear map $B$, the normal is $B^{-t}n/|B^{-t}n|$, the signed numerator is multiplied by $1/|B^{-t}n|$, and the squared chord length grows by at least $\sigma_{\min}^2$. The new two-sided reach is therefore at least $\lambda^2>.9938>.1D_0$, using $D_0<9.90$. Its principal curvatures have absolute value at most $.984/\lambda^2<.991$. All cross-chart pairs are included. No normal estimate uses a subsequent material parameterization.

The true terminal upper pole of R1173/R1175 is within $4.56$ of the long world line: it originally has $X=V=0$, $Z=H_0+2-h+10^{-9}$, $H_0<2.352$, $0<h<.121$. It moves by less than $.0031(4.56)<.01414$ under the final affine map. Its distance to the entire initial image was above $1.9997$, so the new whole-image held distance exceeds $1.9855>.2D_0$. Both non-$C^3$ marked ellipses persist as the only two such image curves, with nonzero third normal jumps preserved on an affine image. Their distinct major semiaxes in $X$ are unchanged and their minor $V$ semiaxes are multiplied by $\lambda(1)<1$. No Euclidean isometry, including a reflection, identifies the images. Alternatively the marker-center distances change by more than $1.98$. Compactness of bounded rigid alignments gives positive quotient distance.

In the natural material before the next registrations the complete relative metric error of $G_t$ is below $.043$. In the normalized channel basis of R1175 §5, at matching raw addresses the angular entry difference is at most $1.007[2(.0231)/1.37+(.0231/1.37)^2]+2(.000022)^2<.0344$, the mixed at most $.00046$ and the meridian at most $.0008$ from the change in $b^2C^2+s^2$ and the actual spatial shear. The least reference eigenvalue exceeds $.992$. Hence the largest relative error before $B_\lambda$ is below $.0353$, and the final affine map adds at most $(1-\lambda^2)(1+.0353)$. The other three charts were originally rigid. The complete registered tensor is addressed separately below.

## 3. Fixing the entire long planar grip pointwise

Let $U$ be the R1165 lower open rectangle $|X|<1$, $|V-V_g|<.005$. In the physical lower-chart horizontal coordinates use a smooth cutoff equal to one on $|X|\le1.0005$, $|V-V_g|\le.006$, supported in $|X|<1.25$, $|V-V_g|<.08$. This support is a valid lower material chart: its pre-affine radial coordinate is below $1.28<A$. Flow there for unit auxiliary time with vector field $(-\log\lambda)(V-V_g)\chi(X,V)\partial_V$ and use zero outside. Call the resulting global material diffeomorphism $P_t$. Throughout a neighborhood of $\overline U$ it keeps $X$ and sends $V$ to $V_g+(V-V_g)/\lambda$. The trajectories there remain in the common strictly flat region. In fact allowing $|X|\le1.0004$, $|V-V_g|\le.0057$ after the small expansion still gives pre-affine radius below $1.01$, $V<0$, off the lower mark. Thus the actual map $G_tP_t$ on this neighborhood is precisely $(X,V,h)=F_0$. The entire original open grip is fixed, not just its axis, and its diameter is at least $2$. No change in area integral or image has occurred.

The support cutoff need not be turned off in the very thin sliver between the long rectangle and the inner disk rim. It is a material diffeomorphism on the larger available chart; only the points where exact grip is asserted use flatness. This avoids demanding a large derivative at either end of the grip or imposing an unintended rigid open channel collar. The material map begins at the identity, varies continuously in $C^2$, and extends as the identity through the other charts and seams.

## 4. Pointwise equality of material area with the grip, seams and poles present

Write $\omega_t$ for the oriented area form of $G_tP_t$ and $\omega_*$ for that of $F_0$. Choose the fixed orientation of the marked sphere throughout. We have $\int(\omega_t-\omega_*)=0$ exactly, and their difference vanishes on one fixed open neighborhood of the closure of $U$ for every $t$. The forms are at least $C^2$ in smooth material coordinates in this construction. Away from the two original non-$C^3$ mark edges the known positions are at least $C^3$, including the matching meridional clock across each rim. This follows from the vanishing angle derivatives of the stated original cap and turn cutoffs; (1) equals the original jet on entire open collars and adds no new seam. At each marked edge the cap is a planar patch plus a normal graph proportional to $(1-r^2/r_m^2)_+^3$. The cross term linear in its slope vanishes from the Gram in horizontal coordinates, also after the diagonal $B_\lambda$. The remaining contribution to the area density vanishes to order four and is $C^2$ across the edge. $P_t$ is smooth and does not pass a mark through the grip. Ordinary Cartesian charts apply at the polar centers. These statements verify the positive-density regularity for this family rather than upgrading a general $C^2$ immersion.

Here is a direct divergence construction with no cap seam held artificially fixed. The complement of a slightly enlarged closed rectangle about $\overline U$ is connected. Cover the compact possible support of $\omega_t-\omega_*$ there by finitely many relatively compact coordinate rectangles, adding overlapping connecting rectangles in that complement. A subordinate partition splits the difference into compactly supported pieces. Route the integrals of the pieces along a tree of the overlapping rectangles: at each leaf subtract its mass times a fixed unit-integral smooth form in its overlap with its parent and add that term to the parent. Finite induction leaves integral zero in every rectangle, including the root by equality of total area. All choices can be fixed before changing $t$.

In a rectangle, after enlarging the coordinate range slightly, let $d(x,y)dx\wedge dy$ be one of the resulting compactly supported zero-integral pieces; take a compact smooth $b(y)$ of integral one there. Put
$$
 f(x)=\int d(x,y)\,dy,\qquad
 U^x=b(y)\int_{-\infty}^x f,\quad
 U^y=\int_{-\infty}^y[d(x,s)-b(s)f(x)]\,ds .
$$
Both components are compactly supported in the rectangle and $\partial_xU^x+\partial_yU^y=d$. The one-form $U^x dy-U^y dx$, extended by zero, has derivative $d(x,y)dx\wedge dy$. Summing gives one $C^2$ form $\beta_t$ supported off the fixed neighborhood of the grip, depending continuously in $C^2$ on $t$, with $d\beta_t=\omega_t-\omega_*$. For $0\le s\le1$ use the strictly positive $\omega_{s,t}=(1-s)\omega_*+s\omega_t$. The vector field $W_{s,t}$ defined by $\iota_{W_{s,t}}\omega_{s,t}=-\beta_t$ has a complete $C^2$ flow $\Phi_{s,t}$ on the compact sphere, equal to the identity near the grip. Cartan's formula gives
$$
 \partial_s\Phi_{s,t}^*\omega_{s,t}
     =\Phi_{s,t}^*(\omega_t-\omega_* -d\beta_t)=0.
$$
Thus the *same* complete three-dimensional output
$$
                  F_t= G_t\circ P_t\circ\Phi_{1,t}
$$
fixes the real open grip and induces exactly $\omega_*$ at every label and phase. At $t=0$ both material maps are the identity. The construction is strongly continuous in $C^2$ by the spatial $C^2$ bounds of the vector fields and their continuous dependence on the compact $(s,t)$ rectangle. Since it is a diffeomorphism of the whole material sphere, local chart descriptions on both sides of a seam describe the same Cartesian position and derivatives. The auxiliary flow is allowed to move the material labels of the marker edges and of portions of a former rim. The image marks, their semiaxes, the pointwise material grip and all Euclidean pair estimates have the specified meanings independently of that freedom.

The resulting fixed-metric equation and its residual can be checked directly pointwise. With $q_t=F_t^*e$, $\det(g_*^{-1}q_t)=1$. If $T=\operatorname{tr}_{g_*}q_t$, the exact relative spectral error on the final material is
$$
       \|g_*^{-1/2}(q_t-g_*)g_*^{-1/2}\|
                 =\frac{T+\sqrt{T^2-4}}2-1.                       \tag{5}
$$
It need not be small just because the determinant is one. In particular the $10^{-6}$ criterion is equivalent here to $T-2\le (10^{-6})^2/(1+10^{-6})$ throughout the field. The unregistered estimate in §2 is not a proof of this very small registered trace bound. The choice of tree and partition fixes one area registration. Subsequent area-preserving material motions, as well as shape motions followed by the physical and material restoration, remain available.

## 5. Uniform free physical perturbations at fixed full area and normalized thickness

The preceding construction is not confined to three rigidly prescribed pieces. For a concrete admissible neighborhood start on the complete physical surfaces $G_t(M)$ of §2. Let $E_t$ be a $C^3$ spatial displacement along them, zero at $t=0$, vanishing on fixed neighborhoods of the two mark curves and the slightly enlarged grip, continuous in phase in the spatial norms used below. It may have arbitrary tangential and normal components on either cap, on the turn, and on any part of either channel away from those protected sets. Impose
$$
 \sup ( |E_t|,\ |\nabla E_t|_{\rm op},\
                        |\nabla^2 E_t|_{\rm op})\le10^{-5},        \tag{6}
$$
with the actual intrinsic covariant derivatives of its three world-coordinate functions, on the complete baseline surface. Use sufficient material regularity across seams for the perturbed area densities to remain $C^2$ (for instance a $C^3$ material displacement off the protected marks). We show a uniform open range; (6) is not proposed as the maximum physical amplitude that can be reached by successive corrections.

For $H_t=G_t+E_t$ the differential on a baseline unit tangent has singular values between $1-\eta$ and $1+\eta$, $\eta=10^{-5}$. The new normal differs by at most $3\eta$: in a baseline orthonormal tangent frame the unnormalized cross changes by at most $2\eta+\eta^2$ and its normalizing variation is bounded more sharply by the inclination of the tilted tangent graph, whose normal slope is at most $\eta/(1-\eta)$. This last estimate alone gives the stated bound. The absolute principal curvature is below $(.991+\eta)/(1-\eta)^2<.992$ by its projected second derivative in the baseline Levi-Civita connection. In a pair of baseline chord length $d\ge.50$, the new ordered signed chord ratio is at most
$$
       \frac{1/.9938+6\eta/d+4\eta/d^2}{(1-2\eta/d)^2}
                                                        <1.007 .  \tag{7}
$$
Here $2\eta$ bounds the difference of the endpoint displacements. For $d<.50$ project the straight chord back to the baseline whose reach exceeds $.9938$. The resulting intrinsic route has length at most $d/(1-.25/.9938)$, hence its new length is less than $.68$. The new surface is embedded: nearest projection of $G_t+E_t$ back to $G_t$ defines a local diffeomorphism, because it stays in the regular tube and the chord-normal inclination is $O(\eta)$ there. In detail the nearest point to $G_t(p)+E_t(p)$ is within $2\eta$ of $G_t(p)$, so the projected-chord route between those two baseline points has length below $2\eta/(1-\eta/.9938)$. Their normals differ by at most $.991$ times that length, which together with the preceding slope bound makes the tangent projection injective. The projection map is homotopic to the identity by the same construction with $sE_t$, hence is a degree-one covering, a diffeomorphism. For a short pair the new minimizing geodesic has length below $.68$ and curvature below $.992$. Integration on the middle tangent and on either initial normal therefore gives the signed ratio at most $.992$, as in R1175. In particular the entire $H_t$ has reach at least $1/1.007$.

Restore its area by one further stretch $B_\gamma$ about the same long line, using the true normals and area of $H_t$ in (4). The total area before this root is between $(1-\eta)^2\mathcal A(0)$ and $(1+\eta)^2\mathcal A(0)$. For factors just above one the area multiplier is between $\gamma$ and $\gamma^2$, and below one it is between $\gamma^2$ and $\gamma$. Monotonicity now brackets the unique correcting factor by $1-.00003<\gamma<1+.00003$. Thus the final signed radius is at least
$$
       \frac{(1-.00003)^2}{(1+.00003)\,1.007}>.9928>.1D_0 .
$$
The pole estimate of §2 loses less than $.0002$ from the additional perturbation and stretch, so held distance still exceeds $1.9853>.2D_0$. The material correction in §3 uses the total factor $\gamma\lambda$, still inside the same flat grip neighborhood. The two preserved world marks have center separation changed by more than $1.98$ from the original. The protected marker neighborhoods and $C^3$ regularity elsewhere prevent additional non-$C^3$ image markers. The area flow in §4 now applies anew to the actual perturbed fields. All these assertions hold for both signs of a physical perturbation satisfying the specified conditions.

For a local physical correction the full first variation of the root and the compensated metric can also be given without finite differences. At a baseline of already correct total area write $v$ for a world velocity and
$$
 p(v)=\operatorname{tr}_{q}\langle dF,dv\rangle
         =\operatorname{div}_{q}v^{\top}-2H v^\perp
$$
in the convention $\langle \nabla_i n,F_j\rangle=-II_{ij}$. Let $P$ be orthogonal projection onto the transverse $V,Z$ plane and $b$ any fixed point on the long axis. The derivative of the auxiliary physical stretch is
$$
 \dot\gamma=-\frac{\int p(v)\,dA}{\int(1+n_X^2)\,dA},\qquad
         v_1=v+\dot\gamma\,P(F-b).                                \tag{8}
$$
Indeed the tangential trace of $P$ is $1+n_X^2$, and the denominator exceeds $200$. In the grip coordinates compensate there by the material field $W_g=-\dot\gamma(V-V_g)\partial_V$ with the cutoff of §3, when beginning on an already registered field fixing that patch. Then $v_2=v_1+dF(W_g)$ is zero close to the grip and $\int p(v_2)=0$. Apply the actual divergence construction of §4 to solve $\operatorname{div}_q W=-p(v_2)$ with $W=0$ near the grip. The full linear output is $v_2+dF(W)$ and its metric variation is
$$
    2\operatorname{sym}\langle dF,dv_2\rangle+\mathcal L_Wq,
      \qquad \operatorname{tr}_{q}
       [2\operatorname{sym}\langle dF,dv_2\rangle+\mathcal L_Wq]=0 .
$$
The volume in this argument is material two-dimensional area, with no enclosed three-dimensional volume target. Formula (8) retains the shared true initial metric, and the denominator has a uniform actual positive bound, including on the two active ends. It gives spatial and area-preserving material directions for reducing the remaining shear in (5); it does not establish a two-component right inverse on the entire sphere. The complete determinant and geometric ratios, and the open spatial correction domain above, are the claims for this fixed input.
