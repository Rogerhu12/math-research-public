# R465. The entire R460 single-harmonic Dirichlet path has trace below 3.416 and a complete strong endpoint

On the fixed positive metric of [R460](R460-a-genuine-smaller-amplitude-polar-donor-and-all-harmonic-dirichlet-ball.md), let $z_\lambda$ be its genuine convex height filling with boundary perturbation
$$
 h_\lambda(\theta)=-\frac{57\lambda}{80000}\cos4\theta,\qquad 0\le\lambda\le1.
$$
Every member is an exact embedded disk, and the family is continuous in $C^2$. On its entire closed material disk,
$$
 H=\operatorname{tr}\mathrm{II}<3.416,\qquad N_z>.42.             \tag{1}
$$
At $\lambda=1$ the complete pointwise Cauchy port satisfies the following bounds against the exact spectral trial defined below.

| field at $r=1$ | uniform absolute error |
| --- | ---: |
| $U=z_s$ | $1.373\,10^{-13}$ |
| $U_\theta$ | $1.607\,10^{-5}$ |
| angular second form $C$ | $1.648\,10^{-12}$ |
| mixed second form $M$ | $3.83\,10^{-5}$ |
| $C_\theta$ | $1.93\,10^{-4}$ |

In particular the mixed bound is $|M-\widetilde M|<3.83\,10^{-5}$, not a bound on $M$ itself. A fixed sufficiently small true R435 grip preserves every strictly enlarged port error and gives absolute principal curvature below $3.42$ on that gripped disk. Neither a closed completion nor the complete-image, diameter and reach requirements follow from this disk theorem.

## Genuine solutions and new exact trial inputs

The frequency-weighted boundary size is $16(57/80000)=.0114<.0115$, so the existence assertion in R460 applies along this whole path. Its unique strictly convex spacelike height solutions patch to a smooth parameter family: at each solution the linearized Dirichlet operator is uniformly elliptic with no zeroth-order term, and the maximum principle gives its inverse. This proves the asserted $C^2$ continuity without a continuation assumption.

The [full](../notes/2026-12-06-e68bc6c3-h114-spectral-full-trial.json) and [half](../notes/2026-12-06-e68bc6c3-h114-spectral-half-trial.json) inputs have 38 fourfold angular modes and 96 Chebyshev coefficients per mode. Their SHA-256 digests are respectively
$$
\texttt{e350a109175e9b6b17f42bd80d8cd7f1e64c95509a55a2347af1fd598e262960},
$$
$$
\texttt{75ae88c4037cc41b99de6cc4568d6a4e8f69e316043ce625b7aba09877a053af}.
$$
All coefficients are exact binary64 dyadics. The omitted constant Chebyshev coefficient is defined from the exact rational boundary height, as in R454. With $r_*=1/8192$ and $x=(2r-1-r_*)/(1-r_*)$, the outer perturbation in mode $j$ is
$$
 b_j(r)=h_j+\sum_{k=1}^{96}c_{jk}[T_k(x)-1].
$$
At $r\le r_*$ retain its constant mean value at $r_*$ and set all nonconstant modes to zero. On $[r_*,2r_*]$ blend with $y^3(10-15y+6y^2)$. These definitions give exact global $C^2$ trials. Write $v$ for the full perturbation, $v_{1/2}$ for the half perturbation, and $w=2v-4v_{1/2}$, with this last subtraction performed exactly before enclosure. Define
$$
 \widetilde z_\lambda=z_0+\lambda v+\lambda(\lambda-1)w .
 \tag{2}
$$
Its boundary is exactly that of $z_\lambda$, and it agrees with the two specified trials at $1$ and $1/2$.

The [floating selector](../notes/2026-12-06-e68bc6c3-h114-spectral-design.py) and its successful run 47600727415 only define these dyadics. The independent [complete observer](../notes/2026-12-06-e68bc6c3-h114-spectral-certificate.mjs) proves their residual and derivative bounds. This is a new input and a new observation on the R460 metric; the R433 numerical certificates are not transferred.

## Covering the complete radius and every angular frequency

The observer uses the exact R460 period-root interval and the original $2^{-224}$ interval arithmetic. On $[10/1024,1]$ it generates 1014 closed radius models, of order 26 in the first 224 steps and order 20 thereafter, and refines their complete-cell remainder models to order 16. The complete residual calculation, fixed-point Chebyshev evaluation, signed all-frequency convolution, complex-circle bounds and 33 distinct radial nodes per microinterval are exactly the method proved in R454. In particular the degree-20 reproduction bound is $3e+4J_0\,12^{-21}/(1-1/12)$. It encloses unsampled radii and all angular Fourier products.

The new pole bounds are independently supplied by R460/R463, not by the old donor:
$$
 |p-.0118994354|<.0000002425,\quad
 |V-.60201|<.000401,\quad
 |H_0-.98582642|<.000016631,\quad |J|<.611.
 \tag{3}
$$
Indeed R463 has $.00295<p_t<.00484$, $.20182618<(H_0)_t<.332406993$, and $-1.27564<V_t<2.13055$, with $t=r^2$. Integrating backwards over $0\le t\le.0001$ from its stated R460 entry intervals gives (3). Its actual field already remains in the enclosing pole box, so this deduction has no bootstrap omission. These removable variables cover all 79 remaining layers down to $r_*$. Below that the residual vanishes identically.

All three full, half and $w$ observers completed in run [47601609982](https://github.com/Rogerhu12/math-research-public/actions/runs/47601609982), jobs 145932926422, 145932926352 and 145932926433. Each covers 1093 layers with 1106 microintervals. The shared exact metric job is 145930866676; its model SHA-256 is $\texttt{96fde1e5d05709df6ce637f5821390f418964bb163146c53bfeba6e1dcbe4cf6}$. The [block record](../notes/2026-12-06-e68bc6c3-h114-spectral-block-observations.json) retains source, input and job-log hashes and all five block bounds for each field. Full leaves are reproducible from the source; none of these successful PDE observations has been rerun.

For $\mathcal F(z)=\det_g\nabla^2z-K(1-|\nabla z|^2)$, let
$\mathcal Q(w)=\det_g\nabla^2w+K|\nabla w|^2$ and let $\mathcal B(v,w)$ be its associated cross term, so $\mathcal Q(v+w)=\mathcal Q(v)+\mathcal B(v,w)+\mathcal Q(w)$. Direct expansion gives the exact identity
$$
\begin{split}
 \mathcal F(\widetilde z_\lambda)
 ={}&\lambda(2\lambda-1)\mathcal F(z_0+v)
 +4\lambda(1-\lambda)\mathcal F(z_0+v_{1/2})\\
 &+\lambda(\lambda-1)(\lambda-\tfrac12)\mathcal B(v,w)
 +\lambda(\lambda-1)(\lambda-\tfrac12)^2\mathcal Q(w).
\end{split}                                                     \tag{4}
$$
On $[0,1]$, the first two coefficients have absolute value at most one and
$|\lambda(\lambda-1)(\lambda-\tfrac12)|<.049$.
For bounds $H_v,H_w$ on the operator Hessian norms and $g_v,g_w$ on the gradient norms, use
$$
 |\mathcal B(v,w)|\le2H_vH_w+2K g_vg_w,\qquad
 |\mathcal Q(w)|\le H_w^2+K g_w^2 .
$$
The observer's gradient field bounds $|\nabla v|/r$, not merely $|\nabla v|$. The block's upper radius therefore supplies the indicated $g$'s. Its Hessian row bound dominates the operator norm.

In each of the five blocks, let $e$ bound (4) and let $c>0$ be the full trial's certified angular Hessian lower bound minus $H_w/4$. This same $c$ bounds the angular Hessian of every trial (2). Using $K<.9744$ and $ds/dr=\sqrt E\le\sqrt{3.4}$, the [final gate](../notes/2026-12-06-e68bc6c3-h114-spectral-final-gate.mjs) gives
$$
\begin{array}{ll}
 B:=\sum (e/c)\,\ell<.00003142,& \max(e/c)<.00006772,\\
 c>.15574,&
 \|\nabla^2(\widetilde z_\lambda-z_0)\|_{\rm op}<.08532,\\
 &|\nabla(\widetilde z_\lambda-z_0)|<.025327r .
\end{array}                                                       \tag{5}
$$
Here $\ell$ is the whole block meridian-length upper bound, rather than a sampled length. The actual rounded-up sum is $B=.000031419693187879125$.

## Two radial barriers on the entire path

The original true donor has $\nabla^2z_0>.0856g$, $|\nabla z_0|<.913$, and zero gradient at its pole. Thus (5) makes every trial strictly convex, with least Hessian eigenvalue $>.00028$, and spacelike. Let $s$ be meridian distance, $S=s(1)<1.844$, and $u=1/\sqrt E$. Choose one smooth nonnegative radial majorant $\beta$ of the finite blockwise $1.01e/c$, zero near the pole, with
$$
 \sup\beta<1.02(.00006772)<.000069075,\qquad
 \int_0^S\beta\,ds<1.02B<.000032049.
$$
Finite transition intervals can be chosen with arbitrarily small excess integral while retaining these strict bounds. Put $W''=\beta,\ W'(0)=0,\ W(S)=0$. Then
$$
 0\le W'<.000032049,\qquad
 \frac{uW'}r\le\sqrt{3.4}\sup\beta<.000128,
 \tag{6}
$$
because $s/r\le\sqrt{3.4}$. Both signed barriers remain convex and spacelike. Moreover
$$
 \widetilde U=(\widetilde z_\lambda)_s
 >(.0856-.025327)s=.060273s,\qquad W'<.000069075s<2\widetilde U.
$$

For a radial $W$, its Hessian is $\operatorname{diag}(\beta,uW'/r)$. The two determinant identities of R446 now apply directly. The positive sign has residual at least $\mathcal F(\widetilde z)+\beta C$. For the negative sign the potentially positive part is controlled by
$$
 1.01\left(1-\frac{.000128}{.15574}\right)>1
$$
and $K[(W')^2-2\widetilde U W']\le0$. Thus the two residual signs are correct, with the same boundary height. Comparison gives
$$
 |U-\widetilde U|<1.02B<.000033
 \quad\hbox{at }r=1,\quad\hbox{for every }\lambda.              \tag{7}
$$
This argument only uses the genuine existence of the fillings and the trial observations; it assumes no upper curvature bound for them.

## Excluding a first curvature maximum of five

The exact boundary height fixes $q=z_\theta=-4F_\lambda\sin4\theta$, where $F_\lambda=.01892-57\lambda/80000$. With the exact trial radial coefficients, (7) gives $n=\sqrt{1-q^2-U^2}>.4227$ at the boundary. The maximum of $|\nabla z|^2$ on a strictly convex height disk is at its boundary: an interior critical point of that function has $\nabla z=0$. Hence $n>.42$ everywhere independently of the following bootstrap.

Suppose temporarily $H\le5$. For
$$
 L\phi=(\operatorname{cof}\nabla^2z):\nabla^2\phi
                    +2K\langle\nabla z,\nabla\phi\rangle
$$
the angular differentiated determinant identity gives
$L(z_{\theta\theta})\ge-2K|\nabla z_\theta|^2/n^2$.
For the rotational Killing field,
$$
 |\nabla z_\theta|/n\le rH+u|\nabla z|/n
 \le5+\sqrt{.84}/.4 .
$$
Take $b_2=-16F_\lambda r^4\cos4\theta$. Its exact polar derivatives give
$|\nabla b_2|<1.26$ and $\|\nabla^2 b_2\|_{\rm op}<14.6$.
For example the three Hessian entries, after factoring $-16F_\lambda r^2$, are
$(12/E-4r^2K)\cos4\theta,\ (4/E-16)\cos4\theta,\ -12\sin4\theta/\sqrt E$.
For $\psi=(s^2-S^2)/2$, $L\psi\ge.542\operatorname{tr}\nabla^2z$.
Since $K>.5446$,
$$
 (400\cdot.542-14.6)\,2(.4)\sqrt{.5446}
 -2(.9744)(5+\sqrt{.84}/.4)^2-2(.9744)(1.26)>13.31.
$$
The maximum principle applied to $z_{\theta\theta}-b_2+400\psi$ therefore yields $U_{\theta\theta}\ge-400S-1.26$. The exact rim sums give
$|\widetilde U_{\theta\theta}|<.941$ along (2). Consequently
$$
 (U-\widetilde U)_{\theta\theta}\ge-750,\qquad
 |U_\theta-\widetilde U_\theta|\le2\sqrt{750(.000033)}.
 \tag{8}
$$
The latter is the one-sided Taylor support inequality for a periodic function with absolute value at most $.000033$.

The final gate evaluates the complete formulas
$$
 C=\frac{q_\theta+uU}{n},\qquad
 M=\frac{U_\theta-uq}{n},\qquad H=C+\frac{K+M^2}{C}
$$
on 512 closed intervals for $\cos4\theta\in[-1,1]$ and 64 closed intervals for $\lambda\in[0,1]$, using (7),(8). Chebyshev recurrences are intersected with $|T_j|\le1,\ |U_{j-1}|\le j$; reflection covers the whole circle. The R460 exact root gives $K(1)=.5447029344134476\ldots$, rather than the old donor's boundary curvature. Outward interval arithmetic gives
$$
 n>.4227011,\qquad C>.4453184,\qquad H<3.2852
                                                        \tag{9}
$$
on every boundary under the bootstrap hypothesis.

At $\lambda=0$, R460 gives $H<2(2.230)<5$. At a first parameter where the maximum could reach five, [R463](R463-an-intrinsic-maximum-gate-for-every-convex-R460-filling.md) forces that maximum onto the boundary, contradicting (9). Thus $H<5$ throughout the continuous path. Applying (9) and R463 once more proves (1), since an interior maximum is below $3.416$.

## The endpoint strong Cauchy errors

For the full endpoint alone the observer gives
$$
 B_1<1.34565\,10^{-13},\qquad
 |U-\widetilde U|<\delta_1:=1.02B_1<1.373\,10^{-13}.
$$
Use the same radial barriers. Repeating the angular maximum principle with $H<3.416,n>.42$ permits coefficient $250$ in place of $400$; the preceding numerical expression with these values is $>11.88$. Thus the one-sided bound is $470$, and
$$
 |U_\theta-\widetilde U_\theta|
 \le2\sqrt{470\delta_1}<1.607\,10^{-5}.
$$
The trial is specified exactly at the rim by
$$
 d_j=\frac{16384}{8191}\sum_{k=1}^{96}k^2c_{jk},\quad
 \widetilde U=u\left(a_0+.10406\cos4\theta+
                         \sum_{j=0}^{37}d_j\cos4j\theta\right).
$$
The [receipt](../notes/2026-12-06-e68bc6c3-h114-spectral-receipt.json) gives all 38 $d_j$'s with error $<3.902\,10^{-19}$. In defining the trial itself use the exact formula, not rounded displayed coefficients.

On the whole segment between the true and trial rim slopes, $n>.42$, $|U|<.91$, $|q|<.076$, $|q_\theta|<.303$, $|q_{\theta\theta}|<1.211$, and $|\widetilde U_\theta|<.235$. Direct differentiation gives $|C_U|<12$, $|C_{UU}|<180$, and, for
$A(U)=q_{\theta\theta}/n+(q_\theta+uU)qq_\theta/n^3$, $|A_U|<21$.
The change of $M$ with $U$ at fixed trial $U_\theta$ has derivative $<4$.
Hence
$$
 |C-\widetilde C|<12\delta_1,\quad
 |M-\widetilde M|<|U_\theta-\widetilde U_\theta|/.42+4\delta_1,
$$
$$
 |C_\theta-\widetilde C_\theta|
 <12|U_\theta-\widetilde U_\theta|+70\delta_1 .
$$
The unrounded receipt bounds give exactly the table at the start.

Finally fix this endpoint before applying R435. Its fourfold analytic pole is umbilic, with the same intrinsic polar curvature as R460, so the shrinking inner model and its bounded-shape sleeve are the same limiting model. The exterior converges in every fixed smooth norm, and the inner perturbation tends to zero after the prescribed shallow normalization. The strict port errors can therefore be enlarged arbitrarily little and the full gripped disk kept below $3.42$. The chosen grip changes the metric inside its fixed small neighborhood; no claim of one common gripped metric for the auxiliary $\lambda$-path is needed.

## Computation and remaining scope

The final block combination and the boundary gate were evaluated successfully in V8. The linked standalone wrapper is a reproducible rendering of those same functions and is not an additional run of the completed PDE observer. The barrier, gradient normalization, exact quartic identity and first-maximum argument were independently audited. Earlier finite-difference full/half designs had much wider residuals; their interrupted refined observer was not counted as a completed certificate. The new frozen spectral inputs and all successful sources, hashes and compact receipts are retained.

This supplies a genuine controlled positive donor and its complete strong port. A true exterior shoulder and whole closed completion on the resulting fixed metric, together with all the topic's global geometric ratios and stationary markers, remain required.
