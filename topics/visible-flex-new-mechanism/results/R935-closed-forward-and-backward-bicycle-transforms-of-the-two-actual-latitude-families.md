# A pair of inverse closed bicycle transforms on each spatial latitude

The two original materials and all four completed bearing paths are those in [the independent-bearing run](R935-actual-independent-bearing-fields-on-the-twofold-and-sixfold-middle-materials.md). The applicable classical facts are the bicycle differential equation and its spherical monodromy, including the smooth small-length attracting and repelling branches. See G. Bor, M. Levi, R. Perline and S. Tabachnikov, *Tire tracks and integrable curve evolution*, [§§2–3 and Appendix B](https://arxiv.org/abs/1705.06314), [published paper](https://doi.org/10.1093/imrn/rny087). We use a forward and a backward branch together to vary a closed sphere away from its poles.

## A closed, invertible transform on a family of true rings

Let $X(z,p)$ be the actual position at one physical time, with closed material angle $p$ of period $2\pi$. On a closed meridian band in $-1<z<1$, assume $|X_p|=\rho(z)>0$ and write $T=X_p/\rho$. Other smooth parameters, including the physical time, may be included. For a positive scalar $\lambda$ constant along each ring solve
$$
u_p=-\frac{T-(u\cdot T)u}{\lambda},\qquad
Y=X+2\lambda\rho u .
$$
Then $|u|=1$ is invariant and $Y_p/\rho=2(u\cdot T)u-T=:T^+$ has unit length. A periodic $u$ gives an actual closed curve $Y(p)$ at the original material label. Differentiate $Y$ itself to obtain both meridian derivatives and its mixed derivative.

Write $K$ for a positive ringwise upper bound on $|T_p|$. For $c\in(0,1)$ the moving spherical cap $-u\cdot T\ge c$ is forward invariant when $\lambda K<\sqrt{1-c^2}$. Indeed on its boundary
$$
(-u\cdot T)_p\ \ge\ (1-c^2)/\lambda-K\sqrt{1-c^2}>0.
$$
The spherical derivative of the vector field on tangent vectors is $(u\cdot T)I/\lambda$. Consequently every orbit variation originating in the cap contracts in norm through one full turn by at most $\exp(-2\pi c/\lambda)$. The cap is closed and geodesically convex. Its return map has exactly one fixed point in that cap. The invariant cap reproduces after a full turn, so this fixed point yields a true periodic orbit. The matrix $I-D\mathcal P$ on the tangent plane is invertible. The implicit function theorem applies to the fixed point in local spherical coordinates, giving the smooth parameter dependence inherited from $T$ and $\lambda$. For the backward orbit use positive traversal parameter $-p$ with the cap $u\cdot T^+\ge c_2$ and the identical estimate.

For these parents $T$ is an actual finite Fourier field of maximal frequency $K_0$. Write $T=\sum_k T_k e^{ikp}$ and set
$$
K=\sum_{0<|k|\le K_0}\sqrt{k^2|T_k|^2+(.03/(2K_0))^2},\qquad \lambda_0=.075/K .
$$
This smooth majorant bounds $|T_p|$. The closing of the curve gives $T_0=0$ and $|T|=1$ gives $K\ge1$. Take $\sqrt{1-c^2}=2\lambda_0 K=.15$. On the attracting first orbit $|u_p|\le2K$. The matrix $2uu^\top-I$ is an orthogonal half turn whose derivative has norm $2|u_p|$. Thus $|(T^+)_p|\le5K$. Choose $\lambda_1=\lambda_0(1+d\chi)$ with $0\le\chi\le1$ and $-.7\le d\le.9$. Then $5K\lambda_1\le.7125<\sqrt{1-(1/2)^2}$. The backward branch for $T^+$ exists in its cap with $c_2=1/2$.

At $\lambda_1=\lambda_0$ its connector is exactly $-u$. Substitution gives the differential equation and $(-u)\cdot T^+=-u\cdot T\ge c>1/2$ gives the required branch, proving this identity for the entire closed orbit. The second transformed curve is therefore exactly $X$ there. Choose $\chi=[1-v^2]_+^3$ where $v$ is a linear meridian coordinate on an interior band and choose $\chi=0$ outside the band. Across its two edges $\chi,\chi_z,\chi_{zz}$ vanish. The paired transform joins the old body with both meridian derivatives, all angular derivatives involved in the two-jet, and the same positions; it equals the old body on two pole neighborhoods. One can replace $d$ by a time-dependent scalar in the displayed range. A choice $d(t)=O(t^2)$ preserves the old middle and its first time variation. At each actual parameter the ideal paired body has exactly the old $G$. Its $E$ and $F$ still depend on $u_z,\rho_z,\lambda_z$ and on the corresponding derivatives of the second connector.

## Finite spatial continuations

The source samples the actual parent Fourier positions and differentiates their angular Fourier polynomial. At each sample ring it sweeps midpoint directions around the forward and both backward circuits. For a fixed driving unit vector $a$ and interval $\Delta p/2$, the exact spherical flow of $u'=(a-(u\cdot a)u)/\lambda$ is
$$
\frac{(1-h^2)u+2h(1+h\,a\cdot u)a}{1+h^2+2h\,a\cdot u},\qquad h=\tanh(\Delta p/(4\lambda)).
$$
The two half steps share the midpoint driving direction. The run records the residual of returning to the same connector after a circuit, the same-length inverse position discrepancy, and the reference unit-speed discrepancy. Subtracting the same-length finite backward pass sets its baseline displacement exactly to zero. These diagnostics describe this numerical predictor. The contraction proof above is for the differential equation.

Each signed predictor is fitted to one periodic Cartesian position by taking real Fourier coefficients on each ring and fitting the meridian polynomials with the two-jet window. A separate position field projects out, on each sampled ring, the least-squares translation, infinitesimal rigid rotation and constant material-angle slip before the same fit. These two fields allow the solver to distinguish changes in actual ring shape from a full-ring shift. Their three world components remain independent. The finite fit generally changes $G$. Its evaluation differentiates the fitted position itself for every spatial two-jet, including the spherical connection terms. The independent run reads all three relative metric components again, including the actual angular defect. The full time polynomial has the same fixed middle and first velocity as the corresponding saved path, hence it retains the already established nonzero first variation of its image moment. The two joined legs use the same old material, the same conjugate marking and the same physical clock as their parent.

Both actual parents on each material are retained independently. Finite seeds and the joint old/new spatial search carry the full original coordinates and the second and third time coefficients. Endpoints use the actual transformed Cartesian positions on the entire sphere. Adding the compact Fourier polynomial row to the directed endpoint support gives an upper bound on its own moving initial diameter. Both registered material parities supply lower bounds on the same endpoint. Curvature and the two signed ordered tangent-ball conditions are then measured with one tenth of this diameter upper on the independent grid. An exact angular row of the ideal paired transform, a discrete closed connector, or a small least-squares error does not establish any of the remaining full-shell requirements.
