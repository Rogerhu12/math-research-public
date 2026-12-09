# Continuing the true negative-curvature annulus toward the soft cap

Keep the actual corrected boundary circle and the radial warped metric $ds^2+C(s)^2d\phi^2$ where $C=C_0(1-k_gs-K_0s^2/2)$, $K_0<0$. On any proposed signed segment with $C>0$, write $\tau=C'/C$, $K=-C''/C$, $\lambda=\sqrt{-K}$, so $\lambda'=-\tau\lambda/2$. In the oriented orthonormal frame put $p=(b+\lambda)/c$ and $m=(b-\lambda)/c$, with $a,b,c$ the true meridional, mixed and angular entries of the second form. The circle has $c<0$, hence $p<m$. The spatial initial data are the complete analytic circle of [the corrected world](R940-the-actual-seventy-fifth-cap-and-its-complete-negative-shoulder-survive-replacing-their-frozen-circle-jet.md).

For $D_p=\partial_s-(m/C)\partial_\phi$ and $D_m=\partial_s-(p/C)\partial_\phi$, the actual Codazzi equations give
$$
D_p p=A=-\tau[m(3/4+p^2)+p/4],\quad D_m m=B=-\tau[p(3/4+m^2)+m/4].
$$
Set $w=p-m$, $Y=w\partial_\phi p$, $Z=w\partial_\phi m$. Because $(A-B)/w=\tau(1/2-pm)$, differentiating and multiplying by $w$ cancels both products of first angular derivatives. Exactly,
$$
D_pY=\tau[(1/4-3pm)Y-(3/4+p^2)Z],\qquad
D_mZ=\tau[-(3/4+m^2)Y+(1/4-3pm)Z].
$$
For $|p|,|m|\le M$ it follows by the characteristic maximum principle that
$$
\max(\|Y\|_\infty,\|Z\|_\infty)\le \max(\|Y(0)\|_\infty,\|Z(0)\|_\infty)
\exp\left[(1+4M^2)\int|\tau|\,|ds|\right].
$$
Thus a uniform positive lower bound on $m-p$ also gives a uniform bound on both first derivatives throughout the slab. For smooth initial data the higher differentiated systems have linear highest-derivative transport with bounded coefficients, and a lower-order source controlled inductively. Periodic smooth local existence and continuation can consequently be bootstrapped on any compact signed slab on which the following strict amplitude and gap checks hold. Frame/position recovery propagates the true Gauss–Codazzi relations and exact periodicity from the original full boundary data. In particular each resulting open band is a single genuine position with this specified metric. Embeddedness and nonlocal tube bounds require separate tests.

For a signed depth $s\in I$ from zero, with $|s|\le d$, first find $M$ satisfying $M>M_0+d\sup_I|\tau| M(3/2+M^2)$. Characteristics have $|d\phi/ds|\le M/\min C$. To bound both invariants on one target angular interval, expand its initial interval by $dM/\min C$, converting from $\phi$ to the native angle using the proved positive lower bound for $\phi'$. Every backward ancestor of every point of the associated shrinking cone lies inside the same cone. Begin with $P,U=[-M,M]$. If $P_0,U_0$ enclose the complete initial feet, intersect $P$ with $P_0+I A(P,U,I)$ and $U$ with $U_0+I B(P,U,I)$, using the same old box for both updates. Each iterate encloses both invariants throughout that cone, without claiming independent pointwise choices give a solution. Disjoint final bounds $\sup P<\inf U$ verify the genuine whole-slab gap. The signed trace has the exact formula
$$
\operatorname{tr}S=2\lambda\frac{1+pm}{p-m}.
$$
The quotient decreases in $p$ and increases in $m$, so its extremal values over a separated rectangle are obtained at two opposite vertices. Together with $\det S=K<0$ this encloses the entire true focal price on the actual surface.

The initialization uses the integer Laurent polynomials $n=(F_s\times F_u)\cdot F_{uu}$ and $m_0=(F_s\times F_u)\cdot F_{su}$ of the previous rim. If $g=|F_u|^2$, $f=F_s\cdot F_u$, and $\delta=|F_s\times F_u|^2$, the signed old orthonormal entries are $c_o=n/(g\sqrt\delta)$ and $b_o=m_0/\delta-fc_o/\sqrt\delta$. The already directed differences of the true new entries from these old entries supply the initial $p,m$ intervals. Dyadic box refinement of the characteristic fields is a new predicate on that physical seam. It does not project the positive-curvature cap as a forward Cauchy problem.


## Directed result on the complete actual circle

The twelve signed slab tests used 8,192 angular cells each, with dyadic denominator $2^{39}$. The negative and positive characteristic problems share the same original periodic world, normal and two-jet. The smooth exact warped-metric immersion exists for every $-1/16\le s\le1/4$, including every angular label. In particular its complete true second form satisfies
$$
  1.01\,\|S\|_{\rm op}\ \le\
  \begin{cases}
    421132576953/2^{39}<0.766036,&-1/32\le s\le0,\\
    507670155549/2^{39}<0.923447,&0\le s\le1/8 .
  \end{cases}
$$
There are zero unresolved signed separations on both closed domains. At $[0,1/8]$ the invariant gap is at least $183532256314/2^{39}$. At $[-1/32,0]$ it is at least $221350600840/2^{39}$. The larger tested intervals $[0,1/4]$ and $[-1/16,0]$ still have positive gap, but their curvature upper estimates are respectively $1.607903$ and $1.155356$ after multiplication by $1.01$. Neither larger estimate gives a lower bound for the actual curvature.

The complete positive $1/64$ and negative $1/64$ intervals have focal price below $0.763103$ and $0.763479$. These widths fit the open plateau of the frozen comparison field. They provide true data for the transition into the actual complete cap on each side. A focal estimate here controls the local normal differential. The nonlocal ball inequalities, transition and remaining positive-curvature cap are separate physical conditions. Native 48376289128, job 148561787603, artifact 16322940992 (1,230 B, SHA-256 8d582ee7a8e3efd3d3771a9eb4a7634b1c8ce05bdb6e47989868a139e5d86a83) ran source 3400b65d with input 8ab98f69.
