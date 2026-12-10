# R1543. A closed, quantitatively thick sign-changing tube with a separate longitudinal compatibility problem

**Status: proved for the two exact transverse Gram entries and the stated whole-body geometry.** The family contains initial centers of changing signed planar curvature, including both amplitudes $.14$ and $.24$. No metric or displacement constants are carried over from the old two-wave circle inputs.

## A unit-speed closed curve

Allow any initial $A\in[0,6/25]$ and put $F_{11}(x)=1+2\sum_{j=1}^{10}(1-j/11)\cos(jx)$. This nonnegative Fejér kernel has maximum 11. For $0\le b\le A$ take the unit-speed tangent and its centered primitive in the horizontal plane
$$
 \phi_b(s)=-\tfrac b2\sum_{j=1}^{10}(1-j/11)\sin(4js)/j,\qquad
 T_b(s)=i e^{is}e^{i\phi_b(s)},\qquad C_b'=T_b,\quad \int_0^{2\pi} C_b\,ds=0.
$$
Quarter-turn symmetry closes the primitive. Its signed curvature ranges from $1-10b$ to $1+b$ and changes sign at the start exactly when $A>.1$. In particular the initial ranges are $[-.40,1.14]$ for $A=.14$ and $[-1.40,1.24]$ for $A=.24$. On the complete range $|\kappa|\le1.4$. Orthogonality gives
$$
 S=\sum_{j=1}^{10}(1-j/11)^2/j^2=\frac{169028081}{153679680}<1.1,\qquad
 \operatorname{mean}(\phi_b^2)=b^2 S/8<.00792.
$$
The rational sum is obtained directly over the common denominator. Thus the RMS of $\phi_b$ is $<.089$. The shorter material arc has some length $0<L\le\pi$. If $L<5\pi/7$, its chord projected on its initial tangent is at least $\int_0^L\cos(1.4u)\,du>0$. For $5\pi/7\le L\le\pi$, comparison with the unit circle and Cauchy–Schwarz bound the chord error by
$$
 \int_{\rm arc}|e^{i\phi_b}-1|\,ds \le \sqrt{2\pi L}\sqrt{\operatorname{mean}(\phi_b^2)}
 \le \pi b\sqrt S/2<.396 .
$$
The unit-circle chord is at least $2\cos(\pi/7)>2-(22/49)^2=4318/2401$. Subtracting $.396+1.4$ from that rational gives $1451/600250>0$. This proves embedding and excludes a short doubly critical chord. The standard thickness formula, minimum of the focal radius and half a doubly critical chord length, gives center reach $>.7$ uniformly. See O. Gonzalez and J. H. Maddocks, *Global curvature, thickness, and the ideal shapes of knots*, PNAS 96 (1999), 4769–4773, §3, equation (9), p. 4771. [Authors’ paper](https://web.ma.utexas.edu/users/og/PUBLICATIONS/paper_GlobCurv.pdf)

Write $e^{i\phi_b(s)}=\sum_j f_j e^{4ijs}$. Oddness of $\phi_b$ makes $f_0$ real, and $f_0\ge1-\operatorname{mean}(\phi_b^2)/2>.99604$. By Parseval, $\sum_{j\ne0}|f_j|^2<.089^2$ from comparison with the constant 1. The centered primitive is
$$
 C_b(s)=\sum_j f_j e^{i(1+4j)s}/(1+4j).
$$
The sum of $(1+4j)^{-2}$ over all integers is $\pi^2/8$, by the odd square reciprocal sum. Cauchy–Schwarz bounds the nonzero-$j$ tail of $C_b$ by $.089\sqrt{\pi^2/8-1}<.089(.485)=.043165$. By reflection $C_A(0)$ is real and $T_A(0)=i$. Thus $b_0=C_A(0)>.952875$ and $|C_A|<1.043165$ everywhere.

## Finite terminal length, width and reach

After bringing $b$ smoothly from $A$ to zero, continue the unit circle by the convex support functions
$$
 h_\mu(\theta)=(1-\mu)+\mu\big[.72+\ell\,z(\theta)\big],\qquad
 z(\theta)=\sqrt{\sin^2\theta+.01^2\cos^2\theta},\qquad
 \ell=.28/\operatorname{mean}(z),\quad 0\le\mu\le1.
$$
These supports give Minkowski sums of a disk of radius $1-.28\mu$ and a centrally symmetric thin ellipse with semiaxes $\mu\ell$ and $.01\mu\ell$. Their perimeter is $2\pi\operatorname{mean}h_\mu=2\pi$. Since $2/\pi\le\operatorname{mean}z\le1.01(2/\pi)$, one has $.432<\ell<.440$. Parameterize each smooth strictly convex boundary by its arclength $s$, beginning at its rightmost point with tangent $i$. The curves depend smoothly on $\mu$ including its zero limit, from the positive-radius Gauss-angle parametrization. The disk offset has center-curve reach at least $.72$ throughout: every sufficiently near exterior or interior point has distance to the underlying closed convex ellipse (a point at $\mu=0$) strictly positive and its unique radial projection onto the offset realizes the distance. The terminal short halfwidth is $b_1=.72+.01\ell<.7244$ and the long halfwidth is $.72+\ell>1.152$.

Use a horizontal curve $C$ from these consecutive stages, its left unit normal $N$, and the fixed vertical unit vector $e_z$. With $\rho=.4$ set
$$
 X(s,v)=C(s)+\rho\{N(s)\cos(v+\alpha)+e_z\sin(v+\alpha)\}.
$$
At the beginning keep $C=C_A$ and rotate the section angle from zero to $\pi/2$ with positive initial physical angular speed. Keep $\alpha=\pi/2$ in the two subsequent center stages. Smoothly flatten the changing clocks at their joins. Both coordinate circles have fixed material periods $2\pi$. The movie consists of smooth embedded tori and is strongly continuous in spatial $C^2$. The tube surface has reach at least $\min(\rho,\operatorname{reach}(C)-\rho)$, as follows. Any point within that open distance of the tube surface has distance $d$ from $C$ strictly between zero and $\operatorname{reach}(C)$. Let $c$ be its unique closest center point. The normal ray from $c$ through the point meets the tube at distance $\rho$ and realizes the lower bound $|d-\rho|$ from the 1-Lipschitz distance function. If $d>\rho$, equality for another tube point forces its center foot also to be a nearest center foot of the original point, hence $c$, with equality in the straight-line triangle inequality. If $d<\rho$, compare the candidate tube point directly to $c$: its distance to $c$ is at least $\rho$ and at most $(\rho-d)+d=\rho$, again forcing equality on the same ray. At $d=\rho$ the point itself is the unique nearest tube point. Thus all times have whole reach $>.30$ (the center reaches $>.7$ and $\ge.72$ on its two stages respectively). The initial whole diameter is $D_0<2(1.043165)+.8=2.88633$. At the terminal time, the two outward long-axis tube points are separated by more than $2(1.152+.4)=3.104$. Consequently the terminal Hausdorff image quotient modulo $E(3)$ is $>(3.104-2.940)/2=.082$.

For the four material sites at $s=0,\pi$ and $v=0,\pi$, write $\sigma=\pm1$ and $j=\pm1$ for their station and section signs. Their initial positions are $\sigma(b_0-j\rho)e_x$ and their terminal positions are $\sigma b_1e_x+j\rho e_z$. The two quadruples are centered. Their mean squared residual after the best orthogonal motion and translation is $(b_0-b_1)^2+2\rho^2$: the centered cross covariance has its single nonzero singular value $b_0b_1$. The optimal all-motion supremum is at least this root mean square, hence the material displacement exceeds $.610>.2D_0$. At the initial physical phase, the four prescribed derivatives are $j\rho e_z$. All these comparisons concern the same closed movie.

## The full-metric condition still missing

The exact transverse entries are $g_{vv}=\rho^2,\ g_{sv}=0$. The longitudinal speed is $1-\rho\kappa(s)\cos(v+\alpha)$, so the uncorrected reference fails the fixed initial longitudinal row. For example, in the first phase at a zero of $F_{11}(4s)$ and $v=0$, the initial speed is $1-.4(1+A)$ and after section rotation it is $1$. The fixed geometry/marks narrow the search, and do not by themselves solve the one-ppm or refinement conditions. The native full-period compatibility experiment tests an actual correction field at this precise sign-changing initial metric and these four initial velocities.

## Original complete periodic compatibility budgets

The following original budgets used only $A=.14$. Native run 48453285285 used the literal [solver](../scripts/20261210-fejer-periodic/fejer_periodic.py), Git blob 5cd76d97f23a06e04a192440b7dc4044bdc4b410, 8894 bytes, SHA-256 d780b3508cf1b673621336587929d0f693ca386519a14f58d1786a8059039988. Python 3.12, NumPy 2.2.6 and SciPy 1.15.3 ran both modes, with no omitted budgets. Set `FEJER_MODE=marks` or `FEJER_MODE=spectrum` and set `GLOBAL_RETURN` to the desired JSON output path. The two actual partial-clone/main pulls read 58a2f18ad083ca31f73eb1c3b530617361152b76 at 02:02:37 and 02:02:39 UTC on 2026-12-10, respectively. All three governing READMEs were unchanged.

- The marked job 148834660198 enforced the actual four velocities with maximum discrepancy $1.12\times10^{-16}$. The three rational-field budgets $(K,N)=(4,6),(7,12),(10,18)$ had held-out full relative Gram first-variation peaks $.009752671,.007665375,.007940732$. The fitted fields include true infinite angular sequences, with a direct bound for the omitted *raw* angular residual beyond 1024 before dividing by the exact positive speed. Those tail bounds do not remove the observed low-mode residual. The complete return has 22445 bytes and SHA-256 bb43a17c8e162f46a0471c0dc6882d4e48a91cfc058c5443c05394475ca75782, artifact 16358655258.
- The periodic job 148834660658 covered all four longitudinal Floquet characters at each of $(N,S)=(10,4),(18,7),(28,10)$. Its true angular basis includes six geometric tails with poles $\pm.62,\pm.80i,\pm.95i$; the squared sequence weights use exact infinite geometric moment formulas evaluated numerically. Every nonzero longitudinal coefficient of the true Fejér curvature was included in the output rows. The finest four smallest residual norms were $.3037007,.2957507,.2753825,.2959186$; their represented infinite tails carried between $3.31\%$ and $4.59\%$ of the normalized input squared norm. The complete return has 6935 bytes and SHA-256 a6288b09651e312e387aa591125c297ef579356407a7c91fdd4907ada9e338d5, artifact 16357048477.

These two diagnostics leave open both the unrestricted periodic linearized kernel for this sign-changing initial tube and the desired finite full-metric continuation.

## Independent stronger physical word at $A=.24$

The stronger center has its own original [full-period solver](../scripts/20261210-fejer-periodic/fejer_periodic_024.py), blob 350227ab580312d37aa4e9782de33334ff270406, 8865 bytes, SHA-256 1ccda689cb279c008bc8c47fd79e2f80b7e528b3896ab7ce9a84a7b51a20c174. It uses the same Python/NumPy/SciPy versions and mode/output environment variables above, with its own signed curvature, global curvature bound $1.4$, and larger frozen resolutions. Native run 48456424296 read f4972e24b5f30494eb2da5e0c435881821c56de3 at 02:26:09 (spectrum) and 02:26:10 UTC (marks) on 2026-12-10. Both partial clones checked the three governing READMEs after pulling main.

- Job 148845544538 completed both $(N,S)=(28,10),(48,18)$ and all four Floquet sectors. The four finest full residual norms were $.2465562,.2351300,.2341920,.2354044$. The complete return has 4664 bytes and SHA-256 e95ac33208e6de5c33fd5768a5e05e231a4bf65ad0fa3588d04c2703fc70582a, artifact 16358981955.
- Job 148845544764 completed $(K,N)=(10,18),(24,28)$ on training grids $(65,183),(97,213)$ and independent grids $(149,683),(201,829)$. The full relative Gram first-variation peaks were $.008703625$ and $.008842308$; the fine-grid mixed and longitudinal peaks were $.002033447$ and $.008842303$. The four velocity constraints were satisfied to $3.9\times10^{-16}$. The fine represented nonpolynomial field had a bound below $4.82\times10^{-17}$ for the stated high angular tail contribution. The complete return has 51682 bytes and SHA-256 a3ce08b4b135dfa08d56c34094ecdb5dad39f96d79edeeab14adc41b2af5a0a5, artifact 16359930538.

Even after raising the longitudinal resolution beyond the highest physical curvature harmonic of the true $A=.24$ center, the tested marked variation misses the target. The two whole-body geometry estimates are independent of both finite search spaces. Neither search proves existence or absence of an unrestricted nonrigid periodic kernel.
