# R647. A harmonic-oscillator sphere with an open fixed patch through degree two

There is a connected embedded $C^2$ sphere in $\mathbb R^3$, with two flat poles and a negative equatorial band, having a nonzero second-order isometric bending supported away from an open material patch. More precisely, there are $C^2$ vector fields $V,W$ along its embedding $X$ such that both vanish on that patch, the infinitesimal change of the second fundamental form of $V$ is nonzero, and
$$
 (X+\lambda V+\lambda^2W)^*e=g+O(\lambda^3).
$$
The reference metric, both poles and the actual second-order compatibility equations are included. These polynomial deformations are embeddings for small parameters. Exact preservation of $g$ at nonzero parameter remains open.

R150 gave a smooth sphere with lacunary Pell frequencies and, on another arithmetic flat-pole metric, a global second-order bending with a fixed open patch. R153 used a second-order change of reference to cancel its cubic obstruction. For the present oscillator with $a=1/2$, R374 already proved the full Hermite frequency list, polynomial bounds, and Gaussian polar regularity. Its quadratic construction retained the mean strain as a freely varying radial metric. R381 subsequently preserved the Jacobi data under finite changes of impedance. Here the full mean strain of the physical oscillator is fixed, the same open material patch is fixed through both degrees and the waist mean has a separate half-line cancellation. The calculation gives the fixed-reference cubic conditions explicitly. The $a=1/2$ option below applies directly to the published R374 metric. [Pell sphere](R150-supplement-smooth-closed-sphere-with-exact-pell-bending-modes.md), [arithmetic second-order bending](R150-supplement-arithmetic-flat-pole-sphere-global-second-order-bending.md), [third-order design](R153-cubic-resonance-design-with-open-grip-and-geometric-controls.md), [physical oscillator](R374-a-closed-physical-oscillator-reference-and-its-complete-resonant-jets.md), [isospectral metrics](R381-a-finite-exact-isospectral-family-of-closed-physical-oscillator-metrics.md).

### The metric and the two polar conditions

Take either $J=2$ or an integer $J\ge12$, put $a=1/J$, and solve $r''=(s^2-a)r$, $r(0)=1$, $r'(0)=0$ on the real line. Define
$$
 w=1/r,\qquad x(s)=\int_0^s w^2\,ds,\qquad
 X(s,\theta)=(w\cos\theta,w\sin\theta,x).
$$
Writing $r=e^{-s^2/2}p$ gives $(e^{-s^2}p')'=(1-a)e^{-s^2}p$. Thus $p>0$ and $p'>0$ on $s>0$, and $r\gtrsim e^{s^2/2}/s$ for $s>2$ by integration over $[s-1/s,s]$. At large $s$ also $r\lesssim e^{s^2/2}$ by scalar comparison with a multiple of that supersolution starting beyond $s=1$. The log slope $\ell=r'/r$ satisfies $\ell'=s^2-a-\ell^2$, so $s/2\le\ell\le2s$ eventually: on the region below the lower barrier its derivative exceeds $1$ and eventually grows at least as $3s^2/4-a$, while the upper barrier is a strict supersolution. Consequently $x$ tends to a finite endpoint. Near either pole $w_x=-r'$, $|x_w|/w=1/|\ell|\to0$ and $|x_{ww}|=|s^2-a|/|\ell|^3\to0$. The radial planar graph therefore fills the pole as a $C^2$ graph with zero Hessian. Evenness gives the second pole. Strict monotonicity of $x$ gives an embedded sphere.

Use the conformal radial coordinate $dt=-\sqrt{1+w_x^2}\,dx/w$ and $u=w_t/w$. The angular and mixed frame curvatures of the surface are $q=(1+w_x^2)^{-1/2}$ and $m=0$. Here $q>0$ off the poles, $u=q r'$, $k=u_t$, $ds/dt=-q/w$, and
$$
 \gamma=w^3w_{xx}=-r''/r=a-s^2=w^2 k/q^4 .
$$
These are coefficients of the actual shape equations in this metric. In the notation $Aq-m^2+k=0$ their two linear Codazzi rows are $q_t+m_\theta=uA$ and $m_t+A_\theta=-um$. For variations write $H=q\,\delta q$ and $L=w\,\delta m$. At first order $\delta A=k\,\delta q/q^2$, so $H_s=L_\theta$, $L_s=\gamma H_\theta$. A nonzero angular frequency $n$ satisfies
$$
 H_{n,ss}+n^2(a-s^2)H_n=0,\qquad L_n=H_{n,s}/(in).
$$

### Real kernel on a prescribed angular arc

For $n=(4l+1)J>0$, the solution equal to $1$ at zero and decaying at both poles is
$$
 Y_n(s)=e^{-ns^2/2}\,\mathrm H_{2l}(\sqrt n\,s)/\mathrm H_{2l}(0).
$$
Here the physicists' Hermite polynomial solves $p''-2xp'+4lp=0$. Thus $Y'_n(0)=0$. Use negative frequencies by conjugation. Let $I$ be a small arc with $4J|I|<2\pi$. The permitted real middle data $\Re[z^J B(z^{4J})]$, $z=e^{i\theta}$ and $B$ smooth on the closed disk and holomorphic inside, can vanish on $I$ without vanishing identically. They can also agree there with any prescribed smooth real function given on a slightly larger arc. Indeed choose $A$ holomorphic on the disk with imaginary boundary value $-J\theta$ on the corresponding arc in the variable $4J\theta$, by extending that value smoothly and periodically and taking its harmonic conjugate. Then $D=z^J e^{A(z^{4J})}$ is strictly positive there. For specified real $g$, take $C$ holomorphic with real boundary value $g/D$ there by the same extension. The real part of $D C(z^{4J})$ interpolates $g$. To obtain a nontrivial datum vanishing on $I$ one may instead take $\Re(iD)$, which cannot vanish everywhere because $D$ is nonconstant and vanishes at the disk center.

For $J=2$ use $D=z^{5J}e^{A(z^{4J})}$ throughout, prescribing $\Im A=-5J\theta$ on the arc. This omits $n=J$ both in the first variation and in the later second-order homogeneous adjustment, with all the same interpolation properties. In either case the smallest retained positive frequency $n_*$ is at least ten.

Choose such a nonzero $h(\theta)$ vanishing on $I$, and extend each coefficient by $Y_n(s)$. The resulting $H_1$ is even in $s$, $L_1$ is odd and both vanish on a material neighborhood of a strict subarc of $I$: the system has finite propagation near $s=0$, where $\gamma>0$. All series converge smoothly away from the poles. For instance $\|Y_n\|_2^2=\sqrt\pi\,4^l(l!)^2/(\sqrt n(2l)!)$ is polynomially bounded, as are its derivatives on compact sets by the differential equation and the energy identity. Smooth Fourier data absorb every such polynomial factor. For $s\ge3$ comparison with $\exp[-n(s^2-9)/4]$ gives tail decay with a polynomial prefactor. Indeed $-\partial_s^2+n^2(s^2-a)$ applied to this barrier is positive; use decay at infinity and both signs. The equation or its integral gives the same Gaussian decay with polynomial factors for derivatives on the tail, with an arbitrarily small decrease of the exponent. Reflect to the other end.

### Quadratic Gauss and both receivers

Write $q_\lambda=q+\lambda q_1+\lambda^2q_2$, $m_\lambda=\lambda m_1+\lambda^2m_2$ modulo $\lambda^3$. Then
$$
 A_2=kq_2/q^2+f,\qquad f=[m_1^2-(k/q^2)q_1^2]/q .
$$
Now $H_2=q q_2$, $L_2=w m_2$ must satisfy
$$
 H_{2,s}=L_{2,\theta}-wu f,\qquad
 L_{2,s}=\gamma H_{2,\theta}+(w^2/q) f_\theta .
$$
The forcing $f$ is even in $s$ and has only frequencies divisible by $2J$. Its zero mode has the whole solution $L_{2,0}=0$, $H_{2,0}=-\int_{-\infty}^s w u f_0$. The integrand is odd, giving decay also at the opposite pole and even $H_{2,0}$.

For each nonzero frequency $n$ of $f$, solve
$$
 [-\partial_s^2+n^2s^2-n^2a]H_{2,n}
       = n^2(w^2/q)f_n+(w u f_n)' .
$$
The whole-line oscillator has eigenvalues $|n|(2j+1-|n|/J)$, $j\ge0$. They are at distance at least $|n|$ from zero on these frequencies. This gives a unique solution at the two actual ends and whole $L^2$ inverse norm at most $1/|n|$. Set $inL_{2,n}=H_{2,n}'+wu f_n$. By parity $L_2(0)=0$. Add a first-order homogeneous solution of the previous section with prescribed middle height $-H_2(0,\theta)$ on a strict subarc of $I$. Its middle $L$ vanishes. This achieves $q_2=m_2=0$ locally at the middle without changing the second-order body or polar conditions. Since $f=0$ on the first-order protected patch, finite propagation makes the second-order curvature identically zero on a smaller common open patch.

For clarity the pole conditions here are continuous curvatures in a regular physical frame, stronger than the abstract whole-line $L^2$ condition alone. Since $r\lesssim e^{s^2/2}$ and $|r'|\le 2|s|r$ on the tails, $1/w,1/q\lesssim(1+|s|) e^{s^2/2}$. The ratio $k/q^2=q^2\gamma/w^2$ is bounded there by the lower bound on $|\ell|$. Each angular derivative of the first-order $H_1,L_1$ decays as $O(e^{-c s^2})$ for any fixed $c<n_*/4$, using the preceding individual barriers for $|s|\ge6$ and then taking $|s|$ sufficiently large. Polynomial factors in $s$ do not affect a strict exponent. Thus $f$ and its required derivatives decay faster than $e^{-3s^2}$ since $n_*\ge10$, absorbing the three possible factors $1/w$ or $1/q$. Angular Fourier coefficients have these bounds with arbitrary polynomial decay in $n$. The second-order source has the same bound with a strictly smaller exponent still greater than $2$. Local one-dimensional Sobolev estimates from the $L^2$ inverse bound give rapid decay in $n$ of $H_{2,n}(\pm3)$ and compact derivatives. Apply comparison on the exterior to both signs of its real and imaginary parts with a multiple of $(1+|n|)^{-N} e^{-2(s^2-9)}$ for arbitrary $N$; $|n|\ge2J\ge4$ there. The inhomogeneous source is absorbed by the positive operator on this barrier. The zero mode follows directly from its primitive and the added kernel from its explicit Gaussian. After dividing by $q w$ or $w^2$ to obtain the orthonormal second fundamental forms, every nonconstant correction still tends uniformly to zero at each pole, as does $A_2/w$. This also verifies the distributional polar conditions.

Finally integrate the frame and position equations over the coefficient algebra $\mathbb R[\lambda]/(\lambda^3)$, with the fixed metric and an initial Euclidean frame and position in the protected patch. Gauss and Codazzi give flatness through degree two. The regular frame increments in a Cartesian pole chart have bounded derivative because the perturbed physical shape tensors are continuous there; their circulation on shrinking circles tends to zero. Thus the compatible system has trivial holonomy on the filled simply connected sphere. The frame increments are $C^1$, the position coefficients are $C^2$, and the prescribed initial frame makes $V,W$ vanish throughout the protected patch. Their metric equations in degrees one and two give the stated isometry to second order. The nonzero curvature variation rules out an ambient rigid infinitesimal motion. At degree three odd multiples of $J$ return in the forcing; the nonresonant second-order inverse does not dispose of those solvability conditions.

### Waist mean and the fixed-metric cubic equations

There is a separate check on the actual waist monodromy. Put $b=1+r'^2$, $c=rr'$, and let $Y=Y_n$ be one of the even regular real radial modes. Apart from its positive constant Fourier weight, the contribution to $wuf_0$ is $c(Y'^2/n^2-\gamma Y^2)=c(YY')'/n^2$. Define
$$
 T=r'^2 Y^2+r^2Y'^2/n^2-2rr'YY'/n^2 .
$$
Using $r''=-\gamma r$ and $Y''=-n^2\gamma Y$ gives $T'=2(1-n^{-2})c'YY'$. Both $T$ and $cYY'$ vanish at zero and at either pole. Integration by parts therefore gives $\int_0^\infty wuf_0=0$ for every one of these modes and, by rapid Fourier convergence, for their superposition. Thus the second-order mean at the waist also vanishes.

The exact Gauss remainder for $H=q(q_{\rm new}-q)$, $L=w m_{\rm new}$ gives the following system wherever $q_{\rm new}>0$:
$$
 H_s=L_\theta-cD,\qquad L_s=\gamma H_\theta+bD_\theta,\qquad
 D=(L^2-\gamma H^2)/(1+bH).
$$
In particular its degree-three coefficient is
$$
 D_3=2L_1L_2-2\gamma H_1H_2-bH_1(L_1^2-\gamma H_1^2).
$$
Writing a subscript $n$ for the Fourier coefficient, self-adjointness of the whole-line oscillator imposes, for each $n=(4l+1)J$ (including omitted input harmonics),
$$
 \int_{\mathbb R}(n^2bY_n-cY_n')\,D_{3,n}\,ds=0 .
$$
Indeed the forced equation has right hand side $n^2bD_{3,n}+(cD_{3,n})'$, and the Gaussian endpoint rates remove the boundary terms. The homogeneous second-order grip adjustment has odd multiples of $J$, so its products with the first variation have even multiples and do not enter these rows. This identifies the compatibility equations for extending this quadratic bending at the same fixed metric.
