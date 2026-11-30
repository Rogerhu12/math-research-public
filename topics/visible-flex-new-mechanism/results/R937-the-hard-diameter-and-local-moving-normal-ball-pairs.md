# R937. The hard diameter, two-point curvature tests, and physical corrections with independent first and second jets

For the R937 shell retain the original two folded wings and their true height $47/40$. At phase zero the material points $\rho=4/5,\phi=\pi/2$ on the upper wing and $\rho=4/5,\phi=3\pi/2$ on the lower reflected wing have world coordinates
$$
 (0,4/5,47/40),\qquad(0,-4/5,-47/40).
$$
The ambient fold is identically the identity on the entire open strip $|x|<.31$. These points are actual limits of the folded disk coordinate at its shared outer rim. All the spatial correction fields used in this note vanish with both jets on the open hard collars. Hence every such candidate satisfies
$$
 D^2\ \ge\ \frac{3233}{400},\qquad (.03D)^2\ \ge\ r_h^2:=\frac{29097}{4000000}.
$$

At any regular point let $U=X_t\times X_\phi$. For a nonzero tangent direction $(a,b)$ put $P=aX_t+bX_\phi$, $Z=a^2X_{tt}+2abX_{t\phi}+b^2X_{\phi\phi}$. Either strict inequality
$$
 r_h^2(U\cdot Z)^2>|U|^2|P|^4,\qquad
 4r_h^2(U\cdot d)^2>|U|^2|d|^4,\quad d=Y-X\ne0,
$$
excludes the required reach for the actual closed candidate. The first follows by applying the two tangent ball inequalities to nearby points on a regular parameter line and passing to the limit. In the second the sign of $U\cdot d$ specifies the violating normal ball at $X$. Two points on the moving surface and their normal at the source undergo one common ambient rotation as images at all times. The material labels used to pick that geometric pair at a different time can change. One directed failure suffices for this candidate. Samples without a failure do not certify the untested pairs.

There is a distinct local sufficient test covering all coincident and nearby material pairs without dividing by their separation. Let $X$ be a regular $C^2$ chart on a convex rectangle $C$ of material coordinates, let $P_0$ be an invertible constant $2\times2$ matrix and let $B:\mathbb R^2\to\mathbb R^3$ be a fixed contraction. Suppose that throughout $C$
$$
 \operatorname{sym}(B^T DX\,P_0)\succeq \sigma I,\quad \sigma>0,
 \qquad
 \left\|\Big[n(p)\cdot D^2X(q)(P_0 e_i,P_0 e_j)\Big]_{ij}\right\|_{\rm op}\le L
 \quad(p,q\in C).
$$
For the difference $v=P_0^{-1}(q-p)$, integrating the projected first derivative along the segment gives $(Bv)\cdot (X(q)-X(p))\ge\sigma |v|^2$, hence $|X(q)-X(p)|\ge\sigma|v|$. Integrating the second derivative against the *fixed source normal* $n(p)$ gives $2|n(p)\cdot(X(q)-X(p))|\le L|v|^2$, since $n(p)\cdot DX(p)=0$. Thus $rL\le\sigma^2$ proves both signs and both orders for every pair in this rectangle. A global conclusion requires a cover of all potentially close pairs, with cross-chart and complementary regions treated separately. At a single regular center choose $P_0$ to orthonormalize its metric and $B=DX\,P_0$ there. The limiting inequalities are exactly the usual principal curvature bound. This makes the local sufficient condition sharp in the limit of small rectangles at a point of strict curvature margin.

For an actual fit one can independently change the measured two-jet near selected interior labels. Set $u=(t-t_0)/h_t,\ v=\mathrm{wrap}(\phi-\phi_0)/h_\phi$, where $0<h_\phi<\pi$ and the closed radial support stays inside the free annulus. Let $\psi=(1-u^2)_+^3(1-v^2)_+^3$. This defines a periodic $C^{2,1}$ compactly supported function; the cut of the angular lift is outside the support. Multiply $\psi$ by $1,u,v,u^2/2,uv,v^2/2$ and give each of these six functions an independent Cartesian vector coefficient. At the center their 2-jet evaluation map is invertible. The first three fix any specified value and first derivatives, and the last three supply arbitrary symmetric second derivatives at the same point; the known second derivatives contributed by the first three are subtracted first. In particular a change using only the last three leaves the actual position, both tangents, Gram matrix and unit normal exactly fixed there for any finite coefficient. The three normal components can then produce an arbitrary finite change in its second fundamental form. For a finite set of distinct centers one can choose disjoint supports. The same construction also permits overlapping supports, in which case the complete assembled operator and the changed physical surface must be evaluated.

The accompanying finite descent uses overlaps, material-registered Gram rows on two physical grids, two-sided curvature and ordered contacts, and an independent signed two-sided derivative comparison. Each trial reevaluates the true finite principal directions and nearest partners on a denser grid. Its acceptance criteria are finite. Fixed $g$ convergence, global embeddedness and whole rolling radius each retain their respective continuous tests.
