# R1714. Three exact nonhelical passages with an opening family of outgoing rulings

Keep the macroscopic polar disk and the three oblique cuts of [R1709](R1709-three-moving-arms-of-a-polar-disk-with-a-common-metric-and-a-full-signed-tube.md). On every cut one can continue the actual movie through a strip of both curvature signs with **no local Killing field on any open part of its interior**, and then into another flat metric region. At the outgoing edges the straight rulings now separate strictly as they run forward, at every phase. In particular even their spatial directions are not parallel on any open subarc. These passages leave the class excluded in [R1710](R1710-oblique-welds-cannot-change-the-screw-axis-of-a-moving-window.md).

The compact extended disk retains a common full metric, strong spatial $C^2$ continuity, initial diameter below $2.78$, full Euclidean material witness above $.645$, quotient Hausdorff change above $.145$, and an embedded signed normal product through $.28$. The moving directions on the exit admit a simultaneous local prescription theorem for arbitrary finite smooth observations **in both phase and edge position**. There are still boundary arcs to be joined.

## Actual input and common metric

Use the same incoming patch coordinates as [R1708](R1708-two-controllable-exit-functions-on-the-moving-polar-windows.md). In its developed material plane $s$ is outward across the cut, $u$ is arclength along it and $s=0$ is the cut. At each phase set
$$
 h=\cos(.5+pt),\qquad a=\sqrt{1-h^2},\qquad
 D=a\partial_s+h\partial_u,\qquad B=h\partial_s-a\partial_u .
$$
Here $0\le t\le .94$, $p$ is the fixed cone factor close to one, and both $h,a$ stay strictly positive. On the incoming circular cylinder $D$ is the unit ruling and $B$ the bending direction. Choose the normal giving second form $\kappa B^\flat\otimes B^\flat$ with $\kappa=3.45$. The three actual space frames are retained separately. The following construction is on one cut.

Use one fixed metric
$$
       ds^2+H(s,u)^2du^2,\qquad H=1+f,\qquad
       f=s^3(L-s)^3 P(s,u)\quad(0\le s\le L)                           \tag{1}
$$
and $f=0$ elsewhere, where $P$ is a real polynomial plus a multiple of $e^u$. The same $f$ is used at every phase. We will use $P=\epsilon e^u$ with $\epsilon>0$ small. Allow other small polynomials for the control assertion. Here $L$ and the working interval of $u$ are small **fixed positive** quantities, chosen before prescribing any finite control list.

## Existence on the full width with both seams

Write $l,m,n$ in the orthonormal frame $\partial_s,H^{-1}\partial_u$. Put $K=-H_{ss}/H$. At the inlet $(l,m,n)=\kappa(h^2,-ah,a^2)$. On the strip use
$$
   l=(m^2+K)/n,\qquad
   n_s=(m_u+H_s(l-n))/H,\qquad
   m_s=(l_u-2H_s m)/H.                                               \tag{2}
$$
This is Gauss and both Codazzi equations with free $u$ dependence. There is a uniform analytic solution on a rectangle containing the whole strip and a neighborhood of its two ends, using the interior analytic formula even in that neighborhood. Only the restriction to the strip will be retained.

For clarity, the width need not shrink with the polynomial degree. Subtract the constant initial pair $(m_0,n_0)$ and call the difference $Y$. The system is $Y_s=A(s,u,Y)Y_u+b(s,u,Y)$ with zero initial data. On a fixed complex polydisk about zero in $s,u,Y_1,Y_2$, all coefficients are uniformly holomorphic and bounded if $f$ and its derivatives through order three are small on a slightly larger bidisk. Indeed $n_0$ is bounded away from zero, and in $l_u$ one uses $(2m m_u+K_u-l n_u)/n$. This smallness can be imposed on any fixed finite list of the analytic directions above by reducing the coefficient ball. The estimates hold on complex neighborhoods of the compact phase interval, with $a$ on its positive branch.

Here are details of a uniform Cauchy majorant. By Cauchy estimates each coefficient series is dominated coefficientwise in absolute value by $M/(1-(s+u+Y_1+Y_2)/d)$ with fixed $M,d>0$. The scalar initial problem
$$
       v_s={M(1+2v_u)\over 1-(s+u+2v)/d},\qquad v(0,u)=0
$$
majorizes both series by the recursion in powers of $s$, with nonnegative coefficients. It is analytic near zero. Along characteristics $\xi=u+2v$ is constant and $dv/ds=M/(1-(s+\xi)/d)$, after which $u=\xi-2v$ is analytically inverted. This gives a fixed smaller rectangle for (2), with analytic parameter dependence for any of the finite perturbations. Choose $L$ and the edge width strictly inside it and inside the incoming circular patch. The same reasoning or continuity keeps $n$ positive. The material curvature and the second form are continuous through $s=0$ because $f$ vanishes there through second order.

Integrate the orthonormal frame and position with the incoming frame. The compatibility equations are precisely (2), so the initial curve and tangential derivatives persist along the whole cut. For instance integrate first in $s$ and use the zero curvature of the frame connection to propagate the $u$ equation from $s=0$; the position one-form is then closed. On the exit $H=1,H_s=H_u=K=0$, so $S$ has rank one and $n>0$. In these flat boundary coordinates put
$$
                q(u)=-m(L,u)/n(L,u).
$$
The outgoing null vector is $\partial_s+q\partial_u$. If $X(u)=F(L,u)$ and $Y_*(u)=F_s(L,u)+q(u)F_u(L,u)$, then $Y_*'=q' X'$ by the true boundary jets. Hence the formula
$$
           F(L+v,u+v q(u))= X(u)+v Y_*(u)                              \tag{3}
$$
has the flat metric, with derivatives $F_u=X'$ and $F_s=Y_*-qX'$ constant along each ray, wherever $1+vq'>0$. Its second form agrees at the join since the angular entry there comes from $X''$, and its kernel and rank fix the other two. All Christoffel symbols vanish there. Thus both welds are spatial $C^2$. Start on a slightly wider $u$ interval and shorten it for (3), so a whole fixed positive-width rectangle is retained for all phases. Boundedness of $q$ on the compact phase set permits this.

## The actual exit differential

Linearize at $f=0$ in an analytic direction $f$ of (1). Denote by $e_D,e_B,N$ the space frame of the unperturbed cylinder and write the physical first variation as $P_1 e_D+Q_1 e_B+W_1 N$. In the constant material frame $D,B$ the three linearized equations, including the shear, are
$$
 DP_1=h^2 f,\qquad DQ_1+BP_1=-2ah f,\qquad
 BQ_1-\kappa W_1=a^2 f.
$$
They use $(e_B)_B=\kappa N$ and $N_B=-\kappa e_B$. The variation has zero incoming data. Put $b=h/a$. On the returned flat side $P_1$ is constant along $D$, with trace
$$
       P_1(L,u)=\frac{h^2}{a} I_f(u,b),\qquad
       I_f(u,b)=\int_0^L f(s,u-b(L-s))\,ds .                          \tag{4}
$$
All statements about this trace can be made on a smaller fixed interval so the backwards characteristics stay in the working rectangle. There $B$ acts by $-a^{-1}\partial_u$ on any such transported scalar. The other two equations give
$$
       DQ_1={h^2\over a^2}\partial_u I_f,\qquad
       DW_1=-{h^2\over\kappa a^3}\partial_u^2 I_f
$$
at the exit. In the mixed $D,B$ entry the normal variation acting on the base mixed derivative contributes zero. Thus
$$
   \delta II(D,B)=\kappa DQ_1+BDW_1
        ={h^2\over\kappa a^4}
                        (\partial_u^3+\kappa^2 a^2\partial_u) I_f .
$$
The null direction changes from $D$ toward $B$ by $-\delta II(D,B)/\kappa$, and the slope of $D+\alpha B$ has derivative $-1/a^2$ at $\alpha=0$. Consequently
$$
       \delta q={h^2\over\kappa^2 a^6}
                  (\partial_u^3+\kappa^2 a^2\partial_u) I_f .           \tag{5}
$$
All these differentiations may be taken from the smooth flat side of (3).

For $f=\psi(s)e^u$ with $\psi=s^3(L-s)^3$, equation (5) gives
$$
               \partial_u\delta q={h^2(1+\kappa^2 a^2)\over\kappa^2 a^6}
          \int_0^L\psi(s)e^{u-b(L-s)}\,ds>0 .
$$
The lower bound is uniform on the compact phase interval. By analytic parameter dependence a single sufficiently small **positive** $\epsilon$ gives $q'>0$ on the entire retained edge for every phase of the actual nonlinear solution. Thus (3) has no forward material caustic even along indefinitely continued individual rays. The spatial direction $Y_*/\sqrt{1+q^2}$ changes at speed $q'/(1+q^2)$, so these are not parallel rulings. Only a common finite rectangle is used as part of the movie.

The strip is genuinely outside the registered screw class. For $P=\epsilon e^u$ its metric has both signs of $K$ since $\psi''$ takes both signs. Write $G_*=|\nabla K|^2$. At $s=0$ in the analytic continuation of the strip formula, $K=K_u=0$ and $K_s=-6L^3\epsilon e^u$, so
$$
       K_s(G_*)_u-K_u(G_*)_s=-2(6L^3\epsilon e^u)^3.
$$
The determinant is analytic and nonzero on a dense open subset. Any local Killing field annihilates both invariants there and must vanish identically on its domain.

## Control over phase and edge position together

On a smaller fixed compact rectangle in $(u,b)$ with nonempty interior, the range of (4) for $I_f$ contains every polynomial in $u,b$. For each $n$ use $f=\psi(s)A(s)u^n$ with $A$ of degree at most $n$. The moments against $(L-s)^j$, $0\le j\le n$, can be prescribed arbitrarily by positivity of the polynomial Gram matrix with weight $\psi$. Expansion gives all homogeneous terms $u^{n-j}b^j$ independently. Polynomials are dense in the smooth topology on a rectangle, for example by tensor product Bernstein approximation of a smooth function with convergence in each fixed finite derivative norm.

The operator in (5) on unrestricted smooth $I_f$ is onto smooth functions of both variables. Its scalar multiplier is bounded away from zero and one can solve the third-order equation in $u$ with zero initial data at a fixed $u$, smoothly in $b$. Thus the differential of the actual outgoing slope has **dense range in $C^\infty$ of the two variables**. Changing from $b$ to time does not affect this since the clock is a smooth diffeomorphism.

For any fixed finite independent continuous linear observations of $q$, choose polynomial directions giving an invertible matrix at zero. For sufficiently small positive $\epsilon$ the matrix remains invertible at the opening strip, so the ordinary inverse function theorem gives exact simultaneous prescription in a neighborhood of its observed values. The metric is designed once per solution. The strict opening, both curvature signs and one witness of independence of the two curvature invariants persist under sufficiently small corrections. The permitted size can depend on the list of observations. This makes no claim of a bounded inverse on the complete smooth space.

## A compact physical movie

Choose the continuation rectangle just obtained on each actual R1709 oblique segment. Shorten its lateral interval again and use a smooth outward boundary graph supported inside that interval, equal to $L+\ell$ on a smaller interval, where $\ell>0$ is within the common width of (3). The graph restricts the patch domain only. No cutoff is applied to the immersion at an interior lateral line. The interior and flat formulas are available on an open rectangle containing every retained point with $s>0$.

The strict-margin extension argument of R1708 applies directly here. First take the unmodified cylinder over the new pieces, with $L,\ell$ sufficiently small. Compactness and the original signed normal product through $.285$ allow the extension through $.281$ with initial diameter below $2.77$. Indeed any colliding signed pair along extensions shrinking to zero width would limit to a single original product point. Its cylindrical neighborhood or the original regular chart gives uniform local injectivity at this smaller radius, a contradiction. Now hold these widths fixed. The analytic solution of (2), its integrated frame and (3) converge in spatial $C^2$ uniformly over time to the cylinder as the perturbation coefficients tend to zero. Normal products converge in $C^1$, so the same argument on this fixed compact domain retains an embedded signed product through $.28$ and initial diameter below $2.78$ for all sufficiently small corrections. Apply the construction at all three arms. The old material witnesses still give displacement above $.645$ and terminal diameter above $3.07$. The two diameters alone give the stated quotient image separation. The old polar motion and the joined patches have the required strong spatial time continuity.

This pays the whole fixed metric on the extended disk. The signed product uses normals to the sheet, and neither the uncovered side arcs nor the return from the three opening regions have yet been filled on a closed surface.
