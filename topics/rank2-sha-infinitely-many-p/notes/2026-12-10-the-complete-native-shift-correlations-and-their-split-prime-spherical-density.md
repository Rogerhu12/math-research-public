# The complete native shift correlations and their split-prime spherical density

Let $p>5$ be a sufficiently large inert prime in $K=\mathbf Q(\delta)$, $\delta^2=-3$. Use the two individual old vectors $\phi=\phi_\pm$ in $\pi_{144}^B$, at the true principal level $180$ of the definite quaternion algebra of discriminant $3$. The right old toric character of $\phi_\pm$ is $\vartheta^{\pm1}$, with $\vartheta=\eta_{22500}/\eta_{225}$ on units. This is the actual order-three character in [the complete oriented Mellin transform, (2) and (7)](2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md). Write $A$ for the mean squared norm of $\phi$ on the norm-one old fiber, $m=(p+1)/6$, $e=2h-1$. The native tame sum is
$$
 B_h(j)=\frac1{p+1}\sum_{\epsilon\in\mu_{p+1}}
       \phi(s_h(x_0\epsilon g^{-j})),\qquad
 g=\frac{1+p\delta}{1-p\delta},\quad j\in\mathbf Z/p^e .
$$
Here $s_h(x)$ is the original old state of the even vertex at distance $2h$ on the path to $x$; in the integral model it is represented by the primitive norm-$p^{2h}$ quaternion divided by $p^h$. We keep the same Teichmüller initial point $x_0$ of norm $-1$ and the original kernel $(x,1)$. The preceding [native Gram theorem](2026-12-10-the-native-tame-projection-on-every-wild-cylinder-and-its-exact-limiting-gram-mass.md) proves the product law for the $m$ representatives of $\mu_{p+1}/\mu_6$ and gives the limit $A/m$ at zero shift.

### Integral rational translates

Set
$$
 b=(1+p\delta)/2,\qquad d=N b=(1+3p^2)/4,\qquad e_\ell=v_\ell(d).
$$
The trace $b+\bar b=1$ gives coprime ideals $(b),(\bar b)$. The integer $d$ is odd, and $3,5,p$ do not divide it. At $5$, use that $3p^2+1$ is nonzero for either nonzero quadratic residue. Every prime dividing $d$ is split: an inert or ramified factor would divide both ideals. Thus all primes of this correspondence are away from the original old level and the study prime.

Use $D_b$ for the embedding of the torus element $b$ and write $D_b^{(p)}$ for its finite idelic components away from $p$, with identity at $p$. On the boundary $D_{b,p}^{-k}$ induces multiplication by $g^{-k}$. At a CM point $t_j u_h$, where $t_j$ is in the torus and $u_h$ is supported at $p$, the two points
$$
 D_{b,p}^{-k}t_j u_h,\qquad t_j u_h(D_b^{(p)})^k
$$
agree in the definite adelic quotient. Indeed multiply the first on the left by the principal element $D_b^k$; the away components commute with $u_h$. This is an exact transfer of the shift $j\mapsto j+k$, including its action on every old unit.

Define $\Phi_\ell(0)=1,\ \Phi_\ell(1)=a_\ell(f_{144})/(\ell+1)$ and
$$
       \ell\Phi_\ell(n+1)=a_\ell(f_{144})\Phi_\ell(n)-\Phi_\ell(n-1)
       \quad(n\ge1).
$$
For every fixed integer $k$, in every fixed coarse wild cylinder, one has
$$
 \lim_{h\to\infty}\operatorname{avg}_{j\equiv j_*\ (p^s)}
           B_h(j)\overline{B_h(j+k)}
   = C_p(k)
   =\frac{A}{m}\overline{\vartheta(b)^{\pm k}}\,
            \prod_{\ell\mid d}\Phi_\ell(|k|e_\ell).                    \tag{1}
$$

To verify the limiting measure, take the simultaneous reciprocity translates by the $m$ tame representatives as in the native Gram theorem. Use the original vector for the first entry and its right translate by $(D_b^{(p)})^k$ for the second. For fixed $k$ both are functions at a finite compact level, so one can apply [Cornut–Vatsal, *CM points and quaternion algebras*, Definition 2.8 and Theorem 2.9](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf) to the same $p$-isogeny class. The intersection of the two levels at $\ell\mid d$ is, in split torus coordinates, conjugate to the intersection of stabilizers of two vertices at distance $|k|e_\ell$. It contains the whole diagonal unit torus and its determinant contains every $\ell$-adic unit. At the old primes $D_b$ normalizes the principal level. Thus neither the norm-component group nor the averaging orbit changes. In particular the toric units used in the Galois averaging away from $p$ stabilize the refined-level tests. The off-diagonal tame pairs still have limit zero: on each norm fiber the means of both cuspidal vectors are zero.

For each diagonal pair, the fiber average is twice the global inner product (using invariant probability and conjugating the second argument). Indeed the fiber indicator is the average over the 48 characters of the old norm group and the fiber probability multiplies the global integral by 48. Only the two self-twists $1,\chi_K$ contribute, because both vectors belong to $\pi_{144}^B$. The multiplier $\chi_K\circ N$ fixes $\phi$ and its translate, since the translating idele has norm from $K$. The same argument at $k=0$ gives $A=2\|\phi\|^2$. At the three old primes the translation has the exact toric scalar $\vartheta(b)^{\pm k}$. Elsewhere, at every $\ell\mid d$, the original compact-fixed line is spherical and has dimension one. Its normalized matrix coefficient at distance $n$ is $\Phi_\ell(n)$: average the adjacency equation at the root, then at distance $n$ where there are $\ell$ outward edges and one inward edge. All remaining local factors are one. This factorization requires no tensor factorization among the three old primes. Division by $m^2$ and summation of the $m$ diagonal terms prove (1).

### Frequency distribution and partial sums

Write $I_h(1,\chi)=p^{-e}\sum_jB_h(j)\chi(j)$. Put mass $|I_h(1,\chi)|^2$ at $\chi(1)$ on the complex unit circle. For the test $z^k$, expanding the squared transform and summing the characters enforces $j'=j+k$. Hence the moment is the unconditioned finite correlation in (1). The limiting measure divided by $C_p(0)$ has the density
$$
 w_p(\theta)=\sum_{k\in\mathbf Z}\frac{C_p(k)}{C_p(0)}e^{-ik\theta}
 \quad\text{relative to }d\theta/(2\pi).                              \tag{2}
$$
The characters of order at most $p^{e-1}$ have energy measure equal to $p^{-2}$ times the measure two levels lower, at the same points of the unit circle. This is the exact conditional mean $-B_{h-1}/p$, lifted without changing the frequency. Thus the measure restricted to characters of order precisely $p^e$ has the same limiting density when normalized by $(1-p^{-2})C_p(0)$.

There is a bound uniform in the frequency for this limiting density. At a split prime the roots $\alpha_\ell,\beta_\ell$ of $x^2-a_\ell x+\ell$ have absolute value $\sqrt{\ell}$ by the CM ideal formula. The complete spherical sum at distance $n\ge1$ is
$h_n(\alpha_\ell,\beta_\ell)-h_{n-2}(\alpha_\ell,\beta_\ell)$ with $h_{-1}=0$ and $h_n=\sum_{i=0}^n\alpha_\ell^i\beta_\ell^{n-i}$. This follows from the adjacency recurrence, with the subtraction of $\ell+1$ backtracks at $n=2$. Dividing by $(\ell+1)\ell^{n-1}$ gives
$|\Phi_\ell(n)|\le(n+1)\ell^{-n/2}$. Hence, writing $\tau(d)$ for the divisor function,
$$
 \frac{|C_p(k)|}{C_p(0)}\le d^{-|k|/2}\prod_{\ell\mid d}(|k|e_\ell+1)
        \le \left(\frac{\tau(d)}{\sqrt d}\right)^{|k|}
        \quad (k\ne0).                                                \tag{3}
$$
For all large $p$, $u_p=\tau(d)/\sqrt d<1$ and
$$
        \sup_\theta|w_p(\theta)-1|\le \frac{2u_p}{1-u_p}
                                \ll_\varepsilon p^{-1+\varepsilon}.
$$
Here we used the elementary divisor bound. Absolute convergence proves (2) from convergence against all trigonometric polynomials. In fact the density is rational in $e^{i\theta}$. The two distinct roots at each split prime give a linear combination of $(\alpha_\ell/\ell)^n,(\beta_\ell/\ell)^n$, including $n=0$. Multiplication over the finitely many primes in $d$ and geometric summation for $k\ge0$, together with conjugation for negative $k$, gives the assertion.

As an application using only the physical native coefficients, for every fixed $L\ge1$,
$$
 \lim_{h\to\infty}\operatorname{avg}_{j\equiv j_*\ (p^s)}
       \left|\sum_{a=0}^{L-1} B_h(j+a)\right|^2
  =\sum_{|k|<L}(L-|k|)C_p(k)
  =L C_p(0)w_p(0)+O\left(C_p(0)\frac{u_p}{(1-u_p)^2}\right).         \tag{4}
$$
The mean tends to zero. Translation of the fixed cylinder in the cross terms preserves (1). For the error, sum $\min(|k|,L)|C_p(k)|$ using (3). Thus the variance of consecutive partial sums has a positive linear leading coefficient for each sufficiently large $p$, even when sampled in a prescribed coarse wild cylinder.

The convergence fixes $p$, and in (4) also fixes $L$, before taking the depth limit. These estimates concern a complex spectral density of finite order characters. The ordinary integer labels entering the central signed derivative involve the entire growing interval of length $p^{2h-1}$; (4) supplies neither a uniform convergence rate at that interval nor a valuation of its first moment.
