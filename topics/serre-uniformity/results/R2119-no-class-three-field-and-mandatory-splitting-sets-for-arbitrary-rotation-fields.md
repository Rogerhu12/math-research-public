# No class-three field, and mandatory splitting sets irrespective of the rotation field

**Proved, including a finite calculation.** For every non-CM $E/\mathbf Q$ and every exceptional prime $p>37$, its actual nonsplit Cartan quadratic quotient $K$ has ordinary class number one or at least five. The assertion is unconditional on the numerator and denominator of $j(E)$. The new exclusion here is class number three, combined with the [class-two exclusion](R2119-the-order-of-a-split-prime-above-two-or-three-in-any-actual-cartan-quotient-field.md) and [class-four exclusion](R2119-all-class-number-four-cartan-quotient-fields-are-excluded-by-global-cyclotomic-units.md).

More generally, for an arbitrary such quotient $K$ and any listed coefficient $p$, **at least one prime in each indicated row for that coefficient must split in $K$**. The $D$ column indexes sample discriminant magnitudes and is not a hypothesis in this splitting assertion.
$$
\begin{array}{r|r|l}
p&D&\text{set requiring a split prime}\\\hline
41&499&83,739,821,1559,2297\\
41&883&739,1231,2297\\
47&283&2069,2351,3761,4513\\
47&331&1129,1693\\
47&379&283,941,2069\\
47&643&283,941,1223,1787\\
47&883&283,659,941\\
47&907&659,1129\\
53&379&1061,1697,2333,3923,4241,6043\\
59&139,379,547,643&709,827\\
59&331&709,1181\\
59&499,907&709,1063\\
107&547&857,1499,2141,5351,6421
\end{array}
$$
For $p=59$, for example, either 709 splits or all of 827, 1063 and 1181 split. The same interpretation applies to the seven probe rows in §3 of the class-four exclusion, for their respective coefficients. A prime ramifying in $K$ does **not** count as a split prime.

## Proof of the splitting test

Take the absolute vector of the [circular-unit proof, §§1–2](R2119-all-class-number-four-cartan-quotient-fields-are-excluded-by-global-cyclotomic-units.md). Its construction uses the actual norm form on $E[p]$, not the discriminant of $K$. In particular its computation of valuations at *all* poles, the first-probe nonzero test for the unit eigenspaces, and the unit decomposition apply here: the largest coefficient is 107 and the same [Buhler–Harvey verification (2009)](https://arxiv.org/abs/0912.2121) covers all of them.

Let $q\equiv1\bmod p$ be a probe which does not split in $K$. If it is inert, every degree-one Frobenius is outer. If ramified, inertia surjects onto the two cosets, so **choose** a degree-one lift in the outer coset. In either case a Tate curve up to twist would have repeated eigenvalues up to a common sign and could only be scalar in the normalizer of order prime to $p$. This is impossible. Take the totally ramified good extension for the chosen lift as in the circular-unit proof. Its reduction has a Frobenius of trace zero modulo $p$, determinant one and square $-I$ on $p$-torsion. These are precisely the outer probes exhausted in that proof; choosing a lift did not change the global unit, and the common scaling of the division polynomial cancels. Thus assuming an entire row fails to split imposes the listed sequence of orbit tests on a **single** absolute vector for $E$. Once the primes in a row have been selected, the algorithm uses no further information about the field.

There is one modification for the coefficients $41,53$, which are $1\bmod4$. The nonsquare twist over $\mathbf F_{q^2}$ still has all $p$-torsion rational since its Frobenius acts as $I$. Its order $n=(q-1)^2+a^2$ for integral trace $a$ may now have $v_p(n)>2$. Write $n=p^\nu m$ with $p\nmid m$. Map an enumerated point to its multiple by $m$ and, if nonzero, keep multiplying by $p$ until the last nonzero point. This always gives a point of order $p$. Every order-$p$ point is attained, up to sign: multiplication by $m$ is an automorphism on the $p$-primary group and in particular maps its order-$p$ subgroup onto itself. The exhaustive scan of the $x$-coordinates and one square root per $x$ suffices, as negation does not affect a line. When $\nu=2$ the entire $p$-primary group is already killed by $p$. This handles arbitrary valuations of $n$ without removing a single model. The basis and Frobenius checks and the orbit comparison of §2 then apply verbatim.

## Application and reproducibility

By the [class-three list, §§2–3](R2119-at-most-one-class-number-three-quotient-prime-on-the-same-original-curve.md), the seventeen pairs obtained by expanding the $D$ column above exhaust the necessary possibilities if $h(K)=3$, with $K$ of discriminant $-D$. For each pair the displayed primes are $1$ modulo $p$ and inert for $-D$ (tested by trial division and the Euler criterion in the loop selecting the probes). In every row the last intersection is empty. This proves the general splitting assertion and simultaneously contradicts all seventeen possibilities.

Use the [exact source](https://github.com/Rogerhu12/math-research-public/blob/b25d0037b27514b590311578964b919da3b2cd28/topics/serre-uniformity/scripts/serre-class-four-global-units.cpp) from the repository root:

```sh
g++ -std=c++17 -O3 topics/serre-uniformity/scripts/serre-class-four-global-units.cpp -o check
./check three
./check 3 41
```

[Public run 48534514758, job 149110220243](https://github.com/Rogerhu12/math-research-public/actions/runs/48534514758/job/149110220243), GCC 15.2.0. The first invocation gives `TOTAL cases=17 unresolved=0`, SHA-256 of stdout `b8b37bc1e7575f7f7a1dded4745f0dc540d829322be3b9df2968ad47fa8622a0`. The second is a positive control for the Eisenstein CM field with $p=41$: three orbits survive ten probes, SHA-256 `d9d3b74862299b3432799e6b0cdaa4be8593ae97cf00571fc46ee5c6570f3252`. Survival of a vector is only a necessary condition. Neither counting survivors in the control nor any assumption on their realization enters the exclusion.
