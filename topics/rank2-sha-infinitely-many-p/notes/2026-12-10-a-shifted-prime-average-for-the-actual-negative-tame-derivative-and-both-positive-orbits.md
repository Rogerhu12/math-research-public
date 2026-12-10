# A shifted prime average for the actual negative tame derivative and both positive orbits

**Theorem (proved).** Let $\psi$ be either primitive CM character of $E_{225}$ and $E_{5625}$ over $K=\mathbf Q(\sqrt{-3})$, with arithmetic center one. Fix $0<b<1/3$. For every sufficiently large good prime $q$ write $r=q-\chi_K(q)$, take $6\mid g\mid r$, $g\le q^b$, and put $D=r/g$. On local units use the ratio $x/\bar x$, with either common reciprocity orientation. For any orbit of the tame anticyclotomic characters of order $D$ over the fixed coefficient field there is a character $\theta$ in that orbit such that
$$
 \begin{cases}
    L(1,\psi\theta)\ne0,&q\text{ split},\\
    L'(1,\psi\theta)\ne0,&q\text{ inert}.
 \end{cases}                                                       \tag{1}
$$
The inert twists in (1) have sign $-1$, hence analytic rank exactly one. No Galois equivariance of transcendental derivatives is used. The result for an orbit asserts existence, separately for each $\psi$. A second consequence is that at either reduction type, for any $b'<2/3$, $g\le q^{b'}$, every such tame $\theta$ and every wild $\xi$ of order $q$ with positive joint sign satisfy
$$
                         L(1,\psi\theta\xi)\ne0.                    \tag{2}
$$
Here the tame orbit has the prescribed order $D$; in (2) retain $6\mid g\mid r$. The inequalities on $b,b'$ are strict.

We use the primitive Hecke normalizations, old factors and folded equation of [the original split tame average](2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) and [the prescribed inert angle](2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md). At split $q$ the inverse Gauss factors give sign $+1$, and at inert $q$ conductor exponent one contributes the negative sign. Indeed in the unramified quadratic field an anticyclotomic residue character is trivial on scalars, and its Gauss sum for the trace additive character is $q$ times its value on a trace-zero unit: group by projective lines, the trace-zero line contributes $q-1$ and the others $-1$. That value is one since the ratio is $-1$ and the exponents are even. The original unramified unitary CM value at the inert uniformizer is $-1$. At the fixed old primes the rational uniformizers or the ratio $-1$ at three are killed. The same calculation at even inert conductor is the positive case of the prescribed-angle proof.

## Primitive orbit weights and a uniform product estimate

Use $e=1$ for (1), $e=2$ for (2), and let $\beta$ be the respective exponent bound $b$ or $b'$ (increase to a small positive bound if needed). Thus $3\beta<e$. Set
$$
 P=\log q,\quad a=1/100,\quad X=q^a,\quad y=P^{100}.
$$
Away from the actual excluded primes $2,3,5,q$ use the mollifier
$$
 M(\vartheta)=\sum_{\mathfrak d\mid\mathfrak D_y,\ N\mathfrak d\le X}
                  \mu_K(\mathfrak d)\psi\vartheta(\mathfrak d)/N\mathfrak d ,
$$
where $\mathfrak D_y$ is the product of prime ideals of norm $\le y$. In (1) take $\vartheta=\theta$, in (2) take $\vartheta=\theta\xi$.

Write the tame characters as $\theta_0^j$ with $(j,D)=1$. One can restrict to a class $j=j_0\bmod c$ with $c=(D,B)$ for any fixed cyclotomic modulus $B$ accounting for the maximal abelian subfield of the fixed coefficient field. This gives a subset of the desired orbit by the Chinese remainder theorem, taking $j_0$ admissible. At $e=2$ the primitive wild powers vary independently. Möbius inclusion-exclusion on $j$ as in (3) of the prescribed-angle proof produces divisors $d\mid D$, $(d,c)=1$, with coefficients
$$
       \lambda_d=\frac{\varphi(c)}c\,\frac D{\varphi(D)}\,
                               \frac{\mu(d)}d .
$$
Their signed sum is one; their absolute sum is $O((\log P)^2)$ by Mertens, and $|\lambda_d|\ll(\log P)/d$. Each term has a phase of modulus one on the selected directions, equal to one on the scalar direction. At $e=2$ primitive wild orthogonality contributes $q/(q-1)$ on the full kernel and $-1/(q-1)$ on the shallower kernel, with **the same Fricke weight**. For $e=1$ no shallow term occurs.

The full directional subgroup for $d$ occupies at most $cgd$ lines modulo $q^e$. It and every translate contain
$$
           O(\min(T,cgd(1+T/q^e)))                                  \tag{3}
$$
primitive ideals of norm $\le T$: use distinct primitive generators in a fixed unit sector and the nonzero lattice determinant divisible by $q^e$ on the same modular line. This is an upper bound even for a translate of the kernel. Products of $l$ ideals in one translate belong to a single power translate. If $T=q^t$, $t_0\le t\le e+3a$ for any fixed $t_0>0$, choose
$$
        0<\delta<\min((2e-6\beta)/4,(e-2\beta-3a)/2),\qquad
        l=\lceil(2\beta+\delta)/t\rceil .
$$
For $l=1$, $2\beta+\delta\le lt\le e+3a$. For $l\ge2$, $2\beta+\delta\le lt<4\beta+2\delta$. In either case
$$
           lt/2-\beta-\max(0,lt-e)\ge\delta/2 .
$$
For the upper endpoint in the latter case this uses $e-3\beta-\delta>\delta/2$. All these integers $l$ are bounded in terms of the fixed parameters. Among $B_T$ primitive ideals of norm in $[T,2T)$ in the coset, an orientation retaining only one of the two primes over each split rational prime can keep $q^{-o(1)}B_T$ by expectation. This uses the bound $o(P)$ for the number of distinct prime factors. Inert factors cannot occur in a primitive ideal and three is omitted. The resulting products are primitive, with at most $q^{o(1)}$ ordered factorizations each by the ordinary divisor bound. Applying (3) up to $(2T)^l$ gives
$$
 \frac{B_T}{d\sqrt T}
    \le q^{o(1)} d^{1/l-1}
          q^{(\beta+\max(0,lt-e))/l-t/2}
    \ll q^{-c_1}.                                                   \tag{4}
$$
Here and below $c_i>0$ may depend on the fixed exponents. The factor $1/d$ in (4) is the actual scale of the orbit weight, so that the $q^{o(1)}$ choices of $d$ cause no problem. Fixed powers of divisor functions and of $P$ may be inserted.

For low primitive norms we may retain only $d\le q^\rho$ with $\rho=1/1000$. Indeed on $N\alpha\le q^{\rho/2}$ the full lattice estimate after weighting gives $q^{\rho/4+o(1)}/d$; above this apply (4) with $t_0=\rho/2$. These bounds hold with absolute scalar harmonic weights of size $q^{o(1)}$ after any truncation at a fixed power of $q$. The omitted signed sum of $\lambda_d$ is $O(q^{-\rho+o(1)})$.

For $d\le q^\rho$, $w=y$ or $w=b_0P^2$ ($0<b_0<1$ fixed), we need
$$
 \sum_{\substack{1<N\alpha\le X,\ \alpha\ w\text{-rough primitive}\\
                   \alpha\text{ in one coset}}}
 \frac{\tau_K(\alpha)}{\sqrt{N\alpha}}
           \ll \exp(D_w)-1,\qquad D_w=C\frac P{\log w}w^{-1/10}.
                                                                    \tag{5}
$$
Use $w^{j/10}\le N\alpha<w^{(j+1)/10}$, $j\ge10$, $v=(j+1)\log w/10$, $l=\lfloor eP/v\rfloor$, $f=\lfloor j/10\rfloor$. There are at most $f$ factors with multiplicity. As before retain a proportion $2^{-f}$; the products have norm $\le q^e$ and (3) bounds their number by $O(q^{\beta+\rho})$. Each has at most $l^{lf}$ ordered factorizations. Since $v/P\le a+o(1)$,
$$
    (\beta+\rho)P/l\le(\beta+\rho)v/(e-v/P)
                         \le(2/5)(j/10)\log w
$$
for $e=1,2$ using $\beta<e/3$. Multiplying the resulting bin count by $2^f w^{-j/20}$ gives $(D_w/f)^f$ up to an enlargement of $C$. Summation proves (5).

## A positive kernel estimate uniform under shortening

Put $c_\psi=2\pi/\sqrt{|D_K|N\mathfrak f_\psi}$, and let $\mathop{\rm Avg}$ denote the indicated finite average, not conjugation. For $1\le u\le 2q^a$ we have
$$
 \mathop{\rm Avg}_{\vartheta} M(\vartheta)
       \sum_{\mathfrak a}\frac{\psi\vartheta(\mathfrak a)}{N\mathfrak a}
             \exp(-u c_\psi N\mathfrak a/q^e)
       = C_{y,q}+o(1/\log y),                                      \tag{6}
$$
where $C_{y,q}=L(1,\chi_K)\prod_{\ell\in S_y}(1-\chi_K(\ell)/\ell)
\gg1/\log y$ and $S_y$ consists of the excluded rational primes and all rational primes below $\mathfrak D_y$. Only (6) at $u=1$ is needed for the positive cases.

Here are details of the truncations. Regroup by $\mathfrak b=\mathfrak a\mathfrak d=(k)\alpha$ as above, cutoff $N\mathfrak b\le M_0=q^eXP^2$ at superpolynomially small cost. The scalar factor is $\chi_K(k)/k$. For $e=2$ the shallow term uses (3) with $q$ in place of $q^e$ and the extra factor $1/(q-1)$. The absolute dyadic sum including the weights is at most
$$
                q^{-1+o(1)}(1+q^\beta + q^\beta\sqrt{M_0}/q)
                     \ll q^{-c_2}.
$$
For the full term, large $d$ are already handled. Fix a remaining $d$. Below $N\mathfrak b\le X$ replacement of the exponential by one costs $O(q^{a-e} X^{3/2+o(1)})$. The Möbius sum then leaves precisely the $y$-rough ideals away from the excluded support.

For $\alpha=1$ this is (7) of the [paired sieve](2026-12-10-the-second-wild-layer-by-sieving-pairs-on-the-critical-projective-lattices.md) with threshold $y$, up to $O(X^{-1/(2\log y)}(\log y)^C)$. Indeed inclusion-exclusion on squarefree scalar divisors $k_0$ costs $O(\min(1/k_0,1/\sqrt X))$ for the omitted harmonic tail by bounded interval sums of the old quadratic character and omission of $q$. For $\alpha\ne1$ the allowed scalar partial sum is $O((\log y)^C)$ by the same computation without a cutoff gain. Formula (5) gives an error $\ll(\log y)^C P^{-9}$, still negligible after summing the absolute orbit weights.

Above $N\mathfrak b>X$, primitive norms $N\alpha>\sqrt X$ are disposed of by (4) with the orbit weights. Otherwise $k>K_\alpha=\sqrt{X/N\alpha}\ge q^{a/4}$. For each $\mathfrak d$ the part with prime divisors already in $\alpha$ has at most $\tau_K(\alpha)$ choices. The rest imposes a squarefree scalar divisor $k_0\mid k$, with at most $3^{\omega(k_0)}$ choices at fixed $k_0$. The exponential after fixing $\mathfrak d$ is monotone in $k$ for every $u$. Abel summation gives $O(\min(1/k_0,1/K_\alpha))$ on the interval, hence a total bound per small $d$ of
$$
       \ll q^{-a/(4\log y)}(\log y)^C
          \sum_{\alpha\text{ in the coset},\ N\alpha\le\sqrt X}
                    \frac{\tau_K(\alpha)}{\sqrt{N\alpha}}.
$$
Splitting off the $w=b_0P^2$-smooth part costs at most $\exp(C_K\sqrt{w}/\log w)$ by its divisor Euler product and the prime upper bound; the rest is in a translate and costs $\ll\exp(D_w)$ by (5).
Since $D_w=o(P/\log P)$, a sufficiently small fixed $b_0$ gives exponential decay in $P/\log P$, uniformly. This proves (6) since the signed sum of the retained weights is $1+O(q^{-\rho+o(1)})$ and $q/(q-1)=1+O(1/q)$ when present.

For the positive cases the two halves of the central integral agree, so twice (6) at $u=1$ gives the nonzero mollified average. This proves the split case in (1). In (2) vanishing of one member implies vanishing of the full indicated orbit by algebraicity and equivariance of the critical value divided by its CM period, as in H. Jia, [*On L-functions of Hecke characters and anticyclotomic towers* (2026), §§2–3](https://arxiv.org/pdf/2412.05867) and the prescribed-angle proof. Thus every member in (2) is nonzero.

## The derivative and the moving prime

Now $q$ is inert, $e=1$. Write
$$
                 E_1(t)=\int_1^\infty e^{-ut}\frac{du}{u}.
$$
The folded central derivative is
$$
        \frac12 L'(1,\psi\theta)
           =\sum_{\mathfrak a}
              \frac{\psi\theta(\mathfrak a)}{N\mathfrak a}
                         E_1(c_\psi N\mathfrak a/q).                 \tag{7}
$$
Indeed the completed Mellin integral has sign minus; on folding at one the two weights are $t^{s-1}-t^{1-s}$ against the theta series and $dt$. Differentiation at one gives $2\log t$. The completed prefactor at one is $q/c_\psi$, its derivative contributes zero since the central value vanishes, and integration by parts gives (7). The central Euler factors at $q$ and the old support are omitted as required by the exact conductor. In particular the logarithm here cannot simply be replaced by $\log q$ inside the mollified sum.

Take $B_1=q^a$ and average uniformly over all prime ideals $\mathfrak l$ over split rational primes with $B_1\le N\mathfrak l\le2B_1$. There are $\gg B_1/P$ by the prime number theorem modulo three. Write $B_{\mathfrak l}=N\mathfrak l$. Multiply (7) by
$$
 M(\theta)\left(1-\frac{B_{\mathfrak l}}
                             {\psi\theta(\mathfrak l)}\right).
$$
In the shifted term with the minus sign, separate $\mathfrak a$ divisible by $\mathfrak l$. Writing $\mathfrak a=\mathfrak l\mathfrak a'$ cancels the scalar and the character exactly. There is no coprimality restriction on $\mathfrak a'$. Thus the unshifted term and this divisible term give precisely the same mollified average as (6), integrated against $du/u$ from one to $B_{\mathfrak l}$, since
$$
               E_1(t)-E_1(B_{\mathfrak l}t)
                   =\int_1^{B_{\mathfrak l}}e^{-ut}\frac{du}{u}.
$$
Their joint value, after averaging $\theta$, is
$$
                (\log B_{\mathfrak l})(C_{y,q}+o(1/\log y)).        \tag{8}
$$
This exact subtraction removes the logarithms of the individual mollifier divisors rather than bounding their absolute values.

For the other shifted terms $\mathfrak l\nmid\mathfrak a$, truncate $N(\mathfrak a\mathfrak d)\le M_0=qXP^2$, using $E_1(t)\le e^{-t}/t$ on the tail. The prime $\mathfrak l$ does not divide $\mathfrak d$ since $B_1>y$. Write $\mathfrak a\mathfrak d=(k)\alpha$ as before. Now $\mathfrak l\nmid\alpha$, so
$$
                        \gamma=\bar{\mathfrak l}\alpha
$$
is a **primitive** ideal. Its direction is exactly the one tested in the orbit average: $\theta(\mathfrak l)^{-1}=\theta(\bar{\mathfrak l})$.
For a given $\gamma$ there are $q^{o(1)}$ choices of $\mathfrak l$ by divisor counting. Its norm is between $B_1$ and $2B_1M_0\le q^{1+3a}$. The weight before the prime average in absolute value is at most
$$
           O(P)\frac{\sqrt{B_{\mathfrak l}}}{k\sqrt{N\alpha}}
           = O(P)\frac{B_{\mathfrak l}}{k\sqrt{N\gamma}},
$$
since the argument of $E_1$ is at least $c_\psi/q$. Averaging the primes removes $B_{\mathfrak l}$ up to $O(P)$, and the scalar harmonic sum and divisor choices cost $q^{o(1)}$. Hence (4) with $t_0=a$ applies to this **entire** leftover average, including the actual $\lambda_d$. Its cost is $O(q^{-c_3})$. In particular no direction on which a short prime happens to lie needs to be assumed absent.

Combining (8) with this error proves that the doubly averaged, explicitly weighted half derivative is $(aP)C_{y,q}(1+o(1))$. This proves the inert assertion in (1), including the individually prescribed primitive tame orbits. Only the nonzero average, not a Galois assertion about logarithms, was needed.

For the [original negative tame specialization](2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md), take $g=(c_0L,q+1)$ at an inert prime, where $c_0$ is the fixed witness multiplier. The exponent $i$ obtained for the target is nonzero, $g\mid i$, $6\mid i$. Thus the hypothesis of its (1) holds for one allowed angle whenever $g\le q^b$. At split primes take $g=(L,q-1)$ and use the original split comparison instead. These implications concern exclusion of nonnative primes in the original Hankel ideal. Neither an allowed nontrivial angle nor a wild positive value proves nonvanishing at the untwisted center.
