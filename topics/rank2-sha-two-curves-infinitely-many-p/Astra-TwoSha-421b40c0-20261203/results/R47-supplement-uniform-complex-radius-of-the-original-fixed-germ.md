# R47 supplement. Uniform complex radius for the original fixed Gaussian difference series

**已证明。** Let $b=1$ or $3$ be the reference marking for $d=137$ or $219$; use the original coordinate $t$ of $E_t:y^2=x^3-b^2x+t$, $B,T,X=T/B$ and $H_\alpha$ as in [R44](R44-fixed-gaussian-difference-equation-and-original-moving-hecke-trace.md), [R46](R46-complex-transcendence-of-the-fixed-gaussian-difference-germ.md), and [R47](R47-large-prime-arithmetic-size-and-infinite-gaussian-difference-rank.md). At each complex embedding, in the usual unweighted absolute value, the André radius of meromorphic uniformization has the lower bound
$$
 R_{\infty}(H_\alpha)\ \ge\ \frac{b^3\Gamma(1/4)^4}{6\sqrt3\,\pi^2}
                           \ >\ \frac{2\pi b^3}{3\sqrt3}>1.       \tag{1}
$$
The estimate is simultaneous in the choice of the fixed Gaussian multiplier and independent of an assumption about the usual primary groups.

Put $d_0=2b^3/(3\sqrt3)$. The smooth base of the Weierstrass family is $\mathbf P^1-\{-d_0,d_0,\infty\}$, as follows from the discriminant. Use the modular lambda function in **Tang's convention** $\lambda_T=\theta_{00}^4/\theta_{01}^4$, and $u=1/\lambda_T$. Then $u:\mathfrak H\to\mathbf P^1-\{0,1,\infty\}$ is a universal covering, $u(i)=1/2$, and
$$
          |u'(i)|=\frac{\pi}{4}\theta_{00}(i)^4
               =\frac{\Gamma(1/4)^4}{16\pi^2}.
$$
Indeed Tang §3.2.5 and the proof of Lemma 6.2.2 give precisely this derivative of the *reciprocal* modular function at $i$; the superscript $^{-1}$ there means reciprocal, as also follows from the displayed theta quotient and $\lambda_T(i)=2$. Since $\theta_{00}(i)=\sum_{n\in\mathbf Z}e^{-\pi n^2}>1$, the left-hand derivative exceeds $\pi/4$.

On the unit disk write $\varphi(z)=d_0(2u(i(1+z)/(1-z))-1)$. This is a universal covering of the actual smooth $t$-base with $\varphi(0)=0$ and $|\varphi'(0)|=4d_0|u'(i)|$. The use of lambda here uniformizes the base as a thrice punctured sphere. It does not identify $u$ with the period map of $E_t$.

Pull the actual smooth elliptic family back along $\varphi$ and transport its marked period basis on this simply connected disk. Its holomorphic elliptic period map $\tau_E$ lands in $\mathfrak H$ by the Riemann bilinear relations, with $\tau_E(0)=i$ after fixing the initial orientation. All the fixed finite level markings lift on the disk. The R27 comparison $c_0X=(\tau_E-i)/(\tau_E+i)$ in its actual frame continues along it by the identity theorem for meromorphic functions, with the same nonzero $c_0$. Indeed $B$ and $T$ are single-valued analytic solutions of the pulled-back Gauss–Manin equation away from the removed singular fibers. In particular $|c_0X|<1$ throughout the disk.

Write $g(X)=B F_\theta=\sum\kappa_m X^m$. In the normalized variable $Z=c_0X$, $g=f(\tau_E)/(k(0)(1-Z))$ is analytic on the full Cayley disk, since $f$ is a holomorphic cuspidal modular form. For $\gamma=\alpha/\bar\alpha$ or its inverse, the same angular series with its $m$-th coefficient divided by $\gamma^m-1$ is analytic on this disk. To see this it suffices that $|\gamma^m-1|^{-1}$ has subexponential growth. For the fixed nontorsion algebraic number on the unit circle, choose $\gamma=e^{i\vartheta}$, $-\pi<\vartheta\le\pi$, and an integer $k$ nearest $m\vartheta/(2\pi)$. The nonzero linear form $m\log\gamma-2k\log(-1)$ in fixed logarithms is bounded below by a negative power of $m+2$ by the Baker–Wüstholz theorem. On $|m\vartheta-2k\pi|\le\pi$ the elementary chord bound converts this to $|\gamma^m-1|\gg_\gamma(m+2)^{-C_\gamma}$. Denote the resulting analytic function by $y(X)$. Thus $y(X(\varphi(z)))/B(\varphi(z))$ is meromorphic on the entire unit disk and has, at zero, the prescribed germ $H_\alpha(\varphi(z))$. This argument works with each simultaneously conjugated theta marking and Gaussian eigenframe. Tang's Definition 3.1.3 now applies with the two functions $h(w)=\varphi(w/\varphi'(0))$ and the displayed meromorphic function at $z=w/\varphi'(0)$, on $|w|<|\varphi'(0)|$. This proves (1).

The product over all infinite places, with their degree weights, has the same lower bound in (1). Multiplication of the variable by $b^3$ has the product-formula compensating factor at the finite places over $3$ when $b=3$. The separate finite-place product, the coefficient tail and the sum of local coefficient growth rates remain required for André’s criterion.

Sources: Y. Tang, *Algebraic solutions of differential equations over* $\mathbf P^1-\{0,1,\infty\}$, Definitions 3.1.3–3.1.4, §3.2.5 and proof of Lemma 6.2.2, https://web.math.princeton.edu/~yunqingt/p-curv.pdf . A. Baker and G. Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. 442 (1993), 19–62, https://doi.org/10.1515/crll.1993.442.19 .
