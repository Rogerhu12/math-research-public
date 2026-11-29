# Continuous radial metric variations pay an entire quadratic and linear resonance tail

**Proved.** In the waist-normalized arithmetic sphere with $\alpha=1+1/(2d),\ d\ge2,\ m=d(1+4j)$, the linear metric-parameter moments have controls for every real sequence
$$
 R_m=c_2m^2+c_1m+O(1).
$$
The principal perturbation is compactly supported, even and continuous. The additive perturbation is compactly supported, even and bounded. The $O(1)$ remainder is arbitrary, including the finitely many first rows. This establishes the radial control budget for symbol-sized data of the displayed form. The nonlinear cubic residual still needs its own symbol estimate after division by its seed Fourier coefficients.

The complete continuous weighted-moment right inverse used below is [proved here](R150-supplement-continuous-principal-radial-control-for-all-weighted-moments.md).

Write $q=1-\alpha^2\operatorname{sech}^2x,\ k=\operatorname{sech}^2x/4$. The normalized even mode solves $y''=(m^2q+k)y,\ y(0)=1$, with decay at both ends. In $x$ variables a pair of perturbations $(v_2,v_0)$ gives the moment $\int(m^2v_2+v_0)y^2\,dx$. Compact supports allow interchange with the $dt=\operatorname{sech}^2x\,dx$ convention by a smooth factor.

## A real linear-in-$m$ row at a turning latitude

Let $x_*=\operatorname{arcosh}\alpha,\ \zeta(x_*)=0,\ \rho=\zeta'>0$, using the increasing Langer coordinate $\zeta\rho^2=q$ on $0\le x<\infty$. Its explicit definition is $|\zeta|^{3/2}=(3/2)|\int_{x_*}^x\sqrt{|q|}\,dx|$, with the sign of $x-x_*$. Set $Y=\sqrt\rho\,y$. Then
$$
 Y_{\zeta\zeta}=(m^2\zeta+\psi)Y,\qquad
 \psi=k/\rho^2+\rho''/(2\rho^3)-3(\rho')^2/(4\rho^4),
$$
where primes of $\rho$ are $x$ derivatives. The simple zero of the analytic $q$ makes $\rho$ positive and smooth through $x_*$. At infinity $q=1+O(e^{-2x})$ with differentiated bounds, $\zeta\asymp x^{2/3},\rho\asymp x^{-1/3}$, and the formula gives $\psi=O(\zeta^{-2})$. In particular $\int_{\zeta(0)}^\infty|\psi(v)|\,|v|^{-1/2}dv<\infty$.

Here are uniform error bounds sufficient for the turn calculation. Let $U$ be the recessive solution normalized to $\mathrm{Ai}(m^{2/3}\zeta)$ at plus infinity, and put
$$
 E_m(v)=(1+m^{2/3}|v|)^{-1/4}\exp[-(2m/3)v_+^{3/2}].
$$
Then $U=\mathrm{Ai}(m^{2/3}\zeta)+O(m^{-1}E_m)$; also $U_\zeta=m^{2/3}\mathrm{Ai}'(m^{2/3}\zeta)+O(m^{-1}m^{2/3}(1+m^{2/3}|\zeta|)^{1/2}E_m)$. To verify, use variation of constants from infinity with kernel $\pi m^{-2/3}[\mathrm{Ai}(m^{2/3}\zeta)\mathrm{Bi}(m^{2/3}v)-\mathrm{Bi}(m^{2/3}\zeta)\mathrm{Ai}(m^{2/3}v)]$, $v\ge\zeta$. The ordinary real Airy function and derivative bounds follow from their standard large-argument expansions and compactness on a bounded interval. After dividing the output by $E_m(\zeta)$ and multiplying the input by $E_m(v)$, the absolute kernel is at most $C m^{-2/3}(1+m^{2/3}|v|)^{-1/2}$. The growing exponential never causes a loss since $v\ge\zeta$. Its integral against $|\psi|$ is $O(m^{-1})$ by the preceding weighted integrability. The resulting contraction for large $m$ yields the first error; differentiating the same kernel gives the second with its stated derivative envelope. The needed Airy expansions can be found in F. W. J. Olver, [Airy and related functions, §9.7](https://dlmf.nist.gov/9.7).

Write $Y=N_m U$. The elementary well action is $\int_0^{x_*}\sqrt{-q}\,dx=\pi(\alpha-1)/2=\pi/(4d)$, by $u=\sinh x$ and the sine substitution. Thus the oscillatory Airy phase at the waist is $m\pi/(4d)+\pi/4=\pi/2+j\pi$. The waist normalization and the negative-argument Airy expansion give $N_m^2=\pi\sqrt{-q(0)}\,m^{1/3}(1+O(m^{-1}))$. At the turn the derivative correction in physical $x$ is removed exactly by
$$
 yy'+{\rho'\over2\rho}y^2=Y\,Y_\zeta
 =\pi\sqrt{-q(0)}\,\mathrm{Ai}(0)\mathrm{Ai}'(0)\,m+O(1).
$$
The coefficient of $m$ is nonzero.

Choose a real smooth compactly supported function $\phi$ on the closed half-line $[x_*,\infty)$ satisfying
$\phi(x_*)=0,\ \phi'(x_*)=1,\ \phi''(x_*)=-\rho'(x_*)/\rho(x_*)$.
On this half-line define $v_2=2\phi'q+\phi q'$, $v_0=2\phi'k+\phi k'-\phi'''/2$. Extend by zero on $[0,x_*)$ and by even reflection. The principal perturbation is Lipschitz through the turn since $q(x_*)=\phi(x_*)=0$, and $v_0$ is bounded. Direct differentiation shows
$$
 [\phi(m^2q+k)y^2-\phi(y')^2+\phi'yy'-\phi''y^2/2]'
       =(m^2v_2+v_0)y^2
$$
on the half-line. Integration at the two turns therefore gives $-2\pi\sqrt{-q(0)}\,\mathrm{Ai}(0)\mathrm{Ai}'(0)\,m+O(1)$. The compact control is expressed in real geometric coordinates with no singular measures.

## Completing all rows

For a quadratic leading term, choose a smooth even principal test supported strictly within the oscillatory belt whose leading nonoscillatory WKB mean is one. The first Volterra correction to $y$ is sine divided by $m$; its cross term in $y^2$ is oscillatory and integrating against the smooth test makes it $O(m^{-2})$ or smaller. The leading cosine also integrates rapidly. Thus its principal row equals $m^2+O(1)$ by the expansion in the weighted moment result. Subtract the two fixed tests times their scalar coefficients. The remaining bounded rows $r_m$ satisfy $(r_m/m^2)\in\ell^2_1$. The proved $H^1$ right inverse gives a further continuous principal coefficient paying them all exactly. For actual small parameter changes, $q+v_2$ is continuous and $h''=(k+v_0)h$ has a $C^1$ solution, so $P=h^4(q+v_2)$ is continuous as required for the reference rotational $C^2$ immersion. This linear control statement gives no convergence or finite stroke by itself.