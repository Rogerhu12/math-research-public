# The nonlinear curvature evolution from the physical middle to both actual roots

Fix the R607 locked metric. At $t_m=5.45176731631273$ use the actual angular height and radial derivative as Cauchy data. The zero-Gauss curvature system in the normalized curvature angle $Y$ has a single real periodic evolution from this circle to **both true turning times**. It stays analytic on a positive common angular width and has continuously limiting curvature variables at both endpoints. The estimates below use the full nonlinear characteristics of this evolution. They require no a priori proximity to the R607 scalar away from its initial circle.

| Outward from the middle | $\max |s_\pm|$ | $\int u\max|s_\pm|^2$ | Jacobian and inverse Jacobian of either curvature characteristic | $\max|\partial_Ys_\pm|/\max|\partial_Ys_\pm(t_m)|$ |
|---|---:|---:|---:|---:|
| South | 5.769 | 1.044386 | 8.08 | 500 |
| North | 1.900 | .599284 | 3.32 | 31 |

The two derivatives in the last two columns concern the independent curvature angle. The physical projection of this parametric solution has $\theta_Y=\bar q\,d$. While $d>0$ and the third physical frame coordinate is positive it reconstructs a scalar graph in the original material coordinates. Both inequalities hold on an open neighborhood of the middle by its actual Cauchy data. Global graph positivity, matching the two outer receivers and the prescribed rotation of such a graph remain further conditions.

### A signed scalar comparison

Put $k=u'>0,\ c=m/q,\ d=1/q,\ s_\pm=c\pm\sqrt k\,d,\ P=s_+s_-$. At the middle set $Y_\theta=q_A/\bar q_A$ with $Y(0)=0$, and set $\bar q=\bar q_A$. Averages below are in the fixed periodic $Y$ coordinate. Reflection interchanges the two families with sign and fixes the angular origin. The two periodic equations and the scalar normalization are
$$
 \mathcal B_Y=u(P-\langle P\rangle),\quad \mathcal B(0)=0,\qquad
 (\log\bar q)'=u\langle P\rangle,\qquad A=u/2+k'/4k ,
$$
$$
 (\partial_t+(\mathcal B\mp\sqrt{k}/\bar q)\partial_Y)s_\pm
 =-u(1+P)s_\pm+A(s_\pm-s_\mp).
$$
They follow from the material conservation law for $q$ and the two exact zero-Gauss speed equations. They are closed even before defining an inverse physical angular projection. [Curvature equations and physical reconstruction](2026-12-10-e68bc6c3-R634-curvature-evolution-and-reconstruction-of-the-same-physical-scalar.md)

Let $M=\max_{Y,\pm}|s_\pm|$. At an extremizing value $r=s_i\ne0$ put $x=s_j/r$. Then $|x|\le1$, $P=M^2x$ and the reaction divided by $r$ is $-u(1+M^2x)+A(1-x)$. The *same* $x$ occurs in both contributions. Maximizing this affine function or its negative gives, in the outward time on the two legs, the following lower differential comparisons for $z=M^{-2}$:
$$
 \dot z\ \ge\
 \begin{cases}
 \min(-2uz-2u,\ (k'/k)z+2u), & S,\\
 \min(-(k'/k)z-2u,\ 2uz+2u), & N .
 \end{cases}
$$
The maximum along real characteristics gives these bounds at almost every time; a zero of both fields is the invariant zero solution. At launch $|c_A|=|E_A|/A_A\le .155168/.301061$ on material cell 2268, $d_A\le1.975133(1.000230)$ and the actual metric clock gives $k<.156$. Thus $M(t_m)<1.297$. The two local coefficients come from the original complete 4119-cell material table, member `full-material-coefficient-budgets.json.gz`, SHA256 `fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec`, run 48179768720, artifact 16225684784. [Original density bound and field transfer](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md)

The [directed scalar calculation](r508_physical_material_integral/r634_signed_curvature_envelope_from_the_physical_middle.mjs) uses the R549 interval clock, including amplitude uncertainty $1.337\,10^{-10}$, pulse uncertainty $6\,10^{-6}$, and the derivative on all active edges. It can also verify the local material coefficients when given the compressed member as its sole argument. The cover extends outside the two actual R607 uncertainty boxes by using endpoints 4.671418214811999 and 6.230920331111001; only its positive-$k$ part enters the evolution. On each of four substeps of length $h$ per accepted cell replace the two affine right sides by lower affine functions $a_i z+b_i$. For positive starting lower value $p$ compare with the solution of the autonomous minimum starting at exactly $p$. Until it reaches zero its value is bounded above by $T=p$ south or $T=(1+p)e^{2u_{\max}h}-1$ north. Hence its lower bound on this whole step is
$$
 L=p+h\min(0,\min_i[b_i+\min(a_i,0)T])>0 .
$$
At the end use $p+h\min_i[b_i+\min(a_iL,a_iT)]$. These are comparisons for an auxiliary scalar solution; the actual $M^{-2}$ need not satisfy the auxiliary upper bound. At a true root only the covered fraction is used, with the same whole-step $L$. The minimum certified $L$ or endpoint exceeds .03005472159 south and .27723736080 north. Summing $hu_{\max}/L$ gives the second column. The two accumulated outward positive mixing rates $\int 2(\operatorname{dir} A)_+$ are below .802462 and .411772. The favorable singularity at $k=0$ never needs an upper bound on $1/k$.

### Existence up to each end

On compact interior intervals the equation is a semilinear characteristic system with a Lipschitz transport speed. Its dependence on the unknown speeds occurs only through their primitive and the scalar $\bar q$; the spatial derivative of the transport speed is $\mathcal B_Y$. For local existence one iterates the characteristic equations and the scalar integral equation. On a bounded $C^1$ ball their uniform differences are contractive on a sufficiently short interval: the additional term is a speed difference times the bounded derivative of the previous iterate. Differentiating once bounds the iterated derivatives on the same short interval; iteration from the analytic data gives higher derivatives on smaller strips. Uniqueness follows from the same difference estimate. Throughout a real leg, $e^{-\int uM^2}\le\bar q/\bar q_A(t_m)\le e^{\int uM^2}$, and the two characteristic Jacobians and their reciprocals are bounded by $e^{2\int uM^2}$.

Writing $L_i=\partial_Y s_i$, the differentiated right side along its characteristic is
$$
 -[\mathcal B_Y+u(1+2P)]L_i-u s_i^2 L_j+A(L_i-L_j).
$$
Thus the outward real logarithmic growth of $\max|L_i|$ is at most $5uM^2+2(\operatorname{dir} A)_+$, with an extra $u$ south. The directed sums give the last column. These bounds yield continuation through every compact subinterval of the open leg.

For a common positive complex width take the pointwise upper envelope $\widehat M=L^{-1/2}$ on each certified time substep (here $L$ is the scalar lower bound on that step). Bootstrap the complex moduli by $\widehat M+1$. The real mean in $\mathcal B_Y$ is fixed by the real solution. The imaginary part of each speed is bounded by $2u(\widehat M+1)^2|\Im Y|$; the offset $\sqrt k/\bar q$ is real. Start with any sufficiently small analytic initial radius $r$ and decrease it by the factor $\exp[-\int2u(\widehat M+1)^2]$. Backward complex characteristics stay within the prior strip. Along these characteristics the complex derivative satisfies the same displayed equation. The mixing matrix with real coefficient has maximum-modulus growth $2(\operatorname{dir} A)_+$, including the favorable sign. All other coefficient norms are bounded by $u[1+5(\widehat M+1)^2]$. The resulting derivative upper bound $D$ on the bootstrap interval is finite and independent of the smaller initial radius. Choose $rD<1/2$ within the initial analytic chart. Vertical integration from the real line then gives $|s_i|\le M+1/2$, closing the estimate across every substep. On smaller strips the integral equations and Cauchy bounds give local continuation with time independent of the previous analytic history on each compact leg.

Finally $c=(s_++s_-)/2,\ d=(s_+-s_-)/(2\sqrt k)$ solve the regular identities
$$
 (\partial_t+\mathcal B\partial_Y)d=c_Y/\bar q-uP d,\qquad
 (\partial_t+\mathcal B\partial_Y)c=k d_Y/\bar q-u(1+P)c .
$$
The first identity bounds $d$ independently of $1/\sqrt k$, up to both roots. Cauchy estimates on a smaller positive strip now bound $d_Y,c_Y$; these equations bound the time derivatives there and give endpoint limits. The normalized mean obeys $\bar q\langle d\rangle=1$ by integrating the first identity and using the equations for $\mathcal B,\bar q$. Integrating $(\partial_t+\mathcal B\partial_Y)\theta=c$ with the original physical angle at launch yields $\theta_Y=\bar qd$ by uniqueness in the differentiated equation. Its degree is one on the full cylinder. This identity identifies the remaining physical nonfolding test on the actual nonlinear solution.