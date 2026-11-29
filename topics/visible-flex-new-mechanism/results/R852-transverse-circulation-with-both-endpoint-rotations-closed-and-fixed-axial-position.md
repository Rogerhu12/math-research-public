# R852. Transverse material circulation with both true endpoint rotations closed and the axial position fixed

Use the R743 material, the R750 hard pieces and one complete genuine parent position $B=(X,Y)$ at original arclength label $s\in\mathbb R/P\mathbb Z$. The world axial coordinate is $X$. The real and imaginary parts of $Y$ are the two physical transverse coordinates. R829 shifts the entire spatial curve using its three-dimensional arclength. R850 balances a transverse curve at fixed $X$. Here a shift of its *transverse* arclength, followed by a transverse rigid rotation, preserves $X$ and its existing pointwise angular Gram throughout the motion. The two motions close at both real radial boundaries while removing an integral of the mixed error at each interior radius. Both remaining pointwise equations and the full shell still have to be evaluated.

## 1. Transverse reparametrization at the original material label

Write $w=|Y_s|>0$, $H=\int_0^P w\,ds$ and $\xi(u,s)=H^{-1}\int_0^s w\,dt$, with lift $\xi(u,s+P)=\xi(u,s)+1$. Fix a transverse origin $O$. Set $\Gamma(u,\xi)=(Y(u,s(u,\xi))-O)/H$, so $|\Gamma_\xi|=1$. Write
$$
 A=\tfrac12\int_0^P\operatorname{Im}(\overline{Y-O}\,Y_s)\,ds,\qquad
 m=\int_0^P(X_uX_s+\operatorname{Re}(\bar Y_uY_s)-g_{us})\,ds .
$$
For finite $q(u),\alpha(u)$ take $\rho=\xi(u,\cdot)^{-1}(\xi(u,s)+q)$ with the true periodic extension. Define the world surface by
$$
 \widetilde X=X,\qquad \widetilde Y=O+e^{i\alpha}[Y(u,\rho)-O]. \tag{1}
$$
Since $\rho_s=w(u,s)/w(u,\rho)$, the actual spatial angular Gram remains $X_s^2+w^2$ pointwise. Input rings already meeting $g_{ss}$ retain that equality. Others retain their actual error.

At fixed $s$ the unrotated radial tangent is $H'\Gamma+H[\Gamma_u+\Gamma_\xi(\xi_u+q')]$, with the three $\Gamma$ terms taken at $\xi+q$ and $\xi_u$ at the original $(u,s)$. Integrate its real scalar product with the new angular tangent. Changing $ds\,\xi_s$ to $d\xi$ makes the $H'H$ term an integral of $(|\Gamma|^2/2)_\xi$. The term $H^2\int\operatorname{Re}(\bar\Gamma_u\Gamma_\xi)\,d\xi$ is unchanged by a complete period shift. The term $H^2\int \xi_u(u,s(u,\xi))\,d\xi$ is also unchanged, since $|\Gamma_\xi|=1$. It need not vanish. The axial contribution is taken at the original $s$. The actual rotation contributes $2A\alpha'$. Therefore
$$
 \widetilde m=m+H^2q'+2A\alpha'. \tag{2}
$$
The mixed moment uses the full material measure throughout.

## 2. Exact return at both hard poses

Let $C$ be compactly supported between two hard collars and equal to one on the intended correction region. Choose $p'=\chi_2-\chi_1$ and $d'=\chi_4-\chi_3$ with each nonnegative bump having unit integral in its own real open window inside $C=1$. Their primitives vanish near both hard ends. Assume $A$ is nonzero where these rates or $C$ operate. Define
$$
 W=\frac{H^2}{2A},\quad J=\int Wp'\,du,\quad D=\int Wd'\,du,\quad
 K=\int \frac{Cm}{2A}\,du .
$$
For $J\ne0$, a signed pre-shift strength $b$ and installation amplitude $\tau$, put
$$
 Q=-\frac{K+bD}{J},\qquad q=bd+\tau Qp,\qquad
 \alpha'=-\tau\left[\frac{Cm}{2A}+W(bd'+Qp')\right],
 \qquad \alpha(u_L)=0. \tag{3}
$$
The bracket integrates to zero. Thus $\alpha=0$ and $q=0$ on both exterior hard open bands, with all available derivatives. This is zero real rotation, with the original material marks. From (2) one obtains
$$
 \widetilde m=(1-\tau C)m+(1-\tau)bH^2d'. \tag{4}
$$
At $\tau=1$ the whole mixed circulation vanishes throughout $C=1$. The transitions retain $(1-C)m$. At $b=\tau=0$ the original position and every original parameter column are unchanged. For all intermediate $\tau,b$, (1) exactly preserves both $X$ and the actual angular Gram.

The true radial tangent is $e^{i\alpha}(Y_u(u,\rho)+Y_s(u,\rho)\rho_u+i\alpha'[Y(u,\rho)-O])$ in the transverse plane. The radial Gram includes all three squares and their three cross terms in addition to $X_u^2$. The unaveraged mixed Gram uses this tangent at each material point. Neither is settled by (4).

If $B$ is $C^2$, $\xi$ has two radial derivatives without assuming $Y_{uus}$ pointwise. With $t=Y_s/w$, the second radial derivative of the primitive contains $\int_0^s |(\mathrm{Id}-t\otimes t)Y_{us}|^2/w$ and the distributional integral of $t\cdot\partial_s Y_{uu}$. The latter is $[t\cdot Y_{uu}]_0^s-\int_0^s t_s\cdot Y_{uu}$. Smooth periodic approximation in $C^2$ preserves the positive-speed margin and proves the formulas. The inverse is $C^2$ and obeys
$$
 \xi_s(u,\rho)\rho_u=\xi_u(u,s)+q'-\xi_u(u,\rho).
$$
A second radial derivative and the mixed/angular derivatives of the original defining equality supply the other three true inverse jets. The integrands defining $m,A$ have one radial derivative, enough for $\alpha''$. Consequently (1) is a single $C^2$ surface. All its six jets match on the two real open bands. This integration-by-parts argument concerns a continuous material integral. A finite interpolant has its own derivatives and measured errors.

## 3. A finite nonplanar example on the actual terminal turn

Use the R750 rigid transform of the true R743 terminal profile $(x(u),\gamma(s)-v(u)N(s))$. Its rotation fixes the axial direction. The half-turn center $O_\lambda$ stays constant in $u$; the R730/R743 source tube keeps the interior parallel circles simple. The original orientation is clockwise. If $A_0>0$ is the unsigned area of the source ring, its inner parallel curves satisfy
$$
 H=P-2\pi v,\quad A_{\rm abs}=A_0-Pv+\pi v^2,\qquad
 \frac{d}{dv}\frac{H^2}{2A_{\rm abs}}
       =\frac{H(P^2-4\pi A_0)}{2A_{\rm abs}^2}>0. \tag{5}
$$
Indeed $\int k\,ds=-2\pi$, $H'=-2\pi$ and $A_{\rm abs}'=-H$ in the inward-distance variable. The actual curve has a straight open arc and a curved U, so the equality case of the planar isoperimetric inequality is excluded. The true $v(u)$ increases strictly in all four chosen fillet windows. Take $\chi_1,\chi_2$ in $(.625,.627)$ and $(.747,.749)$; take $\chi_3,\chi_4$ in $(.628,.6295)$ and $(.743,.745)$. Each may be a normalized $[t(1-t)]^3$ on its physical window. Put $C=1$ on $[.625,.749]$ and zero off $(.623,.751)$. The signed $J,D$ are nonzero: in either pair their magnitude is bounded below by
$$
 \frac{H_{\min}(P^2-4\pi A_0)[v_{\rm later,min}-v_{\rm earlier,max}]}
 {2(\max A_{\rm abs})^2}>0 .
$$

Insert the two genuine positive-curvature R846 shoulder bumps with the same sign on the two opposing halves. The axial coefficient is $.0003\epsilon\lambda[4t(1-t)]^3$ supported in $.630<u<.742$, $0<\epsilon\le1$. On the four disjoint shoulders $h\ge1$ and $|X_s|<.064\epsilon$ by the R850 bump bound. Elsewhere $X_s=0$. Take $w=(h^2-X_s^2)^{1/2}$. The original tangent $T$ reverses on the second half, and $w$ is half-periodic. On the true full circle set
$$
 Y=O_\lambda+\int_0^s wT-\tfrac12\int_0^{P/2}wT ,
$$
including the R750 rigid twist in $T$. This has the original exact angular target. It agrees with the genuine rigid parallel curve outside the wave support. Each ring bearing a nonzero wave is nonplanar. The unperturbed U arc gives three noncollinear points at one axial level, and a shoulder point has a different axial level. All four actuator windows miss the wave, so (5) gives the same nonzero $J,D$ for every phase $0\le\lambda\le1$.

One may choose $\epsilon$ directly from true source data. Write $a_*=\min_u A_{\rm abs}(u)>0$, $H_*=\max_u H(u)$ on $[.623,.751]$, and let $h_*\ge1$ be the lower bound on the four wave shoulders. There $|w-h|\le(.064\epsilon)^2/h_*$. The change of the centered primitive is at most $2P(.064\epsilon)^2/h_*$. The area change of two closed curves is bounded by the sup norm of their position difference times half the sum of their perimeters, by integration by parts. The new transverse perimeter is at most $H_*$. For example take
$$
 \epsilon=\min\!\left(1,\sqrt{\frac{a_*h_*}{8P(.064)^2 H_*}}\right)>0 .
$$
Then $|A|\ge3a_*/4$ throughout the active band at every phase. This gives an actual finite chart for the entire construction. The $C^2$ installation on the full annulus can use the R850 true rigid installation on $[.622,.752]$ and its original full metric transitions. A centered or a marked choice of primitive may differ by a radial translation. The displayed centered choice gives the following additional two signed moments; a marked finite input has to measure them.

The axial position and its first derivatives are half-periodic. The centered transverse angular/radial tangents are half-period reversed, including after (1). The mixed residual is half-periodic and $g_{us}=0$ on this fillet. Hence its products with the two components of $\widetilde Y_s$ have zero integral there. At $\tau=1$ the mean also vanishes on $C=1$. To force an actual nonzero corrective motion at every positive phase choose $b=(\lambda\epsilon-K)/D$. This gives $Q=-\lambda\epsilon/J$, with $K,b,Q,\alpha,q$ tending to zero at $\lambda=0$. The pre-shift and compensation supports are disjoint. On the first actuator, where the starting curve is the true rigid profile and its $m$ vanishes, $\alpha'=-WQp'$ is nonzero. The rotation acts on a noncircular projected curve, so its image there varies. The output rings with a nonzero wave remain nonplanar for every phase and for arbitrarily large finite label shifts. On the original four axial supports the total transverse arclength is at most $.072(1+.112 k_*)<.073$, where $k_*={.0052}/(.102\cdot.998)$ and $0\le v<.112$. On the middle $.0015<t<.9985$ part of either genuine U, the original curvature is $-\pi/(.998 L_U)$. In the original parameter the turn angle has constant derivative $-\pi/.998$ there. Consequently its total vertical chord $.4$ and the vertical excursion integral defining $L_U$ give $L_U\ge .4/(.998\cdot 2/\pi+.003)>.625$. The transverse length of the curved middle part on that U is at least $.997L_U-\pi v>.27$. The arclength shift preserves these transverse lengths. Thus a positive-length open part of a curved U must correspond to labels outside the four axial supports, whatever $q$ is. Its new points have the same constant axial value and contain three noncollinear points. A wave point has another axial value. This proves nonplanarity after the actual correction at all these phases. Three signed moments and a true nonplanar input do not bound the Hausdorff distance between complete shell images.

## 4. Finite controls and physical observations

The operator reads both genuine material halves in world coordinates, the transverse speed, the true mixed source and the projected signed area. The old R829 inverse of the integral of the positive piecewise-linear speed applies now to $w$, with its complete derivative. For any control direction,
$$
 dH=\int\operatorname{Re}(\bar Y_s\,dY_s)/w,\quad
 d(2A)=\int\operatorname{Im}(\overline{dY}Y_s+\bar Y\,dY_s),\quad
 dm=\int(dB_u\cdot B_s+B_u\cdot dB_s).
$$
The target is the same fixed source metric. Thus $dW=H\,dH/A-WdA/A$ and $dQ=-(dK+b\,dD+D\,db+Q\,dJ)/J$. After differentiating the actual inverse label, the transverse position column is the rotation of $dY(u,\rho)+Y_s(u,\rho)d\rho+i\,d\alpha[Y(u,\rho)-O]$. Every original field column is retained at the shifted label. Equal values at a wrap use the same physical periodic seam.

A compact periodic tensor of the resulting displaced positions is the literal finite surface increment. Its six jets are read by differentiating that tensor. Its transverse part has identically zero axial component. The optional conversion of the R850 opposite-half axial wave to equal signs is an explicit preceding axial operation, not an axial displacement attributed to (1). The zero new layer inherits all original positions and original columns exactly. Literal finite radial primitives are forced back to zero at their endpoints and record their pre-correction quadrature errors. The finite angular Gram, each angular integral, all material rows, the global ordinary/marked physical costs and four-grid/whole-shell checks determine actual scientific status. A nonadmissible finite chart retains the genuine zero-layer candidate and its previously paid objects.
