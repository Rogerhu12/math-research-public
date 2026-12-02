# Eliminating both true Frenet collars from the moving annulus and recovering their entire harmonic coordinates

Suppose a closed oriented embedded torus contains the addressed genuine ribbon $P(s,u)=\gamma(s)+uB(s)$, $s\bmod L$, $|u|\le w$, $\tau=1$. The two true edges have absolute linking number two in run 46964155928, so its core is essential on every such torus. Cut at $u=0$ to obtain a connected annulus. The exterior between the two shoulder interfaces $|u|=w$ is an annulus with true arclength labels on its interfaces. A finite parent mesh whose cut passes near the true core does not automatically have these two particular interfaces. For a numerical use of the result below one must either construct those interfaces on the actual physical surface or bound its geometry and labels against them.

Use the same increasing $s$ on both rims and $y=\operatorname{arsinh}|u|$, $a=\operatorname{arsinh}w$. The two inner strips are exactly flat for every scalar Dirichlet energy because
$$
 P^*e=(1+u^2)\,ds^2+du^2=\cosh^2(y)(ds^2+dy^2).
$$
This identity holds for an arbitrary signed varying curvature of the designated unit-torsion curve. Let the harmonic measure be $H=0,1$ at the two rims, its positive capacity $C=\int|dH|^2$, and let the period-$L$ conjugate angle $p$ have degree one, with the orientation and sign as in the two-rim theorem. The angle also minimizes its Dirichlet energy in this fixed closed one-form class with free boundary values, up to one pinned additive constant. Indeed $dp$ is closed and co-closed and has zero normal component on constant-$H$ rims. Fix one physical lift of its class on the exterior for all comparisons.

## Two exact exterior variational problems

Use Fourier coefficients $\widehat f_k=L^{-1}\int_0^L f(s)e^{-i\xi_ks}\,ds$, $\xi_k=2\pi k/L$, $q=|\xi_k|$. On rim $i$ write $F_i=H$ at the zero end and $F_i=1-H$ at the one end. Let $f_i(s)=F_i(s,a)$ be its unknown exterior trace. The full Dirichlet minimization for $H$ is equivalent to minimizing the ordinary exterior energy plus
$$
  L\sum_{i=0}^1\left(\frac{|\widehat f_{i,0}|^2}{a}
      +\sum_{k\ne0}q\coth(qa)|\widehat f_{i,k}|^2\right).
$$
For any admissible exterior function fill the two strips by their unique harmonic extensions with the given traces. The mean extension is $yf_{i,0}/a$ and the nonzero modes are $f_{i,k}\sinh(qy)/\sinh(qa)$. Integration by parts on the strip, using its derivative at $a$, proves the expression. Conversely every other filling costs its harmonic energy plus the zero-trace Dirichlet energy of the difference. This also proves equivalence for weak $H^1$ traces in $H^{1/2}$.

For $p=s+v_i(s,y)$, write $v_i(s)=p(s,a)-s$ in the chosen lifts. There is a Neumann condition at $y=0$, since the boundary angle is free. Its mean is constant throughout the strip and its nonzero periodic modes extend as $\widehat v_{i,k}\cosh(qy)/\cosh(qa)$. Thus the other full minimization is the exterior angle energy plus
$$
   2La+L\sum_{i=0}^1\sum_{k\ne0}q\tanh(qa)|\widehat v_{i,k}|^2 .
$$
The baseline $2La$ comes from the degree-one coordinate $s$ on the two strips; its cross term against a periodic derivative integrates to zero. These formulae compute the two independent minimizing fields on the actual moving exterior while preserving the whole true collars exactly. Merely deleting a layer of elements and assigning Dirichlet data for $p$ at its outer boundary would change that problem.

For an exterior finite element discretization, let a periodic real nodal trace $v$ be piecewise linear **in the true $s$**, with slopes $m_j$ and jumps $j_i=m_i-m_{i-1}$ at the addressed nodes $s_i$. Then
$$
 \widehat v_k=-\frac{\sum_i j_i e^{-i\xi_k s_i}}{L\xi_k^2}\quad(k\ne0).
$$
It follows from periodic integration by parts twice, with the second derivative a signed sum of atoms. The mean is the exact trapezoid integral in those arclength nodes. Let $D$ be the slope-jump matrix of this actual nonuniform trace mesh, $n$ its vertex count and $K\ge1$ the largest retained positive mode. Write $S_{D,K}$ and $S_{N,K}$ for the retained *energy forms* with both signs of $k$ and the exact relevant mean. On the same real nodal traces their remainders are positive semidefinite. With $q_1=2\pi(K+1)/L$ they satisfy
$$
 0\preceq S_D-S_{D,K}\preceq
   \frac{L^2\coth(q_1a)}{8\pi^3 K^2}\,nD^TD,\qquad
 0\preceq S_N-S_{N,K}\preceq
   \frac{L^2}{8\pi^3 K^2}\,nD^TD .
$$
Indeed $|\widehat v_k|\le\|Dv\|_1/(Lq^2)$, $\sum_{k>K}k^{-3}\le1/(2K^2)$, $q\coth(qa)\le q\coth(q_1a)$ and $q\tanh(qa)\le q$. For the affine trace $p-s$ apply the quadratic upper to that periodic residual, including its fixed lift. These are certified truncation bounds for the stated finite trace representation. The actual exterior metric, angular interpolation, finite element solution and the variational discretization still have independent errors. A Galerkin upper for capacity can be obtained from an admissible trial; a lower for the *continuum* does not follow just from the finite-dimensional stiffness lower.

## All Fourier modes of both physical charts on a protected substrip

The maximum principle gives $0\le F_i\le1$. The interior average flux through each true rim equals $C$ in the positive inward convention for $F_i$. Consequently $\widehat f_{i,0}=Ca/L$ on both shoulders. Define $\nu_{i,k}=\widehat f_{i,k}/\widehat f_{i,0}$. This makes $\nu_{i,0}=1$, and the positivity of $f_i$ gives $|\nu_{i,k}|\le1$ **independently of the unknown capacity or global conformal multiplier**. Put $Z_i=LF_i/C$, measured inward from the corresponding flat end; the absolute height is $Z_0$ at the bottom and $L/C-Z_1$ at the top. There is one real constant $d_i$ for the chosen lift of each rim. On the actual strip the formulas are
$$
\begin{aligned}
 Z_i(s,y)&=y+a\sum_{k\ne0}\nu_{i,k}
                \frac{\sinh(qy)}{\sinh(qa)}e^{i\xi_ks},\\
 p_i(s,y)&=s+d_i+a\sum_{k\ne0}\frac{q}{i\xi_k}\nu_{i,k}
                \frac{\cosh(qy)}{\sinh(qa)}e^{i\xi_ks}.
\end{aligned}
$$
The first identity follows from the Dirichlet extension. The conjugate identities $\partial_s p_i=\partial_y Z_i$, $\partial_y p_i=-\partial_s Z_i$ give the second, including its constant mean difference from $s$. The orientation flip between the two inward charts is already absorbed by $F_1=1-H$. The difference of $d_0,d_1$ comes from the actual globally lifted angle and cannot be assigned twice.

For every fixed $0\le b<a$ let $r=\exp(-2\pi(a-b)/L)$, $b_1=\exp(-4\pi(K+1)a/L)$. Each of the two coordinates on $0\le y\le b$ has a uniform tail after mode $K$ at most
$$
 E_0=\frac{4a}{1-b_1}\frac{r^{K+1}}{1-r}.
$$
Each of its first partial derivatives has a tail at most
$$
 E_1=\frac{8\pi a}{L(1-b_1)}
      \frac{r^{K+1}[(K+1)-Kr]}{(1-r)^2}.
$$
In fact either hyperbolic numerator divided by $\sinh(qa)$ is at most $2e^{-q(a-b)}/(1-e^{-2qa})$. Sum over both signs, and for derivatives insert the factor $q$. These estimates apply to the *true harmonic measure* even if the exterior has only weakly regular boundary traces, since on a strict substrip the series and its derivatives converge absolutely. For two true carriers the difference of their unexplored coordinate tails is bounded by $2E_0$ and of each entry in their derivative matrices by $2E_1$. A comparison right up to $y=a$ must control the actual outer traces separately. In particular a macroscopic witness on $|u|=w$ cannot be moved into a strict substrip without subtracting the real endpoint relocation allowance or proving protection to the original label.

Suppose throughout an interval that the two true capacities agree and use the prescribed material shift $\ell(t)$ and the single global chart translation $\theta(t)$. In these formulas comparison with the source true ribbon replaces every $\nu_{i,k}(t)$ by $e^{i\xi_k\ell(t)}\nu_{i,k}(t)$, and the real constant on each rim by $\ell(t)+d_i(t)-d_i(0)-\theta(t)$ modulo $L$. Equality of all these normalized traces and constants is equivalent to complete chart equality on either entire open protected strip in the respective inward coordinates. Sufficiency follows by substitution, including at the actual outer endpoints by the appropriate continuous boundary limits. Necessity on any nonempty open substrip follows by Fourier uniqueness, since the hyperbolic multipliers for nonzero modes are strictly positive in its interior. Finite traces and the explicit $E_0,E_1$ therefore bound the mismatch on an entire positive-width substrip. The relative constant, capacity and the exterior's complete translated metric are additional equations. Matching only the two strip responses has no implication of a whole closed isometric motion.

For a currently evolving family, the exterior can differentiate the shoulder-trace coefficients instead of taking geometric derivatives of a pointwise rim normal flux. In actual fixed $s$ labels the moving Fourier residual uses $\dot\nu_{i,k}+i\xi_k\dot\ell\,\nu_{i,k}$. Its physical phase speed is $\dot\ell$, whereas the bulk harmonic density modes are transported with the lifted harmonic angle speed $\dot\theta$. Only the two constant matching rows connect these two rates. Assuming the shoulder parametrization itself is fixed on the genuine ribbon, the two strip operators above are independent of the changing exterior and contribute no shape derivative. They still belong in each full linearized elliptic solve and each adjoint. This uses the existing moving-area bulk derivative without rebuilding a material grid inside either exact collar.
