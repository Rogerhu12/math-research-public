# R1974. The two waist shape residuals and their three missing scalar moments

**Proved.** Consider one actual northern hemisphere with the balanced R1808 metric continued to the waist, including a single-valued developed disk and the entire intervening annulus. It need only be an immersion. There is a two-function test at the waist which suffices for central closure in the component of the physical initial surface. It involves neither a free endpoint frame nor a separate period correction. Its residual has three exact nonlinear scalar identities. Near any centrally closed waist with strictly positive ordinary support, one can remove three scalar directions from this test without changing its zero set. In the fixed mirror subspace the number of directions removed by these identities is one.

## Half-period data

Write $P$ for the actual trace and $s$ for its material arclength, with full length $2h$. The shift $J:s\mapsto s+h$ is exactly $q\mapsto q+\pi$ since the material reflection $(x,q)\mapsto(-x,q+\pi)$ preserves $g$. Set $T=P_s$, $D$ the unit conormal into the north, $n=T\times D$ and $S=dn$. Write $k=S(T,T)$, $m=S(T,D)$ and $\kappa=\nabla_T T\cdot D$. The metric gives $\kappa\circ J=-\kappa$. Use the frame equations
$$
 T_s=\kappa D-kn,\qquad D_s=-\kappa T-mn,\qquad n_s=kT+mD .
$$
The residual $r$ consists of
$$
             r_1=k\circ J-k,\qquad r_2=-m\circ J-m .             \tag{1}
$$
The first is odd and the second even under $J$. Assume $k$ is nowhere zero on the waist. With $A=[T,D,n]$, put
$$
 \widetilde A=[-T\circ J,D\circ J,-n\circ J],\qquad
 R=\widetilde A A^T .
$$
Both are positively oriented frames in the definition of $R$. The angular velocity of $A$ in its own frame is $(-m,k,\kappa)$. That of $\widetilde A$ in its attached frame is $(m\circ J,k\circ J,\kappa)$. Consequently, writing $[u]_\times v=u\times v$,
$$
                 R_s=R[r_1D-r_2T]_\times .                       \tag{2}
$$

If $r=0$ then $R$ is constant. Since $R\circ J=R^{-1}$, this is a rotation whose square is the identity. Along any continuous family satisfying (1) with zero right sides starting from the actual centered first hemisphere, that constant rotation is the identity throughout. Indeed the trace of an involutive rotation belongs to $\{3,-1\}$ and begins at 3. The same conclusion holds for an individual zero close enough to the identity frame relation. Thus $T\circ J=-T$, $D\circ J=D$, $n\circ J=-n$. The point $(P+P\circ J)/2$ is constant, so translating it to zero makes the positions antipodal.

The conormal and tangent conditions give the required coordinate derivatives by the metric identity for the reflection. The angular and mixed normal shape entries agree under reflection and ambient inversion by (1). The remaining entry is $(K+m^2)/k$ by Gauss, and every tangential entry of the coordinate second jet is fixed by the Levi-Civita connection. The reflected immersion therefore joins in $C^2$ and depends continuously in spatial $C^2$ on a strongly continuous input. Conversely central closure with this waist identification implies $r=0$. This argument applies at each phase to a solution continued from the actual disk, irrespective of the angular gauge used for development. The condition on the component is essential when using only the shape test.

## An exact identity before imposing closure

Let $P$ in the following formulas have any fixed choice of origin. For every periodic immersed waist as above, including a waist with nonzero (1), integration by parts gives
$$
 0=\int_0^{2h} R T\,ds=-\int_0^{2h}R_s P\,ds
   =-\int_0^{2h} B(s)r(s)\,ds,\qquad
 B=R[\,D\times P,\ -T\times P\,].                             \tag{3}
$$
The first integral is zero because $RT=-T\circ J$, and all factors are periodic. No derivative of the second form is used. Put $\mathcal H=\{(f_1,f_2)\in L^2(ds)^2:f_1\circ J=-f_1,\ f_2\circ J=f_2\}$ and let $\Pi$ be the orthogonal parity projection onto it. Define $V:\mathbb R^3\to\mathcal H$ by $Vc=\Pi(B^Tc)$. Then (3) says $V^*r=0$. The operator $V$ is calculated from the current physical trace, so these are nonlinear identities.

At a centered solution in the identity component the two columns have exactly the indicated parities and $R=I$. Write $V_*$ for this map. If $P\cdot n\ge b_0>0$, then with $\widehat P=P/|P|$,
$$
 \|V_*c\|^2=\int|\operatorname{proj}_{n^\perp}(P\times c)|^2\,ds
 \ \ge\ b_0^2 c^T\left(\int (I-\widehat P\widehat P^T)\,ds\right)c.       \tag{4}
$$
Indeed for a vector perpendicular to $P$, its tangent projection has length at least $|\widehat P\cdot n|$ times its length. The matrix on the right is positive definite since the closed regular trace cannot be contained in a line through the origin. In particular $V_*^*V_*$ is invertible. R1820 supplies such waists. Their normals are horizontal and their centered strictly convex projections contain the origin in the interior.

Fix this reference once, and let $Q$ project orthogonally off $\operatorname{ran}V_*$. Then
$$
     Qr=0\quad\Longrightarrow\quad r=0
$$
for every nearby actual periodic immersion. In fact $V^*V_*$ stays invertible by continuity, and $r=V_*c+Qr$ gives
$$
     c=-(V^*V_*)^{-1}V^*Qr,\qquad
     \|r\|\le (1+\|V_*\|\|(V^*V_*)^{-1}\|\|V\|)\|Qr\|.
$$
This is an exact removal of three scalar equations and a local conditioning estimate. It is valid throughout one uniform neighborhood of a compact reference family with the stated support. The reference and $Q$ can then vary with the phase. One can take the origin at the arclength average of the current trace, which is the symmetry center at a centrally closed waist.

## Mirror subspace and the remainder of the sphere

For the physical mirror let $L=\operatorname{diag}(1,-1,1)$ and use $s=0$ at $q=0$. If $P(-s)=LP(s)$ and $D(-s)=LD(s)$, then $T(-s)=-LT(s)$, $n(-s)=Ln(s)$ and $R(-s)=LR(s)L$. The two residuals are respectively even and odd under this reflection. The two columns of $B$ transform by $-L$ and $L$ respectively. Hence their combination $Br$ transforms by $-L$. Only its second component can have a nonzero integral before using (3). In the mirror subspace the range to drop is therefore spanned by $V_*e_2$, which is nonzero by (4). The one-column version of the previous estimate proves the assertion there.

In applying this result to [R1970](R1970-uniform-analytic-continuation-of-the-actual-thick-disks.md), one can evolve the two coordinate components of the shape at each latitude by Codazzi where the angular entry is nonzero, using Gauss to obtain the third, as in R1820. The true disk provides the initial frame and position and all angular periods. On any continuation solving those equations the radial frame and position equations preserve periodicity by uniqueness, and the angular equations propagate by Gauss–Codazzi. If the continuation reaches the waist at every time with the two projected residuals zero in the above neighborhood, the resulting sphere has the exact full metric. For a path with prescribed physical end hemispheres its endpoints are the balanced pair up to rigid placement. R1958 handles the cap shape bound. The remaining one-point hypotheses of R1914 on the rest of the hemisphere suffice for the global tube. Existence of this continuation and vanishing of the retained functions have not been derived. In particular (3) is not an assertion about residuals computed from arbitrary independent approximate shape coefficients.
