# R938. Nonplanar meridians with a finite signed slope allowance

Keep §1–5 of R938 and the R924 target. Work first on the compact upper-angle sector $|\cos\phi|\le .06,\ \sin\phi>0$, where the full replacement is available. Use $\theta$ for tangent angle in the vertical plane of the actual chord, $T=h\cos\theta+e_z\sin\theta$ for its oriented unit direction, $j=e_z\times h$, $n=T_\theta$, and $H$ for the physical length scaling. The two real saturation endpoints, their hard continuations, and all other components of the shell have the same marks as in the main paper. The five input inequalities over the complete $(m,k)$ rectangle hold by [run 46321189233](https://github.com/Rogerhu12/math-research-public/actions/runs/46321189233). This note uses them without another numerical test.

## 1. An explicit sufficient condition for both normal balls on a complete space meridian

Let $\rho(\theta)>0$ be the normalized *planar* radius density, with $H\rho\ge R=121/1000$. Let $t(\theta)$ be the dimensionless slope along $j$. The spatial velocity before arclength normalization is $H\rho(T+t j)$. Suppose
$$
             \|t\|_\infty+\|t_\theta\|_\infty\le1/80 .
$$
Every ordered pair of points on this single complete meridian then satisfies both surface normal-ball inequalities for $\tau=.12$, for every normal perpendicular to its actual spatial tangent.

Indeed let $p$ be the physical plane component of the chord from any chosen source to any chosen target, and $\ell$ its intervening plane arclength. The angle width $\Omega=\beta-\alpha$ is smaller than $\arctan 2+\arctan 5$. Thus $\cos\Omega> -9/\sqrt{130}>-4/5$ and $\cos^2(\Omega/2)>1/10$. The component of $p$ in the direction of the plane tangent bisector gives $|p|\ge\ell\cos(\Omega/2)$, in either order. For clarity the usual plane ball bound follows directly from $H\rho\,d\theta=R\,d\theta+d\mu$ with $d\mu\ge0$. In the forward orientation at tangent angle zero, write $p=p_c+p_\mu$ where $p_c=R(\sin d,1-\cos d)$, $d$ is the angle difference. Then
$$
 |p|^2-2R\,n(0)\cdot p
   = |p_\mu|^2+2R\int_0^d\sin(d-v)\,d\mu(v)\ge0 .
$$
The inward normal projection is nonnegative since $d<\pi$. Reflecting the oriented coordinates supplies the same bound from the other end. Therefore the source plane normal component satisfies $2R|n_0\cdot p|\le |p|^2$.

The other unit direction perpendicular to the actual spatial source tangent is $(j-t_0T_0)/\sqrt{1+t_0^2}$. Before dividing by this factor its chord component is
$$
         \int [\,t-t_0+t_0(1-\cos(\theta-\theta_0))\,]\,d\ell ,
$$
with signed orientation from the source. At plane arclength distance $u$ the angle difference is at most $u/R$, while $1-\cos x\le |x|$. Its absolute value after integrating is at most $(\|t_\theta\|_\infty+\|t\|_\infty)\ell^2/(2R)$. Pythagoras in the two perpendicular directions bounds the entire normal projection by
$$
 \|\Pi^\perp_{\rm source}(Y_1-Y_0)\|
 \le {|p|^2\over2R}\sqrt{1+(10/80)^2}
 < {|Y_1-Y_0|^2\over 2\tau}
$$
for distinct points. The last comparison is $65/64<(121/120)^2$. This considers both source orders. It applies to the whole angle interval, not just to adjacent samples. It also bounds the meridian curvature by the diagonal limit. The other principal curvature and pairs on distinct meridians require separate tests.

## 2. Solving four physical moments with one positive linear correction

Start with any bounded $C^3$ seed $f(\theta,\phi)$ compactly supported in the interior of the sector and away from both ends. Write
$$
 C=r+w(\rho_0-r),\quad B=(1-w)e^{\eta\cdot e+f},\quad
 \bar\rho=C+B,\qquad e=(1,\cos\theta,\sin\theta).
$$
The three original moments of $\bar\rho$ are $(L_0,1,m)$. They can be attained for every such finite $f$: multiplication of the positive weight by $e^f$ preserves its support, and the coercivity and strict Hessian proof of R938 §3 works on the same interior moment cone. The multiplier is locally smooth in the physical data. Thus $\bar\rho>r=R/H$, everywhere on the sector. In particular a purely in-plane density change of arbitrary finite size preserves the plane meridian ball result.

Construct a genuine signed transverse profile as follows. Put
$$
 u={2(\theta-\alpha)/(\beta-\alpha)-1\over 4/5},
 \quad b=(1-u^2)_+^4,\quad
 c={\int_\alpha^\beta \bar\rho\,b u\over\int_\alpha^\beta\bar\rho\,b},
 \qquad \psi=b(u-c)/50 .
$$
Then $|c|<1$, $\int\bar\rho\psi=0$, and $\psi$ is both nonzero and zero on open end intervals. Since $\beta-\alpha>1$ (already $\beta>\pi/3$), $|u_\theta|<5/2$. Thus $\|\psi\|_\infty+\|\psi_\theta\|_\infty \le [2+(5/2)(16+1)]/50<1$. Let $a(\phi)$ be a smooth real compactly supported angular window, $|a|\le1$, positive at some interior angle. Set $t=\epsilon a\psi$ with $\epsilon\ne0$. This is a slope per unit projected physical arclength. The actual transverse displacement will be its integral against the corrected density.

Define
$$
 e_\epsilon=(\sqrt{1+t^2},\cos\theta,\sin\theta,\psi)^{\mathsf T},
 \quad G_\epsilon=\int B e_\epsilon e_\epsilon^{\mathsf T},\quad
 \Delta_\epsilon=\int\bar\rho(\sqrt{1+t^2}-1),\quad
 h_\epsilon=G_\epsilon^{-1}(\Delta_\epsilon,0,0,0)^{\mathsf T}.
$$
Over each fixed meridian $G_\epsilon$ is positive definite. On an open subset of the unsuppressed density where $\psi=0$, linear dependence would force all three coefficients of $1,\cos,\sin$ to vanish. On another open subset $B>0$ and $\psi\ne0$, forcing the fourth coefficient to vanish. These subsets exist because $2\epsilon_\theta\le2\times10^{-5}$, whereas the $\psi=0$ end intervals each have length $(\beta-\alpha)/10$. The matrices depend continuously on $\phi$. Write $\lambda=\min_\phi\lambda_{\min}(G_0)>0$ on this compact angular sector. This minimum depends on the chosen finite $f$. It is defined before choosing any nonzero transverse amplitude.

Use the explicit density
$$
 \rho=\bar\rho-B\,e_\epsilon^{\mathsf T} h_\epsilon .
$$
A direct sufficient positivity test at any chosen amplitude is $\sup_{\phi,\theta}|e_\epsilon^{\mathsf T}h_\epsilon|<1$. An a priori interval of real amplitudes for which it always holds is
$$
                    0<|\epsilon|\le\min(1/80,\sqrt{\lambda/100}) .
$$
Indeed $\|e_0\|\le2,\ \|e_\epsilon\|\le5/2,\ 
\|e_\epsilon-e_0\|\le\epsilon^2/2$ and $\int B\le\int\bar\rho=L_0<5$. Consequently $\|G_\epsilon-G_0\|<12\epsilon^2$, $\|G_\epsilon^{-1}\|\le 2/\lambda$, and $0\le\Delta_\epsilon\le5\epsilon^2/2$. Thus $\sup|e_\epsilon^{\mathsf T}h_\epsilon|\le(25/2)\epsilon^2/\lambda\le1/8$. It follows that $\rho\ge C+7B/8>r$, including the windows on which the original endpoint reserve supplies the strict inequality.

The four equations are exact linear identities once $G_\epsilon$ is assembled:
$$
             \int\rho e_\epsilon=(L_0,1,m,0)^{\mathsf T}.
$$
The actual curve is $P_0+H\int_{\alpha}^{\theta}\rho(T+t j)$, registered at $s=s_0+H\int_{\alpha}^{\theta}\rho\sqrt{1+t^2}$. Its length is the original length, the two displacement components in the original plane are unchanged, and its transverse displacement at the outer end is $H\epsilon a\int\rho\psi=0$. Inverting the strictly increasing arclength gives the original $E=1$ at every point. Near both ends $t=0,\ B=0,\ \rho=\rho_0$; the entire two physical endpoint germs agree. At an angle where $\epsilon a\ne0$, the curve contains open portions of the original non-straight plane curve near an end and has a nonzero transverse derivative elsewhere. It therefore is genuinely nonplanar. Section 1 supplies all same-meridian normal balls at the actual prescribed radius. At $\epsilon=0$ the horizontal graph is embedded; on compact support sufficiently small $|\epsilon|>0$ also preserves its positive horizontal projection Jacobian and the boundary degree. This last embedding assertion allows a further shrink of the amplitude. The two prescribed inequalities on $\epsilon$ alone certify positivity, exact matching, and the same-meridian balls.

The metric and stationary shell in this construction are the R924 and R910 inputs respectively. The other two marked shoulders and their allowed controls are retained. None of the four moment identities enforces the transverse or circumferential metric equations. The whole-assembly finite test and the proof of all mixed-angle and cross-piece contacts remain distinct tasks.

## 3. A smooth finite-amplitude input for the entire registered shell

The complete-shell source uses four in-plane density coefficients and four transverse coefficients. The latter vary the signed angular amplitude through independent cubic angular factors on the same compact sector. To retain a genuinely finite nonzero transverse slope uniformly in the nonlinear solve, the source writes $\sigma=50\psi$ in the fourth moment row. This scales a zero moment and leaves its equation unchanged. With $e_0=(1,\cos\theta,\sin\theta,\sigma)$ put
$$
 \lambda_*=[\operatorname{tr}(G_0^{-1})]^{-1},\qquad
 \epsilon(a)=a\left(1+\frac{a^2}{10\lambda_*}\right)^{-1/2},
 \qquad t=\epsilon(a)\psi .
$$
Here $G_0$ is formed with the scaled row, and $\lambda_*\le\lambda_{\min}(G_0)$. The raw signed amplitude $a$ is a compactly supported linear combination, bounded by $1/80$ everywhere by its coefficient box. Consequently $|\epsilon(a)|\le1/80,\ \epsilon(a)^2\le10\lambda_*$ at every material angle, with a strictly nonzero value wherever $a\ne0$. This normalization is smooth even at $a=0$. For the scaled row $|\sigma|\le2,\ |\psi|\le1/25$. Both four-vectors have norm at most $5/2$ and $\|e_\epsilon-e_0\|\le\epsilon^2/1250$. Thus
$$
 \|G_\epsilon-G_0\|\le\epsilon^2/50\le\lambda_*/5,\qquad
 \Delta_\epsilon\le\epsilon^2/250,\qquad
 \sup | e_\epsilon^{\mathsf T}h_\epsilon|\le
 \tfrac52\,\frac5{4\lambda_*}\,\frac{\epsilon^2}{250}\le\tfrac18 .
$$
All continuum conclusions about the four moments, end germs, meridian speed and complete same-meridian normal balls therefore apply for the entire chosen coefficient box. The general horizontal embedding and different-angle balls still require separate control. At fixed $\phi$, differentiating the common integrals includes $c$, $\lambda_*$, and the correction vector $h_\epsilon$. In particular
$$
 d\lambda_*=\lambda_*^2\,\operatorname{tr}(G_0^{-1}\,dG_0\,G_0^{-1}),\quad
 dh_\epsilon=G_\epsilon^{-1}\bigl((d\Delta_\epsilon,0,0,0)^{\mathsf T}-(dG_\epsilon)h_\epsilon\bigr).
$$
The consumer evaluates the actual perturbed fixed-material $Y,Y_s$ in both signed directions around its nonzero starting coordinates, and compares them with these differentiated moments and the derivative of the arclength inverse. It embeds the resulting positions and all eight columns in a single twice-clamped tensor-spline approximation on the first R931 connector. The numerical closed-shell step uses the original two other shoulders, all old amplitude and insertion coordinates, and the same frozen R924 metric. The analytical meridian conclusions apply to the smooth integral family. Whether the finite spline and its accepted coordinates meet the full numerical shell criteria is an independent measurement.
