# R57.377. Actual target denominators on a relative-density-one set of ordinary primes

Let $C_b(s)$ be the **single** unitary old pattern for $b$ in R375, $b=1,137$. Let $\mathfrak d_s$ be the actual integral denominator ideal of $C_{137}(s)$ in its fixed coefficient field $D$, and
$$
           d(s)=\big(\mathrm N\mathfrak d_s\big)^{1/[D:\mathbf Q]} .
$$
As before take $4\mid s$. The following bounds apply to every complex embedding simultaneously:
$$
     |C_b(s)|\ll_\epsilon s^{-1/3+\epsilon},\qquad
     |C_b(s)|\ll s^{-1}(\log s)^{15}\quad
                       \text{outside }O(X/(\log X)^3)
                       \text{ weights in }[X,2X].                  \tag{1}
$$
The second estimate works in particular at $s=p-1$ for a relative-density-one set of split primes. For such primes
$$
         d(p-1)\gg p^{\,r_p+2}(\log p)^{-15},                    \tag{2}
$$
where $r_p=a_{137}(p)+a_{219}(p)$ uses the actual ordinary anticyclotomic orders of the two original curves. At every sufficiently large split prime the bound is $d(p-1)\gg_\epsilon p^{r_p+4/3-\epsilon}$. Thus if the original infinitude assertion fails, the **actual reduced denominator**, not just its ambient projection ideal, must have size at least a constant times $p^6(\log p)^{-15}$ on this relative-density-one set and at least a constant times $p^{16/3-\epsilon}$ on the full large split set. We give the mean estimate directly since an exceptional set of density zero among integer weights by itself need not imply anything at prime arguments.

## Archimedean reduction and a logarithmic lower bound

Let
$$
 \xi_{s,b,i}=\left(\frac{\psi_1}{N^{1/2}}\right)^{2s+1}
                          ((\chi_b i)\circ N),\quad
 \eta_s=(\psi_1/\psi_1^c)^{2s+1},\qquad S=3+s.
$$
R376 (5), taken with its Hermitian norm on input vectors, yields
$$
 |\sigma C_b(s)|\ll
   \frac{\prod_{i\in\mathcal D}|L_K(1/2,\xi_{s,b,i})|^{1/2}}
                       {S\,|L_K(1,\eta_s)|}                      \tag{3}
$$
for each embedding $\sigma$. Indeed the elliptic form is rational. Galois acts on the algebraic Fourier and old correspondence data before primitive projection, since the latter is defined by rational Hecke operators. Each conjugate of the two Artin slots is formed from the same rational $H$, with the conjugate pair of inverse determinant characters; their tensor still has precisely the same four constituents. No commuting of an arbitrary embedding with Hermitian conjugation is required: apply the norm identity to the resulting complex test itself. The finite local factors in R376 are bounded above independently of $s$. In the unitary convention the varying unramified parameters lie on compact circles; the Cartan denominators in R372 have ratios of absolute value $\ell^{-1/2}<1$, and all inverse adjoint, Euler and norm corrections keep denominators bounded away from zero by the same absolute-value argument. The spherical and ramified fixed determinant normalization here is the unitary one, without a growing $T_5$ multiplier.

We use
$$
                      |L_K(1,\eta_s)|\gg(\log S)^{-7}.             \tag{4}
$$
For detail, both $\eta_s$ and $\eta_s^2$ are nontrivial by their infinity types. For either $\eta$, on $|\Re z-1|\le 2/\log S,\ |\Im z|\le1$, one has $|L_K(z,\eta)|\ll\log S$.
 To verify this insert the exponential cutoff $\exp(-N\mathfrak a/S^4)$ in the ideal sum. By Mellin inversion move the integral of
$\Gamma(u)S^{4u}L_K(z+u,\eta)$ from $\Re u=2$ to $\Re(z+u)=1/2$, picking up just $L_K(z,\eta)$. The displaced integral is $O(1)$: the usual convexity bound on that line is $O_\epsilon((S+|\Im u|)^{1/2+\epsilon})$, by the fixed finite conductor, the complex gamma factor of angular parameter $O(S)$, the functional equation, Stirling and Phragmén–Lindelöf between $1+\epsilon$ and $-\epsilon$. The cutoff contributes $O(S^{-2})$ there and the gamma factor decays exponentially. The smoothed sum is $O(\log S)$ in absolute values by the $O(y)$ count of Gaussian ideals of norm at most $y$ and partial summation. This proves the assertion. Cauchy's estimate gives a derivative bound $O((\log S)^2)$ on $1\le z\le 1+1/\log S$ by using circles of radius $1/\log S$.

At $1+\delta$ the inequality $3+4\cos\theta+\cos2\theta\ge0$ on every prime power gives
$$
     \zeta_K(1+\delta)^3 |L_K(1+\delta,\eta_s)|^4
                           |L_K(1+\delta,\eta_s^2)|\gg1 .
$$
One may omit the fixed bad primes and then restore bounded unit factors. Hence $|L_K(1+\delta,\eta_s)|\gg\delta^{3/4}(\log S)^{-1/4}$. For $\delta=c(\log S)^{-9}$ the lower bound is a constant times $c^{3/4}(\log S)^{-7}$, the difference from the value at one is $O(c(\log S)^{-7})$. Fix $c>0$ sufficiently small. This proves (4).

For the pointwise part of (1), apply the archimedean case of the Hecke character bound in Han Wu, *Burgess-like subconvexity for GL1*, Compositio Mathematica 155 (2019), Corollary 1.2, https://arxiv.org/pdf/1604.08551#page=3 . The finite conductor is fixed on these weights and the archimedean analytic conductor is comparable to $S^2$ by the complex place and angular exponent $2s+1$. Thus each central factor is $O_\epsilon(S^{1/3+\epsilon})$. Applying (3)–(4) and decreasing $\epsilon$ proves the first bound.

## The angular average

For each of the finitely many rows we prove
$$
 \sum_{\substack{X\le s\le 2X\\4\mid s}}
    |L_K(1/2,\xi_{s,b,i})|^2\ll X(\log X)^5.                      \tag{5}
$$
Use the primitive weight $2s+2$ CM newform of the row, whose conductor $N_0$ is fixed. The normalized central value is the same as its classical $L(s+1)$. The form has real coefficients and trivial character. Splitting the Mellin integral at $1/\sqrt{N_0}$ and applying Fricke inversion below that point gives
$$
 (1+\varepsilon_s)\sum_{\mathfrak a}
 \frac{\xi_{s,b,i}(\mathfrak a)}{\sqrt{N\mathfrak a}}\,
     \frac{\Gamma(s+1,2\pi N\mathfrak a/\sqrt{N_0})}{s!}
$$
with $\varepsilon_s$ the root sign and the usual prime-to-conductor summation. This uses the primitive Hecke series including its local conventions at the finitely many bad primes. The incomplete gamma ratio is decreasing in the norm and bounded by one. Above $C X$ for a sufficiently large fixed $C$ the tail is exponentially small, by the inequality $\Gamma(s+1,y)/s!\le 2^{s+1}e^{-y/2}$ and the ideal count. Partial summation reduces (5) to a maximal bound for sharp cutoffs up to $CX$.

Choose one Gaussian generator $z$ per ideal, with a fixed rule. At $4\mid s$ its term without the gamma weight is
$$
                       c_z e^{2is\arg z},\qquad |c_z|=1/|z|.
$$
The finite character and the remaining unit-modulus factor of exponent one are independent of $s$. Extend this expression formally to every integer $s$ in estimating squares. Group $z$'s on lines through the origin, including opposite generators on the same line. The distinct frequencies $\theta=\arg z/\pi\bmod1$ are separated by $\gg 1/X$ since
$$
        |\sin(\arg z-\arg w)|
       =|\operatorname{Im}(z\bar w)|/|zw|\ge 1/(CX)
$$
on distinct lines. For arbitrary coefficients $b_\theta$ the bound
$$
 \sum_{X\le s\le 2X}\left|\sum_\theta b_\theta e^{2\pi i s\theta}\right|^2
                  \ll X\sum_\theta |b_\theta|^2
$$
follows by majorizing the sum by twice the triangular weights $(1-|s|/R)_+$ with $R=\lceil 5X\rceil$. Their Fourier sum is the Fejér kernel bounded by $\min(R,1/(4R\|x\|^2))$ for distance $\|x\|$ to the nearest integer. By spacing, the sum of absolute values in each row of this kernel is $O(X)$; use $2|uv|\le |u|^2+|v|^2$.

On a line with primitive lattice generator $z_0$ the sum of absolute coefficients is $O(\log X/|z_0|)$. Consequently the sum of their squared line totals is $O((\log X)^3)$, since $\sum_{0<|z_0|^2\le CX}|z_0|^{-2}\ll\log X$.
 To treat maxima, pad the norm range to the next power of two. Decompose any initial interval into at most one dyadic interval at each scale. Cauchy–Schwarz costs $O(\log X)$ times the sum of squares over **all** dyadic intervals at all scales. At a fixed scale apply the preceding Fejér bound on each interval. Since the intervals are disjoint, the sum of squared absolute line totals over these intervals is bounded by the same $O((\log X)^3)$. Summing the $O(\log X)$ scales proves (5), including the maximum.

Thus outside $O(X/(\log X)^3)$ integers in the dyadic interval all eight central factors are at most $(\log X)^4$, by summing the eight second moments. Now (3)–(4) imply the second bound in (1), since $4\cdot4/2+7=15$. The progression prime number theorem, also after translating by one, proves the stated relative-density conclusion.

## Actual denominator and an averaged consequence

At every coefficient place above every matched prime R375 (2) supplies its actual numerator valuation. The norm identity as in R375 (6), now with the **reduced** denominator and (1), yields
$$
 \log d(s) \ge
 \sum_{\substack{p\equiv1(4),\ p-1\mid s\\p\ {\rm sufficiently\ large}}}
  \big(v_p\binom{2s}s+(1+v_p(s))r_p\big)\log p
        +\log s-15\log\log s-O(1)                               \tag{6}
$$
outside the indicated exceptions, and at every sufficiently large multiple of four with the last terms replaced by $(1/3-\epsilon)\log s-O_\epsilon(1)$. The numbers whose denominators occur are nonzero by R375. At $s=p-1$ the central binomial has exactly one carry in base $p$, proving (2).

There is a stronger aggregate use which does not discard primes of unusually high order through the exceptional-set argument. For each large split prime $p\le X$, count $\lfloor X/(p-1)\rfloor$ multiples of $p-1$. Using all positive multiples $s\le X$ of four beyond the fixed initial cutoff, we get
$$
 \sum_{\substack{4\mid s\\s_0\le s\le X}}\log d(s)
 \ge \sum_{\substack{p\le X,\ p\equiv1(4)\\p\ {\rm sufficiently\ large}}}
      \left\lfloor\frac{X}{p-1}\right\rfloor r_p\log p
           +\frac X4\log X-O(X\log\log X).                        \tag{7}
$$
Indeed omit the nonnegative binomial and depth extras and choose the fixed prime cutoff above $s_0+1$. Use the pointwise version for every exceptional weight. The loss in the final archimedean term on summing those weights over dyadic intervals is $O(X)$, and the sum of $\log s$ over the progression is $(X/4)\log X+O(X)$. The nonnegative order terms are kept even at the exceptional weights.

To see the scale of the binomial contribution it is useful to separate it **exactly**. Define
$$
 b(s)=\sum_{p\ {\rm in\ (6)}} v_p\binom{2s}s\log p,\qquad
 \mathscr D(X)=\sum_{\substack{4\mid s\\s_0\le s\le X}}
                               (\log d(s)-b(s)).
$$
By the same proof (7) holds with $\mathscr D(X)$ on the left. In particular its right side is at least $(5/4-o(1))X\log X$ unconditionally, and at least $(9/4-o(1))X\log X$ if the original infinitude assertion fails. Indeed $r_p\ge2$ and in the latter case $r_p\ge4$ outside a fixed finite set. Apply the split-prime Mertens estimate of R341, with the floor errors on these fixed lower values bounded by Chebyshev.

The removed term itself satisfies
$$
         \sum_{\substack{4\mid s\\s_0\le s\le X}} b(s)
             =\tfrac14 X\log X\log\log X+O(X\log X).              \tag{8}
$$
For a single $p$ write $s=(p-1)k$ and $1\le k\le Y=\lfloor X/(p-1)\rfloor$. Legendre's formula counts the indices $j\ge1$ for which $s\bmod p^j$ is at least $p^j/2$. When $p^j\le Y$, full periods of $k$ give the fraction $(1-p^{-j})/2$ since $p-1$ is invertible. The total remainder cost over these indices is at most $\sum_{p^j\le Y}p^j\le 2Y$.
 There are only $O(1)$ more indices before $p^j>2X$, since $Y\ge X/(2(p-1))$. Thus the sum of the binomial valuations over these $k$ is
$$
              \frac{X}{2(p-1)}\frac{\log X}{\log p}
                         +O\left(\frac X{p-1}\right)
$$
uniformly; the floor error here uses $\log_p X\ll X/(p-1)$. Multiply by $\log p$ and sum by Mertens in the two residue classes modulo four. This gives (8).

Consequently the distinction between baseline and simultaneous failure survives only after accounting for a larger compulsory term in this average. A strict upper bound below $9/4$ on an unbounded subsequence for $\mathscr D(X)/(X\log X)$ would suffice for the first goal; no such upper bound follows from the single-weight $O(s\log s)$ estimate of R376.
