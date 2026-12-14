# R4127 — A short Euler product lowers the true first-orbit geometric means and forces simultaneously minimal valuations in all four Fermat rows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-short-euler-product-lowers-the-true-first-orbit-geometric-means-and-forces-simultaneously-minimal-valuations-in-all-four-fermat-rows.md)。以下保留全部证明正文。

# A short Euler product lowers the true first-orbit geometric means and forces simultaneously minimal valuations in all four Fermat rows

For the first inert CM isogeny orbit put $e=\ell+1$, $J=\{1\le k<e:(k,e)=1,\ k\equiv1\bmod3\}$ and $d=\varphi(e)/2$. Use its primitive positive central values
$$
   V_{\alpha,k}=L_K(\Psi_k\alpha,1),\qquad
   \alpha\in\{\nu_{19},\bar\nu_{19},\nu_{37},\bar\nu_{37}\}.
$$
The inducing character, embedding, and absolute primitive normalization are those in the [fixed definite comparison](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md). Write $Z_{\alpha,k}=(\ell/\Omega)V_{\alpha,k}$ in one fixed algebraic CM differential normalization. With $\log_j$ denoting the $j$-fold iterated natural logarithm, for relative density one of inert $\ell$ one has simultaneously
$$
 \left(\prod_{k\in J} V_{\alpha,k}\right)^{1/d}
              \ll (\log_3\ell)^{-1/2},\qquad
 \sum_{k\in J} t_{\alpha,k}
        \le \frac d2-\left(\frac12-o(1)\right)
                         \frac{d\log_4\ell}{\log\ell},                 \tag{1}
$$
where $t_{\alpha,k}=v_\ell(Z_{\alpha,k})-k/e\in\mathbf Z_{\ge0}$ at the *same* marked place. In particular there are at least
$$
                     (1-o(1))\,\frac{d\log_4\ell}{\log\ell}            \tag{2}
$$
primitive labels on which **all four** valuations equal $k/e$. Each pair belonging to one curve has at least $d/2+(1/2-o(1))d\log_4\ell/\log\ell$ common minimal labels. The upper bound in (1) also applies to the original marked inverse-weight valuation $t_{\nu_q,1}$ individually. Its leading term still grows with the tame degree.

### A first moment with prescribed angular shift

Work in $X<\ell\le 2X$ and set $S=\log\log X$. Use one generator $\beta_s$ of a chosen prime above each rational split prime $s\le S$ prime to $3\cdot19\cdot37$. Let $\Psi_{\alpha,\rm old}(\beta)=\bar\beta\,\epsilon(\beta)\alpha((\beta))$ on old units, defined on generators with the same primary convention as $\Psi_k$. Write
$$
 z_s(k)=\frac{\Psi_{\alpha,\rm old}(\beta_s)}{\sqrt s}\,
                          \theta_\ell(\beta_s)^k.
$$
The old factor alone can depend on a generator, but the product is invariant at the allowed $k$. For $j_s\in\{-1,0,1\}$ set
$$
 M_{\mathbf j}(k)=\prod_s z_s(k)^{j_s},\quad
 \beta=\prod_{j_s=1}\beta_s\prod_{j_s=-1}\bar\beta_s,\quad
 A_q=2L(1,\chi_{-3})(1-1/q)
$$
for the row of primitive old conductor supported at $3,q$. In particular $\log|\beta|=O(S)$ uniformly. The mean of $V_{\alpha,k}M_{\mathbf j}(k)$ over $k\in J$ has main term
$$
                         A_q\prod_s s^{-|j_s|/2}.                       \tag{3}
$$
We give a uniform error sufficient for the product of all these local tests.

Use the positive-sign central functional equation in the [first-orbit calculation](../notes/2026-12-14-the-inverse-weight-of-the-true-rubin-measure-at-the-first-cm-isogeny-orbit-is-nonzero-for-density-one-inert-primes.md), formula (5). It expresses $V_{\alpha,k}$ as twice the sum over integral ideals, with the generator term $\Psi_{\alpha,\rm old}(\gamma)\theta_\ell(\gamma)^k/|\gamma|^2$ times $\exp(-c_q|\gamma|^2/\ell)$ and the usual six-generator correction. The signs are positive for this entire orbit and these four rows there. They are nonzero simultaneously for density one of inert primes by that result and the [complete conjugacy and norm calculation](../notes/2026-12-14-the-integral-galois-norm-of-the-first-cm-orbit-bounds-the-marked-inverse-rubin-valuation-by-one-quarter-of-the-totient.md). The individual primitive central values are nonnegative by [Lapid and Rallis, *On the nonnegativity of $L(1/2,\pi)$ for $\mathrm{SO}_{2n+1}$*](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf): the unitary automorphic induction on $\mathrm{GL}_2$ has trivial determinant and is symplectic. Equivalently one may use Waldspurger's nonnegativity theorem in degree two.

The true axes for the shifted sum are the $\gamma$ for which $\gamma\beta/\overline{\gamma\beta}$ is a root of unity. In the Eisenstein lattice they give either a sixth root of unity times a rational number or a sixth root times $\sqrt{-3}$ times a rational number for $\gamma\beta$. The latter class has odd valuation above $3$ and is excluded by the old conductor, since $\beta$ is prime to $3$. In the former class the allowed ideals are *exactly* $(a\bar\beta)$ with $a$ a positive integer prime to $3q\ell$: $\beta$ and $\bar\beta$ are coprime and $\bar\beta$ generates the primitive integer ray. On it the old phase of $\beta$ cancels the one of $\bar\beta$, the angular product is one, and the radial character is $\chi_{-3}(a)$. The resulting series equals the right side of (3) up to $O(X^{-1/2+o(1)})$. Indeed the bounded partial sums of $\chi_{-3}(a)1_{(a,q\ell)=1}$ give error $O(|\beta|/\sqrt{\ell})$ on replacing the Gaussian weight in the harmonic series by one, before multiplication by $1/|\beta|$. Removing $\ell$ from the limiting Dirichlet series costs $O(1/\ell)$.

For a residual line of $\gamma$, let $h$ be the order of the angle of $\gamma\beta$ in the group of size $e$. The mean of that angle over $J$ is $O(1/\varphi(h))$, by the reduced-residue sum with the single restriction modulo $3$. There are $\varphi(h)$ such lines; multiplication by $\beta$ permutes the lines for large $X$. On each primitive rational ray sum first over positive multiples with the bounded radial character as above. The resulting bound is $O(\exp(-c_q|\gamma|^2/\ell)/|\gamma|)$ per primitive vector. An inverse-image line of covolume proportional to $\ell$ has $O(1+R^2/\ell)$ primitive integer vectors of length at most $R$. This follows by counting translates of a shortest-vector line; its central translate contains at most two primitive vectors. Thus, if the remaining contributing primitive vectors have length at least $T$, its total bound is $O(1/T+1/\sqrt{\ell})$. Among any $j$ lines the sum of reciprocals of their shortest lengths is $O(\sqrt j)$, since the number of lines with a vector of length at most $R$ is $O(R^2)$ for $R<\ell$.

Take $H=(\log X)^{1/2}$. On the nonaxial part of a line of order $h\le H$, the nonzero Eisenstein integer $(\gamma\beta)^h-(\overline{\gamma\beta})^h$ is divisible by the rational prime $\ell$. Thus $|\gamma|\gg X^{1/h}/|\beta|$. All such orders contribute $O(H\exp(-c\sqrt{\log X}))$, uniformly in $\mathbf j$, by the preceding bound after removing the actual axes. For $h>H$, the bound is
$$
 O\!\left(\sum_{\substack{h\mid\ell+1\\h>H}}\varphi(h)^{-1/2}
                   +\tau(\ell+1)/\sqrt\ell\right).
$$
Its mean over inert primes in the dyadic interval is $O(H^{-1/2+o(1)}+X^{-1/4+o(1)})$. For $h\le\sqrt X$ use Brun–Titchmarsh in the progression $-1\bmod h$, then sum $\varphi(h)^{-3/2}$; larger divisors cost $X^{-1/4+o(1)}$ pointwise. All these error bounds are independent of the signed monomial, irrespective of the chosen primitive angular generator.

### A positive short Euler product

Put $M(k)=\prod_s|1-z_s(k)/\sqrt s|^2$. The sum of the absolute Laurent coefficients is at most $\prod_s(1+s^{-1/2})^2\le\exp(O(\sqrt S))=(\log X)^{o(1)}$. Using (3) in the product expansion therefore gives
$$
 \frac1d\sum_{k\in J} V_{\alpha,k}M(k)
             =A_q\prod_s(1-1/s)+O((\log X)^{-1/8})                    \tag{4}
$$
outside a relative $o(1)$ of inert primes in the interval. Indeed the mean absolute error is at most $(\log X)^{-1/4+o(1)}$ before Markov's inequality. Each prime has local main factor $1+1/s-2/s$. These estimates hold for the four rows at once.

The unweighted mean of $\log M$ tends to zero. To see uniformity for these growing sets of primes, write $d_s$ for the order of $\theta_\ell(\beta_s)$. Since $\beta_s/\bar\beta_s$ is not a root of unity, divisibility of $\beta_s^{d_s}-\bar\beta_s^{d_s}$ gives $d_s\gg\log X/\log s$. The angular mean of $z_s(k)^a$ is at most $O(1/\varphi(d_s/(d_s,a)))$, hence $O(a\log(s)\log\log X/\log X)$ for every $a\ge1$. Expand the absolutely convergent logarithm for each $s$ and sum $s^{-a/2}/a$ with this bound. The total tends to zero. Mertens' theorem for split primes of $K$ gives $\prod_s(1-1/s)\asymp(\log S)^{-1/2}$. Jensen applied to the **positive** $V_{\alpha,k}M(k)$ in (4), followed by subtracting the mean of $\log M$, proves the geometric-mean estimate in (1). Passing from dyadic relative exceptions $o(1)$ to relative density one uses the prime number theorem in the two fixed classes modulo $3$.

### Full finite valuations and simultaneous labels

Use the integral orbit norm of the complete conjugacy calculation, now formed at each row's primitive old level. Its proof applies directly to these finitely many fixed sections, adopting one common old field and a fixed integer clearing their denominators. The normalized tangent eigenvalue at the marked place is the same for all three primitive old levels; restoring the passive Euler factors is a unit at $k=1$ by the fixed definite comparison. In particular $v_\ell Z_{\bar\nu_q,1}=v_\ell Z_{1,1}=1/e$. The entire primitive orbit is nonzero when the marked value is nonzero, since $\operatorname{Gal}(\overline{\mathbf Q}/K)$ acts on each row by a common old scalar, permutation of the lines, and the full action on $\mu_e$ over $K$. With the same inertia convention, $v_\ell Z_{\alpha,k}=k/e+t_{\alpha,k}$ with $t_{\alpha,k}\ge0$ integral. The product formula for the full orbit gives
$$
 \sum_{k\in J} (k/e+t_{\alpha,k})
             \le d+\frac{d}{\log\ell}
               \left(O(1)+\frac1d\sum_{k\in J}\log V_{\alpha,k}\right).
$$
All old integral scales and $\Omega$ enter only in the fixed $O(1)$. Since $\sum_{k\in J}k/e=d/2+O(\tau(e))$ and $\log\log S=\log_4 X$, the second bound in (1) follows.

For each $k\in J$ the orbit comparison on the definite algebra gives
$$
   2v_\ell U_{q,k}
       =t_{\nu_q,k}+t_{\bar\nu_q,k}-2t_{1,k},\qquad U_{q,k}\in H^\times .
$$
Indeed the passive first-orbit value is nonzero and hence so are its full old-scalar conjugates, so the proof of the square-class formula applies to every $k\in J$. The real cyclotomic field $H$ splits completely at $\ell$. In particular the two excesses of a cubic and its conjugate have the same parity. At every label where they are not both zero their sum is at least two. Applying (1) to both rows bounds the number of these labels by $d/2-(1/2-o(1))d\log_4\ell/\log\ell$. Inclusion-exclusion for the two curves gives (2). At the distinguished $k=1$ the target excess is exactly the inverse-weight valuation in the statement of the fixed definite comparison; that index need not belong to the intersection in (2).
