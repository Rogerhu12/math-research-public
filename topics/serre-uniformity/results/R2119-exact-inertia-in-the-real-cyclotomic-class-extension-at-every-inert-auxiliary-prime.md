# Exact inertia in the real cyclotomic class extension at every inert auxiliary prime

Keep the integral original comparison of [the split auxiliary powers](R2119-simultaneous-full-cyclic-cartan-class-quotients-at-all-split-auxiliary-powers-with-all-small-primes-deleted.md). Thus $E/\mathbf Q$ is non-CM of integral invariant $J$, with an actual nonsplit-normalizer prime $p>37$ of rotation field $M=\mathbf Q(\sqrt{-3})$, $p\equiv2\bmod3$, and $E[p]\simeq A_C[p]$ for $A_C:y^2=x^3+C$.

Take any finite set $\mathcal I$ of primes
$$
         5\le\ell<p^2/16,\qquad \ell\equiv2\bmod3,\qquad
                    \rho_{E,\ell}(G_{\mathbf Q})
                         =\mathrm{GL}_2(\mathbf F_\ell).
$$
In particular $\ell\ne p$. For each choose $0\ne P_\ell\in E[\ell]$ and put
$$
   F=\prod_{\ell\in\mathcal I}\mathbf Q(\{\pm P_\ell\}),\qquad
   T=\prod_{\ell\in\mathcal I}\mathbf Q(\zeta_{3\ell})^+ .
$$
These are composita. Define
$$
 \mathcal S=\{\ell\in\mathcal I:v_\ell J=1\text{ or }2\},\qquad
 d_\ell=\begin{cases}
        \gcd(4,\ell-1)&\ell\in\mathcal S,\\
        1&\text{otherwise}.
        \end{cases}
$$

**Theorem.** We have $[F:\mathbf Q]=\prod_{\ell\in\mathcal I}\big((\ell^2-1)/2\big)$. The maximal everywhere unramified subextension $U/F$ of $FT/F$ satisfies
$$
             \operatorname{Gal}(U/F)\simeq
                \prod_{\ell\in\mathcal I}
                      \mathbf Z/\big((\ell-1)/d_\ell\big).          \tag{1}
$$
Every prime of $F$ above a rational prime $q\notin\mathcal S$ with either $q<p^2/16$ or $3\nmid v_qJ$ splits completely in $U$. Hence the ordinary class group after killing all these prime classes maps onto (1).

Set $m=\operatorname{lcm}_{\ell\in\mathcal S}((\ell-1)/2)$, with empty lcm one. There is a number field $B/\mathbf Q$ of degree $m$, linearly disjoint from the compositum of the full selected division fields and $M$, such that the same quotient holds for $FB$, now with **all** primes over $q<p^2/16$ and over $3\nmid v_qJ$ deleted, including the selected shallow primes themselves.

Every $\ell>37$ in the numerical range with $v_\ell J=1,2$ automatically has full image. More generally every preassigned finite list of inert auxiliary primes $\ell\ge17$ has full image when $p$ is sufficiently large by [the fixed auxiliary level result](R2119-uniform-complete-splitting-from-one-coefficient-prime-at-any-fixed-auxiliary-level.md), §1, and special linear perfection. No uniform fullness hypothesis on all moving inert primes is used.

## 1. The character and the local conditions away from its own prime

Let $\chi$ denote the character of $M$, $\delta_\ell$ the mod-$\ell$ determinant. The character $\lambda_\ell=\delta_\ell\chi$ cuts out $\mathbf Q(\zeta_{3\ell})^+$ by its kernel on $(\mathbf Z/3\ell)^\times$. All the full division groups and the quadratic group of $M$ occur independently. Indeed the commutator of the joint image surjects onto each $\mathrm{SL}_2(\mathbf F_\ell)$, which is perfect with unique simple quotient $\mathrm{PSL}_2(\mathbf F_\ell)$. The simple quotients have distinct orders, so Goursat's lemma and induction give their full special linear product. The determinants and $\chi$ are independent by cyclotomic surjectivity. The stabilizer of each pair has index $(\ell^2-1)/2$ and still has every determinant, by taking diagonal matrices with first entry one in an adapted basis. Thus
$$
                     \operatorname{Gal}(FT/F)
                            =\prod_{\ell\in\mathcal I}\mathbf F_\ell^\times
$$
by the characters $\lambda_\ell$.

For $q\ne\ell$ satisfying either deletion condition, the characteristic polynomial on $E[\ell]$ of every decomposition element $g$ is that of multiplication on $\mathbf F_{\ell^2}$ if $\chi(g)=1$, and has trace zero if $\chi(g)=-1$. Indeed for $q<p^2/16$, $q\ne p,\ell$ use [the integer trace comparison, §1](R2119-a-real-cyclic-quartic-class-extension-over-the-five-torsion-pair-field.md) and reduce at $\ell$, now inert. For $q=p$ the argument in §3 there works unchanged at any inert $\ell\ge5$, since the order-three subgroup again has centralizer $\mathbf F_{\ell^2}^\times$. For larger $q$ with $3\nmid v_qJ$, inertia contains an order-three element. Its centralizer is the same torus, and tame Frobenius conjugation preserves or inverts the element according to $\chi$. Thus fixing a pair forces $\lambda_\ell(g)=1$. In fact a root $\pm1$ in the first case is a double root, while the second case then has roots $1,-1$.

At $q=\ell\notin\mathcal S$ the same condition follows from the formal parameter proof of §2 there. Here are the details covering also $v_\ell J=0$. The common good reduction extension at $\ell$ has identical traces on the two reductions by the integer comparison, so the source reduction is supersingular. For an integral short model write $h=v_\ell\Delta$ and scale by $\pi=\ell^{h/12}$. Geometric inertia has order $12/\gcd(h,12)$ dividing six by the $p$-comparison, hence $h$ is even. If $v_\ell J=0$ then $3\mid h$ and both scaled coefficients are integral over $\mathbf Q_\ell$ itself. If $v_\ell J\ge3$ then the scaled linear coefficient has valuation at least one, and the constant coefficient is a unit. All formal coefficients below degree $\ell^2$ of multiplication by $\ell$ are divisible by $\ell$ in either case. In the second case reduce the universal series modulo $\ell$ and the linear coefficient, using supersingularity of every smooth $y^2=x^3+b$ in this characteristic.

With $\varpi=\ell^{1/(\ell^2-1)}$, the nonzero torsion parameters $z$ have valuation $1/(\ell^2-1)$. On the injective coordinate $\overline{z/\varpi}$ inertia acts by the tame character of order $\ell^2-1$ to exponent $1-h(\ell^2-1)/12$. For $\ell>5$ this image cannot be contained in $\mathbf F_\ell^\times$, since multiplying the exponent by six and using evenness of $h$ would give $\ell+1\mid6$. For $\ell=5$ use the odd exponent and the order-eight subgroup from the cited §2. The image thus generates $\mathbf F_{\ell^2}$ as an algebra. As in that proof, decomposition acts by multiplication or multiplication composed with $\ell$-power according to $\chi$. This proves the required splitting at the nonshallow own primes.

## 2. The two slopes at a shallow own prime

Now take $w=v_\ell J\in\{1,2\}$ and write $\ell=6t-1$. On the scaled good model $y^2=x^3+a x+b$ one has $v_\ell a=w/3$, $v_\ell b=0$. The formal series $[\ell](z)$ has Newton vertices through its first unit coefficient
$$
                (1,1),\qquad (\ell,w/3),\qquad(\ell^2,0).           \tag{2}
$$
To see the middle valuation, the coefficient of degree $\ell$ modulo $\ell$ is the Hasse invariant, the coefficient of $x^{\ell-1}$ in $(x^3+ax+b)^{(\ell-1)/2}$. This identity follows by integrating the normalized invariant differential to obtain the formal logarithm: in the identity $\log_E([\ell](z))=\ell\log_E(z)$ the degree-$\ell$ comparison modulo $\ell$ leaves the coefficient of $z^{\ell-1}$ in the differential. The coefficients of $[\ell]$ below degree $\ell$ are divisible by $\ell$ by the same identity. In characteristic $\ell$ the differential coefficient is the residue of $z^{-\ell}dx/(2y)$ at infinity, with $z=-x/y$. Substituting gives $-(x^3+ax+b)^{(\ell-1)/2}x^{-\ell}dx/2$, whose residue is the stated coefficient because the abscissa has pole order two. These identities hold universally modulo $\ell$. In the Hasse polynomial the smallest exponent of $a$ is one, with monomial $a b^{t-1}$ coming from $2t-1$ factors $x^3$, one $ax$ and $t-1$ factors $b$. Its multinomial coefficient is a unit. Higher coefficients below degree $\ell^2$ have valuation at least $w/3$ by the universal reduction used above. This proves (2).

The $\ell-1$ roots of largest valuation $(1-w/3)/(\ell-1)$, together with zero, form a stable line by the formal law. In particular at a moving $\ell>37$ this precludes a nonsplit-normalizer prime by [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), so [R1](R1-exact-remaining-image.md) gives fullness.

On inertia the line and quotient characters are $\delta_\ell^e,\delta_\ell^{1-e}$, where
$$
                 e=1-w/3-h(\ell-1)/12 .
$$
Indeed the scaled parameter is $\ell^{h/12}$ times the rational-model parameter. Dividing by an element of valuation $(1-w/3)/(\ell-1)$ gives the indicated exponent relative to the tame character on $\ell^{1/(\ell-1)}$, equal to the cyclotomic character on inertia by the leading term of $\zeta_\ell-1$. Since $h$ is even and $h\equiv-w\bmod3$, the exponent is integral. Up to adding $(\ell-1)/2$ it is
$$
      e=1-t\quad(w=1),\qquad e=1-2t\quad(w=2).
$$
For $N=\ell-1=6t-2$, both $\gcd(N,2e)$ and $\gcd(N,2(1-e))$ divide four, and the larger equals $\gcd(N,4)$. This is immediate on substituting the two expressions. Fixing any pair therefore forces the determinant on inertia to have order dividing $d_\ell$, since one diagonal eigenvalue must be $\pm1$.

This upper bound is attained among the primes over $\ell$. Choose an inertia element of determinant of order $d_\ell$. By the gcd computation it has an eigenvector with eigenvalue $\pm1$. Its cube still has determinant of order $d_\ell$ and is scalar up to sign on every other selected torsion module, since the geometric inertia order there divides six. By full image one can place the eigenvector on the chosen pair by conjugation, thus choosing a prime over $\ell$. All other $\lambda$-coordinates are trivial on this inertia. This proves that the full inertia subgroup generated over $\ell$ is precisely the subgroup of order $d_\ell$ in its own coordinate.

Only primes over three and the selected auxiliary primes can ramify in $FT/F$. Three was handled by §1, and all the fields adjoined are real. Removing the computed inertia subgroups proves (1), with the stated splitting and ordinary class group quotient.

## 3. Restoring complete splitting at all shallow primes

For $m>1$ take a monic integral polynomial of degree $m$ irreducible modulo each prime in $\mathcal S$ and Eisenstein at one extra prime unramified in the compositum of the selected full division fields and $M$. The coefficient conditions are compatible by the Chinese remainder theorem. Let $B$ be a root field, taking $B=\mathbf Q$ for $m=1$. The extra prime is totally ramified in $B$, so the intersection with the indicated Galois compositum is trivial. Thus $UB/FB$ retains its group. Every $\ell\in\mathcal S$ is inert in $B$.

At such an $\ell$ the two diagonal characters on the full decomposition group have the form $\delta_\ell^e\nu,\delta_\ell^{1-e}\nu^{-1}$ with $\nu$ unramified and valued in $\mathbf F_\ell^\times$. Every decomposition element over $FB$ has Frobenius exponent divisible by $m$, so $\nu$ takes only the values $\pm1$ there. Fixing the selected pair again forces $\delta_\ell^{d_\ell}=1$ by the same gcd test. Also $\chi^{d_\ell}=1$ since $d_\ell$ is even. Thus the own coordinate is trivial in (1) and all others already vanish by §1. This gives the asserted complete splitting and proves the final class quotient.
