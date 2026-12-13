# R3156 — A residual generator already separates the full ordinary finiteness slope from all primitive wild poles of the original rotation inverse

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-residual-generator-already-separates-the-full-ordinary-finiteness-slope-from-all-primitive-wild-poles-of-the-original-rotation-inverse.md)。以下保留全部证明正文。

# A residual generator already separates the full ordinary finiteness slope from all primitive wild poles of the original rotation inverse

Fix the actual degree-$90$ section $C=s_{225}=UP(X)$ in the physical Néron frame on $E_1$, with $X=w^6=x^{-3}$, $U=(\sigma/w)^{90}$ and $u_n=C^{(n)}(0)$. For a nontorsion $g\in\mathbf Q(\sqrt{-3})$ of norm one define
$$
 B_{g,a}(z)=\sum_{n>0}\frac{u_n}{(1-g^n)^a}\frac{z^n}{n!},\qquad
 f_{g,a}=B_{g,a}/U,\qquad a=1,2.
$$
Take a sufficiently large ordinary split prime $p$ where $g$ is a unit and its reduction generates $\mathbf F_p^\times/\mu_6$ at the marked place, that is, $\langle\bar g,\mu_6\rangle=\mathbf F_p^\times$. Its principal logarithm can have arbitrary depth. Write $h=v_p(\log_p\langle g\rangle)-1\ge0$ and let $e_N(g,a)$ be the least nonnegative exponent clearing the coefficients of $f_{g,a}$ through degree $\lfloor N/6\rfloor$ in $X$ at this place. The same results apply at the conjugate place with the conjugate marking. Then the original usual primary group of $E_{225}/\mathbf Q$ is distinguished by the following slopes:
$$
 \begin{array}{ll}
 \displaystyle e_N(g,2)\le2h+\frac{3N}{p(p-1)},\qquad
  \displaystyle\limsup_N\frac{e_N(g,2)}N\le\frac1{p(p-1)},
    &\Sha(E_{225}/\mathbf Q)[p^\infty]\text{ infinite},\\[6pt]
 \displaystyle e_N(g,2)=2h+d_{N,p}-t_p\quad(N\text{ sufficiently large}),
    &\Sha(E_{225}/\mathbf Q)[p^\infty]\text{ finite}.
 \end{array}                                                           \tag{1}
$$
Here $d_{N,p}=\max(\{0\}\cup\{j+v_pj:1\le j\le N/(p-1)\})$ and $t_p$ is the valuation of the native linear coefficient of the original unit measure, in the integral generator used below. The slope in the finite case tends to $1/(p-1)$. Without either alternative on $\Sha$ one has $e_N(g,1)\le h+3N/(p(p-1))$ and $\limsup_N e_N(g,1)/N\le1/(p(p-1))$. For a genuinely wild lower bound, suppose $1\le j\le h$ and the original unit measure is nonzero at a tame-trivial character of order $p^j$. Then
$$
                 \limsup_N\frac{e_N(g,a)}N\ge\frac1{p^j(p-1)}
                              \qquad(a=1,2).                            \tag{2}
$$
Thus the smaller upper slope is exact when $h\ge1$ and the first pure wild orbit is nonzero. If $h\ge2$ the order-$p^2$ orbit gives (2) unconditionally on the sufficiently large ordinary primes covered by the [second-layer nonvanishing theorem](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md), using the [full angular convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md).

The [exact second inverse on the ordinary disk](../notes/2026-12-11-two-rational-rotations-for-the-whole-factorial-defect-and-the-exact-second-inverse-on-the-ordinary-disk.md) gives its precise center contribution for a topological generator, which requires $h=0$. Here the wild poles introduced at $h>0$ persist in the angular variable. Their loss of convergence in the original additive parameter is smaller by a factor of at least $p$.

## From the angular inverse to additive powers

Use the ordinary physical coordinate identifying the formal group with the multiplicative disk over the completed unramified integer ring, with unit differential period $\Omega$. The genuine unit restriction $\nu$ of $C$ has mass zero and moments $(1-\kappa q^n)\Omega^n u_n$ for $n>0$, with $v_p(q)=1$, $\kappa$ a unit, by the [connected Euler calculation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md). Write $T$ for the additive Amice variable. The zero-constant series to be studied there has formal moments
$$
                  \frac{(1-\kappa q^n)\Omega^n u_n}{(1-g^n)^a}
                         \qquad(n>0),                                 \tag{3}
$$
where the $n$th moment is the $n$th derivative in $\log(1+T)$. The zero-constant Euler operator is $H(T)\mapsto H(T)-\kappa H((1+T)^q-1)$. It is triangular integral with diagonal units and an integral inverse on each positive prefix. On every smaller disk the change and its inverse preserve a common Gauss bound, by the convergent geometric iteration on zero-constant series. The multiplicative formal marking, the change from the Néron parameter to $w$, and multiplication by the unit frame $U$ and its inverse are integral changes. Thus bounds in $T$ through degree $N$ give the very same prefix denominator bounds in the physical coordinate. For a difference of two inverses all these operations are linear and the changes and frame are common.

Use $b=1+p$ on principal units, denote the angular parameter by $Z=[b]-1$, and decompose the full unit group by its tame characters. On each component multiplication by $1-[g]$ is
$$
                         1-\chi(\omega(g))(1+Z)^s,\qquad
                         s=\log_p\langle g\rangle/\log_p b,\quad v_p(s)=h .
$$
Only tame characters trivial on $\mu_6$ support $\nu$. Indeed the actual section, the connected unit restriction and the multiplicative formal marking give invariance under scaling by $\mu_6$, also directly from its moments supported on $6\mid n$. On every nontrivial supported tame component this operator has unit constant by residual generation in the quotient, so its inverse is integral. On the other tame components take the zero functional. Write $V(Z)$ for the trivial tame component of $\nu$. Always $V(0)=0$. The original [two-way ordinary primary comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) gives $V'(0)=0$ precisely in the infinite case, and otherwise $t_p=v_pV'(0)$ in this generator.

Put $R=p^{-1/(p-1)}$. In the coefficient norm with weights $R^j$ the series
$$
 E_s(Z)=\frac{(1+Z)^s-1}{sZ}
              =\sum_{j\ge0}\frac1{j+1}\binom{s-1}{j}Z^j
$$
has norm at most one and unit constant one, since $v_p(j+1)\le j/(p-1)$. Its formal inverse has the same bound, either by the coefficient recursion or by inversion on each strictly smaller disk. If $Z^a\mid V$, the angular coefficients of $V/(1-(1+Z)^s)^a$ consequently satisfy
$$
                        |b_j|_p\le p^{ah}R^{-j}.                       \tag{4}
$$
The bound holds as well on all the other tame components. It always applies for $a=1$, and in the infinite case for $a=2$.

To compare at $a=2$ without assuming $V'(0)=0$, choose a local topological generator $\beta$ with $\langle\beta\rangle=b$. Subtract $s^{-2}$ times the angular inverse for $\beta$. On the native component the difference equals
$$
                 s^{-2}\frac{V(Z)}Z\frac{E_s(Z)^{-2}-1}{Z}.
$$
It is regular at zero and its coefficients satisfy (4) with $ah$ replaced by $2h+1/(p-1)$. On nontrivial tame components the same bound follows by the two integral inversions and the scalar $s^{-2}$.

## The change of radius

Consider a finite tame component of an angular functional with coefficients $b_j$ as in (4), or its just-described difference. These coefficients give its values on $\binom tj$ for the exponent $t$ in $x=\epsilon b^t$, $\epsilon\in\mu_{p-1}$. Moving between the finite components and individual $\epsilon$ uses only a finite Fourier inversion with $p$-unit denominator. For a real number $1<c<p$ put
$$
            \rho=p^{-c/(p(p-1))},\qquad
            1<S<p^{(c-1)/(p-1)}.
$$
For fixed $p$ and $\epsilon$, on $|T|_p\le\rho$ the analytic function of $t$ given at nonnegative integers by $(1+T)^{\epsilon b^t}$ extends to $|t|_p\le S$ with norm at most one. To verify this, write it as
$$
 (1+T)^\epsilon
   \exp\!\big(\epsilon\,(\exp(t\log b)-1)\log(1+T)\big).
$$
The inner exponential converges since $p^{-1}S<p^{-1/(p-1)}$ if necessary by choosing $S$ smaller. The norm of $\log(1+T)$ is at most $p^{1-c/(p-1)}$: maximizing $p^k\rho^{p^k}$ gives $k=1$ for $1<c<p$. Therefore the last exponential has argument of norm strictly below $p^{-1/(p-1)}$. These analytic expressions coincide at integer $t$, by the logarithm identity near $T=0$ and analytic continuation on the smaller closed disk. Disk radii can be chosen in the value group or approached from inside.

Let $\alpha_j(T)$ be the $j$th Mahler coefficient of this function in $t$. Expanding in powers of $t$ on the disk of radius $S$ and using $\Delta^j t^k|_{t=0}=j!\left\{\begin{smallmatrix}k\\j\end{smallmatrix}\right\}$ gives
$$
                     \|\alpha_j\|_\rho\le |j!|_p S^{-j}.
$$
Hence $\sum_j b_j\alpha_j(T)$ is convergent. Indeed $R^{-j}|j!|_p=p^{s_p(j)/(p-1)}$ for the base-$p$ digit sum $s_p(j)=O_p(\log(j+2))$. For fixed $c>1$ this gives a Gauss bound independent of $N$. At $c=3$ choose $S>p^{1/(p-1)}$ within the displayed range. Since $s_p(j)\le j$, the resulting Gauss bound is at most $p^{ah}$ in (4), and at most $p^{2h+1/(p-1)}$ for the comparison difference.

The sum of the transferred functionals has exactly the positive moments (3). Indeed each $x^n$ on the component is $\epsilon^n(b^n)^t$ with Mahler coefficients $\epsilon^n(b^n-1)^j$, giving the angular evaluation at $Z=b^n-1$, where the computed quotient is the actual ratio of moments. Extracting moments from the uniformly convergent transferred sum is legitimate on a smaller $T$-disk. Its constant can be subtracted without changing positive moments or enlarging the Gauss bound. This last subtraction is necessary because angular division can leave a nonzero value on the constant test. Formal uniqueness gives the physical series (3) or its comparison difference. This proves the stated finite-$N$ upper bounds when $Z^a\mid V$. Letting $c\downarrow1$ proves their smaller limsup bounds.

In the finite case the local inverse for $\beta$ has exact prefix exponent $(d_{N,p}-t_p)_+$ by the topological-generator calculation cited above. Multiplication by $s^{-2}$ adds $2h$ once that exponent is positive. Meanwhile the exponent of the difference is at most $2h+1/(p-1)+3N/(p(p-1))$. For fixed $p>3$ the first exponent is strictly larger for all sufficiently large $N$. The ultrametric equality of prefix norms proves the second line of (1).

## Genuine poles and the total loss on a set of study primes

Let $\chi$ be as in (2), extended by zero on nonunits modulo $p^{j+1}$. Its additive Fourier expansion is a finite combination of the functions $x\mapsto\zeta^x$ for $\zeta^{p^{j+1}}=1$. If the series (3) had radius strictly exceeding $p^{-1/(p^j(p-1))}$, it could be tested against $\chi$ by evaluating at these additive torsion points. In the disk its equation is $(1-[g]_*)^aH=\Phi_\nu$, where the action uses $T\mapsto(1+T)^g-1$. This holds by the positive moments and by mass zero on the right. The identity continues over the indicated torsion points since the integral substitution preserves every smaller disk. The finite test on the left is zero because $\chi(g)=1$, whereas on the right it is the nonzero genuine angular value. This contradiction proves (2) by the coefficient-radius formula and the integral changes of coordinate. At sufficiently large strong ordinary primes the same finite-order test can be read on the true point quotient by its unit reference. Only the $p^2$-order orbit is used for the unconditional second-layer assertion.

For any set $\mathcal P$ of ordinary primes of infinite primary at which the residual-generation hypothesis holds, the total contribution in (1) is bounded by
$$
 \sum_{p\in\mathcal P}e_N(g,2)\log p
       \le 2\sum_{\substack{p\in\mathcal P\\p\le N+1}}h_p\log p
                    +3N\sum_{p\in\mathcal P}\frac{\log p}{p(p-1)} .
$$
Indeed when $p>N+1$ all $1-g^n$ of the six-divisible positive weights of the prefix are units and both physical coordinate changes and the Taylor denominators are integral through $N$. Thus, on any subfamily with $h_p\le H$, the entire displayed contribution is $O_{g,H}(N)$ by the elementary Chebyshev bound, even if every prime in that subfamily is Wieferich for the chosen rotation. The result leaves two arithmetic costs in a global denominator argument: primes where tame generation fails and the sum of the unbounded depths $h_p$. It does not presume a frequency for either one.
