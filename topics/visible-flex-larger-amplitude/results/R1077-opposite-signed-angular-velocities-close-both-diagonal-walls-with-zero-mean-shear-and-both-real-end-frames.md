# R1077. Opposite signed angular velocities close the exact diagonal wall with zero mean shear and both true end frames

This construction concerns the two complete walls of R1061 in their original arclength coordinates \(s\bmod L\) and increasing original height \(1.35\le z\le6.65\). Set \(D=\sqrt{1+a'^2}\), \(v=\int_{1.35}^z D\). Thus the fixed diagonal entries in \((s,v)\) are both 1 and the desired mixed entry is \(p_0=a'(z)b_x(s)/D\), whose angular integral is zero. Both walls have the same \(v\)-interval. We give an exact nonlinear construction of a genuinely spatial full-circle family which attains both diagonal entries and this zero signed mean on the complete walls, returns every marked tangent and position modulo one common upper translation, and joins the original upper and lower caps with their full two-jets. The construction makes no assertion that the remaining pointwise mixed entry is small. The particular macroscopic centerline used below has a genuine high-curvature obstruction reported at the end; its reach cannot be borrowed from R1072 or R1075.

## Closed angular evolution with a choice of the real endpoint translation

For the moment let a smooth unit spatial vector \(u(v)\), with uniformly positive third component, be given. The reference straight-angle evolution consists of the full planar loop \(\beta(s)\) displaced by \(\int u\,dv\). We will give the path of these data, with real pulse and control locations, below. A nontrivial family of closed curves will be recovered by
\[
              F_s=T,\quad F_v=U,\qquad
              U_s=k\,T\times U,\qquad T_v=k\,T\times U,\qquad
              U(0,v)=u(v).                                          \tag{1}
\]
Here \(k(s,v)\) is a signed scalar control. For a prescribed periodic \(T\), the first ODE in the angular label is a norm-preserving spatial rotation, with initial condition \(u\). It preserves the full unit length of \(U\); the second likewise preserves the unit length of \(T\) at every label. To get a periodic \(U\) requires two independent components of its angular end vector to equal \(u\). The remaining component is then determined in the neighborhood of \(u\). We impose in addition the scalar constraint
\[
                   \int_0^L T\cdot(U-u)\,ds=0 .                    \tag{2}
\]
For closed \(T\), this is precisely the desired zero angular integral of \(g_{sv}\). Using \(U-u\) makes (2) identically zero as a function of \(T\) when \(k=0\), including a neighborhood before applying the closed-tangent constraint.

At the unperturbed \(T_0=\beta_s\) and \(k=0\) write \(N=J_2T_0\) in the horizontal plane. Let \(h(s)=N\cdot\beta(s)\) and
\[
 \mathcal H=\operatorname{span}\{T_{0,x},T_{0,y},h\},\qquad
 \mathcal K=\{b\in C^j(S^1):\int bq\,ds=0\ \text{for every }q\in\mathcal H\}.
\]
Take any fixed integer \(j\ge4\). Differentiating the actual ODE gives \(\delta U(s)=\int_0^s b(l)T_0(l)\times u\,dl\). The two angular end conditions are the two components in \(u^\perp\) of \((\int bT_0)\times u\), an invertible image of the two planar moments since \(u_3>0\). By exchanging integrals, the differential of (2) is
\[
 \int b(l)(T_0(l)\times u)\cdot[\beta(0)-\beta(l)]\,dl
\]
and thus modulo the first two moments it is \(u_3\int b h\). The third test is independent: a relation \(N\cdot\beta=A T_{0,x}+B T_{0,y}\) puts all tangent lines through a fixed planar point, which would make each regular arc straight away from that point (the position minus that point is parallel to the tangent). The original strictly convex closed regular curve excludes this. The first two tests are independent because its tangents span the plane.

Use any three fixed smooth functions with nonsingular moment matrix, for example the three functions defining \(\mathcal H\). To each chosen free signed control \(b(s,v)\in\mathcal K\) add a combination of these three functions with coefficients solved from the two angular end conditions and (2). The rank just proved is uniform for the compact range of \(u\) with positive \(u_3\). Dependence of the angular ODE on its \(C^j\) coefficients and initial data is smooth without loss of \(s\) derivatives, by its integral equation and differentiated integral equations on the fixed period. The ordinary implicit function theorem for the three scalar coefficients, with \(T,u,b\) as parameters, gives a smooth true \(k\) near the unperturbed state. In particular \(k(T,u,0)=0\) for every nearby \(T\), \(D_T k=0\) at zero control, and \(D_b k[b]=b\) for \(b\in\mathcal K\) at \(T_0\). Periodic derivatives of \(U\) agree because its end vector returns and all angular ODE coefficients are periodic.

With this choice the second equation in (1) is an ordinary differential equation in the Banach space \(C^j(S^1,\mathbb R^3)\). The multiplication, the integral angular solve and the three finite moments are locally Lipschitz there. For all sufficiently small chosen controls the solution exists on the actual entire finite \(v\)-interval: near \(T_0\) its speed is bounded by a uniform constant times the control norm since the vector field vanishes at \(b=0\). Integration and the usual continuation criterion give this statement without analytic strip loss or a sign restriction on Gaussian curvature. Its angular mean remains zero since \(\partial_v\int T=\int U_s=0\). Recover the *position* by \(F(s,v)=F(s,0)+\int_0^v U(s,l)\,dl\). Both material derivatives in (1), spatial periodicity, both exact diagonal entries, and (2) follow. The anchor \(F(0,v)\) is the original anchor plus \(\int u\,dv\), independently of the signed controls. Consequently the two material wall endpoints undergo the same prescribed translations if their angular tangents are returned. Smooth control functions in \(v\) give the mixed and second \(v\) derivatives by the same ODEs. They can vanish identically on the two end neighborhoods.

## Actual full terminal shape shooting modulo a single number

Suppose three axially disjoint smooth scalar windows \(w_i(v)\), outside the physical end collars and the wave windows used later, give three independent vectors \(d_i=\int w_i(v)u(v)\,dv\) in \(\mathbb R^3\). The \(u\) specified below satisfies this with uniform rank for the phases in which deformations are switched on. Use the additional free controls \(\sum_i w_i(v) b_i(s)\), \(b_i\in\mathcal K\). At the planar base, the terminal differential obtained by integrating (1) in \(v\) is
\[
              (b_i)\ \longmapsto\ T_0\times\sum_i d_i b_i(s) .       \tag{3}
\]
Since the \(d_i\) form a basis, the sum is equivalently an arbitrary vector \(K(s)\) with each of its three Cartesian components in \(\mathcal K\). In the pointwise tangent plane to \(S^2\) at \(T_0\) the image is
\[
       W=A\,N+B e_z,\qquad
       A=-K_z,\qquad B=T_{0,x}K_y-T_{0,y}K_x.                       \tag{4}
\]
The manifold of nearby closed unit tangents is a split Banach submanifold: for pointwise tangent fields \(W\), the differential of the mean \(\int T\) has rank three, since \(\int A N\) ranges through the horizontal plane while \(\int B\) ranges through the vertical line. In this manifold the tangent constraints on \(W\) are \(\int A T_{0,x}=\int A T_{0,y}=\int B=0\).

The range in (3) is closed of finite codimension and has a bounded right inverse on its range. One direct verification is to start with \(K=-T_0\times W\), project each component to \(\mathcal K\) by subtracting its three \(\mathcal H\) moments, and insert in (3). The composition is identity minus finite rank on the target tangent space, up to the harmless projection onto closed tangents if working first with unrestricted \(W\). The usual finite-dimensional splitting here requires no compactness theorem: enlarge the finite-dimensional image of the error if necessary, take a closed complement, and invert identity minus the error modulo its finite-dimensional kernel. This gives a bounded lift on a closed finite-codimensional subspace of the range; lift a basis of the remaining finite-dimensional range and combine. The same argument applies on the unrestricted pointwise tangent space and then on its closed-tangent subspace.

In fact the vertical range \(B\) in (4) consists of every \(C^j\) function of zero mean. To see this, a continuous linear functional \(p\) on \(C^j\) annihilating all such \(B\) of the displayed form must have \(p T_{0,x},p T_{0,y}\) in the three-dimensional span of the moment functionals \(\mathcal H\). Since \(T_{0,x}^2+T_{0,y}^2=1\), \(p\) itself then has a smooth density, so it suffices to treat the same equations as identities of functions. Write
\[
 pT_x=A_1T_x+B_1T_y+C_1h,\qquad
 pT_y=D_1T_x+E_1T_y+G_1h ,
\]
suppressing the zero subscript. Eliminating \(p\) gives
\[
 D_1T_x^2+(E_1-A_1)T_xT_y-B_1T_y^2+(G_1T_x-C_1T_y)h=0 .
\]
No nonzero projective quadratic vanishes on these tangent-line coordinates. Indeed the actual curve is not a conic: on the interval \(-r<y<r\) the two possible first coordinates are \(x_\pm=\eta(y)\pm\sqrt{r^2-y^2}\). Subtraction in any quadratic \(A x^2+(B y+C)x+D y^2+E y+G\) vanishing on both branches gives \(2A\eta(y)+B y+C=0\). Its nonzero cubic term forces \(A=B=C=0\); the remaining coefficients must then vanish. To transfer to the tangent coordinates, write \(L=(N_x,N_y,-h)\), so \(L\cdot(\beta,1)=L'\cdot(\beta,1)=0\), and \(L,L'\) are independent because \(k_\beta>0\). If an invertible real symmetric \(Q\) satisfied \(L^TQL=0\), then \(QL\) would be proportional to \((\beta,1)\) by differentiation, implying the excluded conic \((\beta,1)^TQ^{-1}(\beta,1)=0\). A nonzero singular quadratic either vanishes on a point or on a union of at most two projective lines over the reals. The analytic tangent locus could then lie only in one projective line, putting every tangent through a single projective point. A finite point would force straight radial lines; a point at infinity would give parallel tangents. Strict convexity rules out both. The coordinates \((T_x,T_y,h)\) differ from \(L\) by an invertible linear map. All coefficients of the displayed quadratic must accordingly vanish, and \(p\) is constant. The closed-range calculation before this argument and the Hahn–Banach separation of a proper closed subspace now prove the vertical range assertion.

The only unavailable linear functional on the closed-tangent manifold is therefore \(\int Ah\,ds\). The direction \(T_0'(s)=k_\beta N\) of a *marked arclength shift* pairs with it by
\(\int k_\beta h\,ds=\int\beta''\cdot\beta\,ds=-L\).
Using a bounded right inverse of (3) and this last transverse direction gives a split Banach implicit-function theorem with no derivative loss. More explicitly impose
\[
                      T(\,\cdot\,,v_{\max})=T_0(\,\cdot+\delta\,)     \tag{5}
\]
in a local chart on the manifold of closed unit tangents, and solve for the three control functions restricted to the image of the right inverse, together with the one real \(\delta\). The full derivative in these variables is bijective onto that chart. Arbitrarily small additional controls in other windows thus give an exact return to this same shifted end shape. If the added controls give zero first-order endpoint variation, the correcting \(b_i\) and \(\delta\) are \(O(e^2)\) at amplitude \(e\). Smoothness in all finite parameters, in \(C^j\), follows from (1) and the implicit function theorem. When applied over a compact family of \(u(v,t)\) with uniformly independent \(d_i(t)\), choose the three window control coordinates through that basis and a fixed right inverse for \(K\mapsto T_0\times K\). This supplies a common parameter neighborhood; uniqueness on the same chosen chart and complement identifies the local solutions.

## Removal of the last scalar by two opposite physical shape circuits

Write \(\xi(s,v)=F(s,v)-F(s,0)-\int_0^v u(l)\,dl\). It starts at zero and is periodic in \(s\). Equation (2) on the closed solution is the *exact* identity
\[
 \partial_v\int T_0\cdot\xi\,ds=-\int \xi_s\cdot\xi_v\,ds .         \tag{6}
\]
At the terminal slice (5) gives
\(\xi(s,v_{\max})=\beta(s+\delta)-\beta(s)-[\beta(\delta)-\beta(0)]\), using the genuine position anchor at zero. Integrating (6) and using \(\int T_0=0\) yields
\[
              L\delta+O(\delta^2)
               =-\int_0^{v_{\max}}\int_0^L \xi_s\cdot\xi_v\,ds\,dv .\tag{7}
\]

Choose two disjoint subintervals of a region where the unperturbed anchor velocity equals a constant \(u_*\) with nonzero horizontal component and \(u_{*,3}>0\). We construct two fixed smooth controls \(k_1,k_2\in\mathcal K\) such that the anchored primitives \(X_s=k_1(T_0\times u_*), Y_s=k_2(T_0\times u_*)\) satisfy \(\int X_s\cdot Y\,ds\ne0\). Both primitives are periodic since \(\int k_iT_0=0\). Take a small smooth bump \(\chi\) supported on an angular arc avoiding the marked origin and where \((T_0\times u_*)_3\ne0\). Start with \(\chi\cos(2\pi n s/L),\chi\sin(2\pi n s/L)\); project them into \(\mathcal K\) using three fixed smooth bump functions supported outside this arc and outside a further nonempty arc. Such bumps exist because the three analytic moment functions are independent on every open angular interval. Their coefficients are \(O(n^{-m})\) for every fixed \(m\) by integration by parts in each original moment. With \(g=\chi(T_0\times u_*)\), integration by parts twice in the anchored primitive of the sine gives
\[
  \int X_s\cdot Y\,ds=
       -\frac{L}{2\pi n}\int |g|^2\cos^2(2\pi n s/L)\,ds+O(n^{-2}).
\]
It is nonzero for one fixed finite sufficiently large \(n\); no limiting fine-frequency surface is used. In the example below \(u_*\) ranges over a compact family of vectors in the \(y,z\) plane with positive vertical and uniformly nonzero horizontal component. Choose an arc with \(T_{0,x}\ne0\); the same bumps and \(n\) work uniformly since the leading positive integral is uniformly bounded below.

In the first pulse interval prescribe \(b(s,v)=e[p'(v)k_1(s)+q'(v)k_2(s)]\), with \(p,q\) smooth, compactly supported inside and \(\int p q'\,dv\ne0\). For example use a nonconstant compact bump \(p\) and \(q=p'\), giving \(-\int(p')^2\) for that integral. Use the translated same pulses in the second interval, reversing \(q\) and multiplying their amplitudes by \(\lambda e\). All remaining functional return controls occupy different intervals. The two prescribed circuits have zero first-order endpoint tangent and position change. Consequently the functions correcting (5) and its shift have no first-order term. On the first interval the actual first variation of \(\xi\) is \(pX+qY\), directly from (1); on the second it is \(\lambda(pX-qY)\) in translated coordinates. It vanishes outside the two pulses at first order. Periodicity gives \(\int X_s\cdot X=\int Y_s\cdot Y=0\) and \(\int Y_s\cdot X=-\int X_s\cdot Y\). Substitution in (7) gives
\[
          \delta/e^2=C(u_*)(1-\lambda^2)+O(e),\qquad
 C(u_*)=-\frac{2}{L}\left(\int X_s\cdot Y\,ds\right)
                               \left(\int p q'\,dv\right)\ne0 .     \tag{8}
\]
The expansion is smooth after division by \(e^2\), by the integral Taylor formula since both lower coefficients vanish for every nearby \(\lambda\). The derivative at \(e=0,\lambda=1\) is nonzero. An ordinary implicit-function theorem gives one true \(\lambda(e)\) near 1 with \(\delta=0\) for every small fixed \(e\), uniformly for the activated compact phase interval. Therefore the upper tangent is exactly \(T_0(s)\), not an unverified small function. Its position is exactly its original full labeled curve plus the one anchor translation. The same construction is performed independently on both walls using their own \(L,\beta\), and the anchor translation is identical because the same \(u(v)\) is prescribed. Since \(k=0\) on neighborhoods of both material rims the whole adjacent wall frames equal those of the chosen physical centerline there and all two-jets agree with the translated caps whenever that centerline equals the original one near both rims up to translation.

The controls give truly nonplanar angular sections in the wave interval. At first order \(T_v\) has vertical component \((T_0\times u_*)_3[p'k_1+q'k_2]\); at an interior time the first-order tangent perturbation has a nonzero vertical component on the selected arc and vanishes on the disjoint spare arc. Such a height derivative cannot come from tilting a plane containing the strictly convex original loop: that would require a fixed linear combination of \(T_{0,x},T_{0,y}\) throughout, which cannot vanish on an open arc without vanishing identically. More explicitly two nonparallel tangents in the spare arc determine the candidate plane normal smoothly for small \(e\), and the derivative of the coplanarity equation at the other mark is nonzero. This gives nonplanarity of the finite small-amplitude angular curve. All corrective endpoint controls can be taken later than the two waves.

## A real initial body and a complete macroscopic reference for this control problem

We specify the anchor through the same initially nonround torus. The actual walls have radii 1.45 and 4.45, height labels \(z_l=1.35,z_h=6.65\), and \(\beta_r=(r\cos\theta+\eta(r\sin\theta),r\sin\theta,0)\), \(\eta(y)=.04y+.003y^2+.00055y^3\), \(a(z)=.18\sin(\pi z/4)\). The closed lower and upper caps are the original rounded cap and horizontal face of R1061. Define \(S(v)=10v^3-15v^4+6v^5\) on \([0,1]\), extended by 0 and 1. Use the even \(j(w)=1-S((|w|-2.30)/.30)\) and the odd \(W(w)=\operatorname{sgn}(w)S(|w|/.12)[1-S((|w|-2.15)/.13)]\). Put
\[
   A'(z)=[1-S(2t)j(z-4)]\,a'(z),\qquad \psi=\psi_* S(2t-1) W(z-4),
\]
and in the physical \(v\) clock use
\[
   u(v,t)=\left(A'/D,\ \sqrt{1-(A'/D)^2}\sin\psi,\
                         \sqrt{1-(A'/D)^2}\cos\psi\right).          \tag{9}
\]
It is a smooth-enough \(C^2\) function in space and phase with exactly unit length. At the zero phase it is \((a',0,1)/D\), and hence integrating it as the real physical anchor gives the complete original wall. On both real end neighborhoods it coincides with the original normalized material tangent at all phases. In the second stage, \(A'=0\) on the entire support of \(W\). The terminal vertical advance on the wall is prescribed by
\[
 \int_{z_l}^{z_h}\sqrt{D^2-[(1-j)a']^2}\cos(\psi_*W)\,dz=2.70 .
\]
At zero angle the left side is at least 5.30. At angle 1.5 it is at most \(1.011(1.24+4.06\cos(1.5))<1.55\). Its strict decrease on \((0,1.5)\) yields exactly one \(\psi_*\); also \(\psi_*\ge\arccos(2.70/5.30)>1.03\). In particular \(u_3\) has a positive uniform lower bound. The total \(y\)-translation of the upper anchor is zero by oddness of \(W\) and evenness of both other factors. Its horizontal \(x\)-translation is determined by the same \(A'\) on both walls and is allowed in the free terminal slab.

Use an amplitude \(e(t)=e S((t-.75)/.15)\), for one small fixed \(e>0\). For \(t\le.75\) take the bare centerline solution \(k=0\); it still has both exact diagonal rows and zero integrated mixed since \(U=u(v,t)\) is constant in \(s\). All return controls and the scalar shooting operate only on \(t\ge.75\); the implicit constructions are uniform on a slightly larger compact interval starting below .75. On the negative plateau \(W=-1\), which extends for \(-2.15<z-4<-.12\), choose the two pulse windows first, for example inside \(-1.90<z-4<-1.20\); use translated identical smooth pulses in the original \(v\) variable with support strictly inside this interval. The unit anchor there is the constant \((0,-\sin\psi_t,\cos\psi_t)\), where \(\psi_t=\psi_* S(2t-1)>0\) uniformly in the activated range. Later choose one control window in the same negative plateau, a second in the positive plateau, and a third in \(6.50<z<6.60\), away from the rim. The two plateau vectors \((0,\pm\sin\psi_t,\cos\psi_t)\) span the \(y,z\) plane. In the third window \(1-j>0\) and the true \(a'>0\), giving a nonzero positive first component of the window integral for any nonnegative nonzero cutoff. This proves the asserted uniform rank of the three vectors. The schedules on both walls use the same real \(v\) metric. Vanishing of the pulse and correction supports at both actual rims is an open collar statement.

The top boundary position on *each* complete circle now equals its original position plus the common translation \(\int [u-(a',0,1)/D]\,dv\). Together with its endpoint collars it joins the entire translated upper cap with all first and second jets. The lower cap and its original open grip remain fixed. The construction therefore supplies *one full closed surface* from the original zero phase throughout, with both diagonal metric entries exact and the angular integral of the mixed error exactly zero at every actual wall height and phase. On both cap complements all three rows are exact. Smooth dependence of the finite and Banach implicit solves and (1) gives strong \(C^2\) continuity on the complete phase interval, including activation. The two solutions use the same physical anchor and height root, not two separately adjusted upper poses.

For \(k=0\) each wall is a planar loop translating along the integral of the centerline vector (9), with strictly monotone vertical height. These two wall surfaces and their cap complements are embedded, since at each physical height the original sheared planar nested loops are translated by the *same* horizontal amount, with lower and upper collar agreement. The family is compact in \(C^2\) and consists of embeddings. There is consequently some uniform positive reach on this family: in finitely many regular charts the ordered normal chord quotient is bounded near the diagonal by second derivatives and the lower first-derivative bound, and far material pairs are uniformly separated. All small controlled fields converge to this actual family in \(C^2\) uniformly through the phases, by the full finite-height estimates and the endpoint solves. The same argument yields embeddings and a positive uniform reach for the controlled family. It does not provide the required numerical thickness; in fact the following address rules it out for this shot clock.

At \(z-4=-2.215\) before any wave or return controls, \(j=1\) and \(|W'|=1.875/.13\). At \(t=1\) one has \(U=(0,\sin(\psi_*W),\cos(\psi_*W))\) and \(T=T_0\) before the pulses. At either real angular mark with \(T_0=\pm e_x\), the unit-speed meridian acceleration \(U_v\) is perpendicular to both \(T_0\) and \(U\). Its true normal curvature magnitude is therefore \(\psi_*|W'|/D>14.6\). The reach is at most the reciprocal (take the limit of the ordered normal chord along this curve), below .069. The original \(D_0>8\) would require reach at least .24. This is a genuine obstruction for the data (9), including their specific short steering interval. It does not exclude the zero-mean mechanism for differently distributed steering or its extension by larger shape changes. Also, on an earlier unchanged part of the negative plateau, choose the true material mark where the original tangent is \(+e_y\). Here \(b_x=0\) while \(T\cdot U=-\sin\psi_*\), whose magnitude exceeds .85. Thus exact cancellation of the integrated signed shear is not pointwise cancellation.

The terminal cap heights are exactly 0 and 5.40. The uncontrolled walls occupy \([1.35,4.05]\); the small controlled interior perturbations are uniformly separated from the terminal slab boundaries. The whole terminal image remains inside the stated slab. The initial diameter is the original \(D_0<12.60\), the lower grip remains of diameter \(>2.97\), and the original top points at 8 certify whole-image held displacement at least 2.60. The ball of radius 2.85 in the initial convex hull, from the two sheared \(r=3.08\) end circles of R1061, still certifies reflection-quotient distance at least .15. These actual macro and full frame conclusions coexist with the explicit failed curvature and pointwise shear. No separate run or qualifying whole-surface example is inferred.
