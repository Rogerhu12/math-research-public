# Both ordinary directions in the same finite Fourier table, with the full slope-three bound on the étale direction

Let $E:y^2=x^3+225$ with $\Lambda=\Omega\mathcal O$ for $K=\mathbf Q(\delta)$, $\delta^2=-3$ and $\mathcal O=\mathcal O_K$. Keep $f=DG$ from the primitive conductor-$90$ character, the four copies of $J=-y/x$, and the original differential. Use $J(O)=0$, its constant Laurent coefficient. At a sufficiently large ordinary prime $p=\pi\rho$ write $\mathfrak p=(\pi)$ for the marked place and $\rho=\bar\pi$. In this embedding $E[\pi^\infty]$ is connected and $E[\rho^\infty]$ is étale. Write $h_p$ for the order of the original trivial-tame measure at its origin.

Take integral ideals prime to $90$, choosing once and for all generators of the prime ideals and multiplying them, with the same Frobenius normalization at the marked prime. For a resulting element $\lambda$ write $A_\lambda=\mathcal O/(\lambda)$, $P_\lambda=\Omega/\lambda$, $n_\lambda=\mathrm N(\lambda)$. We use
$$
 \epsilon_\lambda(x)=\exp(2\pi i\,\operatorname{Tr}_{K/\mathbf Q}
                                      (x/(\delta\lambda))),\qquad
 B_{g,\lambda}(a)=\frac1{n_\lambda}\sum_{b\in A_\lambda}
                 \epsilon_\lambda(-ab)\,g([b]P_\lambda).
$$
The inverse different $\delta^{-1}\mathcal O$ makes this a perfect additive pairing, also when the rational prime below a factor is inert. Define on the full finite ring
$$
 R_\lambda(z)=\sum_{\substack{a_0,\ldots,a_4\in A_\lambda\\
                                     a_0a_1a_2a_3a_4=z}}
                     B_{f,\lambda}(a_0)\prod_{i=1}^4 B_{J,\lambda}(a_i).
                                                                    \tag{1}
$$
These are algebraic numbers. Restriction of the index to a divisor of $\lambda$ gives exact pushforward, by finite Fourier orthogonality and compatibility of $P_\lambda$ and $\epsilon_\lambda$ under division by a CM factor. This applies jointly to all ideals. On one split prime ideal the ring is cyclic additively; its additive pairing only changes the primitive root from an initially chosen one. In (1), changing this root or the chosen point reindexes via a fifth power and preserves all indexwise bounds.

For $\lambda=\pi^m\rho^n\lambda'$ with $(\lambda',p)=1$, at every index and every $m\ge0$ one has
$$
 h_p\ge4\quad\Longrightarrow\quad
 v_{\mathfrak p}R_\lambda(z)\ \ge\
 \begin{cases}
 0 & n=0,\\
 -5 & n=1,\\
 -3n & n\ge2 .
 \end{cases}                                                       \tag{2}
$$
The bounds are uniform in the entire prime-to-$p$ ideal $\lambda'$. In particular the two mutually conjugate prime ideals over a given rational study prime may both occur to unbounded depth in this single system. The slope three cannot be decreased uniformly: taking $m=0,\lambda'=1$ recovers exactly the raw opposite-column comparison for the conjugate marking, with maximum negative valuation $3n+O_p(1)$ on at least one unit coset. This sharpness uses the [opposite-place measure and its nonzero positive moment](2026-12-09-the-denominator-at-the-opposite-ordinary-place-and-the-archimedean-size-of-the-native-fivefold-fourier-coefficient.md) and its [uniform fifth-power reindexing](2026-12-09-a-single-cyclotomic-fourier-coefficient-detecting-the-fourth-order-ordinary-condition-on-the-curve-with-coefficient-225.md); it is independent of finiteness of the usual primary group.

## The auxiliary ideals of residue characteristic different from the study prime

The unweighted CM traces of the two inputs are
$$
 \sum_{T\in E[\gamma]}g(z+T)=\kappa_g(\gamma)g([\gamma]z),\qquad
        \kappa_f(\gamma)=\chi(\gamma)^{-1}\gamma^2,\quad
        \kappa_J(\gamma)=\gamma .                                   \tag{3}
$$
Here $\chi$ is the inverse finite part of the primitive Hecke character. These formulas, including the constant-term convention at $O$, and the following crucial consequence at the original connected place were proved in [integral interpolation](2026-12-09-integral-interpolation-of-every-mixed-fourier-coefficient-from-the-native-condition-at-one-ordinary-prime.md), (3)–(5):
$$
           h_p\ge4\quad\Longrightarrow\quad
                   B_{f,\pi^m}*B_{J,\pi^m}^{*j}
                    \text{ integral at every index},\quad 0\le j\le4.
                                                                    \tag{4}
$$
The product here is multiplicative convolution of the additive Fourier arrays. For $m=0$ each array has its specified scalar value at $O$.

Write $A'=A_{\lambda'}$, $D=B_{f,\pi^m}$, $J_m=B_{J,\pi^m}$. Chinese remaindering gives independent point indices and additive phases on every local ideal factor. More explicitly for coprime $\lambda_1,\lambda_2$ write the point index as $b=\lambda_2b_1+\lambda_1b_2$, so the two points are $[b_i]P_{\lambda_i}$ and the two phases have the same reduced Fourier index $a_i=a\bmod\lambda_i$. The same argument applies by iteration. For a fixed index $a\in A'$ the connected column corresponding to any nonzero prime-to-$p$ shift of the old function is bounded integral provided that its reduction does not meet a pole. The bound follows by expanding the rational function on the formal disc in the integral Igusa parameter and taking its finite Fourier specialization. The $f$ shifts at all these points avoid its old poles. For $J$ the only exceptional shift is zero, contributing $J_m/n_{\lambda'}$ independently of $a$. This holds for $A'$ a product of arbitrary prime-ideal power rings, since the nonzero shifts have order prime to $90p$.

For every $\gamma\mid\lambda'$ summing the $f$ columns on the index ideal $(\gamma)\subset A'$ gives
$$
        (\mathrm N\gamma)^{-1}\kappa_f(\gamma)[\gamma]D.             \tag{5}
$$
Indeed the point sum is over $E[\gamma]$ by orthogonality, and then (3) applies. Here $[\gamma]$ is multiplicative pushforward on the connected index. On local ideal valuation strata use inclusion-exclusion in (5). A constant auxiliary factor in any slot lets us sum its index $w$ last. The constraint $cw=y'$ has, on $\mathcal O/\mathfrak l^e$, exactly $(\mathrm N\mathfrak l)^t$ solutions if $y'\in\mathfrak l^t$ and zero otherwise, where $t=\min(e,v_{\mathfrak l}(c))$. On $A'$ multiply these ordinary integers. With the other indices fixed, this count depends on the $f$ index only through its local valuations. Thus in the factors containing $J_m$ the $f$ column can be summed by (5), after which (4) applies. All other factors are integral. This proves the first line of (2) and allows an arbitrary prime-to-$p$ ideal, including higher residue degrees and both primes over another split rational prime.

## The Kloosterman sum for the second direction at the study prime

Now put $N=p^n$ with $n\ge1$. First take a unit in the $\rho$ index. Expand the finite transforms in this direction in their original **point** coordinates $b_i\bmod N$. Keep every connected index and every $A'$ index, as well as the product constraint on each. The scalar from summing the five étale Fourier indices is $N^{-5}$ times
$$
 {\rm Kl}(y;b)=
  \sum_{\substack{x_i\in(\mathbf Z/N)^\times\\\prod x_i=y}}
               e_N(-\textstyle\sum_i b_ix_i),\qquad p\nmid y,         \tag{6}
$$
where the choice of primitive $e_N$ incorporates the inverse-different factor. For $b\ne0$ in the point ring, the entire connected disc at $[b]P_{\rho^n}+[c]P_{\lambda'}$ avoids all the old poles of both inputs for every $c\in A'$. Indeed the first summand reduces with its exact nontrivial $p$-power order. It cannot cancel prime-to-$p$ old or auxiliary points. Every such Fourier column in $A'$ is therefore integral, its Fourier denominator being a $p$-unit.

Suppose first that each of the four $J$ slots has $b_i\ne0$. The $f$ slot is integral whether or not $b_0=0$. For $n\ge2$ the scalar (6) is divisible by $p^{2n}$ in the cyclotomic integer ring. To see this, if all five $b_i$ are multiples of $p^{n-1}$, the sum is $p^{4(n-1)}$ times the level-one sum, which suffices. Otherwise let $t<n-1$ be their minimum valuation. The sum is $p^{4t}$ times the sum at level $n-t$ with at least one unit input. At the last digits the critical equations in the four freely varying units force all $b_ix_i$ equal modulo $p$, hence all $b_i/p^t$ must be units for a nonzero reduced sum. With unit inputs and level $n-t\ge2$, the five-variable stationary formula gives a factor $p^{2(n-t)}$ times a signed integral sum of phases. For even levels this is the sum over the lifted stationary points; at odd levels the nonsingular four-variable finite Gaussian has determinant $5$ up to unit squares and contributes $p^2$ times a sign. This is precisely the prime-power sum used in the cited opposite comparison, with a unit change of the additive character. For $n=1$ integrality of (6) suffices. These terms of (1) therefore have the denominators in (2).

It remains essential to handle unshifted $J$ inputs, since they are the singular connected columns. Partition the $b_i$ in the four $J$ slots by the *exact* set of indices at which $b_i=0$. Pick one such index $i$. Eliminating $x_i$ from (6) gives the separate Ramanujan sums
$$
            {\rm Kl}(y;b)=\prod_{j\ne i} c_N(b_j),\qquad
            c_N(b)=p^{n-1}\big(p\mathbf1_{b=0}
                                     -\mathbf1_{p^{n-1}\mid b}\big).
                                                                    \tag{7}
$$
There is no remaining $y$-dependent phase. Keep the $f$ point input unrestricted. After removing the four factors $p^{n-1}$, its weighted $b_0$ sum is the difference of $p$ times the unshifted $f$ column and the sum of the $f$ columns over the whole $E[\rho]$. By (3) this difference, as a family of $A'$ columns, is
$$
          pD_a-\kappa_f(\rho)[\rho]D_{\rho^{-1}a}.                  \tag{8}
$$
Here $D_a$ denotes the unshifted (in the étale $p$-point variable) connected $f$ column at $a\in A'$. To check the index, in $f(\rho z+[\rho c]P_{\lambda'})$ replace $c$ by $\rho^{-1}c'$ in the phase at $a$. The factor $[\rho]$ on the connected Fourier index is by pushforward; $\rho$ is a unit there. The old labels in $\kappa_f(\rho)$ remain in (8).

If a slot with $b_i=0$ is expanded in its $A'$ point index, it gives $J_m/n_{\lambda'}$ plus a bounded integral column. All slots with $b_i\ne0$ are bounded as already proved. If at least one $J_m$ is used, sum its constant $A'$ index last. The count preceding (5) and (8) reduce the $f$ factor to an integral combination of translates of $D$. The unit substitution $a\mapsto\rho^{-1}a$ preserves all those valuation strata. Thus (4) applies to the *actual* $j$ singular factors in every term. Without a $J_m$ all columns were already integral. We have shown that after the scalar $p^{4(n-1)}$ in (7) no further integrality is lost. Including $N^{-5}$ gives lower bound $-n-4$, which is at least $-3n$ for $n\ge2$, and equals $-5$ for $n=1$. This proves (2) for every unit $y$, independently of the chosen $A'$ output.

## Nonunits and sharpness in the two independent depths

For $y=p^s y_0\ne0$, $s<n$, partition by the five exact valuations $t_i$ of the étale Fourier inputs; their sum is $s$. Removing $p^{t_i}$ from an index amounts to tracing its point input over $E[\rho^{t_i}]$. This multiplies the normalized column by $(\kappa_g(\rho)/p)^{t_i}$, and moves the other point variables by $[\rho^{t_i}]$. In detail the remaining étale point generator is $[\rho^{t_i}]P_{\rho^n}=P_{\rho^{n-t_i}}$. The residual additive character for $p^{t_i}a$ consequently introduces the unit $\pi^{t_i}$ multiplying $a$ in the smaller étale index, since $p^{t_i}=\rho^{t_i}\pi^{t_i}$. The changes on the connected and auxiliary indices are likewise multiplications by units. In a multiplicative convolution these changes only reindex the output by the product of the slot scalars. Push all the unit étale inputs from depth $n-t_i$ to depth $n-s$ to impose their product constraint. Pushforward on units is exact between these positive depths, since all lifts of a unit are units. Each list is therefore a reindexed unit coefficient already bounded above, times the indicated scalar of valuation $-s$. For $n-s\ge2$ the loss is at most $s+3(n-s)\le3n$, and for $n-s=1$ it is $s+5=n+4\le3n$ if $n\ge2$. The remaining zero output follows by subtraction: the sum over all étale indices is exactly the $n=0$ table with the other outputs specified. This proves (2) as claimed.

The native fourth-order condition can still be recovered by uniform boundedness in $m$ at any **fixed** étale depth, when the other auxiliary levels are fixed. For instance with $\lambda'=1$, summing all unit étale outputs gives exactly
$$
 \left(1-\frac{\kappa_f(\rho)}p[\rho]\right)
 \left(1-\frac{\kappa_J(\rho)}p[\rho]\right)^4 (D*J_m^{*4}).        \tag{9}
$$
At the only possible pole, the inverse first-power character, the two Euler terms evaluate to $1-\chi(\rho)^{-1}/\pi$ and $1-1/p$. Both are nonzero. Thus if $h_p<4$, the family of sums (9) is unbounded in the connected depth $m$. Since there are only finitely many outputs at fixed $n$, they cannot all be bounded. Equivalently one may sum all étale indices to recover the original table with no Euler operator. This argument does not confuse the negative valuation of an Euler factor with a zero.

Under the fourth-order condition, formula (2) controls the same algebraic table in *every* prime-to-old ideal direction, including both primes above the study prime. It permits étale growth of exactly the slope already present for the opposite pure tower. Extending it to an archimedean distribution that identifies the native unsmoothed low coefficients is a further assertion.
