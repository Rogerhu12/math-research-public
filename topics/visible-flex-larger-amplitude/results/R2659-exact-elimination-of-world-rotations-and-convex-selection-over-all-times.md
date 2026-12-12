# R2659. Exact elimination of all infinitesimal world rotations and convex selection over the entire material time interval

Let $P$ be the original $g_0$-orthonormalized two-frame of R2651, and $F$ the physical native position. For an actual Cartesian displacement $u$ write the rows of $d(F+u)-P$ in the same $g_0$-orthonormal frame as $e_1,e_2$. Write $a,b$ for the orthonormal rows of $P$, $n=a\times b$, and $H_{ij}=e_i\cdot P_j$. The following rotation vector eliminates the three free components exactly:
$$
 \omega=(e_2\cdot n)a-(e_1\cdot n)b+
          \tfrac12(e_1\cdot b-e_2\cdot a)n.
$$
Indeed the normal components of $e_1,e_2$ are those of $\omega\times a,\omega\times b$, and their tangential skew part is the displayed coefficient along $n$. The remaining two rows are exactly $(\mathrm{sym}\,H)P$. Every other vector leaves the same tangential symmetric projection, whose operator norm is at most that of its originating residual, so $\min_{\tilde\omega}\|e-\tilde\omega\times P\|_{\rm op}=\|\mathrm{sym}\,H\|_{\rm op}$.

If $\|\omega\|\le m$ and $\|\mathrm{sym}\,H\|\le e$, the actual full spectral Gram error satisfies
$$
 \|d(F+u)d(F+u)^T-I\|\le m^2+2\sqrt{1+m^2}\,e+e^2
$$
in these material coordinates. The rank-two linear terms from $\omega\times P$ cancel identically; $|(I+\omega\times)v|^2=|v|^2+|\omega\times v|^2$. Thus $m=10^{-6}$ and $e\le4.49\,10^{-12}$ suffice for $10^{-11}$. Both inequalities are convex in the actual displacement coefficients when $P$ is fixed. These constants are sufficient budgets, not measured prices.

**Time continuation from genuine positions.** Set $B_t=P_t-dF_t$ as an intrinsic world-valued one-form. For two adjacent actual controls $(u_i,\omega_i)$ on the same physical sphere let $s\in[0,1]$ be the affine time parameter and use the bar for their same-weight interpolation. The interpolated actual field $F_t+\bar u$ has frame residual $d\bar u-B_t-\bar\omega\times P_t$ equal to
$$
 (1-s)E_0+sE_1+\bar B-B_t+
 \bar\omega\times(\bar P-P_t)+s(1-s)(\omega_1-\omega_0)\times(P_1-P_0),
 \qquad E_i=du_i-B_i-\omega_i\times P_i.
$$
This is an identity in the same material coordinates at every point. The rotation bound stays at most $m$. The three last terms can be priced using the original frames and the actual endpoint controls, without estimating $u_t'$. More generally, if controls with uniform margins exist independently for every clock in a fixed physical $C^2$ space, continuity of $P,B$ on the compact interval supplies a finite time subdivision on which the increase is arbitrarily small (bound by the oscillation of $B$ plus $m$ times the oscillation of $P$). Set $u_0=\omega_0=0$ at the actual initial position. The resulting physical $C^2$ position is continuous in that norm. Embedding, reach and displacements remain obligations for the positioned family.

**Original R2151 test.** On the same two full native position dictionaries and two-chart held grid as R2655, minimize the largest eigenvalue magnitude of $\mathrm{sym}\,H$ plus a quadratic physical derivative penalty. On every sweep take active eigendirections on a $5\times4$ partition of the training grid, solve the finite dual simplex problem, and use its resulting genuine world-position coefficients. The two penalty values are .2 and .015 in the program's ppb units. Independently recompute the exact quadratic Gram, both chart maxima, the actual skew-vector magnitude and the resulting bound on the held points after iterations 1,3,6,8. The table excludes the zero update from both trial columns. It reports finite sampling of the actual nonlinear Gram in ppb.

| Original clock | Native whole sphere | Best nonzero low-space trial | Best nonzero intermediate-space trial |
|---:|---:|---:|---:|
| 0.015225380246798 | 2.574425 | 7.588542 | 5.785318 |
| 0.5 | 0.842889 | 2.602955 | 2.873640 |
| 0.972 | 0.841801 | 3.536255 | 1.884629 |
| 0.9857955337261094 | 0.890041 | 2.560745 | 1.461735 |

All four clocks favor retaining the original among these candidates. The positive finite-dimensional prices do not exclude other free physical directions, contact sets, or the different fixed B sphere.

Reproduce at commit `17369429d33a82b4495b1663f2264191c8608704`, public [run 48967351993](https://github.com/Rogerhu12/math-research-public/actions/runs/48967351993). Complete JSON SHA-256 by case 0–3:

- `02eda62ac6894257e1f9a5ddce7557580431eea4007c88a392396fc82b380dc7`
- `645e7350e3ed33c66be7ce345570d6fa66bedbb091c87c4264724bf961d0b2a9`
- `34a551cea1775cfff6773511dbac31be8b2ed0ae694ad52cb01fd67976096459`
- `af133b3dbc87d730e3e283da076bebd0db84a830dfdef93c6676efffa87ae01c`
