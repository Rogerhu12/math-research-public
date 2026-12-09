# Cartesian development at two higher resolutions of the same frozen material

The coefficient file recovered from run 48402228538 was `frozen-material-K-12-N-224.npz`, SHA-256 bdead93bee12fb41fe7c242c0fad9aaf98e5e865dbdd46b9a51dc6658ffeb490. The coefficient refinements retained the identical binary64 material parameter $\beta=0.09176558865438002$. Each started from the immediately preceding saved nonzero polynomial. The implementation integrates the reference height with the modified mass, recovers the mirror-axis horizontal position by radial quadrature from the actual pole, and keeps both mean terms in the angular integrations. For nonintegral total turning it separates the measured turning factor before interpolating the periodic part of the horizontal velocity. It differentiates the resulting angle and position in the radial variable to price the three Gram entries of the actual developed position. [Reconstruction formulas](../notes/2026-12-09-actual-cartesian-reconstruction-of-the-frozen-compact-darboux-field.md) · [Cartesian source](../scripts/r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns.py) · [Fixed-material driver](../scripts/r940_continue_only_the_actual_frozen_compact_Darboux_waist_to_16_and_20_angular_modes.py)

| Independent quantity | $K=16,N=256$ | $K=20,N=288$ |
|---|---:|---:|
| Developed radial by angular stations, with pole and waist | 793 × 408 | 889 × 504 |
| Largest relative Gram spectral error | $1.0118200\,10^{-9}$ | $2.1361831\,10^{-10}$ |
| Maximum full angular position return | $3.28\,10^{-14}$ | $3.96\,10^{-15}$ |
| Maximum full turning return, radians | $4.75\,10^{-14}$ | $9.07\,10^{-15}$ |
| Maximum normalized radial-jet return | $1.20\,10^{-11}$ | $8.49\,10^{-13}$ |
| Physical Gauss residual, absolute | $8.58\,10^{-7}$ | $1.16\,10^{-7}$ |
| Peak absolute sampled height-Hessian principal curvature | 3.181460 | 3.182227 |
| Conditional reflected paired-chord witness | .03085932 | .03085991 |

The PDE solver's normalized per-mode collocation peaks were $9.7316\,10^{-9}$ and $4.0532\,10^{-6}$. Each exceeded the original $3\,10^{-9}$ stopping criterion. Both final line searches returned no further accepted step. On the exact saved binary coefficients of $K=20$, re-evaluation with a 112-bit-mantissa Chebyshev recurrence and the same binary reference mass gave $5.3296\,10^{-6}$ at mode 20 and $y=0.9743346083$, where the contributing nonlinear term was about $1.8161\,10^9$. The high-mode normalization and cancellation have a large effect on that metric. The independently measured Gauss and Gram quantities in the table use the physical field. The full Fourier and spatial returns above were measured without projecting them to zero. These finite evaluations leave continuous errors, an exactly closed regular realization, the full tube and the macro threshold open.

Run 48410296771, job 148683711072, produced artifact 16338165932, 22,197,349 bytes, SHA-256 139e725bde4e0d090daa302d4e00b1e35cce590ec149734c8fe2a84bf7340df7. Its $K=16$ coefficient member SHA-256 is 9808e44fc26e4a1433f5f3e90f8cdffc582de10449f53b3216166e3f1b285532. Starting only from that member, run 48410831161, job 148685637037, produced artifact 16338970057, 30,172,485 bytes, SHA-256 552f71f9ea26afe40225b5ed8ce5a83ad0b7d73b4ad6965f0d2bf3bf1db93943. The $K=20$ coefficient member SHA-256 is dae7b2fcc62c2c57de093a348361f73a7ddd1df74c34716b9d7f6e1b1311d078. The $889\times504$ position/derivative member SHA-256 is d6d1b5a656141e3f568cdada5d3b1b9b8a94ddb713d0e4f8f42d604716f0e44f.


## Exact angular closure and the cylindrical two-jet on a different finite position

Use the same frozen $K=20$ height. At every $y$, take the first 60 even sine primitives of $\alpha_\theta-\langle\alpha_\theta\rangle$ on 256 equally spaced angular samples. Write their sum as $p$. Subtract $(1-y^2/d^2)_+^4[yp_y(0,\theta)+y^2p_{yy}(0,\theta)/2]$ for $d=.07$. The two waist derivatives follow by differentiating $J^{-1/2}$, where $J=1-7mV$, $J_y=-8mV_y$ and $J_{yy}=-9mV_{yy}$ at $y=0$. The horizontal position is the actual angular primitive of $i b\exp(i(\theta+p))$ plus the mirror-axis basepoint, with $b=\sqrt{r^2-z_\theta^2}$. Its angular velocity changes sign on each half turn, giving exact full angular closure. Its speed is $b$ everywhere, including the unit-speed waist. The implementation integrates the complex velocity directly by Gauss quadrature.

At the waist $b_y=b_{yy}=p_y=p_{yy}=0$. The physical mirror-axis radius has both first and second $y$ derivatives zero there. Thus both horizontal radial jets vanish along the entire rim. The vertical coordinate has $z=1/40$, $z_y=2m(0)$ and $z_{yy}=0$, giving a $C^2$ join to the vertically extruded waist curve. At the pole $y=(1-r^2)^{1/4}$ the angular correction is $O(r^2)$ and the axis is $r+O(r^3)$. The horizontal position is $re^{i\theta}+O(r^3)$, with the same angular order through two derivatives and the usual one-power reduction for each radial derivative. This follows from smoothness of all angular factors in $r^2$ there, and gives a $C^2$ Cartesian extension. The height is also regular since $r^{2k}\cos(2k\theta)=\operatorname{Re}(x+iy)^{2k}$. These are closure and regularity statements for the new position.

On 514 by 320 stations with angular Gauss order four, the new maximum relative Gram spectral error was $1.3988709\,10^{-7}$. On separate 863 by 508 stations with order eight, it was $1.3987411\,10^{-7}$. The dominant mixed entry occurred at $y=.0155902$. The measured spatial return was $1.45\,10^{-15}$ and sampled waist speed error $1.12\,10^{-16}$. The conditional reflected paired-chord measurement was 0.03085936. The earlier unprojected field retains its own measurements above. The finite prices leave the continuous spectral bound, global tube, macroscopic motion and fixed-metric refinement open.

Run 48411968688, job 148689735262, artifact 16337749873, 26,066,354 bytes, SHA-256 d8e6bb7b48888a7d7f53c85b8b7be41f8e5747e90e55edd841d271e69d933416. The finer position and derivative member SHA-256 is cac1f0a03babb1e8a5a5ed5e47d673f838a92833937618fe25681475951195de. [Closed-cap source](../scripts/r940_close_the_actual_developed_frozen_waist_by_a_half_turn_and_match_both_cartesian_radial_jets_to_its_cylinder.py)


## Three exact waist derivatives in the frozen radial basis

The material value remains $\beta=0.09176558865438002$. The independent run 48413763097, job 148696121759, used source 28ba07bd. Its metadata identify artifact 16339477989 (43,904,461 bytes, SHA-256 fdfe82ad3dccc85637159a4e550dd7feb083e7a6de29491b2b12c832d0893617). For every retained angular coefficient take a constant $a$ and a polynomial $P$ with $V(0)=a$ and $V''(y)=y^2P(y)$, $V'(0)=0$. The two definite integrations give $V'(0)=V''(0)=V'''(0)=0$ identically. The resulting half-turn construction joins its cylinder to second order without an angular waist correction.

At 20 angular orders and 288 radial unknowns per order the unadjusted Cartesian development has measured relative Gram peak $7.26534\,10^{-11}$ on 717 by 488 sites. The literally closed position has peaks $7.25986\,10^{-11}$ and $7.25975\,10^{-11}$ on respectively 409 by 320 and 717 by 488 sites. On the latter mesh the three component maxima in normalized radial, mixed and angular order are $7.25975\,10^{-11}$, $2.67288\,10^{-11}$ and $6.67\,10^{-16}$. The cylinder-side horizontal radial derivative vanishes in the formula. The pole first derivative is the horizontal identity in its Cartesian material chart. The actual defining coefficients have SHA-256 1cb33155ab26ba212962d67243f12a7fbfd2631b341a5873d6041eee474d561f and the finer reconstructed world has SHA-256 c00605a3b747957596477d20d65ded3b127093dfe288e871392b4743c896a4c1.

The analytic Jacobian agreed with an independent complex perturbation to relative $2.70\,10^{-15}$. The final raw scaled equation peaked at 0.240046 at collocation and 0.257257 on independent radii, with omitted scaled modes as large as $7.85\,10^{17}$. The independent full Gauss defect was $1.16446\,10^{-7}$, the minimum projected-area ratio squared exceeded 0.88864 and the sampled principal curvature reached 3.18238. The conditional material chord quantity was 0.0308591. These are separate tests of the same object. The original scaled threshold $3\,10^{-9}$ failed.

Lifting these coefficients to 24 angular orders and 320 radial unknowns preserved the waist jets. Five small accepted Newton increments reduced the working physical merit from $2.55482\,10^{-7}$ to $2.55259\,10^{-7}$. The held physical modal peak grew to $4.4314\,10^{-4}$; the independent full Gauss defect was $5.40827\,10^{-4}$. Literal Cartesian relative Gram peaked at $7.44241\,10^{-7}$ on 781 by 488 sites. This larger truncation does not refine the saved 20-order cap. The measured 20-order result is a finite-grid test of one frozen cap, and supplies neither a uniform error enclosure nor the problem's macroscopic motion.


## The physical cap after three compact Cartesian corrections

Run 48415122206, job 148700998835, restored the 20-order integrated coefficients and both actual spatial meshes by their original digests. Artifact 16338998089 (16,870,056 bytes, SHA-256 48336243ec7ad5e052829f6df3f0191d66fcb5bab7ed82c40ccbe8c805b2c277) contains the three accepted correction layers and independent physical tangents. The source at 949f7419 uses compact quintic radial splines and full radial, azimuthal and vertical Fourier vector fields. All fields vanish on the waist and pole collars, including their first two derivatives. The same frozen metric was used at every step. After selecting all three layers on three grids, a new 905 by 532 grid reduced the measured relative spectral defect from $7.20549\,10^{-11}$ to $3.96389\,10^{-11}$. The final three component maxima were $3.81389\,10^{-11}$, $2.80085\,10^{-11}$, $6.401\,10^{-12}$. The conditional chord quantity there was 0.03085950. The three changes act directly on the embedded position. The scalar Darboux residual reported above describes their uncorrected parent. Independently bounding the full material domain and the actual second derivatives remains a separate obligation.

## A curvature-form bound for a centered, literally closed spatial reconstruction

There is also an axis-free reconstruction of the horizontal position. On $0<y<1$ put $h=g-dz^2$, write $h_{\theta\theta}=b^2$, $h_{y\theta}=ab$, and $h_{yy}=a^2+c^2$ with $b,c>0$. For a unit horizontal tangent $T=e^{i\alpha}$ the sought horizontal derivatives are $bT$ and $(a+ic)T$. Define
$$
\Omega=(a_\theta-b_y)/c,\qquad \gamma=(a\Omega+c_\theta)/b .
$$
The two equalities of mixed derivatives for a flat $h$ are $\alpha_\theta=\Omega$, $\alpha_y=\gamma$. On any curved $h$ the curvature form satisfies $|\Omega_y-\gamma_\theta|=bc|K_h|$. Let $\nu^2=\det h/\det g$ and $S$ be the formal height shape tensor with $\det S=\det(\nabla_g^2z)/(\nu^2\det g)$. The graph of $z$ over $(M,h)$ in the Riemannian product gives $K_g=\nu^2 K_h+\det S$ even when the desired Euclidean development does not exist. Thus
$$
bc|K_h|={\sqrt{\det g}\over\nu}|\det S-K_g|
 ={m\over 2D^{3/2}}\left|\sum_{k=0}^{2K}s^kR_k\cos(2k\theta)\right|.
$$
Here $s=1-y^4$, $\nu^2=y^6D/(y^6+m^2s)$, $\sqrt{\det g}=2\sqrt{y^6+m^2s}$, and $R_k$ have the scaling in the exact Gauss equation conversion in 89c7e1a. In particular the final formula has no inverse power of $y$ at the waist.

Choose $\alpha=\theta+\pi/2+p$, where $p$ is a smooth sine series in $2\theta$, for example the finite series of the preceding literal construction. Define
$$
Z(y,\theta)=\int_0^\theta bT\,dt-\tfrac12\int_0^\pi bT\,dt .
$$
This new position obeys $Z(\theta+\pi)=-Z(\theta)$ and dispenses with the horizontal axis integral. With $d=\alpha_\theta-\Omega$ and $W=Z_y-(a+ic)T$ one has
$$
\partial_\theta W=(c-ia)dT+i bT(\alpha_y-\gamma),\qquad
\partial_\theta(\alpha_y-\gamma)=\Omega_y-\gamma_\theta+d_y .
$$
The second expression has a primitive vanishing at each multiple of $\pi/2$ by mirror parity, so the supremum of that primitive is at most $\pi/4$ times the supremum of its derivative. The antiperiodicity of $W$ gives $\|W\|_\infty\le(\pi/2)\|\partial_\theta W\|_\infty$. At each $y$ a sufficient relative tangent bound is therefore
$$
\eta(y)={\pi\over 2\sqrt{g_{yy}}}
\left(\|\sqrt{a^2+c^2}\|_\infty\|d\|_\infty+
 {\pi\over4}\|b\|_\infty(\|bcK_h\|_\infty+\|d_y\|_\infty)\right).
$$
The angular derivative of $(Z,z)$ has exactly the prescribed length. The radial derivative differs from one completing the prescribed $g$ by $(W,0)$. The relative Gram operator has error at most $2\eta+\eta^2$. This argument applies on each interior latitude. Bounds uniform to the endpoints extend by the proven waist and polar jets. The $d$ and $d_y$ contributions include the full angular projection and mean. No interval evaluation of their supremum on this specific new centered cap has yet been supplied.


## Exact centering and independent physical height corrections

On the three-layer physical cap the 112-bit-significand evaluation of the unrounded integrated radial polynomial changed world points by at most $1.64\,10^{-13}$ and normalized radial derivatives by $1.41\,10^{-11}$ on the same 905 by 532 network. Run 48415861133, job 148703613459, then accepted three further genuine compact physical corrections with 130, 246 and 372 possible radial intervals. A fresh 1283 by 604 net gave a relative Gram peak $3.62340\,10^{-11}$ and RMS $3.63913\,10^{-12}$. The coefficient and result artifact 16338878678 has 482,359 bytes, SHA-256 bfe542e48f6e8151133540851f689b29d0810083c76765acd4f26512e57e23e2. Angular Fourier frequency one alone reached $1.812\,10^{-11}$ in a component of the relative tensor.

The exact horizontal midpoint of the antipodal pair at a latitude, minus that same midpoint at the waist, can be subtracted from the physical position. The waist value and its first two radial jets are unchanged. The polar correction is a constant plus $O(r^3)$, hence remains $C^2$ in the two Cartesian pole coordinates. Run 48416841262, job 148707158935 (artifact 16341556093, 27,135,894 bytes, SHA-256 54185fc4c48671a0f656d4c4f7df686c4c34117a5606a5d54626b9331f85e820) measured a horizontal displacement of at most $7.26\,10^{-13}$ but a normalized radial derivative correction as large as $2.68\,10^{-11}$. After all six preceding compact physical changes, literal centering gave the following actual relative Gram peaks.

| Independent grid | Before centering | After centering |
|---|---:|---:|
| $669\times388$ | $3.64517\,10^{-11}$ | $7.53886\,10^{-12}$ |
| $984\times524$ | $3.64429\,10^{-11}$ | $7.42385\,10^{-12}$ |
| $1290\times612$ | $3.62568\,10^{-11}$ | $7.39231\,10^{-12}$ |

The last-grid RMS is $3.54545\,10^{-13}$. The remaining largest angular component is frequency 40. This actual midpoint correction is an additional choice of position. The measured curvature values on an earlier field are not a certificate for all its spatial derivatives.

A separate branch starts with the *centered 20-order height*, before those six arbitrary Cartesian changes. It adds true height in world units through compact clamped quintic radial functions times $\cos(2k\theta)$ and evaluates the entire unscaled Gauss defect at all sampled angles. The resulting height field uses a prescribed pole and waist, the original material and the original $\beta$. Run 48417127322, job 148708192765 (artifact 16341266851, 50,439 bytes, SHA-256 cd46a365c6d23e19952242f15febcf2471c9476a0053a26a01f60af35b9ec494) accepted the first two height levels; the third gave a smaller sampled Gauss error but increased the actual spatial metric error and was rejected. On 1320 by 399 previously unused points, the complete physical Gauss peak changed from $1.15767\,10^{-7}$ to $3.34439\,10^{-8}$, with minimum projected area ratio squared above 0.88863. On a separately reconstructed 1033 by 528 grid the actual spectral Gram defect changed from $3.61465\,10^{-11}$ to $3.42429\,10^{-11}$. The centered six-layer value in the table refers to a different physical branch.

The controlled version of the native radial basis now accepts an arbitrary controlled Profile, a free $\beta$, and a prescribed true pole amplitude. The source in 9d137c69 retains the derivative of the physical weight in the $\beta$ and six shape columns, as well as all omitted angular rows for held evaluation. The independent check 48416229925, job 148704953589, found relative errors $8.69\,10^{-16}$ in the full state direction and $2.54\,10^{-10}$ in the six-control centered derivative, with the polar amplitude row matching directly.
