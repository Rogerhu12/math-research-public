# The exterior Euler formula and the radial sequences of one fixed theta germ

Let $C=\sigma^{90}R=s_{225}$ be the original marked target section on $E_1$. In its Néron additive coordinate define the fixed formal series
$$
                      H(Z)=\sum_{n\ge1}\frac{D^nC(0)}{n}Z^n .
                                                                    \tag{1}
$$
The section and coordinate are fixed in characteristic zero. In the original model its coefficients are rational: the polynomial in $x^3$, the Néron Weierstrass series, and the reduced hexagonal sigma expansion have rational coefficients. The series uses the Hurwitz derivatives themselves.

At an ordinary prime $p=\pi\bar\pi$, put $\alpha=\pi/\bar\pi$, $\kappa=\eta_{\pi,C}/\bar\pi$ and $W=\Omega\alpha$, with the same Igusa period and connected Euler normalization as in [the exact opposite-ray formula](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). Let $\mu$ be the whole original bounded measure, $\nu=\mu|_{\mathbf Z_p^\times}$. Its total mass and that of $\nu$ vanish, and $\mu|_{p\mathbf Z_p}=\kappa[\alpha]_*\mu$. Write $N(\beta)$ for the full logarithmic integral divided by $\kappa$ in [the Cauchy deformation](2026-12-10-the-actual-cauchy-singularities-and-their-distance-from-the-algebraic-division-logarithms.md). Its value $N(0)$ is the native tangent times $\log_p(1+p)/\kappa$.

## Values on both sides with one logarithm branch

At this prime, (1) has the following particular extension of its values:
$$
 H_p(z)=-\int_{\mathbf Z_p}\log_p(1-xz/\Omega)\,d\mu(x),\quad
 z\notin\{\Omega/x:x\in\mathbf Z_p\setminus\{0\}\}.                 \tag{2}
$$
Here $\log_p p=0$. For each indicated finite $z$, the argument is bounded away from zero on the compact integration set, and the function of $x$ is continuous. Thus (2) uses a single continuous logarithm branch, including on different residue disks. For $|z|_p<1$ the uniformly convergent logarithm series gives (1), since $\int x^n d\mu=\Omega^n D^nC(0)$. Locally the derivative is the Cauchy transform; the value itself is fixed by (2), not by an unspecified choice of constants for local primitives.

In particular (2) is defined for **every finite $z$ algebraic over $\mathbf Q_p$**, since $\Omega$ is not algebraic over $\mathbf Q_p$. For the section in its rational marking its value belongs to $\mathbf Q_p(z)$. Indeed any $\sigma\in\operatorname{Gal}(\overline{\mathbf Q}_p/\mathbf Q_p)$ acts on $\Omega$ by a scalar $\lambda_\sigma\in\mathbf Z_p^\times$. Comparing moments gives $\sigma\mu=[\lambda_\sigma]_*\mu$. Polynomial approximation, or the Mahler basis on $\mathbf Z_p$, gives this equality of bounded measures from all moments. Hence $\sigma H_p(z)=H_p(\sigma z)$ in (2). The fixed-field assertion for the completed algebraic closure is the Ax–Sen–Tate theorem. Equivalently one can work in the completed maximal unramified extension composited with $\mathbf Q_p(z)$ and take the corresponding Frobenius invariants. This is a local finite-field-of-definition assertion for each input, not algebraicity over the global rationals.

For $z=1/(\alpha\beta)$ split (2) over the unit and inner balls. When both sides are defined this gives
$$
                      \kappa N(\beta)=-H_p(z)+\kappa H_p(\alpha z).
                                                                    \tag{3}
$$
Indeed $1-xz/\Omega=(-z/\Omega)(x-W\beta)$ and the extra scalar logarithm vanishes after integration against $\nu$. At $|\beta|_p>p$ both right-hand evaluations are in the disk of convergence of (1). Consequently this exterior branch is given by the single, fixed series
$$
        \kappa N(\beta)=
        -\sum_{n\ge1}\frac{D^n C(0)}n
                 \big(\alpha^{-n}-\kappa\big)\beta^{-n}.              \tag{4}
$$
All Igusa periods cancel in (4). Formula (3) continues to hold at every nonzero algebraic $\beta$ even where (4) diverges, as an identity between the integrals on their prescribed logarithm branch. In particular its limit as $\beta\longrightarrow0$ through algebraic arguments is $\kappa N(0)$. The two individual $H_p$ values need not have individual limits.

## Exact radial error and the original zero test

Fix any $0\ne z\in\overline{\mathbf Q}_p$ and put
$$
                 z_h=\alpha^{-h} z,\qquad H_h=H_p(z_h).
$$
These values all belong to the same local number field $\mathbf Q_p(z)$. Let $r_p$ be the least positive integer $n$ with
$$
                         I_{-n}=\int_{\mathbf Z_p^\times}x^{-n}\,d\nu(x)\ne0.
$$
For every sufficiently large split $p$ one has $6\mid r_p$ and $6\le r_p\le p-7$. Rotation invariance makes all moments vanish outside multiples of six, and $I_{-(p-7)}$ is a unit since its reduction equals the sixth positive moment $35\cdot6!\,\Omega^6$. On the inner parameter disk the defining integral has Taylor expansion
$$
              \kappa N(\beta)
              =\kappa N(0)-\sum_{n\ge1}\frac{(W\beta)^n}{n} I_{-n}.
$$
Taking $\beta=\alpha^{h-1}/z$ gives a convergent identity for all sufficiently large $h$:
$$
      H_h-\kappa H_{h-1}
           =-\kappa N(0)
               +\sum_{n\ge1}\frac{I_{-n}}n
                              \left(\frac{\Omega\alpha^h}{z}\right)^n.
                                                                    \tag{5}
$$
Since the moments are bounded, $r_p$ gives the unique leading term for large $h$. In particular the error has exact valuation
$$
 v_p\!\left(H_h-\kappa H_{h-1}+\kappa N(0)\right)
          =r_p\big(h-v_p z\big)+v_p(I_{-r_p}/r_p).                  \tag{6}
$$
This proves an equivalent convergence test using one and the same globally defined formal series and a single nonzero algebraic starting value:
$$
             N(0)=0
          \quad\Longleftrightarrow\quad
             \big(\kappa^{-h}H_p(\alpha^{-h}z)\big)_{h\ge0}
                                  \text{ converges in }\mathbf Q_p(z). \tag{7}
$$
If $N(0)=0$, the increments have valuations given by (6) because $\kappa$ is a unit. Conversely if $N(0)\ne0$, their absolute values eventually equal the nonzero constant $|N(0)|_p$. Thus convergence at any one nonzero algebraic starting point is equivalent to convergence at every such point. Without a zero assumption set $L=-\kappa N(0)/(1-\kappa)$; here $\kappa\ne1$ since $\eta_{\pi,C}$ has finite order and $\bar\pi$ has complex absolute value $\sqrt p$. Then $\kappa^{-h}(H_h-L)$ always converges, by the same estimate. Determining whether the subtraction of this constant is necessary at infinitely many primes remains the original problem.
