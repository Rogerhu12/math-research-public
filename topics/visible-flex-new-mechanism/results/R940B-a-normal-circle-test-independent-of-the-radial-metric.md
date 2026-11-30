# A normal-circle test independent of the choice of radial metric

Consider a regular $C^2$ oriented annulus $X(t,p)$ with $p$ of period $2\pi$. Fix its geometric latitude foliation. The quantities below can be read in any positively oriented angular registration of each latitude, including registrations depending on $t$. Define
$$
J=X_t\times X_p,\qquad w=|J|,\qquad v=|X_p|,\qquad N=J/w,\qquad L=\int_0^{2\pi}v\,dp.
$$
Write $K$ for the Gaussian curvature. The arclength mean normal $b$, signed Gaussian mass per unit $t$ denoted by $I$, and directed mass $a$ are
$$
b=L^{-1}\int v N\,dp,\qquad I=\int K w\,dp,\qquad a=\int K w N\,dp .
$$

### 1. The exact identity

Suppose the induced metric in some angular registration $\alpha$ has the form
$$
m(t)^2dt^2+D(t)^2(d\alpha+c(t)dt)^2,\qquad m,D>0.
$$
Then
$$
D=L/(2\pi),\qquad  a=I b,\qquad
I=-2\pi\frac{d}{dt}\left(\frac{D_t}{m}\right).
\tag{1}
$$
The middle equality uses only two physical jets and contains no prescribed target function.

Indeed, the shift $\alpha\mapsto\alpha+\int c(t)\,dt$ removes the mixed term. In meridian arclength $ds=m\,dt$, the warped metric has $K=-D_{ss}/D$. On a latitude its area density is $mD\,d\alpha$ per unit $t$, whereas its arclength is $D\,d\alpha$. Hence $Kw\,dp=(I/L)v\,dp$ pointwise. Integrating this equality against $1$ and $N$ proves (1). The middle identity also follows whenever the curvature and transverse speed $w/v$ are both functions of latitude. For the warped formula take the radial coefficients of class $C^2$, or use it on cells with compatible continuous traces.

The term $a$ has an interpretation independent of the angular parametrization of the Gauss image. Write
$$
\mathcal A(t)=\tfrac12\int_0^{2\pi}N\times N_p\,dp .
$$
Then $\mathcal A'=a$. The Weingarten equation gives $N_t\times N_p=KJ$. For smooth fields differentiate the boundary integral and integrate by parts on the circle. For $C^2$ immersions the normal is $C^1$. Periodic smoothing of the normal in $C^1$ on a compact interior cylinder gives
$$
\mathcal A(t_1)-\mathcal A(t_0)=\int_{t_0}^{t_1}\int N_t\times N_p\,dp\,dt .
$$
The right hand integrand is continuous, giving the derivative. The same integral identity extends to a regular endpoint by continuity.

In particular $a$ has zero component perpendicular to $b$ when $b\ne0$, and $a=0$ when $b=0$. The full test $a-Ib$ avoids division by a small mean normal. It also tests the parallel component using the actual Gaussian mass. Under a change of positively oriented angular coordinate the arclength measure is unchanged and the extra term in the radial tangent is parallel to the angular tangent. Under an increasing radial relabeling $a$ and $I$ acquire the same radial Jacobian. Thus vanishing is independent of the choice of these coordinates for the given physical foliation. A fixed proposed metric must also give the prescribed value of $I$ in (1).

### 2. Finding where a physical change can help

A stronger pointwise necessary residual is
$$
q(t,p)=K w/v-I/L .
$$
It has arclength mean zero and
$$
a-Ib=\int vqN\,dp,\qquad
|a-Ib|\le L\left(L^{-1}\int vq^2\,dp\right)^{1/2}.
$$
This follows from the definitions and $|N|=1$. More generally each bounded test field on the physical circle can be paired against the same signed density. A small vector integral can coexist with large discrepancies on opposite arcs.

For an admissible $C^2$ spatial increment $Z$, write a dot for its directional derivative at fixed raw material coordinates. Then
$$
\dot J=Z_t\times X_p+X_t\times Z_p,\quad
\dot w=N\cdot\dot J,\quad
\dot N=(\dot J-N\dot w)/w,\quad
\dot v=X_p\cdot Z_p/v .
$$
With $l_{ij}=N\cdot X_{ij}$, put $k=(l_{tt}l_{pp}-l_{tp}^2)/w=Kw$. Thus
$$
\dot l_{ij}=\dot N\cdot X_{ij}+N\cdot Z_{ij},\qquad
\dot k=\big(l_{pp}\dot l_{tt}+l_{tt}\dot l_{pp}-2l_{tp}\dot l_{tp}-k\dot w\big)/w .
$$
Differentiating the actual arclength normalization gives
$$
\dot b=L^{-1}\int [\dot v(N-b)+v\dot N]\,dp,\qquad
\frac{d}{d\epsilon}(a-Ib)=\int[\dot k(N-b)+k\dot N]\,dp-I\dot b .
$$
These formulas require only the two jets of $X$ and $Z$. The same data give $\dot q$ by the quotient rule. For a variable quadrature its node and weight derivatives must also be included.

### 3. Scope for material selection

The test applies to every rotational metric compatible with these actual latitudes. A measured violation can guide a spatial change even when the meridian speed, angular radius and twist are still being selected. A change of latitude foliation changes the test. Relative $C^0$ closeness of metric tensors alone controls neither Gaussian curvature nor the two-jet residual above. Finite sampled integrals give diagnostics. A strict exact obstruction for a specified foliation requires a justified nonzero bound on the actual integral or pointwise residual. Passing these conditions leaves the three Gram components, global matching, injectivity, all-time reach and macroscopic displacement to be established for the final material.
