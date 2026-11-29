# R961. A mirror-symmetric closed donor and a full third-order deformation on one endpoint metric

We construct a smooth compact embedded torus, a nonzero field \(Y_1\) and a smooth path between \(X+\epsilon Y_1\) and \(X-\epsilon Y_1\). The endpoints have exactly the same metric and different enclosed volumes for sufficiently small positive \(\epsilon\). On every phase and the entire torus the metric agrees with that one true endpoint metric through degree three in \(\epsilon\). Both correction fields are periodic in the physical longitude and vanish in open collars of both edges of the active band. A mirror in the spherical donor removes the cubic closed-characteristic range function. A signed finite set of full translated packets removes the cubic ruling range function at every station. This construction does not require a nondegenerate Hessian of the quadratic obstruction, which vanishes on all profile directions of this donor.

We use the principal-normal band and the first fields from Ghomi, Qiu, Raffaelli and Zhang, *Nonrigidity of smooth tight surfaces*, §§2.1–2.4, and the full Cartesian range and polynomial moment constructions of R957 and R959. We construct the new mirror donor below. No spherical curve or speed is changed as the deformation parameter runs. [Primary source](https://borowiecki.dev/pdf/2611.17269).

## An embedded physical donor with the mirror and the ten real controls

Write \(O(x,y,z)=(x,-y,z)\), \(J=-O\), so \(J\) is a proper half turn about the \(y\)-axis. On one half of a regular spherical circle choose
\[
 B=\cos b\,e(a)+\sin b\,e_y,\qquad
 e(a)=(\sin a,0,\cos a),\quad f(a)=(\cos a,0,-\sin a).
\]
The angle \(a\) increases strictly in the interior of a compact interval in \((-\pi/2,\pi/2)\) and \(0<b<\pi/2\) there. At either end use a regular inward parameter \(h\) and set \(b=h\) and \(a=a_-+h^2\) on the left, \(a=a_+-h^2\) on the right. Smooth interpolations with \(a\) strictly increasing give the central portions, where \(a\) itself is a valid parameter. Reflect the other half by \(O\). The result is a smooth simple circle in the upper hemisphere, with arclength period \(2S\), \(B(-s)=OB(s)\) and \(B(S+s)=OB(S-s)\). The physical unit vectors \(N=B'\) and \(T=B'\times B\) satisfy
\[
 N(-s)=-ON(s),\qquad T(-s)=OT(s),\qquad
 T_{xz}=b' f(a)+a'\sin b\cos b\, e(a),\quad T_y=-a'\cos^2b .
                                                               \tag{1}
\]
All primes in (1) use oriented arclength of the half. Its derivative \(a'\) need be positive only in the open half. In particular \(T_y<0\) there and \(T_{xz}\) never vanishes, including at the two ends. The latter follows either from (1) or from \(B_y>0\) and \(T\perp B\) in the interior.

We will need two complete control groups in disjoint compact subintervals of this open half. Each group carries the five optical plateaus and the positive and negative curvature and speed controls of R959, as well as its own two-component vector closure control. Here are the geometric provisions for that last control. Fix three interior angles \(a_0-d,a_0,a_0+d\), with \(0<d<\pi/4\), within the chosen group. Give \(b(a)\) large negative derivative at \(a_0-d\), zero derivative at \(a_0\), and large positive derivative at \(a_0+d\). Smooth narrow perturbations give these finite prescribed slopes with \(b\) still strictly between 0 and \(\pi/2\). The projected directions \(T_{xz}\) at the three stations are arbitrarily close, after positive normalization, to
\(-f(a_0-d),e(a_0),f(a_0+d)\).
The sum of the first and third limiting vectors is \(-2\sin d\,e(a_0)\), and the first and third are independent. Thus the three directions positively span the plane, an open condition. Replace a small arc at each station by the great circle with the same position and tangent there. Each resulting true \(T\) is constant on a positive-width interval. A small circle or a great circle with any fixed prescribed signed curvature may likewise be inserted at any of finitely many distinct interior stations for the other controls. In a regular local graph the new and old curves have matching position and first derivative at the station. A smooth cutoff supported in an interval of width \(\delta\) changes the graph and its first derivative by \(O(\delta^2)\) and \(O(\delta)\) respectively for each such fixed choice. Hence every replacement still has strictly increasing \(a\). The short Fermi inserts from R959 also preserve this property, by fixing their tangent-angle bounds below the strict local margin before selecting their length scale. Outside these finitely many subintervals the two exact end models are unchanged.

Take \(v>0\) even under both end reflections, smooth and constant on small end neighborhoods. Let \(p=1/\sqrt v\), \(T'=\kappa N\). Then \(\kappa\) is even and \(p\kappa'\) odd around each reflected end. The full optical period is zero exactly for every one of these speeds. Choose the primitive \(\omega' =p\kappa'/2\) starting at \(s=0\). It is smooth, periodic and even. Put \(c=\omega-\kappa p,\ j_x=p(x+\omega)\). In particular all eight coefficients of
\[
 K(x,y)=\tfrac18\oint [\kappa(x+\omega)^2-(1+\kappa^2)p(x+\omega)-j_x'']
                              [p+(y+c)^2/p]\,ds                         \tag{2}
\]
are twice the corresponding half integrals, including the two arclength derivatives at fixed \(x\). On the reflected ends \(p'=\omega'=0\), so integration by parts for the antisymmetric quotient leaves no half-end terms. R959 proves the general identity \(K_{11}=2K_{20}+2K_{02}\).

For specificity, each of the two groups has slow levels \(h=0,1,2,3,4\) in this order. At scale \(p=P/n\), each transition uses the short great-circle Fermi insert with signed limiting curvature \(\chi=\vartheta'\) and a positive \(P\) chosen to give the prescribed \(\int P\chi'/2\). Follow the last level by a jump back to 0 before the next group. Closure of the exact half primitive at its right end is unnecessary. Its next mirror retraces the scalar integrals in reverse. The jumps give the specified plateau limits for both groups and the slow connectors, with errors tending to zero together with the first control derivatives. The active amplitudes used below leave each jump unchanged.

The eight moments, in their actual finite form (2), can be cancelled while keeping **each** of the two groups a full-rank set of controls. To see this, use the fixed-domain expansions (4)–(7) of R959 on the actual spherical Fermi chart \(db_F^2+\cos^2 b_F\,da_F^2\). The antisymmetric quotient of the normalized polynomial \(8K/n\) has on the three selected levels the independent directions \(V_j=(x+h_j)(y+h_j)\). A great-circle speed insert with \(P=\exp(\gamma b_*)\), for a nonconstant compact bump \(b_*\), supplies \(+\gamma^2\int(b_*')^2 V_j\). A pair of opposite small angles with constant speed shape \(\eta\) on the curved arcs supplies \(-M V_j+\eta^2\int(\chi'^2/2-\chi^4/4)\). The last term is a scalar. These are actual limiting integrals in the rescaled arclength, including the derivatives in (2). Fix the whole finite contribution of the jumps. In both groups choose a common finite \(M\) large enough to dominate its three coefficients with strict slack, then fix a positive \(\eta\) sufficiently small. The six positive amplitudes can now cancel all three negative coordinates, dividing the required positive contribution in each coordinate between the two groups with both shares strictly positive. The three active derivatives in either group therefore span the quotient.

In the remaining symmetric subspace the five slow directions \(W_j=(x+h_j)^2(y+h_j)^2\) form a basis. Each of the two groups has opposite-signed nonzero constant-curvature arcs at every level. Adding a positive multiple of a nonnegative interior bump to \(1/P\) on these arcs adds the corresponding signed multiple of \(W_j\), through the integral of \(\kappa/P\). It does not change the limiting antisymmetric coefficients. Taking both amplitudes interior permits any signed target. Distribute the required correction between the groups, retaining five independent active derivatives in each. These statements about \(V_j,W_j\) concern polynomial coefficients, so they pay (2) on the entire real \((x,y)\) plane.

The remaining vector condition on the real spherical circle is just
\[
                 U(S)=0,\qquad U(s):=\int_0^s v\,T_{xz}\,d\sigma .
                                                                    \tag{3}
\]
Indeed \(\int vT_y\) on the reflected circle vanishes by (1). On each reserved slow great-circle segment an increment of \(P^{-2}\) by a nonnegative interior bump contributes to \(n^{-2}U(S)\) a positive multiple of the exact constant vector \(T_{xz}\). This operation leaves all leading moments unchanged, since \(\kappa=0\) there. The positive hull of each triple is the full plane. Any given vector correction can be written with all three coefficients positive, by adding a sufficiently large strictly positive zero dependence. Thus both groups can share the required correction and each retains two independent derivatives. These reserves may be placed after the five levels or within slow background portions, whichever fits the chosen half graph.

In each group the ten columns so obtained have block lower triangular limiting derivative, in the order of three antisymmetric coefficients, five symmetric coordinates, and the two components in (3). Every diagonal block is invertible. The rescaling on each short support gives convergence of all coefficients and their controlled first derivatives on a neighborhood of these chosen positive amplitudes. The slow expansions are on fixed support intervals and the speed shape has a fixed strictly positive lower bound. These are exactly the two local convergence arguments of R959; reflection only doubles the integral in (2). Therefore for all sufficiently large finite \(n\) there is an exact solution after varying one group, with both groups still of rank ten. For example use the inverse of the limiting ten-dimensional derivative in the fixed-point map on a small ball; for large \(n\) its derivative norm is at most \(1/2\) there and the residual at its center tends to zero. Fix such a finite \(n\). The arclength curve \(B\) and its two control group intervals are now fixed. Further sufficiently small smooth variations of the even speed are allowed inside the open half in order to ensure that the actual center curve is simple.

## Removing the only possible self-intersections along the constrained family of speeds

Set \(\alpha(0)=0,\ \alpha'=vT\). Then \(\alpha(-s)=J\alpha(s)\) and (3) gives \(\alpha(S)=\alpha(-S)\). All velocity jets at the two seams already match. The first half has strictly decreasing \(y\) in its interior, so it is simple there, as is the other half. Two different halves can coincide only at parameters \(s,-s\) with \(U(s)=0\), by equality of their \(y\)-coordinates. The endpoints themselves are distinct, since the half-integral of \(vT_y\) is strictly negative.

For the current positive speed, \(U\) has no further zero in sufficiently small neighborhoods of 0 and \(S\). Indeed \(vT_{xz}\) at each endpoint has strictly positive component along its own endpoint direction on a whole adjacent interval. Use (3) at the right endpoint. The same neighborhoods work for all nearby positive constrained speeds. The other possible zeros form a compact set in the interior. At any such \(s_*\), the vectors \(T_{xz}\) on \((0,s_*)\) span the plane. Otherwise their nonzero continuous values lie on the same open ray of a line, contradicting their zero integral with positive weight. The same argument applies on \((s_*,S)\), because that integral is zero as well.

At least one complete ten-column control group lies strictly to one side of \(s_*\); the groups were placed inside disjoint compact intervals. On the other side select two smooth variations of \(v\) supported in small neighborhoods where the two projected directions are independent. Their integrals against \(T_{xz}\) are independent by continuity with sufficiently narrow supports. Reflect each variation to preserve the physical mirror. Vary the ten controls of the first group to compensate the derivatives of the complete ten equations in each of those two directions. This gives two tangent vectors to the true constraint set. If the freely varied side precedes \(s_*\), its two raw integrals are the corresponding variations of \(U(s_*)\), since the compensator follows that station. If it follows \(s_*\), the same assertion holds with a minus sign by differentiation of the exact total \(U(S)=0\). A variation can alter \(\omega\) outside its support. That effect is included in the full derivative of (2) before the ten-column compensation; it does not affect the spatial speed integral for \(U\).

Here is a finite-dimensional justification that all unwanted zeros can be avoided at once. The preceding two constrained tangent directions remain independent as responses to \(U(s)\) on a neighborhood of each zero. Choose a finite subcover of the compact zero set and keep all the corresponding tangent vectors as actual smooth even speed increments. Use the finite-dimensional implicit function theorem in one fixed ten-column group to realize these increments by a smooth map of an open parameter ball into the true constraint set. The compensating parameters in this chart have zero first derivatives for the selected increments, since the selected directions already annihilate the full derivative of the constraints. Thus the map \((z,s)\mapsto U_z(s)\in\mathbb R^2\) has rank two at all zeros with \(z=0\). Restricting the ball preserves rank two wherever a zero can occur in the selected compact interior interval, by continuity and compactness. Off these neighborhoods there are no new zeros for small \(z\), by compact separation and the uniform endpoint signs. If the parameter dimension is \(d\), the joint zero set in the interior is locally a \(C^1\) manifold of dimension \(d-1\). Its projection into the \(d\)-dimensional parameter ball has Lebesgue measure zero: cover by countably many compact coordinate pieces, on each of which the projection is a Lipschitz image of dimension at most \(d-1\). Choose a parameter outside this projection. This gives a single smooth even positive \(v\) satisfying all the exact equations and with \(U(s)\ne0\) for all \(0<s<S\). If there were no possible zeros to begin with, the original speed already suffices.

The resulting regular closed \(\alpha\) is embedded in three-dimensional space, and the band \(X(s,u)=\alpha(s)+uN(s)\) is an embedded immersion at every sufficiently small width. Along the zero section \(vT,N\) are independent. A finite cover by local embedded charts and positive separation away from pairs near the parameter diagonal give the global statement. The two identities that will be used for all phases are
\[
             X(-s,u)=JX(s,u),\qquad K\equiv0.                       \tag{4}
\]
Take the compact smooth torus extension inside the tube coordinates of this band as in R959: a smooth simple rounded curve in the \((u,z)\)-plane has one straight side \(z=0\), containing the active subband and its two open collars. Mapping \((s,u,z)\) to \(X(s,u)+z\nu(s,u)\) embeds that product for sufficiently small width and height. This extension need not itself be invariant under \(J\). All corrections below are zero on its exterior. Shift the constant of \(\omega\) if necessary, and choose a positive interior optical window on the straight side with \(x+\omega>0\) for all stations, where \(u=r/(x+\omega)\) and \(r=1/p\). One can choose \(x\) sufficiently large and then a narrow compact window to fit within the positive subband at every \(s\). All coefficient cancellations in (2) are invariant under a common translation of the two arguments. From this point the entire closed input and all of its physical coefficients remain fixed.

## A compactly supported gauge for the quadratic Cartesian correction

Use \(r=\sqrt v,\ q=p(x+\omega)=1/u,\ w=v-\kappa u\), and write a general real vector field as \(W=uZ(s,x)\) in world Cartesian coordinates. Denote by a prime on \(Z,q\) the \(s\) derivative at fixed \(x\), by \(Z_x\) the spectral derivative and by
\[
                    A=\partial_s|_x-(q'/p)\partial_x
\]
the \(s\) derivative at fixed physical \(u\). All fields in the calculation have support in the positive compact window. For a quadratic source \(D=I_W\), set
\[
 \begin{split}
 {\cal B}&=\tfrac r2\int_x^\infty |Z_y(s,y)|^2dy,\\
 P_x&=\kappa(x+\omega)^2-(1+\kappa^2)q-q'',\\
 H&=\tfrac12\{|Z'|^2+[\kappa(x+c)/p-1]|Z|^2\}+P_x{\cal B}.
 \end{split}                                                        \tag{5}
\]
All expressions in (5) and below for a difference of quadratic sources are interpreted linearly by taking their differences; polarization works as well. The following formulas use no claim that each single \(I_W\) is in the two-sided clamped range.

Indeed \(W_u=Z-(x+\omega)Z_x\), and at fixed \(s\) integration in \(u\) gives
\[
 C=\tfrac12\int_{u_-}^u D_{uu}\,du'={\cal B}+\frac{|Z|^2}{2q}.
\]
This follows by integrating the derivative of \(-|Z|^2/(x+\omega)\) once. The full ruling energy is \(r\int|Z_x|^2dx\). Write \(\dot u=\partial_su|_x\). In the R957 range formula the integrand for \(d/u^2\) is
\[
 I=\big[D_{ss}/2+(\kappa w-u)C+\dot u(D_{su}-C_s)\big]/u^2 ,
 \qquad C_s=\partial_s C|_u .
\]
Since \(2C_u=D_{uu}\), it equals
\(\tfrac12|\frac{d}{ds}W(s,u(s,x))|^2/u^2+(P_x+q'')C+q'\partial_s C|_x\),
where the first term means the squared norm of the **whole** derivative of \(W(s,u(s,x))\). Substitute \(W=Z/q\) and the preceding expression for \(C\). Both mixed \(Z,Z'\) terms and both terms containing \((q'/q)^2|Z|^2\) cancel. What remains is the pointwise identity
\[
                            I=H+(q'{\cal B})'.                       \tag{6}
\]
In particular (6) retains the exact primitive gauge, including the variable coefficients on every characteristic.

When the two range conditions hold for the difference under consideration, choose
\[
  z=q'{\cal B}+\int_0^s H(\sigma,x)\,d\sigma,\qquad
  J_0=-r\langle AZ,Z_x\rangle-A{\cal B}+r z_x .                     \tag{7}
\]
The vanishing of the closed-characteristic integral gives \(\oint H=0\), so \(z\) is periodic. The complete quadratic correction \(R\) in this choice of gauge is
\[
 \frac{R}{u}=\frac{J_0}{2v}\,T+
                \left(q{\cal B}+\frac{|Z|^2}{2}\right)N+
                \left(\frac{p(x+c)}2J_0-z\right)B .                  \tag{8}
\]
To check (8), set \(d=u^2z\), \(m=(D_{su}-C_s-d_u)/2\) as in R957. Direct differentiation gives \(D_{su}-C_s=-r\langle AZ,Z_x\rangle-A{\cal B}\) and \(d_u=2uz-r z_x\). The coefficients of \(T,N,B\) in \(R\) are \((d+um)/v,C,m-\kappa(d+um)/v\), respectively. These are exactly (8), proving \({\cal L}R=D\) for the range difference, where \({\cal L}R=dX^T dR+dR^T dX\). If the radial integral vanishes on one entire packet, \({\cal B}\) for the difference vanishes on both sides of that packet. Formulas (5)–(8) give \(R=0\) there as well. No homogeneous tail in the adjacent spectral interval is introduced by this gauge.

## Third-order range on a finite union of physical packets

Take a small nonnegative nonzero smooth bump \(b_*\), and a second small bump \(d_*\) in its support with nonproportional first profile jets on a subinterval. For a single packet put translates of \(b_*+i d_*\) at \(b_*^{\,c}+\delta\{-2,-1,3\}\) and translates of \(i(b_*+i d_*)\) at \(b_*^{\,c}+\delta\{-3,1,2\}\), with disjoint cell intervals. Here \(b_*^{\,c}\) is just the packet center. Call the resulting real and imaginary profiles \(f_1,f_2\), and \(f_\theta=f_1\cos\theta+f_2\sin\theta\), \(0\le\theta\le\pi\). The two triples have equal power sums of orders 0, 1 and 2. The complex bilinear squares of the two multipliers are \(1,-1\). Thus \(\int x^j[(f_1+i f_2)'']^2dx=0\) for \(0\le j\le2\) and \(\int[(f_1+i f_2)']^2dx=0\), including after any translation of the full packet. The real bending associated with a profile is
\[
       Y_f=uZ_f,\qquad Z_f=fB-\tfrac12 f'[pT+(x+c)B].              \tag{9}
\]
It follows from R957 (4) that \(D_\theta=I_{Y_{f_1}}-I_{Y_{f_\theta}}\) has zero full ruling integral at every \(s\). R959 (2) and (4) above give zero closed-characteristic range function on every \(x\). The correction \(R_\theta\) from (8) thus exists on this single packet. All fields and coefficients depend smoothly on \(\theta\), and \(R_0=R_\pi=0\).

Write \(\iota(s,u)=(-s,u)\). From (1), (4), (9) and the evenness of \(p,c,x(s,u)\), one obtains
\[
            Y_f\circ\iota=-JY_f,\qquad \iota^*D_\theta=D_\theta .
\]
Replace \(R_\theta\) by \([R_\theta+J^{-1}(R_\theta\circ\iota)]/2\). By \(X\circ\iota=JX\), both terms solve the same physical equation. The resulting \(R_\theta\) is even under \(J\) and still supported on the whole packet. For the cubic source
\[
             E_\theta=-(dY_{f_\theta}^T dR_\theta+
                                  dR_\theta^T dY_{f_\theta})         \tag{10}
\]
one therefore has \(\iota^*E_\theta=-E_\theta\). Its \(ss,uu\) entries are odd and its \(su\) entry even. Its lower-edge primitive \(C\) in (6) of R957 is odd and its fixed-\(u\) derivative \(C_s\) even. For each true \(x\), \(u(s,x),w,\kappa\) are even and \(\dot u\) is odd. Every term of the full characteristic integrand for \(E_\theta\) is odd and its integral around the real circle vanishes. The cumulative \(uu\) error can at this point be nonzero; it is handled next.

Translate the whole packet by \(b\), write \(x=b+t\), and keep the local coordinate \(t\) fixed. The functions \(Z_f,(Z_f)_x,(Z_f)'\) in (9) are polynomials of degree at most 1 in \(b\), with coefficient functions of \(s,t\). For the difference \(D_\theta\), \({\cal B}\) has degree at most 2, including its truncated integral within a packet: change \(y=b+t'\) in (5). Its outside values are zero. Both \(q,q'\) have degree at most 1 and \(P_x\) has degree at most 2. Equations (5)–(7) give degree at most 4 for \(H,z\), degree at most 2 for \(AZ_f\), and degree at most 4 for \(J_0\). Here \(\partial_x\) is differentiation in \(t\), so it does not increase the degree of a translated expression. The fixed \(s\)-primitive also preserves that degree. Consequently \(R_\theta/u\) and \(\partial_x(R_\theta/u)\) have degree at most 5 by (8), also after the mirror average. These are bounds on the actual Cartesian coefficients of the compactly supported field; there is no extrapolation between sampled values.

Polarizing the full ruling formula immediately before (6), the radial cost of this one translated packet is
\[
 \int (E_\theta)_{uu}\,du
       =-2r\int (Z_{f_\theta})_x\cdot\partial_x(R_\theta/u)\,dx .    \tag{11}
\]
It is a polynomial in \(b\) of degree at most 6 for every fixed \(s,\theta\). Multiplying both initial profiles of the packet by the same sign multiplies (11) by that sign, since \(R_\theta\) depends on a quadratic difference. In particular this cost can be cancelled without changing a single coefficient of the new donor.

Choose 128 equally spaced centers \(b_j=b_0+jh,\ 0\le j<128\), with the signs \(\sigma_j=(-1)^{\mathrm{popcount}(j)}\), where \(\mathrm{popcount}(j)\) counts the ones in the seven binary digits of \(j\). Choose the packet cell spacing and widths small enough for all 128 full packets to be disjoint. The signed sums of every polynomial of degree at most six vanish, since \(\sum_{j=0}^{127}\sigma_j T_{jh}=\prod_{k=0}^6(1-T_{2^kh})\) for translation \(T_a F(b)=F(b+a)\). Apply these same signs to both real and imaginary profiles, producing two global profiles \(\phi_1,\phi_2\). Use \(\phi_\theta=\phi_1\cos\theta+\phi_2\sin\theta\). The global second correction \(R_\theta\) is the sum of the single-packet even corrections: quadratic cross terms between packets vanish, and each packet separately has both open clamped collars by (5)–(8). Hence cubic cross terms vanish as well. Formula (11) and the seven differences show
\[
     \int E_{\theta,uu}(s,u)\,du=0\quad\hbox{for every }s,\qquad
     {\cal G}[E_\theta](x)=0\quad\hbox{for every }x .                \tag{12}
\]
The second equation uses parity for the complete sum. The first equation need not hold separately within each packet. R957 now gives a periodic fully Cartesian \(V_\theta=\mathcal R E_\theta\) clamped outside the **entire** 128-packet window. A third-order field can be nonzero between neighboring packets. Only the two open outer collars are required. The physical angular and position periods both hold, all jets sew to zero there, and \(V_0=V_\pi=0\).

The sign choice still gives noncongruent true endpoint images. With the additive constant chosen so that \(x+\omega>0\) on \(x>0\), the real analytic volume-flux weight for (9) is
\[
 {\cal W}(x)=2\oint[\kappa v^{3/2}(x+\omega)^{-4}
                           -(1+\kappa^2)v(x+\omega)^{-5}]\,ds .
\]
Its derivative of order seven cannot vanish on any whole open interval. Otherwise analyticity makes it a polynomial of degree at most six, and its decay at \(+\infty\) makes it identically zero. To check the last exclusion on the actual donor, identically zero and the \(j\)-th derivative at any positive \(x\) would imply
\[
 (j+4)\min_s[(1+\kappa^2)v/(x+\omega)]
                              \ \le\ 4\max_s\kappa v^{3/2}.
\]
The left coefficient is strictly positive. This is the argument of GQRZ Proposition 2.3, which uses only the smooth physical coefficients and \(v>0\). The volume-flux formula follows by inserting \(X_s\times X_u=wB+uT\) and (9) and integrating the profile derivative by parts.

Choose the complete 128-packet window inside an interval of strict sign for \({\cal W}^{(7)}\), in an admissible positive optical window. Each sevenfold translated difference of \({\cal W}\) on the supports is the integral of that derivative over the product of intervals of lengths \(h,2h,\ldots,64h\), up to the common sign. For \(d_*=0\), the three copies of the nonnegative \(b_*\) in the real part of a packet therefore give strictly nonzero total flux after all signed copies. Taking \(d_*\) sufficiently small preserves strict nonzero flux and the overlap of independent profile jets. This order of choice fixes the spacing and the single true pair of profiles before the deformation begins.

Finally take on the entire torus
\[
 g_\epsilon=I_{X+\epsilon Y_{\phi_1}}=I_X+\epsilon^2 I_{Y_{\phi_1}},
 \qquad F_\theta=X+\epsilon Y_{\phi_\theta}
                             +\epsilon^2 R_\theta+\epsilon^3 V_\theta .
\]
The exact error tensor, with \(S(U,W)=dU^TdW+dW^TdU\), is
\[
      I_{F_\theta}-g_\epsilon
       =\epsilon^4[I_{R_\theta}+S(Y_{\phi_\theta},V_\theta)]
           +\epsilon^5 S(R_\theta,V_\theta)+\epsilon^6 I_{V_\theta}.
                                                                    \tag{13}
\]
Every field here is smooth on a single compact cylinder of phases and materials. For sufficiently small fixed positive \(\epsilon\), the entire path consists of embeddings, with an unchanged open exterior and a common positive lower normal radius by smooth closeness to the fixed compact embedded torus. The endpoint volumes differ by twice the nonzero first flux times \(\epsilon\), up to higher-order terms, hence their images have positive quotient Hausdorff distance even allowing reflections. These arguments do not quantify the required normalized grip, held distance, or normal radius. Equation (13) improves the order of the actual full error on this donor. It leaves a quartic tensor at a fixed nonzero input. It supplies neither its vanishing nor a sequence converging to an exact family at that fixed \(g_\epsilon\).
