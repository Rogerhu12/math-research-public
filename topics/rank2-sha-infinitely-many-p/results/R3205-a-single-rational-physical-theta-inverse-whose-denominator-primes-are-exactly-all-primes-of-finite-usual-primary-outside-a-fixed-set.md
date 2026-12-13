# R3205 — A single rational physical theta inverse whose denominator primes are exactly all primes of finite usual primary outside a fixed set

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)。以下保留全部证明正文。

# A single rational physical theta inverse whose denominator primes are exactly all primes of finite usual primary outside a fixed set

Fix the actual degree-$90$ theta section $C=s_{225}=UP(X)$ on $E_1:y^2=x^3+1$, $U=(\sigma/w)^{90}$, $X=w^6=x^{-3}$, with $w=z+\cdots$ in the Néron additive coordinate, $u_n=C^{(n)}(0)$. Use the fixed finite exclusions $S$ and the two original angular derivative valuations $t_p\in\mathbf Z_{\ge0}\cup\{\infty\}$ of the [ordinary second inverse and inert first inverse](../notes/2026-12-11-two-rational-rotations-for-the-whole-factorial-defect-and-the-exact-second-inverse-on-the-ordinary-disk.md). In particular for both types
$$
 t_p<\infty\quad\Longleftrightarrow\quad
                  |\Sha(E_{225}/\mathbf Q)[p^\infty]|<\infty .
$$
We construct one rational multiplier sequence $b_n$, independent of all the $t_p$ and the coefficients $u_n$, and the **single** rational physical series
$$
                 Y(w)=U(z)^{-1}\sum_{n>0} b_n u_n\frac{z^n}{n!}.          \tag{1}
$$
Write $r_p=p-\chi_{-3}(p)$, $m=\lfloor H/r_p\rfloor$,
$$
 e_{H,p}=m+v_p(m!),\qquad
 d_{H,p}=\max(\{0\}\cup\{j+v_p(j):1\le j\le m\}).
$$
The least common denominator $D_H$ of the coefficients through $w^H$, omitting primes of $S$, satisfies for **all** $H$
$$
 D_H=\prod_{p\notin S\ {\rm split}}p^{(d_{H,p}-t_p)_+}
           \prod_{p\notin S\ {\rm inert}}p^{(e_{H,p}-t_p)_+}.           \tag{2}
$$
Thus every retained prime with finite entire usual primary occurs, and no other retained prime ever occurs. Furthermore
$$
 \lim_{H\to\infty}\frac{\log D_H}{H}
   =\sum_{\substack{p\notin S\ {\rm split}\\t_p<\infty}}
                          \frac{\log p}{p-1}
     +\sum_{\substack{p\notin S\ {\rm inert}\\t_p<\infty}}
                          \frac{p\log p}{p^2-1}.                       \tag{3}
$$
This gives linear local growth at both types directly in the usual coefficient lattice. The same true section occurs in the [earlier torus factorial formulation](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md), where the local prefix growth is logarithmic. Here one obtains the primitive rotation denominator at every retained prime with a fixed sequence over $\mathbf Q$, with no pair of rotations depending on $H$, gcd operation or auxiliary denominator primes. In contrast with the [ordinary fourth inverse](../notes/2026-12-13-a-single-rational-diagonal-inverse-of-optimal-gevrey-order-one-half-with-exactly-the-original-jet-denominators.md), this uses a different section, local multiplicities and factorial, and the equivalence for the whole usual primary in both directions.

## The common multiplier

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$. For each $p\notin S$ take the local norm-one group $T_p$. At a split prime identify it with $\mathbf Z_p^\times$ by one projection, and at an inert prime use its embedding in the unramified quadratic ring. At both types use a topological generator $g_p$. At split $p$ take the least positive integer primitive modulo $p^2$ in that projection. At inert $p$ take the first $(a+\delta)/(a-\delta)$, $a\ge1$, of order $p(p+1)$ modulo $p^2$. Such generators exist since the norm-one group has cyclic reduction of order $p+1$ and one principal direction. A primitive residue is different from one, so $a=\delta(g_p+1)/(g_p-1)$ belongs to $\mathbf Z_p$ and one may approximate modulo $p^2$.

Prescribe for $n>0$ the local model
$$
          l_{p,n}=
      \begin{cases}
             (1-g_p^n)^{-2}, &p\ {\rm split},\\[2mm]
             \delta(1+g_p^n)/(1-g_p^n), &p\ {\rm inert}.
      \end{cases}                                                       \tag{4}
$$
These values lie in $\mathbf Q_p$, including in the second line since conjugation inverts $g_p$ and reverses $\delta$. In both cases put $l_{p,0}=0$.

Use the torus factorial
$$
                          T(n)=\prod_{p\notin S}p^{e_{n,p}}.
$$
Set $b_0=0$ and choose $b_n$ recursively in the half-open interval $[T(n),2T(n))$, integral at $S$, so that at every retained prime the map
$$
                       x^i\longmapsto b_i-l_{p,i}
$$
is integral on all polynomials of degree at most $n$ integer-valued on $T_p$. The coefficient ring in the inert case is the full unramified quadratic ring. Existence and uniqueness follow from triangular interpolation. More explicitly take the nodes $1,g_p,g_p^2,\ldots$. The monic Newton product through the first $n$ nodes has minimum valuation $e_{n,p}$ on $T_p$, attained at the next node: in each tame class the principal indices run through at least $m=\lfloor n/r_p\rfloor$ consecutive integers and the unit distances within the class contribute $1+v_p(i-j)$ in valuation. The product of $m$ consecutive differences has valuation at least $v_p(m!)$ by integer-valued binomial coefficients. The class of the next node attains equality. These products divided by $p^{e_{n,p}}$ form the integer-valued basis by successive evaluation. Thus just one coset modulo $p^{e_{n,p}}$ is prescribed. At inert primes the coset descends by the half trace, since the test space is conjugation-stable. If $r_p>n$ the coset is the integral ring. Finite CRT after clearing denominators gives exactly one coset modulo $T(n)\mathbf Z$, as claimed. In particular
$$
 \operatorname{den}(b_n)=
      \prod_{\substack{p\notin S\ {\rm split}\\r_p\mid n}}p^{2(1+v_p n)}
      \prod_{\substack{p\notin S\ {\rm inert}\\r_p\mid n}}p^{1+v_p n}.
$$
This follows by testing the monomial itself and using (4).

## Passing from the torus tests to the physical coefficients

For fixed $k$ the polynomial
$$
             Q_k(x)=[w^k]\ U(z)^{-1} C(xz)
$$
is integer-valued on $T_p$. At split $p$ this follows from the integral ordinary frame and multiplicative formal coordinate: substitution by any $x\in\mathbf Z_p^\times$ acts integrally, and both frame factors are units. At inert $p$ this is the integral norm-one action on the section in the [two-type jet calculation](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md), extended by continuity on each finite jet. Since $C(0)=0$, constants in the functional play no role. Applying the integral correction functional to $Q_k$ proves that (1) differs by an integral series from the physical series for (4) at every retained prime.

At split primes (4) is exactly the ordinary second inverse, whose prefix denominator exponent is $(d_{H,p}-t_p)_+$ by the cited second-division calculation. At inert primes
$$
              \delta(1+g_p^n)/(1-g_p^n)=2\delta/(1-g_p^n)-\delta .
$$
The subtracted section is integral and $2\delta$ a unit. The zero-constant first inverse for a topological generator has prefix exponent $(e_{H,p}-t_p)_+$ by the same torus calculation. Indeed the missing constant of the regular angular quotient has valuation $t_p$, and interpolation at the zero node against the $m$ positive nodes costs exactly $m+v_p(m!)$. This proves (2). At fixed $p$, $d_{H,p}/H\to1/(p-1)$ for split primes and $e_{H,p}/H\to p/(p^2-1)$ for inert primes. In each case the exponent divided by $H$ is at most twice the corresponding limiting weight before the logarithm, and vanishes identically for $t_p=\infty$. Dominated convergence in the summable case and restriction to arbitrary finite sets otherwise give (3).

## Exact archimedean size

Define the absolutely convergent constant
$$
 c_T=\sum_{p\notin S}\left(\frac p{r_p(p-1)}-\frac1{p-1}\right)\log p
                    -\sum_{p\in S}\frac{\log p}{p-1}.
$$
Then
$$
                  \log(T(n)/n!)=c_T n+O_S(\sqrt n\log(2n)).
$$
For $p\le2\sqrt{n+1}$ use Legendre's formula in both factorials, with error $O(\log(2n))$ per prime after weighting. For larger primes the only possible difference is between $\lfloor n/(p\pm1)\rfloor$ and $\lfloor n/p\rfloor$. A discrepancy requires one of the adjacent integers to be $\lfloor n/j\rfloor$ for some $j\le\sqrt{n+1}$, with at most two possibilities per $j$. The omitted tail in $c_T$ costs $O(\sqrt n\log(2n))$ after multiplication by $n$.

Write $\kappa>0$ for the order-two type of $C$ in the Gaussian type theorem cited above. Then the actual physical coefficients satisfy
$$
      \limsup_{n\to\infty}
           \left(\frac{|[w^n]Y|}{\sqrt{n!}}\right)^{1/n}
                              = e^{c_T}\sqrt{2\kappa}.                 \tag{5}
$$
In additive coordinates before removing $U$ this follows from $T(n)\le b_n<2T(n)$ and the coefficient criterion for type, namely $\limsup(|u_n|/\sqrt{n!})^{1/n}=\sqrt{2\kappa}$. The same assertion there holds on each fixed progression of multiples of six by that theorem. For (5) observe that composition by $z(w)=w+O(w^2)$ and multiplication by a convergent unit preserve this limsup. If the input is bounded by $A B^j\sqrt{j!}$, take a small circle of radius $a$ where $|z(w)/w|\le1+\epsilon$. After division by $\sqrt{n!}$ the term from $j$ costs at most
$$
              C A\, (B(1+\epsilon))^j a^{j-n}/\sqrt{(n-j)!}.
$$
The sum is bounded by a constant times $(B(1+\epsilon))^n$. Pass to the infimum and apply the same argument to the inverse transformation. This proves (5) and exact Gevrey order one half for (1).

Thus (1) combines the two physical local inverses in the same rational coefficients, including their sharp individual first occurrences and growth. Neither (5) nor the much larger denominator support of $b_n$ alone proves that infinitely many primes survive in (2).
