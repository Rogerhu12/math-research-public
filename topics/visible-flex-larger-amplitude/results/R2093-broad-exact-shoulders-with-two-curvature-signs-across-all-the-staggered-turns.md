# R2093 Broad exact shoulders with two curvature signs across all the staggered turns

Keep the R2089 thick exchange and both witnesses. One common metric can include **over 43 units of nonzero Gaussian-curvature area** on the belt and eight actual arms. Each arm has a rectangle of length 1.835 and full width 2.94 with both curvature signs. Extend on narrow strips through the middle and late bends, sign cuts and polar crossings. These are spatial $C^2$ motions. The remainder of the eight sectors still needs a common metric.

## The two equations through the end of a bend

Use the untapered R2089 choice with the common signed curvature on each interval of the form
$$
                   k(s)=f(s)L_0(s),
$$
where f is a fixed polynomial positive inside and zero at the ends and $L_0$ is a polynomial uniformly separated from zero, either sign. The metric below is the same for all phases but $L_0$ depends on phase. A single sufficiently close polynomial approximation is fixed first, so there is a positive lower bound even over data approximating a zero bend. Write y for transverse distance. Leave a small cylindrical strip $|y|\le d_0$ unchanged and start one side at $y=d_0$. Put $\tau=\epsilon(y-d_0)$ with $\epsilon>0$ small. Take an analytic function b of $\tau$ with zero two-jet at zero and use
$$
 G=1-f^4 b,\qquad g=G^2 ds^2+dy^2.
$$
Specify the entries of the second form in these coordinates by
$$
                  G f L,\qquad \epsilon f^2 M,\qquad \epsilon^2 f^3 N,
           \qquad N=(M^2+G b'')/L .
$$
Here the form is the derivative of the chosen unit normal paired with the tangent vectors. Gauss holds with $K=\epsilon^2 f^4 b''/G$. The Codazzi equations, in terms of entries $(G l,m,n)$, are $l_y=(m/G)_s+G_y n$ and $m_y=n_s-G_y m/G$. It therefore suffices to solve
$$
\begin{aligned}
 L_\tau &= f(M/G)_s+2 f'M/G+\epsilon^2 G_\tau f^2 N,\\
 M_\tau &= f N_s+3f'N-G_\tau M/G,\qquad
 (L,M)|_{\tau=0}=(L_0,0).
\end{aligned}                                                     \tag{1}
$$
No division by f is needed in (1). In particular zeros right at a turn endpoint cause no degeneracy. Both equations are regular analytic first order systems in Cauchy form. The Cauchy–Kowalevski theorem applies on an entire smaller complex neighborhood of the compact real s interval with a uniform positive time radius, extending slightly beyond the ends. Indeed the input polynomials have bounded degree and range over compact coefficient sets with $|L_0|$ uniformly positive on the interval. Treat those coefficients, the small parameter and the parameters of b as analytic variables constant under the derivatives. Finite covering and uniqueness then give a common time interval and continuous dependence even if the original coefficients vary only continuously in phase.

Any preassigned finite physical y width now fits by making $\epsilon$ small. Throughout it the forms converge to the original extruded ones, with $G\to1$ in $C^1$. Integrate the Gauss–Weingarten equations with the actual frames at $d_0$ to get the isometric patch. The data there agree since $b,b',b''$ vanish. The convergence of positions and first two derivatives is uniform by the frame equations. Reflect for the other side with the corresponding change in sign of the mixed entry.

At a cut in s the metric has Euclidean first jet, and all entries of the second form vanish independently of $L,M,N$. The frame is therefore constant along this edge, and positions are precisely the original transverse affine line. The two incoming patches have the same position and two-jet on the entire edge. This also works against an original planar region. Thus the separate solutions glue in spatial $C^2$ through the sign changes. They also attach to the prescribed planar belt panels and preserve the polar crossings.

## Returning to a flat metric

For any subdivision $0=\tau_0<\cdots<\tau_m$ corresponding to fixed physical distances times $\epsilon$, one may use on the i-th band
$$
            b(\tau)=c_i[(\tau-\tau_{i-1})(\tau_i-\tau)]^4
$$
with any fixed nonzero real $c_i$. Pass L and M continuously to the next band. The preceding analytic argument applies successively. In detail, the solutions evaluated at their right endpoints are analytic in the parameters and s in a possibly smaller neighborhood, equal to the initial data at $\epsilon=0$. Induct over the finite list and finally take a sufficiently small common $\epsilon$. At the joins b has zero two-jet, so the metric, connection and second form agree. Beyond the final band one may continue with $b=0$ on additional finite width. The extrinsic data there can differ from a cylinder. The returning condition here is intrinsic.

The zeros of $b''$ are null. Its signs both occur, and the integral of $KG$ in y is zero by the return of $b'$. Without the flat exit one can use $b=\pm\tau^4$ for a prescribed strict sign in one band.

## The outgoing edge actually changes shape

For a single such band $d_0\le y\le d_0+w_0$ write $r=y-d_0$, $b=\epsilon^8 h(r)$ and $E=F_y(s,d_0)$. If $N_0$ is the initial normal, the frame equation in y gives
$$
 F_y=E-\epsilon^8 f^3 h'(r)N_0/L_0+o(\epsilon^8)
$$
uniformly. Indeed $b''=\epsilon^6 h''$, and (1) in physical r gives $M=O(\epsilon^7)$ by integration with bounded analytic s derivatives on smaller neighborhoods. Integrate $M_r=\epsilon(fN_s+3f'N-G_\tau M/G)$ using uniform bounds on $M_s$, $L_s$ and Gronwall.

Since $h(0)=h(w_0)=0$, the transverse chord length is
$$
 w_0-\frac{\epsilon^{16} f(s)^6}{2L_0(s)^2}
                      \int_0^{w_0} h'(r)^2\,dr+o(\epsilon^{16}).
$$
Use $E\cdot F_y=1-|F_y-E|^2/2$ and the vanishing mean of the first-order correction. This gives different chord lengths at the two ends of the motion inside every early pulse, taking s in an interval where the limiting circular profile is active on one side and straight on the other. It also shows why the exit cannot simply be identified with the original extruded line even though its intrinsic data are flat.

## Fitting the broad strips

Use the centre coordinates of R2085. For the first long-arm interval $0\le s\le a_*$ the centre height increases from C by at most $(a_*-p)\sin\beta$. A lower bound for the allowed transverse half-width before the R2089 clip is
$$
    B-\max(q/h,\cot j)(a_*-p)\sin\beta .
$$
Indeed the y panel decreases with slope $-q/h$, any circular continuation has nondecreasing slope and the last line has slope $-\cot j$. For the short arm up to the same s, the centre height is between $C_s$ and $C_s+ha_*$ since the reversal has not yet started and any first positive bend contributes a single centre. Hence a lower bound for its width is
$$
    \min\{ B+2qw,\ A-\ell(C_s+ha_*-C)_+ \}.
$$
The bounds exceed 1.47 by the accompanying enclosures. The long strip is unchanged under the R2089 clip since $1.47<1.48$. For the short strip at the endpoint the centre stays below W, the x ceiling on $C\le z\le W$ is above three before trimming, and the clip costs less than one. At $z\le C$ the changed part can occur only just below C, again with x ceiling above three before trimming. The lower rotated clip does not affect this strip since $C_s>-C+.084h$ and coordinates on the transverse strip have magnitude below 1.48 in the clipping argument. All strict margins persist on the support of a sufficiently short inclination cutoff.

These centre bounds give true extrusions on adding the meridian normal. The two horizontal normal directions are distinct. The upper and lower strips on one axis have separated centre profiles with the belt panel in between. Thus there is no overlap by uniqueness of the foot. The strict margins allow continuation a little beyond each broad rectangle, in particular across the first cut into the middle interval, before restricting to narrow width less than $c/3$ through the polar crossings. At the earlier edge there are genuine affine belt panels. No flat approach beyond the retained polar strips is asserted. R1977 still matters in choosing the rest of the metric.

Choose for example $d_0=.001$. With one returning band per side over the full early rectangle, its curved part over the eight arms has area tending to
$$
                         16(1.47-.001)1.835>43
$$
as $\epsilon\downarrow0$. One may place the end of the band slightly beyond 1.47 to allow extra room. The strict area bound and both signs persist. As R2089 approximations improve, take each new shoulder so close in $C^2$ that the local distances in the R1929 gluing still satisfy the same Hessian bounds up to $o(1)$. Fix one sufficiently close construction. Its metric stays fixed throughout the motion, all inequalities retain strict margins, and the image test still works on the unchanged central strips.
