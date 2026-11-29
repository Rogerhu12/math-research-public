# R858. Four actual moment windows give positive coordinates for the complete curvature-reserved lips

Use the wider translated ruled sheets and the fixed three-arc tangent trace of R855. The separation is \(H=.47\), the material lip length \(L=.90\), and the curvature reservation is \(r=.17\) on both entire lips at every phase and longitude. The three separate families use \(\theta=.02,.06,.12\). This note gives a positive, explicitly differentiable replacement for the exponential three-vector moment solve. The two physical Gram rows, the mixed and longitudinal second form, and the remaining nonlocal chords of the actual fitted closed surface are still scientific unknowns.

## The exact residual to be distributed

At a fixed material angle and phase put \(z=\sin\beta,\ p=\cos\beta\), with the actual core bounds \(0\le z<.565,\ p>.825\). In the R855 orthonormal lip frame the endpoint displacement is \((-eHz,Hp,0)\), where \(e=1\) on the outer lip and \(e=-1\) on the inner one. Write \(c=\cos\theta,\ d=\sin\theta\). The real unit vector is \(T=(\cos\phi,\sin\phi\cos\eta,\sin\phi\sin\eta)\). The first arc has \(\eta=\theta,\phi:0\to\pi/2\), the second has \(\phi=\pi/2,\eta:\theta\to-\theta\), and the last has \(\eta=-\theta,\phi:\pi/2\to\pi\). Each orbit uses the same material clock \(s\in[0,1]\), with the successive junctions at .38 and .62. Lift the vector to \(U=(1,T_x,T_y,T_z/d)\). The small-yaw scaling is part of the coordinates of the four equations. Physical positions use the original unit vector.

Reserve \(\rho_0(s)=r|T'(s)|\) pointwise. Its mass is \(r(\pi+2\theta)\). The first and last semicircle quarters have opposite net first component and opposite third component. Their combined second component integrated against spherical arclength is \(2c\). The middle arc contributes \(2d\) to that component. Thus the remaining four-vector equals
\[
 M=(A,X,Y,0),\qquad A=L-r(\pi+2\theta),\quad X=-eHz,\quad Y=Hp-2r(c+d).
\]
No fraction of \(\rho_0\) is released during a fit. The true source, fixed frame, full closure relation and positive sign of the physical clock are retained.

## Four ordinary smooth windows on the actual spherical arcs

Set \(a=.004\), and set \(B(t)=630t^4(1-t)^4\) on \([0,1]\), zero outside. Its integral is one and its zero extension is \(C^3\). On the first arc place a unit window on each of the actual intervals \(\phi\in[0,a]\) and \(\phi\in[\pi/2-a,\pi/2]\). On the third arc place the reflected windows \(\phi\in[\pi/2,\pi/2+a]\) and \(\phi\in[\pi-a,\pi]\). In order along the real path call these \(b_0,b_1,b_2,b_3\). In every case \(b_j(s)\,ds=B(t)|dt|\), where \(at\) is angular distance from the particular endpoint or junction. Thus these are functions of the actual smooth clock, including its stops. Their masses are exactly one. They introduce no point mass or jump in any two-jet. The zero-extension and the endpoint orders of the R855 clocks give at least two continuous derivatives, including through the two junctions.

Define \(C+iS=\int_0^1 B(t)e^{iat}\,dt\). This is an explicit scalar constant. For example its series uses \(\int_0^1 B(t)t^k\,dt=(5)_k/(10)_k\). After the terms \(0,\ldots,n\) the absolute remainder is at most \(a^{n+1}/(n+1)!\), by the integral Taylor remainder for the real exponential phase. In particular \(1\ge C>\cos(.004)>.999991\) and \(0<S<.004\). Integration on the four actual windows gives the following lifted, column-oriented matrix:
\[
 V_{ij}=\int_0^1 U_i(s)b_j(s)\,ds,\qquad
 V=\begin{pmatrix}
 1&1&1&1\\ C&S&-S&-C\\ cS&cC&cC&cS\\ S&C&-C&-S
 \end{pmatrix}.
\]
Each column has its own nonzero-width material support. The formula includes the variation of the true tangent across that support.

For a general lifted vector \(m=(m_0,m_x,m_y,m_z)\), set \(J=m_y/c\). The inverse returns endpoint and middle mass sums and differences
\[
 A_e={C m_0-J\over C-S},\quad A_m={J-S m_0\over C-S},\qquad
 d_e={C m_x-S m_z\over C^2-S^2},\quad d_m={C m_z-S m_x\over C^2-S^2}.
\]
Then \(V^{-1}m=((A_e+d_e)/2,(A_m+d_m)/2,(A_m-d_m)/2,(A_e-d_e)/2)\).
This gives \(\lVert V\rVert_\infty=4\) and
\[
 \lVert V^{-1}\rVert_\infty={C+\sec\theta+1\over2(C-S)}<1.512,\qquad
 \kappa_\infty(V)<6.05.
\]
Indeed \(\sec(.12)<1.008\), and each row's mass-sum and mass-difference parts involve disjoint right-hand-side coordinates. Without scaling, the third vector equation has the physical factor \(d\); the change of coordinates to the above system has condition \(1/d\). The numerical source can report both actual matrix conditions and all four actual columns for every distinct quadrature.

Write \(\alpha=V^{-1}M\). Here are uniform strict margins on the original material and all three yaws. We have \(.325<A<.366,\ |X|<.266,\ J>.0093\) because \(c+d<1.113\) and \(H p>.47(.825)\). Moreover
\[
 A-J-|X|=L-r(\pi-2)-H(z+p/c)+2r(\tan\theta-\theta)>.036 .
\]
For this last inequality use \(z+p/c<\sqrt2+.008<1.423\), \(\pi<3.142\), and \(\tan\theta\ge\theta\). It follows that \(A_m>.0093-.004(.366)>.0078\) and \(|d_m|<.00107\). For the endpoint pair, \(A_e\ge A-J-(1-C)A\) and \(|d_e|<1.0001|X|\). All four coordinates therefore exceed \(.0033\). The construction covers the actual positive and negative endpoint displacements of the two lips.

## A positive linear closure that retains arbitrary positive residual densities

Choose any positive smooth background \(\sigma(s,\psi,t)\) and \(\delta\in(0,1/4)\). Let \(D=V^{-1}\int U\sigma\,ds\) and \(q_j=D_j/\alpha_j\). Set
\[
 h(y)=\begin{cases}0&y\le0,\\ y e^{-1/y}&y>0,\end{cases}\qquad
 \gamma=\left[1+\delta\sum_{j=0}^3h\!\left({q_j-1+2\delta\over\delta}\right)\right]^{-1},
 \qquad c_j^*=\alpha_j-\gamma D_j.
\]
The function \(h\) is smooth at zero. For \(q_j<1\) the inequality \(1/\gamma\ge1\) gives \(c_j^*>0\), including when \(D_j\le0\). For \(q_j\ge1\), put \(y=(q_j-1+2\delta)/\delta>0\). Since \(e^{-1/y}>1-1/y\), \(\delta h(y)>q_j-1+\delta\), giving \(1/\gamma>q_j\). Thus all four coefficients are strictly positive without a search, a clipped mass or a moment residual tolerance. The full density
\[
 \rho=\rho_0+\gamma\sigma+\sum_{j=0}^3c_j^* b_j
\]
satisfies all four moments identically. Its length is \(L\), its vector endpoint is the required world displacement, and \(\rho>\rho_0\) at every \(s\), including the stopped junctions.

This construction includes every sufficiently smooth **strictly positive residual density** with these moments when \(\delta\) is allowed to vary. In detail, suppose \(\rho^*-\rho_0>0\) on the whole compact parameter and material domain. Choose fixed positive \(\epsilon_j\) sufficiently small that \(\sigma=\rho^*-\rho_0-\sum_j\epsilon_j b_j>0\) there. Then \(D_j=\alpha_j-\epsilon_j\). Choose
\(\delta<\inf_{\psi,t,j}\epsilon_j/(2\alpha_j(\psi,t))\), also below \(1/4\). Every argument of \(h\) is nonpositive, so \(\gamma=1\) and \(c_j^*=\epsilon_j\) identically. The output equals \(\rho^*\). Exactly the same argument works in a single fiber. For a declared fixed \(\delta\) the conclusion is limited to the backgrounds and margins satisfying this inequality. A finite-dimensional log-background word approximates only functions in its actual approximation range. A fixed positive smooth baseline \(\sigma_b\) may be used with \(\sigma=\sigma_b e^W\), since an arbitrary positive background then corresponds to \(W=\log(\sigma/\sigma_b)\).

For an explicit positive initial background in the computation, repeat the four physical windows with angular width .020. Denote the corresponding matrix by \(V_b\). Symmetry of \(B\) and \(\sin x\le x\) give \(S_b\le .010\), while \(C_b>\cos(.020)>.99979\). The same inverse gives \(A_m>.0093-.010(.366)>.00563\), \(|d_m|<.00267\), and every middle coefficient exceeds .00147. The endpoint coefficients exceed .017 by the same bound on \(A-J-|X|\). In particular, after subtracting the four moments of the constant floor \(10^{-4}\), all four coefficients remain positive: \(\lVert V_b^{-1}\rVert_\infty<1.53\) and \(\lVert\int U\,ds\rVert_\infty\le1\). Thus the explicit smooth background
\[
 \sigma_b=10^{-4}+\sum_j b_{b,j}\left[V_b^{-1}\!\left(M-10^{-4}\int U\,ds\right)\right]_j
\]
is strictly positive and has all four residual moments exactly. A fitted smooth word acts as \(e^W \sigma_b\) before the narrow four-window correction. The broad field, the material time interval and the density coordinates remain fixed throughout the independent evaluations of a single fit.

## Physical arclength and its actual derivatives

In the physical local frame let \(l(s)=\int_0^s\rho\,du\) and
\(F(l)=F_{\rm rim}+Q\int_0^{s(l)}\rho T\,du\) with the actual orthogonal world frame \(Q\). On the entire transverse interval, \(F_l=QT\) and \(|F_{ll}|=|T'|/\rho\le1/r\), with the limit zero at the stopped endpoints. The two real rims, their first tangents and their second jets agree with the same core data as in the fixed-trace construction. The arbitrary angular and phase dependence of the positive density enters the arclength inverse, without moving the endpoint or the fixed grip.

For fixed trace, frame and material evaluation angle, a word variation gives \(\dot\sigma=\sigma\dot W\),
\(\dot D=V^{-1}\int U\dot\sigma\,ds\), \(\dot q_j=\dot D_j/\alpha_j\) and
\[
 \dot\gamma=-\gamma^2\sum_j h'\!\big((q_j-1+2\delta)/\delta\big)\dot q_j,\quad
 \dot c^*=-D\dot\gamma-\gamma\dot D,\quad
 \dot\rho=\dot\gamma\sigma+\gamma\dot\sigma+\sum_j b_j\dot c^*_j .
\]
At fixed physical \(l\), \(\displaystyle \dot s=-{\int_0^{s(l)}\dot\rho(u)\,du\over\rho(s(l))}\). Consequently
\[
 \dot F=Q\int_0^{s(l)} [T(u)-T(s(l))]\dot\rho(u)\,du,\qquad
 \dot F_l=QT'(s(l))\dot s .
\]
For variations of the geometric frame or endpoint material angle use the ordinary product rule and the same inverse-arclength equation, with the direct derivative of \(T\) included wherever needed. The angles, the material label, the actual full Cartesian time-zero metric and each full phase interval stay fixed while taking a word derivative.

For the discrete construction, normalize each of the same four sampled nonnegative windows with its **actual positive quadrature weights**, form every column of the resulting \(4\times4\) matrix by summation, and use the exact three-arc reserved length and vector integral above. The material arclength and Cartesian primitive integrate the reserved part analytically and the positive residual with those same quadrature weights. Solve this matrix for the actual \(\alpha\) and \(D\). The all-trapezoid moment discrepancy is recorded separately. Record the original condition, the smallest margin and all four final physical residuals. The resulting finite hybrid identity follows from finite linear algebra and the exact reserved primitive independently of the continuous column formula. New quadrature nodes can explicitly resolve each nonzero-width window; full-width and full-phase checks retain their own finite arithmetic. The actual Cartesian derivative of the numerical position may differ from the true unit tangent, and the independent whole-surface audit must retain that discrepancy. None of these identities forces the other two Gram entries, all principal curvatures, every global contact inequality or refinement toward an isometric embedding.
