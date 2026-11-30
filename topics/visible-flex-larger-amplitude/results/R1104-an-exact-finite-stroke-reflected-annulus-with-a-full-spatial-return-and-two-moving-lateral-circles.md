# R1104. Genuine two-rim infinitesimal Cauchy data, and an exact finite-stroke reflected annulus with a full closed spatial return and two moving lateral circles

R1103 shows why driving two new planar rims while keeping the old rigid lateral sectors cannot furnish a regular pointwise start on its cap. Here the whole lateral traces are released. First, for a cap with two genuinely flat rim contacts we construct a nonzero pointwise infinitesimal bending, including every rim displacement and its actual Cartesian two-jet. Then for a different, curved return we solve all three metric equations **nonlinearly** throughout a finite stroke, on a full periodic physical return at each station of a nonflat finite longitudinal band. Its two lateral boundary circles move and their entire spatial jets are outputs of the same field. The band itself has reach greater than \(0.03D_0\), frame-dependent full-image Hausdorff displacement above \(0.2D_0\), and positive shape distance even allowing reflections. It has two boundary circles and no pointwise fixed open grip. No cap is attached to those circles by declaration.

## A flattening meridian whose two actual Cartesian rim traces emerge in a plane

Use the mutually perpendicular physical directions \(H,E,n\). Take the reference
\[
  F_0(X,z)=XH+s(z)E+(q(X)+z)n,\quad
  s=S_0+a(1-\eta^2)^\gamma,\quad \eta=z/B,\quad -1\le\eta\le1,\quad
  q(X)=kX^2/2 .
\]
Here \(a,B>0,\ \gamma=1/m,\ m=4\). Either physical rim is regular in the true transverse coordinate \(y=s-S_0\): \(z=\pm B\sqrt{1-(y/a)^m}\) there. Its position can be extended by the planar ruling \(E\) on the opposite side with matching two-jets. At the outwardmost point \(z=0\) the displayed \(z\) parameter itself is regular. The fixed \(k>0\) will be taken small enough for any one preassigned finite station interval \([-L,L]\).

Write a first-order displacement in the three physical directions as \((U,V,\zeta)\). Exact linearization of the three metric equations gives
\[
 U_X=-q'\zeta_X,\qquad s' V_z=-\zeta_z,\qquad
 U_z+q'\zeta_z+s'V_X+\zeta_X=0 .                                     \tag{1}
\]
Eliminating \(U,V\) gives the actual Darboux equation
\[
   \zeta_{XX}=q''{\cal A}\zeta,\quad {\cal A}\zeta=w\zeta_{zz}-\zeta_z,
   \qquad w={s'\over s''}=
        B\,{\eta(1-\eta^2)\over1+(1-2\gamma)\eta^2}.                  \tag{2}
\]
This single analytic operator covers the entire closed \(z\) interval, including the two true rims and the middle turn. The expression for \(w\) is in physical length units. At the turn \(w=z+O(z^3)\); hence \({\cal A}\) maps analytic functions vanishing through first order at zero to functions with the same property.

Put \(\xi=\sqrt{k}X\) and take the analytic data \(\zeta(0,z)=z^3,\ \zeta_\xi(0,z)=0\). The actual equation in these variables is \(\zeta_{\xi\xi}={\cal A}\zeta\), independent of \(k\). Analytic Cauchy existence and uniqueness on a neighborhood of every point of the compact starting interval, followed by gluing of the agreeing germs, gives one strip \(|\xi|<c>0\) over that *whole* interval. One may equivalently insert \(\zeta=z^2 A\): since \(w/z=1+O(z^2)\), the conjugated equation has analytic coefficients at zero. Thus \(\zeta_z(0)=0\) at the turn for every station, where this last argument denotes \(z=0\). Fix \(0<k<(c/(2L))^2\) once. No further station continuation or changing radial profile is needed to cover \([-L,L]\).

To reconstruct, set \(U(0,z)=0,\ U(X,z)=-\int_0^X q'(b)\zeta_X(b,z)\,db\), and \(T=U_z+q'\zeta_z+\zeta_X\). Equations (2) and the Cauchy data show that
\[
             T=w(U_{zz}+q'\zeta_{zz}) .
\]
Indeed the difference vanishes at \(X=0\) and its \(X\) derivative vanishes identically. This proves exactness of the one-form
\[
                      dV=-{T\over s'}\,dX-{\zeta_z\over s'}\,dz .
\]
Its apparent poles at the middle turn disappear: \(s'\) has a simple zero, \(T(0)=\zeta_z(0)=0\) there. The resulting \(V\) solves all of (1). At each rim \(1/s'=O((1-|\eta|)^{1-\gamma})\), so \(V_X\) tends to zero. The two constant rim values of \(V\) agree. At \(X=0\) their difference is the integral of \(-3z^2/s'\) between the two symmetric endpoints, with odd integrable integrand. Set the common value to zero. In the true coordinate \(y\), \(U,\zeta\) have remainder \(O(y^m)\) after their actual rim values, and \(V=O(y^{2m-1})\). These assertions hold with their differentiated radial and station traces by the analytic formulas in \(z\) and the fixed explicit powers. Both first and second radial derivatives of the displacement therefore vanish, together with the mixed radial-station derivative, at both real rims. Extending their planar \(H,n\) displacements constantly along the cylinder's \(E\) rulings gives an actual matching infinitesimal cylinder at these rims; the angular row on each follows directly from (1).

The turning rate of the planar rim tangent at each station is \(\zeta_X\), since its variation is \(\zeta_X(-q'H+n)\). At \(X=0\) its station derivative at either rim is \(-3k B^2\). Hence these are real, nonrigid rim displacements. The entire two lateral spatial curves and all their angular and transverse jets are given by the integrals above. In particular their \(n\) components, approaching the nonconstant \(z^3\) uniformly at small \(\sqrt{k}L\), violate the constant lateral hypothesis of R1103. The two remote curved sectors that would match these traces have not been declared rigid.

## Exact nonlinear equation for a curved full return

For the finite field below choose \(a=B=1,\ S_0=0,\ \gamma=1/2\). This changes the two former flat contacts into smooth reflected curved contacts. Use \(|X|\le L=.05,\ \psi\in\mathbb R/(2\pi\mathbb Z)\) and put
\[
  \eta=\cos\psi,\quad h=\sin\psi,\quad d=1-\eta^2,\quad
  F_*(X,\psi)=(X,h,q(X)+\eta).
\]
The fixed \(k>0\) is chosen once below. This band has nonzero intrinsic curvature on an open set: on its positive graph the Hessian determinant in the plane \((X,q+\eta)\) is \(-q''s's''\), with \(s=\sqrt{1-\eta^2}\). The two signs of \(\eta\) give different intrinsic curvature signs.

Seek an actual field
\[
                F_t(X,\psi)=(\Phi_1(X,\eta),\
                        h+h^3 W(X,\eta),\ \Phi_2(X,\eta)) .             \tag{3}
\]
Here \(\Phi\) is a single planar development shared by both reflected sheets. On the positive sheet, in the reference planar variables \((X,Y)=(X,q+\eta)\), write \(f=s(\eta)\) and \(V=d^{3/2}W\). The required planar metric is \(g_*-d(f+V)^2\), where \(g_*=dX^2+dY^2+df^2\). Where that planar metric is positive, it is flat exactly when the Darboux equation for the height \(f+V\) holds. For completeness the curvature identity is
\[
 K_{g-dl^2}={K_g\over 1-|\nabla_g l|^2}
       -{\det(\nabla_g^2 l)\over \det(g)(1-|\nabla_g l|^2)^2}.
\]
It follows by viewing the graph over \(g-dl^2\) in its Riemannian product with a straight line: the ambient tangent sectional term is \(K_{g-dl^2}(1-|\nabla_g l|^2)\) and the scalar second form is \(\nabla_g^2 l/(1-|\nabla_g l|^2)^{1/2}\). For the reference graph put \(K_0=1+|\nabla f|^2\), \(\rho=1-\nabla f\cdot\nabla V\), with plane derivatives. The covariant Hessian of \(l=f+V\) is \(D^2V+\rho D^2f/K_0\), while \(K_0(1-|\nabla_g l|^2)=\rho^2-K_0|\nabla V|^2\). Substitution reduces exact flatness to
\[
       K_0\det D^2V+\rho\,\operatorname{cof}(D^2f):D^2V
                         +\det(D^2f)|\nabla V|^2=0.                    \tag{4}
\]

All subsequent \(X\) derivatives are at fixed \(\eta\). Pull the plane Hessians in (4) back by the triangular shear \(Y=q(X)+\eta\). The pulled-back \(D^2f\) is diagonal with entries \(-q''s',s''\); the pulled-back \(D^2V\) has diagonal \(V_{XX}-q''V_\eta,V_{\eta\eta}\), off-diagonal \(V_{X\eta}\). In particular no angular derivative of the initial physical shear is lost. Put
\[
 A=1+q'^2,\quad P=d W_\eta-3\eta W,\quad Q=dP_\eta-\eta P,\quad
 J=d+A\eta^2,\quad
 {\cal D}=1-q'\eta d W_X+A\eta P-JQ .
\]
Then (4), including the actual two ends \(\eta=\pm1\) by analytic extension, is
\[
 \begin{split}
 {\cal D} W_{XX}={}&q''\big[(1-q'\eta d W_X)(P+\eta P_\eta)
            -P Q-\eta d W_X^2+2q'\eta W_XP\big]-J P_X^2 .             \tag{5}
 \end{split}
\]
To check all endpoint cancellations, \(s'=-\eta/\sqrt d,\ s''=-d^{-3/2}\),
\(V_\eta=\sqrt d\,P,\ V_{\eta\eta}=Q/\sqrt d,\ K_0/s''=-\sqrt d\,J\).
The linear expression \(V_\eta+(s'/s'')V_{\eta\eta}\) equals \(d^{3/2}(P+\eta P_\eta)\). In the quadratic terms the potentially singular contribution \(A s'V_\eta^2\) combines with \(\rho V_\eta\); the analogous \(A(s'^2/s'')V_\eta V_{\eta\eta}\) combines with \(\rho(s'/s'')V_{\eta\eta}\). The surviving product \(V_\eta V_{\eta\eta}/s''\), divided by \(d^{3/2}\), is exactly \(-P Q\). These identities give (5) without dividing by a vanishing coefficient in the final equation.

## A finite interval of time and all the true physical stations

Use the entire interval \(-.32\le t\le .15\) and the data
\[
                        W(0,\eta)=t,\qquad W_X(0,\eta)=0.
\]
At \(X=0\) the denominator of (5) is \(1+3t-9t\eta^2\ge .04\). The planar metric in the true \((X,\eta)\) chart has entries
\[
 A_{11}=1+q'^2-d^3W_X^2,\quad
 A_{12}=q'+\eta d W_X-d^2W_X P,\quad
 A_{22}=1+2\eta P-dP^2 .                                               \tag{6}
\]
Initially in the station direction these are \(1,0,R_t^2\), where
\[
                R_t^2(\eta)=1-6t\eta^2-9t^2\eta^2(1-\eta^2).
\]
For \(t\ge0\) this exceeds \(.049\) by \(1-.90-9(.15)^2/4\). For \(t<0\), \(6|t|-9t^2(1-\eta^2)>0\), so it is at least 1. These strict bounds are uniform up to both endpoints.

For clarity the existence width is uniform for this finite amplitude, without successively taking smaller values of \(t\). Set \(e=\sqrt k,\ \xi=eX,\ q'=e\xi,\ q''=e^2\). In (5) substitute \(W_X=e W_\xi,\ P_X=e P_\xi,\ W_{XX}=e^2W_{\xi\xi}\), and divide the resulting identity by \(e^2\). The resulting right-hand side for \(W_{\xi\xi}\) is analytic even at \(e=0\), with exactly the initial denominator above. Its other derivative arguments have total order at most two and \(\xi\)-order at most one. The analytic Cauchy theorem therefore applies with \(\eta,t,e\) as tangential variables (no derivative of the last two occurs). By compactness of \([-1,1]\times[-.32,.15]\times\{0\}\), finitely many agreeing analytic germs give one \(|\xi|<c_1\), \(|e|<c_2\) and one neighborhood of the full closed parameter rectangle on which \({\cal D}>0\) and (6) is positive definite. Overlaps agree by uniqueness near the initial hypersurface and analytic continuation after shrinking into product neighborhoods. This is the ordinary Cauchy–Kovalevskaya theorem in solved normal form; e.g. the higher-order reduction and analytic theorem in the author's lecture notes, Chapter 2, Theorem 4.1, https://www2.math.upenn.edu/~qze/notes/pde2.pdf . Our data and coefficients in the application are analytic including both true rim values, not nonanalytic window extensions.

Now choose one strictly positive \(e\) small enough that \(|e|<c_2,\ 2eL<c_1\), with the additional open geometry margins below. This covers the full *physical* \(|X|\le L\) and an extension beyond it. The initial metric, including this \(q\), is fixed for all \(t\). The choice of \(e\) never has to change as position evaluation or the time mesh is refined.

Equation (5) gives zero curvature for (6) on \(|\eta|<1\), and by analyticity also at its ends. The positive planar metric on the simply connected rectangle thus has a genuine developing map \(\Phi\): orthonormalize its coordinate coframe, integrate its closed connection one-form to a rotation, then integrate the two closed rotated coframe forms. Specify a base position \(\Phi(0,0)=0\) and frame agreeing with increasing \(X,\eta\) at that point. This construction depends smoothly on \(t,e\) and gives all spatial two-jets on the *same* field. Formula (3) is analytic and \(2\pi\)-periodic in \(\psi\). In particular the two actual return joins have \(\Phi_\psi=0\), \(F_\psi=(0,\pm1,0)\), horizontal \(F_{\psi\psi}=-\cos\psi\,\Phi_\eta\), vanishing \(E\) component of \(F_{\psi\psi}\), and \(F_{X\psi}=0\). The two mirrored sheets meet with the actual common two-jet, including the longitudinal jets of \(\Phi\); no independent face is welded to an estimated plane trace. On the open negative sheet the height and its gradient change sign together, yielding exactly the same planar metric, and continuity gives \(F_t^*e_{\rm Euclidean}=g_*\) on the entire annulus. In particular \(g_*\) is also the physical initial metric if the time path starts at \(t=.15\) and ends at \(t=-.32\). It is not recomputed as an independently optimized target.

## Size, signed normal pairs and the two free end circles

The actual fields on \([-L,L]\times S^1\) converge in \(C^2\), uniformly in \(t\), as \(e\) tends to zero to the product
\[
        (X,\ h+t h^3,\ Z_t(\eta)),\qquad
                      Z_t(\eta)=\int_0^\eta R_t(v)\,dv .               \tag{7}
\]
Indeed \(W(eX,\eta,t,e)\to t\) with all required physical derivatives; each positive-order \(X\) derivative also carries a factor \(e\). Formula (6) tends in every fixed \(C^j\) to the diagonal metric \(dX^2+R_t^2d\eta^2\), and the normalized coframe development converges with its needed jets. Each plane loop in (7) is unit speed in \(\psi\). It is embedded since \(Z_t\) is strictly increasing and at each \(|\eta|<1\) the two heights have opposite signs. Its positive curvature is
\[
                 {1+3t-9t\eta^2\over R_t(\eta)} .
\]
This follows by differentiating \(h+t h^3\) twice and using unit speed and \(\partial_\psi Z_t=-hR_t\); the formula extends at \(h=0\). Its maximum is bounded by \(2.92/\sqrt{.049}<13.2\). Hence the convex planar ring has reach at least \(1/13.2\): in support-angle coordinates subtracting any inner normal offset of size \(r<1/13.2\) retains positive radius of curvature, so the inner parallel is an embedded convex curve; the exterior parallel has the same property. The product with a closed interval has the same lower bound by independent nearest-point minimization in the two orthogonal factors.

For the finite field, uniform \(C^2\) closeness gives reach at least .071 even with the two lateral boundaries included. Here are details for the boundary issue. Away from the diagonal, for every unit normal-cone vector at a point the product satisfies the chord bound \(2N\cdot(F(v)-F(u))\le 13.2\,|F(v)-F(u)|^2\). At a boundary this cone is the span of the surface normal plus the outward surface conormal half-line. The conormal is perpendicular to the ring on the product and has nonpositive dot with every chord. Equivalently the bound follows by the nearest-point characterization from the product reach. For parameter pairs at fixed positive distance their limiting product chords have a uniform positive length, including across the two different ends. The normal and conormal vectors converge uniformly; representing the cone vector by its coefficients in this frame gives the bound with \(1/.071\) for all sufficiently small positive \(e\). For nearby points use a local lift in \((X,\psi)\). Every allowed initial parameter difference has differential with nonpositive dot with the chosen cone vector. The product's metric in those coordinates is the identity, and its complete second-derivative operator norm is at most \(13.2\). Taylor's integral formula and uniform \(C^2\) closeness therefore give \(2N\cdot\Delta F\le(13.2+o(1))|\Delta|^2\) and \(|\Delta F|\ge(1-o(1))|\Delta|\), uniformly as \(e,|\Delta|\) become small. This proves the same strict chord bound, with a single positive radius and no wrong-sign continuation at the boundary. The local and separated chords also show embedding. Finally any point at distance \(r<.071\) with two different nearest points would give a proximal unit normal in this cone and \(2N\cdot\Delta F=|\Delta F|^2/r\), contradicting the bound.

For initial \(t=.15\), \(R_t\le1,\ |Z_t(\eta)|\le|\eta|\), and
\[
       (h+t h^3)^2+Z_t(\eta)^2
                  \le (1-\eta^2)(1+t(1-\eta^2))^2+\eta^2
                  \le 1.15^2 .
\]
Consequently the product initial diameter is at most \(\sqrt{2.30^2+.10^2}<2.303\). In its fixed physical frame the high point at \(X=0,\psi=\pi/2\) has \(E\) coordinate exactly \(1.15\). At final \(t=-.32\) the limiting whole band has \(E\) support at most \(.68\), since \(h-.32h^3\) is increasing on \([-1,1]\). The finite final whole support tends uniformly to this limit. Taking the same one small nonzero \(e\) above gives
\[
              D_0<2.304,\qquad {\rm reach}\ge .071>.03D_0,\qquad
              d_H(F_{.15},F_{-.32})>.465>.2D_0                         \tag{8}
\]
in this common frame. No chosen endpoint is merely compared to its own new material location.

At final time \(R_t^2=1+.9984\eta^2+.9216\eta^4\ge(1+.4992\eta^2)^2\). The limiting final vertical diameter in the \(n\) direction is consequently at least \(2(1+.4992/3)=2.3328\). After the same small choice of \(e>0\) the final diameter exceeds \(2.326\). The diameter difference gives \(\inf_{Q\in E(3)} d_H(F_{.15},QF_{-.32})>.011\) for these actual compact bands, including reflections. At the middle station the separation between \(\psi=\pi/2\) and \(3\pi/2\) is exactly \(2(1+t)\) in (3), since the other two coordinates are the very same \(\Phi(0,0)\).

Both lateral end circles \(F_t(\pm L,\psi)\) and their complete jets \(F_X,F_\psi,F_{XX},F_{X\psi},F_{\psi\psi}\) come from one analytic field on an open extension in \(X\). They are not fixed rigid rim data: even the opposite-height separation at each end is \(2(1+W(\pm L,0))\), arbitrarily close to \(2(1+t)\) uniformly across this finite stroke. The band (8) is thus genuinely isometric, curved, and physically large in its chosen frame, but has no pointwise fixed open grip and still needs the two actual closing end pieces. Gluing flat rigid caps to these curves would impose different data and cannot inherit these estimates. In particular (8) does not certify the reach or the held quotient after making a closed surface. These are the remaining geometric return and clamping conditions on this input.
