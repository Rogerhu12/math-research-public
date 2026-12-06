# The rotation row and first phase on the smooth threefold sphere trial

The nine-harmonic, two-turn field at $\epsilon=.208$ and $\gamma=.6986682835876783$ gives a sampled $60^\circ$ displacement $.21801137$ at enclosing diameter $4.21776184$. Its unprojected Codazzi residual has components as large as $.686$ and $1.878$. The numerical observations below concern this stored field.

## Differentiating the rotation number

Let $L=2\pi/m$ be the material sector length and $F_{\pm,t}$ the two characteristic flows from the southern turning circle to time $t$. Form $G=F_{-,b}^{-1}F_{+,b}$ at the northern turning circle $b$. Suppose an increasing smooth circle diffeomorphism $h$ conjugates $G$ to translation by $\omega$, with $\omega/L$ irrational. For differentiably varying speeds and simple turning circles with common smooth germs, put
$$
J_\pm(t,\theta)=\partial_\theta(h\circ F_{\pm,t}^{-1})(\theta).
$$
The derivative of the lifted rotation displacement is
$$
D\omega=L^{-1}\iint(J_+^2\,\delta c_+-J_-^2\,\delta c_-)\,d\theta\,dt .
$$
Here $\delta c_\pm$ vary the speeds at fixed material coordinates. For $c_\pm=-(P\pm\sqrt{-k})/Q$, the direct coefficient of $\delta k$ is $(J_+^2+J_-^2)/(2Q\sqrt{-k})$. A physical column includes the variations of $P$ and $Q$ as well.

In fact $W_\pm=\delta F_\pm/F_\pm'$ has integral $\int(\delta c_\pm\circ F_{\pm,t})/F_{\pm,t}'\,dt$ for fixed endpoints. Differentiating $F_-\circ G=F_+$ gives $\delta G=G'W_+-W_-\circ G$. In the fixed coordinate $h$, the perturbed map is $y+\omega+\lambda d(y)+o(\lambda)$. Its invariant probabilities converge weakly to normalized Lebesgue measure by unique ergodicity at $\lambda=0$. Integrating the lifted displacement gives $D\omega=L^{-1}\int d(y)\,dy$. Now $h'(G)G'=h'$, and changing angular variable at time $t$ gives the formula. A moving terminal endpoint cancels because both speeds there agree. A moving initial endpoint changes the section by conjugacy. The speed derivative at a moving simple root is integrable, and truncated differentiation yields the stated limit.

For effective frequency tuning write $G_p\circ v-v\circ T_\alpha=E$ with inverse conjugacy $v$. Setting $\delta v=v'U$ gives the linearized conjugacy term $(v'\circ T_\alpha)(U-U\circ T_\alpha)+E'U$. The average selects a parameter correction if $\langle\partial_pG_p(v)/(v'\circ T_\alpha)\rangle$ stays away from zero. A closed nonlinear problem requires this average in the same finite Schur complement as the geometric rows.

## Turning coordinates and the finite endpoint derivative

Use the self-adjoint centered operator and the off-solution correction in [R476](../results/R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md). On either negative half-band $\phi$ and $\sigma$ are the mean angle and the inward-oriented half-difference of the transported labels. Set $\xi=(3\sigma/2)^{2/3}$. With exact conjugacy the halves meet at $\xi_c=(3T/4)^{2/3}$ for $T=-\omega/2$. The signed principal density and its half-density logarithm are $a=\sqrt{-K}/(W\sqrt{\xi})>0$ and $\ell=\log\sqrt a$. The normalized equation on the negative side has potential
$$
{\cal V}=-\ell_{\xi\xi}-\ell_\xi^2+\xi(\ell_{\phi\phi}+\ell_\phi^2)
 -{\operatorname{sgn}(B_{\theta\theta})w^2V\over{\cal J}a},
\qquad V=2K/W^{3/2}+3F/W^{5/2}.
$$
The Jacobian is $\mathcal J=|\partial(\xi,\phi)/\partial(\tau,\theta)|$. Components of $B$ are in the orthonormal material frame. Equivalently the final term is $w^4\sqrt W B_{\theta\theta}V(\xi/k)/(\phi_\theta^2-\sigma_\theta^2)$. The ratio $\xi/k$ has a regular root limit. For evaluation on the frame trial, the observer takes $W$ to be its squared normal support and inserts the zero-residual frame expressions. For a single-valued scalar trial the actual $F$ and $B$ must be supplied.

Write $s$ for conformal distance from the chosen root into the band. With velocities $c\mp\sqrt s\,d$, $d>0$, the transported labels satisfy
$$
\phi_s=-c\phi_\theta+\sqrt s\,d\sigma_\theta,\qquad
\sigma_s=-c\sigma_\theta+\sqrt s\,d\phi_\theta .
$$
At the root $\phi=h_e$ and $\sigma=0$. Put $\psi=\sigma/s^{3/2}$. Writing Taylor coefficients with subscripts $0,1$, direct comparison gives
$$
\phi_1=-c_0h_e',\qquad \psi_0=2d_0h_e'/3,\qquad
\psi_1=2(d_0\phi_1'+d_1h_e'-c_0\psi_0')/5 .
$$
Thus $\xi=s(3\psi/2)^{2/3}$ and
$$
\ell=\tfrac14\log(-k/s)-\tfrac12\log w-\tfrac12\log W-\tfrac16\log(3\psi/2).
$$
The endpoint derivative at fixed $\phi$ is $l_1(\phi)=(\ell_s+c_0\ell_\theta)/(d_0h_e')^{2/3}$ in initial angle coordinates. Integration by parts gives the exact regularized identity
$$
-\int_0^{\xi_c}{\ell_{\xi\xi}\over\sqrt\xi}\,d\xi
={l_1-\ell_\xi(\xi_c)\over\sqrt{\xi_c}}
-\tfrac12\int_0^{\xi_c}{\ell_\xi-l_1\over\xi^{3/2}}\,d\xi .
$$
The angular average of $\ell_{\phi\phi}$ vanishes.

## Physical frequency and average first phase

At the common midsection the Airy phase on each half is $\zeta+\pi/4-5/(72\zeta)+O(\zeta^{-2})$, where $\zeta=nT/2$ and physical frequency $n=mj$. The extra midsection term $-1/(2\xi_c)$ in the two-sided radial derivative cancels the two Airy amplitude derivatives. The forward first Born phase of a scalar potential on one half is its integral against $d\xi/(2n\sqrt\xi)$ along the ray. A constant potential has the same sign by the exact translation of the Airy argument. Averaging over the straight angular label gives
$$
 b=-{1\over\pi m}\left({1\over2}\sum_e\int_0^{\xi_c}
     {\langle{\cal V}_e(\xi,\cdot)\rangle\over\sqrt\xi}\,d\xi-{5\over18T}\right).
$$
In fact the phase equation $nT+\pi/2+B/n\in\pi\mathbb Z$ is $j\alpha+b/j\in\mathbb Z+1/2$ for $\alpha=-mT/\pi$ and $b=-B/(\pi m)$. Use of this quantity in the inverse requires justification of the whole reflection operators, elimination of the variable angular phase, an effective remainder on Sobolev spaces, and the finite Schur inverse. The coordinate and matching conventions are in [Hu, (7.33)–(7.38)](https://hexagonmath.org/pdf/2611.00534v1#page=74). The Airy expansions are in [DLMF §9.7](https://dlmf.nist.gov/9.7).

## Floating observations

The inputs are the [nine-mode seed](2026-12-06-e68bc6c3-amplitude-weak-germ-threefold-9-seed.json) and the [smooth metric kernel](2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-kernel.mjs). The roots are at material radii $1.0019865876$ and $1.5927633583$, with respective inward slopes $dk/ds=-20.29551589,-2.222106696$. For 144 angular labels and 36 sine coefficients in the conjugacy fit, the rotation estimate was $-.65399466$, its fitted derivative was between $.6361$ and $2.4878$ and the real conjugacy residual was $.00016661$ radians. The minimum sampled absolute support on the negative band was $.80471$ at $O_z=2.1088000965023674$. The minimum sampled $Q$ was $.38668$.

At the roots $\ell_\xi$ ranged from $-.4740$ to $-.3789$ and from $-3.2022$ to $-2.5650$. The small remaining root interval in the regularized quadrature is extended using its closest value in $\sqrt\xi$. Refining both cutoffs gives the following estimates.

| Lower fraction of $\xi_c$ | $.014$ | $.006$ | $.002$ | $.0008$ | $.00025$ |
|---|---:|---:|---:|---:|---:|
| Estimated $b$ | $.62611$ | $.68197$ | $.69665$ | $.69919$ | $.70012$ |

A nearby target is $\alpha=-(587+\sqrt5)/902$, with $451\alpha^2+587\alpha+191=0$. The R475 half-integer cancellation set remains $(2\mathbb Z+1)/(4\sqrt5)$. At the finest value in the table its nearest member is $7/(4\sqrt5)\simeq .782624$. An interval certificate at the exact target remains open, as does the global nonlinear scalar equation.

From the directory containing the note, the [extractor](2026-12-06-e68bc6c3-threefold-two-turn-spectral-phase-extract.mjs) and [observer](2026-12-06-e68bc6c3-threefold-two-turn-spectral-phase-observer.py) may be run with Node, NumPy and SciPy.

~~~sh
prefix=2026-12-06-e68bc6c3
node $prefix-threefold-two-turn-spectral-phase-extract.mjs . /tmp/threefold-phase-field.json 12 "$prefix-amplitude-weak-germ-threefold-9-seed.json" 3
OPENBLAS_NUM_THREADS=1 python3 $prefix-threefold-two-turn-spectral-phase-observer.py /tmp/threefold-phase-field.json 144 36 3 2.1088000965023674 .014 .006 .002 .0008 .00025
~~~
