# R429. A finite flat outer collar on the visible exact polar disk

**Proved, intermediate.** There is a single embedded $C^2$ polar disk with rotational metric, a nonumbilic regular pole, a nonaxisymmetric image, a complete flat annulus extending to material radius $.83$, a whole-image quarter-turn support gap $>.315$, and the ordered two-sided surface-normal ball inequality of radius $.16$ for all its point pairs. The full flat annulus begins at $.60+\epsilon$ for a fixed sufficiently small positive $\epsilon$. The data here are a new continuation of the [regular polar disk](../notes/2026-12-06-e68bc6c3-amplitude-regular-pole.md) cut at $.60$. They replace its original outer negative-curvature region. The construction is piecewise analytic, and the gluing is $C^2$. A complementary polar cap carrying a stationary open patch and appropriate closed-surface curvature changes is still needed.

## Switching to exact zero curvature

Use $g=E(r)\,dr^2+r^2d\theta^2$, and the true height $z=h+f\cos2\theta$ up to $r_0=.60$. Write $a=h'$, $b=f'$, and $E_0=E(r_0)$, $e_0=E'(r_0)$. All quantities are taken at the same bracketed initial root as the [annulus certificate](../notes/2026-12-06-e68bc6c3-amplitude-exact-annulus.md). At $r_0$, with $R=r_0/E_0$, $A=Ra$, $W=Rb-4f$,
$$
 D_\theta=z_{\theta\theta}+(r/E)z_r=A+W\cos 2\theta>.00612662,\quad N_z>0 .
$$
The original curvature at this rim is positive: $W<0$, $A>|W|$, and the radial field in the integer certificate has positive $K$ there (equivalently check $K(r_0)$ directly). The projected rim supports satisfy $h_y-h_x>.18023397$.

For $r=r_0+\epsilon\xi$, $0\le\xi\le1$, choose
$$
 E=E_0+\epsilon e_0(\xi-\xi^2/2),
$$
and extend it as the constant $E_c=E_0+\epsilon e_0/2$ afterwards. This glues in $C^1$ and has nonnegative $K=E'/(2rE^2)$ in the transition. The full, unrestricted height Cauchy equation is
$$
 z_{rr}=\frac{E'}{2E}z_r+
 \frac{(z_{r\theta}-z_\theta/r)^2+
       (rE'/2E)(1-z_r^2/E-z_\theta^2/r^2)}
      {z_{\theta\theta}+(r/E)z_r}.
$$
For $U=(z_\theta,z_r)$ it is a first-order system $U_\xi=\epsilon F(\xi,\theta,U,U_\theta;\epsilon)$, with first component $\partial_\theta U_2$. Recover $z$ by radial integration. The data are analytic in angle. Its denominators have a strictly positive lower bound on the real initial circle and remain nonzero on sufficiently small uniform complex angle neighborhoods. On $|\xi|<2$ the coefficients $r,E,E'$ are uniformly bounded analytic functions for all sufficiently small $\epsilon$.

Here are details of existence through the whole transition notwithstanding its rapidly varying radial derivatives. Around a real angle subtract the analytic initial function $U_0(\theta)$. On fixed small complex polydisks in angle displacement $x$, the unknown difference $V$, and $P=\partial_xV$, the resulting right side is bounded and analytic for $|\xi|\le T$ with a fixed $1<T<2$. Its Taylor series is majorized componentwise by $(1-\xi/T)^{-1}\Phi(x,V,P)$ with a common positive-coefficient convergent geometric majorant, by Cauchy estimates with slightly smaller polydisks. Replacing each component of $V$ and $P$ by the same scalar argument preserves domination. The autonomous scalar majorant $w_\sigma=\Phi(x,w,w_x)$, $w(0)=0$, has a convergent solution near zero by the analytic Cauchy theorem; its recursive coefficients are nonnegative. Putting $\sigma=-\epsilon T\log(1-\xi/T)$ dominates the original recursion term by term. On $0\le\xi\le1$, $\sigma=O(\epsilon)$, so the solution and its angular derivatives on smaller disks converge uniformly to the initial data as $\epsilon\to0$. Finitely many initial angle charts and uniqueness give the global circle and both original reflection symmetries. The existence theorem used here is [S. von Kowalevsky, *Zur Theorie der partiellen Differentialgleichungen* (1875), Journal für die reine und angewandte Mathematik 80, pp. 1–32](https://www.degruyterbrill.com/document/doi/10.1515/9783112342428-001/html).

The horizontal metric $g-dz^2$ is positive and flat by the displayed Darboux equation. Its plane development matches the original in value and first derivatives across the seam. Indeed its metric and first derivatives match there, since $E,E'$ and all height two-jets match by the Cauchy data and equation. One may integrate a parallel coframe radially from the already developed rim; the zero curvature gives the angular compatibility and preserves its full Euclidean monodromy. One obtains a $C^2$ immersion with no period or translation mismatch. At the exit $E'=0$ and the same argument glues to the ruled continuation below. The normals and the angular and mixed orthonormal curvature entries $C,M$ converge uniformly with angular derivatives to their original rim values as $\epsilon\to0$: these involve only $U,U_\theta,E$, not $E'$. Throughout the layer the remaining entry is $(K+M^2)/C$, with $C>0$ and $K=(1-\xi)K(r_0)+O(\epsilon)$. Thus in the limit the curvature matrix varies between the positive-semidefinite zero-curvature choice and the original positive-definite rim matrix; their difference is a nonnegative multiple of the first diagonal unit. The whole transition has $k_*/N_z<6.25$ for small $\epsilon$ by the [disk section estimates](../notes/2026-12-06-e68bc6c3-amplitude-disk-normal-balls.md). Its projected parallels retain strict convexity and the positive horizontal Jacobian by continuity of $N_z$, $C$ and the turning formula below.

## Explicit extension on the flat metric

First compute the limit $\epsilon=0$ of the exit data. This limit need only be $C^1$: the true glued disk always uses fixed positive $\epsilon$. The flat cone has unfolded polar coordinates $\rho=\sqrt{E_0}\,r$, $\phi=\theta/\sqrt{E_0}$. At the rim, a ray making angle $\beta$ to the outward material radial vector is the null direction of the rank-one second form precisely when $\tan\beta=-M/C$. If $c=\cos2\theta$, $s=\sin2\theta$, $D=A+Wc$, $B=2r_0(b-f/r_0)/\sqrt{E_0}$, then
$$
 \cos\beta=D/(D^2+B^2s^2)^{1/2},\quad
 \sin\beta=Bs/(D^2+B^2s^2)^{1/2},\quad
 \psi'=\frac1{\sqrt{E_0}}+\frac{2B(Ac+W)}{D^2+B^2s^2},
$$
where $\psi=\phi+\beta$ and prime here means $\partial_\theta$. Use the rays $\rho_0 e(\phi)+\ell e(\psi)$, with $e(\eta)=(\cos\eta,\sin\eta)$. Their positive area factor is $J=J_0+\ell\psi'$, $J_0=r_0\cos\beta$. To reach $r_1=.83$ the ray length is
$$
 \ell_1=-\rho_0\cos\beta+
   \sqrt{\rho_0^2\cos^2\beta+E_0(r_1^2-r_0^2)} .
$$
The [integer certificate](../notes/2026-12-06-e68bc6c3-amplitude-flat-shoulder.mjs) checks all angles and $0\le\ell\le\ell_1$: $\cos\beta>.649$, $\ell_1<.439$, $J>.0818$, $J/J_0>.1875$. For intermediate lengths linearity of $J$ suffices. Each ray has increasing radius. Each constant-radius parallel has strictly increasing endpoint angle as a function of the original angle by this Jacobian, and degree one by periodicity. This gives one-to-one material coordinates up to the entire final rim.

For clarity about the spatial construction, let $\Gamma(\theta)$ be the spatial starting curve and $T$ the spatial unit tangent to the null direction; let $V$ be its orthogonal tangent unit vector in positive orientation, so the final surface is $\Gamma+\ell T$. The Gauss formula gives $T'=\psi' V$ since $\mathrm{II}(\Gamma',T)=0$ and the intrinsic connection is the unfolded plane connection. Consequently the three coefficients of the ruled metric are exactly those of the plane rays (use $\langle\Gamma',V\rangle=J_0$). Throughout a ray the surface normal is the fixed starting $N$. The only nonzero principal curvature evolves by $k(\ell)=k(0)J_0/J$, obtained by differentiating this same normal with respect to the ray label. Initially $k(0)=C/\cos^2\beta>0$. All these formulas apply to the actual positive-$\epsilon$ data with $r_0$ replaced by $r_0+\epsilon$ and $E_0$ by $E_c$. At that exact seam its rank-one second form matches because $K=0$ on both sides. The exit data converge with all needed angular derivatives to the listed limit, so all strict margins persist.

The supremum of $k(0)/N_z$ is below $2.710$ and that of $k(\ell)/N_z$ below $4.537$ in the limit. To see that these are bounds on a graph, the original vertical radial slope $u=(a+b c)/\sqrt{E_0}$ exceeds $.57$ and the vertical angular slope $v=-2fs/r_0$ has $|v|<.32$. Let $\delta$ be a ray's change in material polar angle $\phi$. Then $\cos\delta=(\rho_0+\ell\cos\beta)/\rho \ge .60/.83$. The new vertical coordinate of the unit radial vector is $u_1=u\cos\delta+v\sin\delta>0$. For the positively oriented unit angular tangent $t$ of a new parallel, the horizontal turning determinant is
$$
 (t\times\partial_{\rm arc}t)_z=N_z/(r\sqrt{E_0})+\mathrm{II}(t,t)u_1>0 .
$$
The tangent turning number of the projected parallels is one by continuation. A closed plane immersion of positive curvature and turning number one is strictly convex: its tangent turns once monotonically, so every direction has one supporting maximum and one minimum. Positive projection Jacobian then makes these convex regions strictly nested (their support derivatives are strictly positive at each supporting angle). Together with the old disk and transition this gives a single graph over the outer convex domain. The same proof applies to the true exit by strictness. As the full disk has $k_*/N_z<6.25$, its radius $.16$ ordered normal-ball inequality follows by the vertical-section proof of [the disk certificate](../notes/2026-12-06-e68bc6c3-amplitude-disk-normal-balls.md).

On the two symmetry axes the material rays are radial and $\ell=\sqrt{E_0}(r_1-r_0)$. By symmetry, convexity and outward nesting their endpoints give the actual horizontal supports along those axes. Their horizontal gains therefore differ by
$$
 \sqrt{E_0}(r_1-r_0)
 \left[\sqrt{1-(a-b)^2/E_0}-\sqrt{1-(a+b)^2/E_0}\right]
 >.13527330 .
$$
The total limit gap exceeds $.31550727$. By positive-$\epsilon$ continuity the entire glued disk has gap $>.315$ for a fixed sufficiently small $\epsilon$. This exact developable shoulder has nonradial rulings. No stationary open grip or closed completion is inferred from it.

## Source identity

The small integer program is `notes/2026-12-06-e68bc6c3-amplitude-flat-shoulder.mjs`, Git blob `ad6a62c733c2ef9888a113c27fb8c7a7bd75be9c`. It imports the R424 integer Taylor kernel, Git blob `632ac4030ed6600fdee62ded283645cfce44d82d`. Execute the program with Node; the fixed period bracket and all 4096 closed angular boxes are explicit in that source. The successful native run verifies the strict integer assertions stated above. The sufficiently small positive transition width is selected analytically after these fixed limiting margins; it is one fixed width for the entire disk. No finite-frequency equation is substituted for the unrestricted Darboux equation in the transition, and no reproduced interval arrays are retained.

