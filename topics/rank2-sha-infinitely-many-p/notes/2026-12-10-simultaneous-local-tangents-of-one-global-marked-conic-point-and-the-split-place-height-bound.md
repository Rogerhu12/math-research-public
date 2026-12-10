# Simultaneous local tangents of one global marked conic point and the split-place height bound

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $\mathcal R=\mathcal O_K+j\mathcal O_K$ be the definite maximal order of discriminant 3. Use the actual two sections $C=s_{225}$ and $R_*=a_{22500}/a_{22500}(0)$. Let $w$ be the integer-valued function of the **whole** old state $s$ at level 180 from [the fixed quaternionic vector and its CM boundary integral, (1) and (5)](2026-12-10-the-fixed-quaternionic-coefficient-144-vector-and-its-noncritical-cm-boundary-integral.md):
$$
  w(s)=\frac{D_*}{\delta}\operatorname{ev}\rho(s^{-1})
                (C\otimes R_*-R_*\otimes C).
$$
It is extended by zero off the original special-unitary image. It is left invariant under the twelve units $H=\mathcal R^\times$. Its mean on every old norm fiber is zero; indeed the full vector is a sum of cuspidal components, all orthogonal to norm characters. It satisfies $w(1)=0$ and $A_p w=0$ everywhere for every sufficiently large inert study prime $p$. We work in this range, retaining the fixed old exclusions of the source.

### A single rational generalized Jacobian point

Let $N=\prod_{p\in P}p^{h_p}$ for a nonempty finite set $P$ of these primes, $h_p\ge1$. Write $\mathcal V_N$ for the left-unit orbits of integral quaternions
$$
 Q=\begin{pmatrix}\alpha&-\bar\beta\\ \beta&\bar\alpha\end{pmatrix},
 \qquad N\alpha+N\beta=N^2,
 \qquad Q\notin p\mathcal R\quad(p\in P).
$$
Here $N\alpha$ denotes the field norm. Both coordinates are units at every $p\in P$: reduction of the norm equation and inertness imply that divisibility of one by $p$ forces divisibility of the other. In particular there are no zero-coordinate terms. Define
$$
 x_Q=\frac{\alpha\beta}{\bar\alpha\bar\beta},\qquad
 \Omega_N=\prod_{Q\in\mathcal V_N}x_Q^{w(Q/N)}\in K^\times,\qquad
 c_{p,h}=(-p)^h(1+1/p),\qquad C_N=\prod_{p\mid N}c_{p,h_p}.           \tag{1}
$$
The notation $Q/N$ in the old state means multiplication by the inverse of $N\bmod180$. Left diagonal units preserve $\alpha\beta$; the other six interchange the coordinates up to unit multipliers of product $-1$. All twelve preserve $x_Q$. Thus (1) is a literal orbit product over $K$. The product over all integral representatives is exactly $\Omega_N^{12}$. No extraction of a root is involved. Each factor is the generalized Abel--Jacobi value of the true marked divisor $[1]+[-1]-[Q^{-1}0]-[Q^{-1}\infty]$ for the modulus $\{0,\infty\}$ on the fixed conic, as in [the marked tangent-value formula (1)](2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md).

For every $p\in P$ the simultaneous multiplicative congruence is
$$
           \Omega_N\equiv\Omega_{p^{h_p}}^{\,C_N/c_{p,h_p}}
                         \pmod {p^{2h_p}\mathcal O_{K,p}},
           \qquad \Omega_N\in1+p\mathcal O_{K,p}.                    \tag{2}
$$
To prove this, fix the right $p$-primary factor $M$ of $Q$, up to left units, with norm $p^{2h_p}$. Its kernel modulo $p^{2h_p}$ is the primitive line of $Q$ there. Such $M$ is unique up to left units by local elementary divisors, the count of vertices in the split local tree and principality of the one-sided lattice ideals. Then $Q=RM$ with $R$ integral and of norm $(N/p^{h_p})^2$. Indeed $RM=Q$ gives $R=QM^\dagger/p^{2h_p}$; its integrality at $p$ follows from equality of the right kernels and at other primes from invertibility of this denominator. Choices of $R$ in the remaining left-unit shell give all $Q$ lying above the selected $M$ exactly once. The primitivity at any other divisor of $N$ is unchanged. In particular
$$
              |\mathcal V_N|=\prod_{p\mid N}(p+1)p^{2h_p-1}
                         =N^2\prod_{p\mid N}(1+1/p).
$$

In the right-kernel chart $(1,\theta)$ one has $\theta=-\beta/\bar\alpha\bmod p^{2h_p}$. Thus $x_Q=\theta/\bar\theta\bmod p^{2h_p}$, and $x_Q\equiv x_M\bmod p^{2h_p}$ for every left factor $R$. The remaining exponent is the full **left**-sphere sum on $w$ at the old state $M/p^{h_p}$. At an inert $q$ the normalized primitive sphere of radius $2j$ acts on the entire $w$ as $c_{q,j}$: the first even eigenvalue is $-(q+1)$, and the subsequent even steps multiply by $-q$, using $A_qw=0$ and the nonbacktracking identities. The spheres at distinct primes compose because the kernel factors are coprime. This gives the first formula of (2), without projecting away any constituent of $w$.

For the second assertion fix one depth-one edge of the $p$-tree. The sum of $w$ on its $p$ even children equals $-w(1)=0$. This is the adjacency equation at the odd vertex for the full vertex function (zero on odd vertices). From every even level at least two, all grandchildren below a vertex have total $-p$ times its value: each of the $p$ forward odd vertices has even children of total minus the given even-parent value. Hence at every even depth the sum of $w$ above each depth-one edge is zero. All the $x_M\bmod p$ on that branch are equal. Their product with these exponents is one. This proves the assertion for $\Omega_{p^{h_p}}$, and then for $\Omega_N$. In particular no least common multiple of the integers $p+1$ is required to remove residual torsion.

### The simultaneous derivative and an actual integer

Use $g_p=(1+p\delta)/(1-p\delta)$ and the signed angular quotient $F_p=D_C/D_B$, with its original unit frame $B$. Put
$$
                  L(p)=-\frac{4D_*}{\delta}\log_p(g_p)F'_p(0).
$$
With the same group generator and the orientation $x_Q=\alpha\beta/\bar\alpha\bar\beta$ as in (1), the complete local readings are
$$
                \log_p\Omega_N\equiv C_N L(p)\pmod {p^{2h_p}}
                          \quad(p\in P).                              \tag{3}
$$
Indeed in [the fixed divisor series, (4)](2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md) the primitive numerator is $12\log_p\Omega_{p^h}$ for the twelve integral lifts. The same bilinear proof with $R_*$ holds in the retained range: the second section has mass one relative to $B$ at zero, and $F_p(0)=0$. In detail the signed numerator is $P_h a_h$, $P_h(0)=p^{h-1}$, $a_h(0)=0$, and changing its bounded lift by a multiple of $Y\prod_{i=1}^h\Phi_{p^{2i-1}}(1+Y)$ changes its derivative by a multiple of $p^h$. The extra reference unit has value one. This yields $\log_p\Omega_{p^h}\equiv c_{p,h} L(p)\bmod p^{2h}$ and (2) proves (3). The factor in (3) is an ordinary signed integer; the multiplicative point in (1) has received no fractional power.

In particular the single tuple of normalized logarithms $(C_N^{-1}\log_p\Omega_N)_{p\in P}$ approximates the actual tangents at all those primes, with $p$-adic precision at least
$h_p+1-\sum_{q\in P\setminus\{p\}}v_p(q+1)$.
For fixed $P$ these precisions tend to infinity with the exponents. The same holds one prime at a time on an increasing exhaustion $P_k$ if one chooses $h_p\ge k+\sum_{q\in P_k\setminus\{p\}}v_p(q+1)$. If $p\nmid q+1$ for the other primes the comparison already retains the full $h_p+1$ digits. In general the displayed cross-cost must be paid. In (3) itself no exclusions on cross-divisibility were made.

For a statement wholly in rational integers choose $y_N\in\mathcal O_K$ generating the numerator ideal of $\Omega_N$ in lowest terms. Since $\Omega_N\bar\Omega_N=1$, that ideal and its conjugate are coprime, supported at split primes, and $\Omega_N=\nu y_N/\bar y_N$ with $\nu\in\mu_6$. For each of the six possibilities fix a primitive integral generator $v_\nu$ of $\{z\in\mathcal O_K:\bar z=-\bar\nu z\}$, a free rank-one $\mathbf Z$-module. Then
$$
                  \nu y_N-\bar y_N=m_N v_\nu,\qquad m_N\in\mathbf Z.  \tag{4}
$$
At every retained inert $p$, $v_\nu$ is a $p$-unit: an element of this lattice divisible by the rational integer $p$ in $\mathcal O_K$ would also be divisible in the lattice. Also $y_N$ and $\bar y_N$ are units there. Consequently $v_p(m_N)=v_p(\Omega_N-1)=v_p(\log_p\Omega_N)$ simultaneously. Changing the generator only changes (4) by a fixed finite unit normalization, preserving these valuations. If the usual $p$-primary group is infinite at every $p\in P$, (3) yields $N^2\mid m_N$. A prime $p_0\in P$ with $L(p_0)\ne0$ instead ensures $m_N\ne0$ whenever $v_{p_0}(C_N L(p_0))<2h_{p_0}$, with exact valuation $v_{p_0}(C_N L(p_0))$ there. Thus one can retain a verified witness prime while testing the other primes with the very same integer.

### Height at all split places and a uniform bound for each fixed place

In the absolute logarithmic height,
$$
  h(\Omega_N)=\log|y_N|
      =\tfrac12\sum_{\ell\ {\rm split}}|v_{\lambda_\ell}\Omega_N|\log\ell
      \le \|w\|_\infty |\mathcal V_N|\log(N^2/2),                     \tag{5}
$$
using either of the primes $\lambda_\ell$ above each $\ell$. The complex coordinates have absolute value one and the norm of the positive ideal is $|y_N|^2$. The upper bound follows from $|\alpha\beta|\le N^2/2$ for each representative. If $m_N\ne0$, then $\log|m_N|\le h(\Omega_N)+O(1)$. In particular $p^{2h_p}$-divisibility at a collection of bad primes forces height at least $2\sum_{\rm bad}h_p\log p-O(1)$. This compares the same torus point in a fixed field without adjoining any normalization roots.

There is more cancellation at each individual split place than the last upper bound gives. Uniformly in every split prime $\ell$, its chosen place $\lambda$, and $i\ge1$,
$$
 \left|\sum_{Q\in\mathcal V_N} w(Q/N)
   \left({\bf1}_{\lambda^i\mid\alpha}+{\bf1}_{\lambda^i\mid\beta}
             -{\bf1}_{\bar\lambda^i\mid\alpha}
             -{\bf1}_{\bar\lambda^i\mid\beta}\right)\right|
       \ll_w |C_N|\prod_{p\mid N}(2h_p+1).                            \tag{6}
$$
Here $\ell$ is automatically away from $2,3,5$ and from $N$. At its split component $Q$ is invertible. Let $S_i$ consist of the two coordinate axes in $\mathbf P^1(\mathbf Z/\ell^i)$. The expression in parentheses is precisely ${\bf1}_{S_i}(Qe_1)-{\bf1}_{S_i}(Qe_2)$. For example $\lambda^i\mid\alpha$ sends the first column to the second axis, and $\bar\lambda^i\mid\alpha$ sends the second column to the first. The two inequalities in each column cannot hold together. This identity is invariant under left integral units, which permute the two target axes.

Refine the old definite set by a single projective flag at $\ell^i$. Its model is $H\backslash(G\times\mathbf P^1(\mathbf Z/\ell^i))$, since the maximal order has class number one and the only group left after choosing a maximal-level representative is $H$. It carries the invariant probability. The action on the old $G$ factor is free, so each point has mass a fixed old constant times $1/L_i$, $L_i=(\ell+1)\ell^{i-1}$. On this set take the function $w(s){\bf1}_{S_i}(x)$, which has $L^2$-norm $O_w(L_i^{-1/2})$. Its mean on every norm fiber is zero: determinant units at the flag level are all local units, and averaging the flag yields $2w(s)/L_i$. Thus there is no one-dimensional norm-character contribution.

The normalized even primitive shell acts on this refined space, at the primes of $N$, with cuspidal operator norm at most
$$
             N\prod_{p\mid N}\big(2h_p+1+(2h_p-1)/p\big)
                  \le |C_N|\prod_{p\mid N}(2h_p+1).
$$
Indeed Jacquet--Langlands and the weight-two Ramanujan bound give the estimate for each unramified factor by subtracting the radius-$(2h_p-2)$ complete homogeneous Satake polynomial from the radius-$2h_p$ polynomial with its central unit. Central normalization is unitary. This is the same spectral bound as on the original shell, now applied at the prime-to-$N$ flag level. Evaluation at either starting flag costs $O_w(\sqrt{L_i})$. This exactly cancels the norm factor $L_i^{-1/2}$, proving (6) without a parameter depending on $\ell$ or $i$. Summing over $i$ gives
$$
        |v_\lambda\Omega_N|
          \ll_w |C_N|\prod_{p\mid N}(2h_p+1)
                    \left\lfloor\frac{2\log N}{\log\ell}\right\rfloor .
                                                                        \tag{7}
$$
Only $\ell^i\le N^2$ can occur. For a fixed finite set of split places, (7) bounds its entire contribution to (5) by $O_{w,S}(|C_N|\prod(2h_p+1)\log N)$. The other split places really enter $y_N$ in (4); there are potentially primes up to $N^2$. Neither the single-place bound nor the simultaneous congruences give a total height upper bound as small as the divisibility lower bound for general $N$. The infinitude of primes with nonzero central tangent remains open.
