# R2369 — One compatible unit disk solution of all two-type rotation equations and the exact cost at every prefix

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-compatible-unit-disk-solution-of-all-two-type-rotation-equations-and-the-exact-cost-at-every-prefix.md)。以下保留全部证明正文。

# One compatible unit disk solution of all two-type rotation equations and the exact cost at every prefix

The [first-lattice construction](../notes/2026-12-12-the-exact-complex-cost-of-solving-the-two-type-integral-rotation-equation-below-the-leading-coefficient-radius.md) uses a new set of rotations at each length and has a radius loss from the ordinary unit-support tests. Here a choice of orientation at every split prime allows a **single** family of series on the open unit disk, with all earlier coefficients left unchanged at every extension. The local requirements on the inputs are specified explicitly. The scalar obstruction at split primes is the coefficient-lattice second inverse, whose finite-depth exponent can be smaller than the first-lattice one.

## Conditions on the sources and the assertion

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$. Use $E_{225}$ and its true $C=s_{225}$ on $E_1$, the additive coordinate $z$, $U=(\sigma/w)^{90}$ and $X=w^6=x^{-3}$ as in the [two-type comparison](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md). Use positive six-divisible jets only. In degree through $N$, $W_{v,N}$ at a finite place $v$ of $K$ means that the coefficients of $A/U$ in $X$ are integral. In particular, on a difference zero in lower degrees, its first potentially nonzero additive coefficient and the corresponding algebraic coefficient are equal. Write $\rho(a)A(z)=A(az)$ and $T_a=1-\rho(a)$.

Fix any allowed finite set $S$ of omitted rational primes containing those through 13. At each rational split prime $l$ choose $\pi_l$ over it, $\xi_l=\pi_l/\bar\pi_l$, and call the place with $v(\xi_l)=1$ the selected place. At a retained split $p$ take any topological generator $b_p$ of $\mathbf Z_p^\times$, and write $D_v=T_{b_p}$ at its selected place. Impose the following conditions on each individual input $A_\xi$.

* At every retained inert prime and every nonselected place of a retained split prime, require $A_\xi\in W_{v,N}$.
* At the selected place over each retained split prime require
$$
          A_\xi\in D_v W_{v,N}\quad \text{if }v(\xi)=0,\qquad
          A_\xi\in D_v^2 W_{v,N}\quad \text{if }v(\xi)>0.             \tag{1}
$$
All rotations below have nonnegative valuation at every selected place. These are images of integral jets under one or two differences of a generator. They do not use the original arithmetic readings.

Set $g=\xi_7,\ h=\xi_{13}$. With $L_n=100(n+1)^4$ and $d_n=\lceil C_0\log(2n)\rceil$ for a sufficiently large absolute constant, use the nested lists
$$
       \mathcal R_n=\{u g^i h^j : u=1\ \text{or}\ u=\xi_l,\ 
            l\le L_n\ \text{split},\quad 0\le i,j\le d_n\}-\{1\}.       \tag{2}
$$
Here $u=1$ is always included before the final removal of the identity. Keep distinct rotations once. Each list has polynomial size and polynomial multiplicative heights. Require $[z^n]A_\xi=0$ if $\xi\notin\mathcal R_n$, so each degree contains finitely many inputs. One may, in addition, prescribe at $v\mid S$ that $[z^n](A_\xi-A_\xi^*)$ be integral, with
$$
         A_g^*=b\sum_{6\mid n,\ n>0}
              \frac{C^{(n)}(0)}{n!(1-g^n)}z^n,\qquad A_\xi^*=0
              \quad(\xi\ne g).
$$
These optional affine normalizations prevent the use of arbitrarily small real steps from localization. At an omitted place we do not require integrality of $A_g^*$.

**Theorem.** For $N$ a multiple of six the positive integers $b$ for which
$$
                   b C=\sum_{\xi}T_\xi A_\xi\pmod {z^{N+1}}              \tag{3}
$$
has solutions over $K$ as above are precisely the multiples of
$$
 \begin{split}
  B_N&=\prod_{p\notin S,\ {\rm inert}}p^{(e_p-t_p)_+}
            \prod_{p\notin S,\ {\rm split}}p^{(d'_p-t_p)_+},\\
  m_p&=\lfloor N/(p-\chi_K(p))\rfloor,\quad e_p=m_p+v_p(m_p!),\\
  d'_p&=\max(\{0\}\cup\{j+v_p(j):1\le j\le m_p\}).
 \end{split}                                                          \tag{4}
$$
Here $t_p$ is the valuation of the normalized first derivative of the actual principal transform. Infinity contributes exponent zero. For any fixed allowed $b$ at length $N$, **every** admissible solution at a shorter prefix with the same $b$ extends to $N$ respecting the support restrictions in (2).

There are such solutions with
$$
            \sum_{\xi\in\mathcal R_N}\sup_{|z|\le1}|A_\xi(z)|
                              \le O(b)+\exp(o(N))                     \tag{5}
$$
for the polynomial representatives, including the optional normalizations. Thus the logarithm of the infimum of this sum over all solutions and all $b$, divided by $N$, tends to
$$
 \sum_{\substack{p\notin S\ {\rm inert}\\t_p<\infty}}
                 \frac{p\log p}{p^2-1}
          +\sum_{\substack{p\notin S\ {\rm split}\\t_p<\infty}}
                 \frac{\log p}{p-1}.                                  \tag{6}
$$
In particular, **all** the retained usual primary groups are infinite if and only if there is one family of $K$-coefficient series satisfying (1) and the other stated local conditions through every prefix with
$$
                C(z)=\sum_{\xi\in\bigcup_n\mathcal R_n}
                                    (A_\xi(z)-A_\xi(\xi z)),\quad |z|<1,
                                                                         \tag{7}
$$
where the inputs themselves are absolutely normally summable on every compact subdisk, even after taking absolute values coefficientwise. The main assertion for $E_{225}$ is equivalent to ruling out (7) after **every** further finite deletion.

## The local image at a split prime

We give the extension proof since simply having a generator at each final length need not give compatible global lifts. On the ordinary formal disk at a retained split prime, $\rho(a)$ acts integrally on $W$ for every $a\in\mathbf Z_p$, including nonunits. Indeed use the integral multiplicative formal coordinate and the unit frame in the [ordinary coefficient-lattice proof](../notes/2026-12-11-two-rational-rotations-for-the-whole-factorial-defect-and-the-exact-second-inverse-on-the-ordinary-disk.md). In that coordinate the operation on the full series is substitution by $(1+T)^a-1$. It respects the sixth-power subspace. If $v(a)>0$, $T_a$ is an automorphism of $W$ by the positive triangular diagonal. If $a$ is a unit, $T_a W\subset D_v W$: approximate $a$ by powers of $b_p$, telescope and use closedness of the finite lattice. In particular the images in (1) do not depend on the generator.

Every allowed summand lies in $D_v^2 W$ at the selected place, by commutativity and the preceding inclusions. For $p\le n+1$ the member $\xi_p$ of the degree-$n$ list is contracting and $T_{\xi_p}$ is an automorphism of this image. The exact obstruction for $bC$ to lie in $D_v^2 W$ through $N$ is $v_p b\ge(d'_p-t_p)_+$, by the generator case of the second-inverse formula just cited. When $p>n+1$ both images in (1) are all of $W$ through $n$, since the relevant generator diagonals are units.

Suppose a solution through $n-6$ is given, and $B_N\mid b$ with $n\le N$. At a selected place with a contracting direction in $\mathcal R_n$, lift every active input in its allowed image through $n$, setting previously inactive inputs initially to zero. Such lifts exist by truncating the defining image of $W$. The error lies in $D_v^2 W$ with earlier coefficients zero. Correct it with the inverse contracting difference in just one input. This correction has zero earlier coefficients because the difference is diagonal on additive powers. The argument applies also when the contracting label has just become active.

At the nonselected place the ratios can have negative valuations. When this happens choose an active $\eta$ of least valuation. Both
$$
     T_\eta^{-1}=-\rho(\eta^{-1}) T_{\eta^{-1}}^{-1},\qquad
     T_\eta^{-1}T_\xi=
        T_{\eta^{-1}}^{-1}\big(\rho(\xi/\eta)-\rho(\eta^{-1})\big)
$$
preserve $W$, since $\eta^{-1}$ contracts and $\xi/\eta$ is integral. Lift the inputs in $W$ arbitrarily and apply $T_\eta^{-1}$ to the error. The two formulas and $C\in W$ show that the correction belongs to $W$, even if individual terms of the error do not. Again the earlier coefficients remain zero.

## Inert places and large unit places

At an inert prime all the ratios act integrally on $W$. If $p\le n+1$, the closed subgroup generated by the active ratios and the sixth roots of unity is the full norm-one group. In fact a generator modulo $p^2$ can be written in the form
$$
                    (a+\sqrt{-3})/(a-\sqrt{-3}),\qquad 1\le a\le p^2.
$$
The Cayley parametrization covers the residual generators and has unit derivative there. The lift is a topological generator. Factoring $a+\sqrt{-3}$ into primes gives this ratio as a product of active $\xi_l$ to integer powers and a sixth root: its norm is at most $p^4+3\le L_n$, and inert and ramified factors contribute only units of finite order. This proves the group assertion with the prescribed orientations.

For a topological generator $u$ the sum of the images $T_\xi W$ equals $T_u W$ by telescoping, approximation and closedness. The same is true on the sublattice of jets having zero earlier coefficients: all the unit rotations preserve it and their inverses do too. By the [inert generator calculation](../notes/2026-12-11-a-logarithmic-family-of-rotation-denominators-with-the-exact-common-inert-defect-and-large-individual-growth.md) the exact obstruction at length $N$ is $v_p b\ge(e_p-t_p)_+$. This lower bound on $b$ also holds even without generation since all images lie in $T_u W$. To extend, lift the individual inputs in $W$. The error is in $T_u W$ and vanishes in lower degrees. Its inverse by $T_u$ is still zero there, so the image equality on this sublattice corrects the error with no changes to earlier coefficients.

In either reduction type, when $p>n+1$ and all active ratios are units, we only need an active ratio with $\xi^n\ne1\bmod v$. Such a ratio exists. For $p\le 4(n+1)^2$ use a Cayley parameter $1\le a\le p$ giving a generator modulo $p$. Its norm bound $a^2+3\le L_n$ allows the same factorization argument. For larger $p$ take $1\le a\le 2(n+1)^2$; the Cayley values are distinct modulo $p$ after discarding at most two nonunit parameters, so they cannot all be roots of $X^n-1$. Their norms also fit. Since sixth roots disappear in degree $n$, some individual factor has the required property. Through these degrees $W$ is ordinary additive coefficient integrality (or just use its leading coefficient on a correction). The error at the last coordinate is therefore removable. At omitted places the optional constraint is a coset on each additive coordinate separately and $A^*$ itself is a local solution at that coordinate.

## Global extension and radius one

For a fixed earlier solution, the local conditions on each new coefficient, before applying the equation, are cosets of local ideals. At all places except the selected split ones the step is the local unit ideal, using the optional normalization at the omitted places. At a selected split place the step is generated by $(1-b_p^n)^a$, $a=1$ or $2$ according to (1). Indeed lift in the image of the whole lattice; on an input difference vanishing in lower degrees the preimage under the generator differences vanishes there as well. Its last additive coefficient could be any local integer. Consequently all step ideals contain the rational integer
$$
               H_n=\prod_{\substack{p\notin S\ {\rm split}\\p-1\mid n}}
                                  p^{2(1+v_p n)} .
$$
Only finitely many cosets differ from the local integer rings. To obtain a global solution use finite CRT to choose global representatives, allowing fractional values at the finitely many places where needed. Each remaining variable ranges over a fractional ideal. The row evaluated on the product of these ideals has image the sum of their multiples by the row entries, itself a fractional ideal. Local solvability already proved gives membership of the remaining target at every place, hence a global lift. This proves (4) and the extension assertion, with the additional normalization. If it is omitted, the identical argument uses unrestricted variables at the omitted places, or the same cosets for the new coordinate only.

For control of size use the uniform enlarged-square estimate (4) of the first-lattice construction. Its proof allows any list of polynomial size and polynomial heights as here, with the factor from the number of vectors replaced by a polynomial in $n$. Explicitly each additional block for $\xi_l$ has $|\pi_l|\le 10(n+1)^2$. Represent the two powers of $\pi_l,\bar\pi_l$ divided by a common $\bar\pi_7^{kn}$ using $k=O(\log(2n))$ digits in the fixed base square. Each digit uses only the [fixed-square last-minimum theorem](../notes/2026-12-12-subexponential-last-minima-for-the-relations-on-a-fixed-square-of-cm-rotations.md) for $g,h$. The construction needs a further fixed width depending on a chosen tolerance $\epsilon$, which fits in $d_n$ for all sufficiently large $n$ with $C_0$ fixed. Thus the kernel of $(1-\xi^n)_{\xi\in\mathcal R_n}$ has a spanning set of integral vectors of length $O_\epsilon(n^{O(1)}\exp(\epsilon n))$. In particular the last independent length is $\exp(o(n))$ in the upper-bound sense. No effective rate for this little-oh is needed.

Every $H_n$ times an integral kernel vector can be added to a global lift. We have
$$
                    \log H_n\ll (1+\tau(n))\log(2n)=o(n)
$$
by indexing $p$ by the divisor $p-1$ of $n$ and bounding the product of $p^{v_p n}$ by $n$. Subtracting the particular target coefficients of $A^*$ leaves a vector in the complex kernel. Round it in a parallelepiped of the indicated integral kernel vectors multiplied by $H_n$, using also the cube-root multiples. There are only polynomially many vectors. Thus we can achieve, for a single bound independent of the earlier solution and of $b$,
$$
                     \sum_{\xi\in\mathcal R_n}
                 |[z^n](A_\xi-A_\xi^*)|\le \exp(o(n)).                \tag{8}
$$
At finitely many small degrees use any fixed integral basis of the kernel and enlarge the bound there. Since $|1-g^n|^{-1}\le|\pi_7|^n$ and $C$ is entire, the absolute coefficient sum of $A_g^*$ on the closed unit disk is $O(b)$. Summing (8) gives (5).

Conversely the supremum norm of (3) on the unit disk, or just comparison of the first nonzero coefficient, gives a lower bound by a constant times $b$ for the sum of norms. For each fixed prime the limit of the logarithmic contribution in (4) divided by $N$ is the indicated term of (6) if $t_p$ is finite. In the split case $m_p\le d'_p\le m_p+\log_p(m_p)$ for $m_p\ge1$. For domination one can use $d'_p\le2m_p$ and the factorial upper bound at inert places. This proves (6) by finite partial sums and dominated convergence when the sum is finite.

Finally, if all retained $t_p$ are infinite, use $b=1$ at **every** step, choosing the lift with (8) each time. Each new coefficient has finite support, and (8) implies absolute convergence of the double series of coefficient magnitudes on every strictly smaller disk. This proves (7). Conversely an identity of the stated kind gives (3) with $b=1$ at all depths, so every retained $t_p$ is infinite. This is an equivalence for the original primary groups. The proof has not excluded this type of normally convergent representation on the open unit disk.
