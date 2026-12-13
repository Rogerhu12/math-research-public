# Dense simultaneous control of an entire exit circle for a continuum of times on a large moving belt

**Proved.** There is a $C^2$-continuous movie of embedded closed material spheres with
$$
          D_0<2.95,\qquad \inf_t\operatorname{reach}>.300,\qquad
          \delta_{\rm mat}(1)>.90403,\qquad\delta_{\rm E}(1)>0 .
$$
It has a fixed strictly negatively curved annulus $-h\le v\le h$, $s\bmod 2\pi C$, isometric for every $t\in[0,1]$, with the following property. Write $X$ for its movie and $g=dv^2+R(v)^2ds^2$ for its metric. Keep a full entrance collar fixed in **all** poses. Change only the scalar coefficient of $dv^2$ by $2\lambda p(s,v)$ with $p$ smooth, compactly supported in the open annulus and **independent of $t$**. Integrate the actual isometric Cauchy problem from the entrance. Let $Y$ be its derivative at $\lambda=0$.

Then the set of exit functions
$$
        (s,t)\longmapsto
             \big(\langle Y,X_s\rangle,\langle Y,X_v\rangle\big)(s,h,t)   \tag{1}
$$
is dense in $C^\infty(S^1\times[0,1];\mathbb R^2)$, with its ordinary finite-derivative seminorms. In particular this controls both components and their time derivatives uniformly throughout the time interval. It approximates the full spatial variation on an exterior collar for every smooth prescribed linearized isometry there, including arbitrary time-dependent rigid motions. One may take any fixed finite spatial regularity needed in this assertion by choosing the profile regularity accordingly.

The linearized map is used at **one and the same** nonzero large motion, without truncating time or shrinking its range. We also give a nonlinear tangent statement below. No norm bound on a control as the approximation error decreases is claimed. This is a density theorem, not local surjectivity onto a ball of fixed size. The exterior disks of the carrier have no common-metric assertion.

## A large physical motion with a transverse angular derivative

Use $C=1.0477$. On the waist use the [five-mode data](./R940-a-fixed-width-hyperbolic-waist-and-two-complete-caps-on-one-thick-folding-sphere.md) with a new interpolation. Put $\theta=s/C$, and let the coefficients in
$$
      \alpha=\theta+\sum_{j=1}^5 a_j(t)\frac{\sin(2j\theta)}{2j},
        \qquad q=\partial_\theta\alpha
$$
vary **linearly** between
$$
 (1.2862,.6673,.2500,.0567,.0038),\qquad
 (-1.2902,.6673,-.2500,.0567,-.0038).
$$
Integrate $O_s=(-\sin\alpha,\cos\alpha,0)$ with central symmetry about zero. The two endpoints are exactly the ovals with the label shift of the linked proof, the final one rotated back in space. The half-chord difference of the two opposite labels at $\theta=0,\pi$ therefore exceeds $.90403715$. At all times $.18\le q\le3.268$ by linearity and the endpoint bounds. These are strictly convex closed ovals since their tangent turns once with positive speed and opposite points have opposite tangent. Importantly, with $x=\cos(2\theta)$,
$$
               q_t=-x(1.1144+1.848x^2+.1216 x^4).                      \tag{2}
$$
Thus the zeros are four fixed simple zeros. At every time the fourth angular frequency is present with coefficient $.6673$.

Here is a convenient closed carrier. First take the vertical cylinder over each oval, from height $-.024$ to $.024+.002t$. At both ends turn inward by a right angle in the planes of the horizontal normals, and complete with the two plane faces. For a precise smooth turn start with constant curvature $1/.312$ on $[0,.312\pi/2]$ in arclength, zero elsewhere. Convolve with a smooth positive even unit mass bump of support $[-.0005,.0005]$ (positive on the interior). Use the entire support of the result, translated to start at the end of the cylinder. The angle increases from zero to $\pi/2$, strictly inside. Both the horizontal inward travel and the additional height are below $.315$ since the angle is between the circular turn angles delayed and advanced by at most $.001$ in arclength. All section offsets are regular convex ovals, since the horizontal radius of curvature before offset is at least $C/3.268>.320$.

For detail, with turned angle $\omega$ from vertical and horizontal inward travel $b$ the two unsigned principal curvatures on the turn are $\omega'$ and $\cos\omega/(\rho-b)$, where $\rho$ is the original horizontal curvature radius. The outward normal has horizontal component $\cos\omega$ and vertical component of magnitude $\sin\omega$. Since
$$
         (b+.312\cos\omega)'=\sin\omega(1-.312\omega')\ge0,
$$
we have $b+.312\cos\omega\le b_{\rm end}<.315<\rho$. Each closed normal layer at signed distance $d$, $|d|\le.305$, has horizontal offset $b-d\cos\omega$ and height on the top increased by $d\sin\omega$, with the opposite sign on the bottom. Along the turn the meridian derivative is multiplied by $1+d\omega'>0$. These layers are embedded, since height is strictly monotone up to the horizontal faces and the horizontal ovals remain regular, with exactly the corresponding face boundaries. They are disjoint for different $d$. Indeed at the same nonfacial height the horizontal outward displacement of a support line has derivative $1/\cos\omega>0$ with respect to $d$, obtained by differentiating at fixed height. This includes the cylinder. The same nesting holds by a limit at a face, whose height is itself strictly increasing outwards. It follows that the full normal product through $.305$ is a $C^1$ embedding. The initial image has horizontal radius below $1.42311$ by the waist support bound in the linked proof, and absolute height below $.341$. Its diameter is therefore below $2.95$. The pieces can be registered continuously on a fixed sphere, for example by the angle on the waist and on the parallel sections, and a smooth radial registration on the convex planar faces agreeing on an outer collar. For this last step extend the boundary collar velocity smoothly into the interior using a cutoff and integrate its time flow. All inequalities here have slack uniform in time.

We now replace a very short part of the cylinder by a genuine isometric band. Fix an integer $b_0\ge8$ as large as desired. Choose $R(0)=1,\ R'(0)=0$ and $R''>0$ as small as necessary, of class $C^{b_0}$ but not of class $C^{b_0+1}$ on **any** open interval. For example integrate a uniformly convergent sum $\sum_{n\ge1}2^{-n}|v-v_n|$ with distinct dense $v_n$ in $(-1,1)$ exactly $b_0$ times, add a large positive constant and scale down. The one-sided derivatives of the sum differ at $v_n$ by $2^{1-n}$ by dominated convergence for difference quotients.

Use $X=O$, $X_v=e_z$ at zero. For the second form convention $h_{ab}=X_{ab}\cdot n$ choose the inward normal and the free data
$$
          L=h_{ss}=q/C,\qquad M=h_{sv}=0 .
$$
In the following write $a=R'$ and $H=h_{vv}$. The equations are
$$
     H=(M^2-Ra')/L,\qquad
     L_v=M_s+(a/R)L+RaH,\qquad M_v=H_s-(a/R)M .                           \tag{3}
$$
They are strictly hyperbolic on a sufficiently short common strip. At zero the characteristic speeds have opposite signs and absolute values $\sqrt{R''(0)}/L$. These bounds persist with uniform strict margins for all $(s,t)$ after fixing $R$ and shrinking the strip. The local Cauchy argument of the [transverse tube construction](./R940-a-fixed-entrance-and-independently-movable-complete-exit-collars-at-any-finite-set-of-times.md) applies, with continuous coefficients in evolution, and bounded derivatives as needed for the strict hyperbolic estimates. Differentiation in $(s,t)$ to arbitrary finite order uses the same principal system with lower-order terms and gives smoothness in these variables on a common shorter strip. In $v$ the fields $L,M$ have $b_0+1$ continuous derivatives by (3), also after each fixed number of such differentiations. Integrating the compatible frame and position from the periodic data gives a genuine immersion. The same estimates on a slightly larger strip give differentiable dependence in each fixed lower norm under smooth metric changes, by the difference equation followed by the linearized equation. For a non-unit $vv$ component use the general Codazzi equations with the new connection and $H=(K\det g+M^2)/L$. Strictness persists for small changes.

Keep this solution on $|v|\le 2h$ for sufficiently small $h$. Match to the original cylinder on $2h<|v|<3h$ by multiplying its difference from the cylinder by a fixed smooth scaled cutoff. The difference vanishes to first order at zero. Its only potentially nonzero second derivative there is $X_{vv}=-(R''(0)/L)n$. The cutoff product is therefore as small in $C^2$ as desired, first making $R''(0)$ small and then choosing $h$ small. This follows by integrating the bounds for the second derivatives once or twice for the terms with derivatives of the cutoff. The full normal product on $[-.300,.300]$ remains embedded by openness in $C^1$ and compactness in the movie parameter. Taking the perturbation slightly smaller gives the strict reach inequality. The waist labels have not moved. There are exactly two maximal open planar parts since the turns have nonzero curvature in their interiors and in the changed portion the angular curvature stays strictly positive. The distance of their planes increases by $.002t$, so the images are pairwise noncongruent. This proves the geometric assertions.

Two features on $|v|\le h$ will be used below. First, (3) gives $L_v(s,0,t)=0$. With $\mathcal Z$ the four positions from (2), for some fixed $B>0$ we therefore have
$$
         L_t\ne0\quad\text{if }\operatorname{dist}(s,\mathcal Z)>Bh^2 .  \tag{4}
$$
Here (2) has a uniform linear lower bound in the distance to its zeros and the variation in $L_t$ is $O(h^2)$. Second, in the interior of each interval between two successive positions of $\mathcal Z$, at each time some $s$ has $(L^2)_s\ne0$ at $v=0$. Indeed the trigonometric polynomial cannot be constant on an interval. By compactness choose finitely many such interior tests and time neighborhoods so this property persists with
$$
                 (L^2+R^2a^2)_s\ne0
$$
at those tests throughout $|v|\le h$ and after removing the margins of (4).

## The full-time linear adjoint

Put $y_b=Y\cdot X_b$ and $\nu=Y\cdot n$. The strain equation is
$$
          \tfrac12(\nabla_i y_j+\nabla_j y_i)-\nu h_{ij}
                        =p\,(dv)_i(dv)_j .                              \tag{5}
$$
Solve its $ss$ equation for $\nu$ and the other two for $\partial_v y$. The two principal speeds are distinct and nonzero near the seam by (3). In particular (5) with zero entrance data uniquely describes the actual first variation. The adjoint with respect to $ds\,dv$ has stress density entries $u=S^{vv},w=S^{sv},z=S^{ss}$. Its system as distributions in $(s,t)$ is
$$
        z=-(2Mw+Hu)/L,\qquad
        u_v=-w_s+Ra z,\qquad w_v=-z_s-2(a/R)w .                         \tag{6}
$$
These are divergence zero and $h:S=0$.

Suppose a continuous functional annihilates (1). Take its two distribution entries as terminal data for $(w,u)$ at $v=h$. We work with the closed time interval, so functionals at the endpoints, including their derivatives, are allowed. To spell out the distribution evolution, after elimination of the algebraic row, smooth invertible diagonalization gives scalar transports in $(s,v)$ with $t$ a parameter and a matrix of order zero coupling them. The speeds are continuous in $v$, smooth in $(s,t)$ with all fixed tangential derivatives bounded, and the diagonalization has continuous first $v$ derivative with the same tangential regularity. Solve the dual equations on smooth tests by characteristics and variation of constants. On any fixed finite derivative norm in $(s,t)$ the flows act boundedly by the differentiated ODEs, and the iterated source terms have the factorial bounds from the ordered integration simplex. This gives invertible evolution on smooth tests, hence by duality on distributions of any finite order. Equations (6) hold weakly with continuous $v$ dependence. Repeated differentiation of (6) shows $u,w$ are weakly $C^{b_0+1}$ in $v$, allowing higher derivatives on the tests. These statements also hold on a slightly extended time interval, or directly on the closed one since there is no time transport.

Contract (5) with this solution, integrate by parts in $s,v$ and use the entrance condition. The terminal functional applied to (1) equals the pairing with $p$ of the time projection of $u$. Varying the scalar control gives
$$
                     \langle u,1\rangle_t=0                             \tag{7}
$$
as a distribution in $s$ for every $v$ in the strip, by weak continuity. Thus we have only **one** projection identity. We prove it suffices.

## Separating the times by the radial regularity

Use the following operation on expressions in $R,a,L,M,u,w$ depending also on their $s$ derivatives. Let $D$ commute with $\partial_s$ and act by the product rule with
$$
 \begin{aligned}
 DR&=0,\qquad Da=1,\qquad DL=-R^2a/L,\qquad DM=-R(1/L)_s,\\
 Du&=-R^2a u/L^2,\qquad Dw=-R(u/L^2)_s .
 \end{aligned}                                                          \tag{8}
$$
These are the coefficients of $a'=R''$ in (3) and (6), as in the [finite radial stress proof](./R940-radial-metric-jets-alone-kill-the-stresses-including-coalescent-time-derivatives.md). The expressions will be linear in distribution entries and their angular derivatives, with smooth functions of the other entries as coefficients. Their $v$ derivatives have the form
$$
                          a'DG+G_0 ,
$$
where $DG,G_0$ are again of the same kind, without explicit $a'$. When paired with any fixed smooth test they are $C^{b_0+1}$ in $v$. This follows by (3),(6) and the product rule for a distribution paired with a varying test, with finitely many additional test derivatives. Therefore a vanishing identity for $G$ after projection against fixed tests gives the same identity for $DG$. Otherwise division on a nonempty interval would give $a'$ of class $C^{b_0+1}$ there. One can iterate this argument to **every** order, always differentiating the newest zero identity only once.

Apply it first to (7), with arbitrary tests in $s$. Holding $R$, $J=L^2+R^2a^2$ and $u/L$ fixed, the operation $D$ just differentiates in $a$ on the entries needed for $u$. Summing the resulting formal Taylor identities with parameter $\sigma$ gives
$$
            \left\langle u\sqrt{1-(2R^2a\sigma+R^2\sigma^2)/L^2},
                               1\right\rangle_t=0 .
$$
Only finite coefficients are needed. The substituted scalar series is independent of both $s,t$, and is nonzero even if $a=0$. Thus, as distributions in $s$ at each $v$,
$$
                \langle u,(L^{-2})^j\rangle_t=0\quad(j\ge0).             \tag{9}
$$

On each good interval of (4), $t\mapsto L^{-2}$ is a diffeomorphism onto its range at fixed $s,v$, including nonzero derivatives at both endpoints. Hence $u=0$ there. Indeed localize by a compactly supported angular test inside the good interval. Push the resulting distribution forward by $(s,t)\mapsto(s,L^{-2})$. It has compact support and all polynomial moments in the second coordinate vanish, also against arbitrary angular tests by (9). Testing with exponentials follows by the convergent Taylor series in every finite derivative norm on this compact set. Fourier inversion, or the smooth Fourier series in a larger rectangle, gives zero. The change of variables has a smooth inverse near the support, extending a little past the time endpoints by the strict bounds. This proves the claim for distributions, without assuming a density in time.

There $w_s=-2Ra(M/L)w$ and $Dw=0$ locally by $u=0$. Apply the same repeated operation to this unprojected equation using arbitrary time and local angular tests. Every positive Taylor coefficient under $D$ of $RaM/L$ annihilates $w$. At a point with $J_s\ne0$ some coefficient is nonzero. In fact putting $x=a+\sigma$ gives $L_x=-R^2x/L$ and $M_x=R J_s/(2L^3)$ by (8). If $xM/L=c$ were constant in $x$, differentiating $M=cL/x$ and clearing denominators gives
$$
                       -cJ(J-R^2x^2)=R J_s x^2/2 .
$$
The constant term forces $c=0$, contradicting $J_s\ne0$. Consequently $w=0$ on open neighborhoods of the interior tests following (4). At fixed $v$ the scalar equation in $s$ with a smooth integrating factor extends this vanishing throughout each good interval, time neighborhood by time neighborhood. The tests cover all times. Both entries are zero there.

## No distribution can remain on the four exceptional lines

For each fixed $v$ we can use the same proof with smaller strip height whenever $|v|$ is smaller, since (7) already holds throughout. Thus $(u,w)$ is supported in
$$
                         \operatorname{dist}(s,\mathcal Z)\le B v^2       \tag{10}
$$
at each $v$, by taking the limit from larger heights. At zero its angular support consists of at most four points. We give the propagation argument to avoid any transverse smoothness assumption on distributions of high tangential order.

Write the diagonalized form of (6) as
$$
           \partial_v W_i+\partial_s(\lambda_i W_i)
                          =\sum_j B_{ij} W_j .
$$
The speeds at zero are uniformly separated from zero. The change of variables is pointwise invertible and preserves (10). Near each $s_0\in\mathcal Z$ the initial distributions are finite sums
$$
                  \sum_{k=0}^{m} \partial_s^k\delta_{s_0}\,A_{ik}(t).
$$
This elementary description follows by subtracting a cutoff Taylor polynomial in $s$ through the distribution order. The remainder pairs to zero by localizing to a shrinking interval around $s_0$, since all its needed derivatives with the cutoff tend uniformly to zero there. The coefficients are finite-order distributions in the time variable.

If some such sum is nonzero, take the highest nonzero $k=m$ over its two components. For $\epsilon>0$ use $\xi=(s-s_0)/\epsilon$, $z=v/\epsilon$, push the distributions forward in $s$, and multiply by $\epsilon^m$. On bounded $\xi$ intervals initial data converge to $\partial_\xi^m\delta_0\,A_{im}(t)$. Over $0\le z\le1$ the transport speeds converge to $\lambda_i(s_0,0,t)$ in every fixed $(\xi,t)$ derivative norm on bounded sets. The coupling is multiplied by $\epsilon$. By the same characteristic representation on tests as above, at $z=1$ the limit in each component is the distribution acting by
$$
              \Psi\longmapsto (-1)^m
                 \langle A_{im},\partial_\xi^m\Psi(\lambda_i(s_0,0,t),t)\rangle .
$$
Indeed the backward tests stay on bounded sets by the uniform speed bound, converge in all required tangential norms, and all terms with at least one coupling factor tend to zero. No other exceptional point enters those sets. By (10) this limit is supported at $\xi=0$, whereas the displayed graph is disjoint from zero. Taking a test equal near the graph to $(\xi-\lambda_i(s_0,0,t))^m$ times any time test proves $A_{im}=0$ for both components, a contradiction.

Thus the data at zero vanish and the terminal functional is zero by uniqueness. Hahn–Banach separation for the space of smooth functions now proves the density in (1).

## What this gives on actual collars

On $[h,2h]$ the control vanishes. For any smooth prescribed infinitesimal isometry on this collar, its two tangential components at $h$ determine it by (5), including the normal component from the algebraic row. The homogeneous evolution and the algebraic recovery are continuous from sufficiently high $(s,t)$ norms into each desired finite joint norm there, with the number of $v$ derivatives limited only by the chosen profile regularity. This follows from the transport estimates and (5), which costs one angular derivative for the normal component. Thus density controls full variations on this collar, with the exact entrance kept for all times.

For example fix a family of proper rigid motions $A_\delta(t)$ smooth in $(\delta,t)$ through the identity at $\delta=0$. For every sufficiently small positive $\delta$ we can change the movie on the closed sphere to keep the entire lower side fixed and realize $A_\delta(t)X$ exactly on the entire upper side beyond a smaller exit collar. Throughout $[-h,2h]$ the changed maps have one common metric up to a relative error $o(\delta)$ as $\delta\downarrow0$. The metric may depend on $\delta$ and equals the original one near both ends. The maps stay close to the original movie in spatial $C^2$, uniformly in time. One may keep the lower side up to the entrance, with a further collar whose width can depend on the chosen control. To retain the precise waist positions as well one would need additional interior control. The strict geometric and displacement inequalities persist by uniform closeness, including positivity of the final unmarked discrepancy by the triangle inequality.

Indeed first approximate $\partial_\delta A_\delta(t)X|_0$ on $[h,2h]$ in $C^2$ within $1/j$ by the response to a fixed control $p_j$. Integrate the nonlinear problem with $g+2\delta p_j\,dv^2$ from the entrance. For sufficiently small $\delta$ depending on $j$, the actual maps differ from the desired rigid images on the exit collar by at most $3\delta/j$ in $C^2$, by differentiability for this fixed control. Cut off that difference on a fixed interior subcollar to use the prescribed maps all the way beyond it. Only on this transition is there any metric error in $[-h,2h]$, bounded by $C_1\delta/j$ in the relative norm with $C_1$ independent of $j$. Also require the total $C^2$ change and the metric change in $C^0$ below $1/j$. Choose thresholds decreasing strictly to zero and use the $j$th control between successive thresholds. This proves the assertion without bounding the cost of a sequence of controls. It does not justify iteration of this construction for a fixed positive change. In particular the exterior disks and control at fixed size remain open.
