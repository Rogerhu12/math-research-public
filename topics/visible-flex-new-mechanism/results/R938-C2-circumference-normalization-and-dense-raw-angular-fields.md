# C² partial arclength, a complete two-jet, and dense raw angular fields

This supplements [R921's circumference normalization](R921-circumferential-arclength-and-global-mixed-metric-correction.md). Its spatial rescaling and angular inverse are already established there and are used here without claiming them as new. The additions are a proof requiring only C² regularity of the raw position, formulas that do not request a third pure radial derivative, and a conditional density statement for the raw angular class. They apply to the new two-buffer material; they do not reopen the excluded exact R924 target or establish an isometric shell.

## 1. Second radial derivatives of a partial arclength

Let $I$ be a compact radial interval, let $\theta$ have period $2\pi$, and let $Z:I\times S^1\to\mathbb R^3$ be $C^2$ with
$$
v=|Z_\theta|\ge \nu>0,\qquad T=Z_\theta/v,\qquad
P_\perp=I_3-T\otimes T .
$$
The identity matrix $I_3$ is unrelated to the radial interval. Fix a material angle $\alpha$. On its chosen lift set
$$
A(s,\theta)=\int_\alpha^\theta v(s,u)\,du,\qquad
\ell(s)=\frac{1}{2\pi}\int_\alpha^{\alpha+2\pi}v(s,u)\,du .
$$
Although a general $C^2$ position need not have a classical $Z_{ss\theta}$, the following functions are continuous:
$$
v_s=T\cdot Z_{s\theta},\qquad
v_\theta=T\cdot Z_{\theta\theta},\qquad
T_\theta=P_\perp Z_{\theta\theta}/v,
$$
$$
J=\frac{|P_\perp Z_{s\theta}|^2}{v}-T_\theta\cdot Z_{ss}.
$$
The partial arclength is $C^2$ and
$$
\begin{aligned}
A_s&=\int_\alpha^\theta T\cdot Z_{s\theta}\,du,\\
A_{ss}&=[T\cdot Z_{ss}]_\alpha^\theta+\int_\alpha^\theta J\,du,\\
A_\theta&=v,\qquad A_{s\theta}=v_s,\qquad A_{\theta\theta}=v_\theta,\\
\ell_s&=\frac{1}{2\pi}\int_\alpha^{\alpha+2\pi}v_s\,du,\qquad
\ell_{ss}=\frac{1}{2\pi}\int_\alpha^{\alpha+2\pi}J\,du .
\end{aligned} \tag{1}
$$
All integrands use only the position and its material derivatives of total order at most two. The endpoint term in $A_{ss}$ must be kept. It cancels for $\ell_{ss}$ by periodicity.

For a smooth $Z$ this follows from
$$
v_{ss}
 =\frac{|P_\perp Z_{s\theta}|^2}{v}+T\cdot Z_{ss\theta}
 =\partial_\theta(T\cdot Z_{ss})+J .
$$
For a merely $C^2$ position, take periodic smooth approximations in the $C^2$ norm, using a $C^2$ extension at the radial ends. Their speeds stay above $\nu/2$ eventually. Every expression on the right of (1), including the endpoint term, then converges uniformly on the compact lifted rectangle. The values and all first derivatives converge too. The elementary theorem obtained by integrating a uniformly convergent derivative therefore identifies the continuous limits as the actual second derivatives of $A$ and $\ell$. This proves (1), rather than assigning a formal third derivative to $Z$. Radial endpoints use their one-sided traces.

The same proof covers a finite piecewise $C^2$ description whose complete material two-jet agrees across the seams. Split an integral at every actual formula boundary; interior endpoint terms cancel by the true common traces. A numerical collection of nearby cuts is not permission to omit an interval.

R921 uses the arclength centroid. It also has this regularity. Put
$$
Q(s)=\int_\alpha^{\alpha+2\pi}vZ\,du,\qquad
B=Q/(2\pi\ell).
$$
Its derivatives can be evaluated without $Z_{ss\theta}$:
$$
\begin{aligned}
Q_s&=\int(v_sZ+vZ_s)\,du,\\
Q_{ss}
 &=\int\big[JZ-Z_\theta(T\cdot Z_{ss})+2v_sZ_s+vZ_{ss}\big]\,du .
\end{aligned} \tag{2}
$$
The limits in these full-period integrals are the same as above. The boundary term of the integration by parts vanishes. Formula (2) and $\ell>0$ prove that $B$ is $C^2$. Thus this regularity result applies to R921's original centroid, as well as to the anchored variant below.

## 2. The existing normalization with every material trace retained

Keep a prescribed positive $C^2$ coefficient $D(s)$. Define
$$
p(s,\theta)=\alpha+A(s,\theta)/\ell(s),\qquad
\lambda=D/\ell,\qquad C_0(s)=Z(s,\alpha),
$$
$$
W(s,\theta)=C_0(s)+\lambda(s)[Z(s,\theta)-C_0(s)] .
$$
One may use $B$ instead of $C_0$ to recover the centroid version of R921. For the anchored version the labelled point at $\alpha$ is exactly retained. Since
$$
p_\theta=v/\ell>0,\qquad p(s,\theta+2\pi)=p(s,\theta)+2\pi,
$$
there is a unique increasing marked inverse $\theta=\Theta(s,\phi)$. It is $C^2$ by (1) and the ordinary implicit function theorem. Set
$$
Y(s,\phi)=W(s,\Theta(s,\phi)).
$$
This is the already known rescaling and registration, now valid for every regular $C^2$ raw input. It is closed and
$$
Y_\phi=\frac{\lambda Z_\theta}{p_\theta}=D\,T,\qquad |Y_\phi|^2=D^2. \tag{3}
$$
Injectivity and independence of $Y_s,Y_\phi$ are separate conditions.

For implementation, the radial derivatives of $p$ at fixed raw angle are
$$
p_s=\frac{A_s}{\ell}-\frac{A\ell_s}{\ell^2},\qquad
p_{ss}=\frac{A_{ss}}{\ell}-\frac{2A_s\ell_s+A\ell_{ss}}{\ell^2}
                      +\frac{2A\ell_s^2}{\ell^3},
$$
$$
p_{s\theta}=\frac{v_s}{\ell}-\frac{v\ell_s}{\ell^2},
\qquad p_{\theta\theta}=\frac{v_\theta}{\ell}.
$$
Its inverse derivatives are
$$
\begin{aligned}
\Theta_s&=-p_s/p_\theta,&\quad \Theta_\phi&=1/p_\theta,\\
\Theta_{ss}&=-\frac{p_{ss}+2p_{s\theta}\Theta_s+
                               p_{\theta\theta}\Theta_s^2}{p_\theta},\\
\Theta_{s\phi}&=-\frac{p_{s\theta}\Theta_\phi+
                          p_{\theta\theta}\Theta_s\Theta_\phi}{p_\theta},\\
\Theta_{\phi\phi}&=-\frac{p_{\theta\theta}\Theta_\phi^2}{p_\theta}.
\end{aligned} \tag{4}
$$
All right-hand sides are evaluated at $(s,\Theta)$. The same quotient rule gives $\lambda_s,\lambda_{ss}$. Before the inverse, the actual derivatives of the anchored spatial homothety are
$$
\begin{aligned}
W_s&=C_0'+\lambda'(Z-C_0)+\lambda(Z_s-C_0'),&
W_\theta&=\lambda Z_\theta,\\
W_{ss}&=C_0''+\lambda''(Z-C_0)+2\lambda'(Z_s-C_0')
                         +\lambda(Z_{ss}-C_0''),\\
W_{s\theta}&=\lambda'Z_\theta+\lambda Z_{s\theta},&
W_{\theta\theta}&=\lambda Z_{\theta\theta}.
\end{aligned} \tag{5}
$$
Finally the complete returned two-jet is
$$
\begin{aligned}
Y_s&=W_s+W_\theta\Theta_s,&
Y_\phi&=W_\theta\Theta_\phi,\\
Y_{ss}&=W_{ss}+2W_{s\theta}\Theta_s+
                    W_{\theta\theta}\Theta_s^2+W_\theta\Theta_{ss},\\
Y_{s\phi}&=W_{s\theta}\Theta_\phi+
                    W_{\theta\theta}\Theta_s\Theta_\phi+
                    W_\theta\Theta_{s\phi},\\
Y_{\phi\phi}&=W_{\theta\theta}\Theta_\phi^2+
                    W_\theta\Theta_{\phi\phi}.
\end{aligned} \tag{6}
$$
Using a separately fitted angular tangent in one of these rows would define a different finite world.

On an entire genuine hard collar where the raw position already has $|Z_\theta|=D$, one has $\ell=D$, $p=\theta$, $\lambda=1$ and $Y=Z$ as functions on the open collar. All two-jets and all labels there agree. A statement only about an endpoint position does not give this open-collar conclusion.

Parameter derivatives at fixed raw angle may be taken through (1)–(6) whenever the chosen parameterized raw source has the corresponding derivatives. In particular a finite angular Fourier source with $C^2$ radial coefficient functions has the angular derivatives of its entire radial two-jet. This is enough for its actual finite coefficient variations. The continuity theorem here does not assert Fréchet differentiability of arbitrary composition in the whole $C^2$ Banach space, nor that a one-sided piece boundary can be ignored in a direction check.

## 3. Continuity and a raw angular class that can be enlarged

For $C^2$ inputs with a uniform positive speed, the preceding normalization is continuous as a map into $C^2$. To see this, (1) and (2) give uniform convergence of $A,\ell,C_0$ or $B$ and their two-jets under $C^2$ convergence of $Z$. The angular derivatives $p_\theta$ stay uniformly positive. Monotonicity gives uniform convergence of the marked inverses, and (4) then gives convergence of their two-jets. Formula (6) finishes the argument. A fixed raw angular shape need not have small radial or mixed metric error after normalization.

The normalization fixes every input already having $|Z_\theta|=D$. This yields a useful conditional density statement. Suppose a regular $C^2$ candidate $Y_*$ with that angular metric and the genuine two hard open collars exists. In the Enneper case each hard collar is a trigonometric polynomial of degree three in its original material angle. Let $\sigma_n$ be the Fejér operator, with multiplier $1-|k|/(n+1)$ for $|k|\le n$. Put
$$
V_N=2\sigma_{2N-1}-\sigma_{N-1},\qquad Z_N=V_NY_*.
$$
For every $|k|\le N$ the multiplier of $V_N$ is exactly one. Thus for $N\ge3$ both complete Enneper collars are unchanged, while $Z_N$ is a finite raw angular polynomial of degree at most $2N-1$.

Fejér's positive unit-mass kernels concentrate at zero. Splitting their integral into a small angle interval and its complement proves uniform approximation of each continuous periodic function. Applying that argument to every material derivative of $Y_*$ of total order at most two proves $Z_N\to Y_*$ in $C^2$, uniformly also in the compact radial parameter. Angular convolution commutes with those derivatives. The norm of $V_N$ on each such derivative is at most three. Hence $Z_N$ is regular for all sufficiently large $N$.

Normalize each $Z_N$ with the same fixed $D$. Continuity and the fixed-point property give
$$
\mathcal N_D(Z_N)\longrightarrow Y_*\quad\hbox{in }C^2,\qquad
|\partial_\phi\mathcal N_D(Z_N)|^2=D^2
$$
while the two exact hard collars remain unchanged. When the hard input is more general, use a fixed extension of that input and apply the angular approximants to the residual, which vanishes on the hard collars. This gives the corresponding finite free angular class without approximating the prescribed hard data.

Finite $C^2$ radial approximations can be added after this angular step while keeping their perturbations zero on the hard collars. The residual and its first two derivatives vanish at the edges of those open collars. A shrinking radial cutoff followed by smoothing therefore converges in $C^2$; its terms with cutoff derivatives tend to zero by those vanishing jets. Smooth residual coefficients can then be approximated on compact interior subintervals by ordinary piecewise polynomial interpolation with their clamped traces. This does not change the fixed target.

The output in the material angle includes its true nonlinear inverse and the physical circumference correction. A finite raw Fourier degree is consequently not a common finite Fourier cutoff for $Y(s,\phi)$. The former finite-material-angle exclusion cannot be applied simply by counting the raw coefficients. The result establishes approximation of a hypothetical regular candidate, not existence of such a candidate, a descent direction at every iterate, or a finite error bound for a computed input.

## 4. How this relates to the whole-shell requirements

If an exact full candidate with the stated hard collars is available, the above conditional approximation extends to the attached fixed pieces because the collars are preserved. Its radial and mixed Gram entries converge on the same fixed material. Quantitatively, if $dY_*^TdY_*=g$ and
$\varepsilon=\|(dY-dY_*)g^{-1/2}\|$, then
$$
\|g^{-1/2}(dY^TdY-g)g^{-1/2}\|\le2\varepsilon+\varepsilon^2 .
$$
For a compact continuous family in the $C^2$ topology, the same approximants can be chosen uniformly in the family parameter; compactness upgrades the bounded approximation operators' convergence to uniform convergence on that compact set.

Strict geometric margins can also be retained, but must not be assumed for the present incomplete candidates. For example, let an embedded compact family have reach at least $r_0>0$ and choose $r<r_0$. Away from the material diagonal the radius-$r$ signed ball gap is at least
$(1-r/r_0)|X(b)-X(a)|^2$, giving a uniform positive margin on compact separated pairs. Near the diagonal, a uniform $C^2$ Taylor expansion and the curvature bound $1/r_0$ give the same radius-$r$ inequality for sufficiently small perturbations. Uniform regularity and separation also preserve embedding. This explains the role of a strict reach margin; it does not transfer a finite sampled gate.

Uniform position error at most $e$ changes a diameter by at most $2e$, and changes the Hausdorff distance of a pair of images, or its infimum over rigid motions, by at most $2e$. Pointwise fixed grips remain fixed when they are in the unchanged pieces. Thus already strict full geometric inequalities survive sufficiently small uniform perturbations. Establishing those inequalities for a new computed family still requires the complete actual geometry.

For the active R938 calculation the existing R921 normalization is therefore available on the new two-buffer target with unrestricted regular raw angular shape fields. Its full radial and mixed equations, stationary and moving contacts, macroscopic motion and global reach remain actual tasks. No result in this supplement asserts that they have been solved.

## 5. A represented positive speed and its explicit angular error

A finite evaluator may represent a positive periodic scalar $S(s,\theta)$ approximating $v$, rather than integrate a square root exactly. Let $\bar S$ be its actual full-period mean. In the preceding construction replace $A,\ell,p,\lambda$ by
$$
A_S=\int_\alpha^\theta S\,du,\quad
\ell_S=\bar S,\quad
p_S=\alpha+A_S/\bar S,\quad
\lambda_S=D/\bar S .
$$
Use this same represented primitive and its true inverse in every returned material derivative. The resulting world is exactly periodic and its actual angular metric obeys
$$
\frac{|Y_\phi|^2}{D^2}=\frac{|Z_\theta|^2}{S^2},\qquad
\frac{|Y_\phi|^2-D^2}{D^2}=\frac{|Z_\theta|^2-S^2}{S^2}. \tag{7}
$$
It need not equal zero in finite arithmetic or for a nonzero approximation error. All radial and mixed rows belong to this represented world too.

For finite raw trigonometric $Z_\theta$ and $S$, the numerator of (7) is a finite real Laurent polynomial. If its coefficients are $c_k$ and a verified full-circle lower bound is $S\ge s_0>0$, then
$$
\sup_\theta\left|\frac{|Y_\phi|^2}{D^2}-1\right|
 \le \frac{\sum_k|c_k|}{s_0^2}.
$$
Coefficient rounding and radial dependence require their own outward bounds. Positivity on a finite angular net is not the asserted lower bound. A complete finite primitive can therefore expose its own angular error instead of claiming the ideal identity for an approximate speed.

For each finite smooth raw source the represented speed and its needed two-jets can be refined before normalization. The continuity argument gives convergence to that raw source's exact-speed normalization when these errors tend to zero and positivity is uniform. Increasing raw angular freedom and increasing the accuracy of the represented speed are separate operations on the same target. Neither substitutes for actual spatial correction of the remaining metric and geometric errors.
