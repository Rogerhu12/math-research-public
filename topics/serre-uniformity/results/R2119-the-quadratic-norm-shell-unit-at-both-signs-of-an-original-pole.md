# The quadratic norm-shell unit at both signs of an original pole

**Proved.** Fix a non-CM $E/\mathbf Q$, $J=j(E)$, an actual nonsplit-normalizer exceptional prime $p>37$ and its genuine rotation field $K$. Put $n=(p-1)/2,\ L=(p^2-1)/4$, and let $N$ be the full odd part of $L$. The real quadratic field of the construction is
$$
 M=\begin{cases}\mathbf Q(\sqrt p)&p=1\bmod4,\\
 \text{the third quadratic field of }K\,\mathbf Q(\sqrt{-p})&p=3\bmod4 .
 \end{cases}
$$
The coefficient prime is unramified inert in $K$, so the second $M$ is genuine, real, and ramified at $p$. There is a single exact norm-one number $W\in M^\times$ whose valuations are divisible by $L$ everywhere. Both signs of the pole prime are visible to this construction, including $q=-1\bmod p$, where the $p$-th power residue of a real cyclotomic unit is always trivial. No other exceptional coefficient, nonquadratic own type or class-number hypothesis is required.

At fixed $p,M$, effectively computable positive-density sets of $q=-1\bmod p,\ q=1\bmod N$ are forbidden as poles of *every* original curve with this input. If the congruences already force $q$ inert in $M$, the whole such progression is forbidden. For $p=1\bmod4$, these exclusions are independent of the unknown original rotation field. For any fixed virtual value $w=[W]$, in the finer compatible progression $q=-1\bmod p,\ q=1\bmod 2L,\ q$ split in $M$, the density of the allowable Frobenius classes is at most
$$
                 {2\gcd(12,L)\over L}\ \le\ {96\over p^2-1}
$$
relative to that progression. The same upper bound holds with $q=+1\bmod p$. The progression is always compatible for $p=1\bmod4$. There is also a rational invariant encoding all the true poles at once:
$$
   J=A/b^p,\qquad W+W^{-1}=C/b^L,\qquad
   b\ \mid\ p^{3p}C^p-(-1)^n A^L ,
   \tag{1}
$$
where both fractions are in lowest terms with $b>0$. If $b>1$, the squareclass of $C^2-4b^{2L}$ defines $M$.

## The exact product and its divisor

Identify the marked $\mathbf F_p$-space $E[p]$ with $\mathbf F_{p^2}$ and use its nondegenerate anisotropic norm $Q$. Let $\chi$ denote the quadratic character of $\mathbf F_p^\times$. Using one rational Weierstrass model, set
$$
              W=\prod_{v\in E[p]\setminus\{0\}}\psi_2(v)^{\chi(Q(v))}.
$$
The values are nonzero, every nonzero norm occurs $p+1$ times, and the total weight is exactly zero. Any common factor in a change of Weierstrass equation cancels. The sum and product really use *all* nonzero vectors, including $v$ and $-v$; for the odd division function $\psi_2$ these two signs must be retained when computing the Tate leading coefficient.

If $\sigma$ is in the marking normalizer then $Q(\sigma v)=\det(\sigma)Q(v)$ in the Cartan and $Q(\sigma v)=-\det(\sigma)Q(v)$ in its other coset. Hence $W^\sigma=W^{\theta(\sigma)}$, where
$$
       \theta=\left(\frac{\det\rho_{E,p}}p\right)\,\kappa_K^{\,n}.
$$
This is exactly the real character of $M$ displayed above, so $W\in M^\times$ and its quadratic norm is 1. In particular its valuation at the unique prime over $p$ is zero. A different compatible norm normalization can invert $W$, with no change in the theorem. At each potentially good place away from $p$, passage to a good model makes every order-$p$ section disjoint in the special fiber from $[2]^*(O)-4(O)$. Thus all valuations of $\psi_2$ on nonzero $p$-torsion have the same vertical contribution, which cancels. This includes residue characteristic two.

At a true pole $q$ the original Tate criterion gives $q=\pm1\bmod p$, $v_q(J)=-p m_q<0$. For $q=1\bmod p$ the original Frobenius is scalar, since the Tate representation has both eigenvalues 1 up to the central quadratic twist and the actual normalizer is prime to $p$. Thus $q$ splits in $K$. For $q=-1\bmod p$ the two distinct eigenvalues $1,-1$ up to a sign rule out the nonsplit Cartan, so $q$ is inert in $K$. The pole never ramifies in $K$. In either case $\theta(q)=1$, so $q$ splits in $M$.

Let $T$ be the Tate parameter after the possible preliminary quadratic twist. There is $t\in\mathbf Q_q$ with $t^p=T$ and $v_q(t)=m_q$. For $q=-1\bmod p$ this follows from $p\mid v_q(T)$, since raising to $p$ is an automorphism of residue and principal units. For $q=1\bmod p$, $\mu_p$ is local and the prime-to-$p$ normalizer kills the whole Tate Kummer representation. Write the labels as $u=z^b t^a,\ 0\le a<p,\ b\in\mathbf F_p$, with $z$ a primitive $p$-th root in the unramified quadratic extension if needed. Transporting the norm form gives $Q(a,b)=c b^2+h ab+k a^2$, $c\ne0$, with nonsquare discriminant. Its weight along $a=0$ is the constant $\chi(c)$ for $b\ne0$. For each $a\ne0$ completing the square gives
$$
                 \sum_{b\in\mathbf F_p}\chi(Q(a,b))=-\chi(c).
$$
Indeed $\sum_x\chi(x^2-u)=-1$ for $u\ne0$ by counting $(x-y)(x+y)=u$.

In the Tate theta normalization the function is, up to one common factor, $u\,\vartheta(u^2;T)/\vartheta(u;T)^4$; see the [absolute division-polynomial construction](R2119-all-class-number-four-cartan-quotient-fields-are-excluded-by-global-cyclotomic-units.md). Its $t$-valuation is $\min(a,p-a)$, independent of $b$. The sum over $1\le a<p$ is $n(n+1)=L$. Therefore $v_q(W)=-\chi(c)Lm_q$ in the chosen embedding. The conjugate prime of $M$ has the opposite valuation. The original $J$ can have poles only away from $p$ at these levels. This proves that $W$ is an ordinary virtual $L$-unit and that $W+W^{-1}$ has exactly the stated reduced denominator; at a prime dividing $b$ there is no cancellation between its two summands. If there is a pole $W$ is not rational, and $(W-W^{-1})^2=(W+W^{-1})^2-4$ gives the squareclass assertion in (1).

## The leading unit, including at an inert pole

For $a>0$, set $h_a=\lfloor 2a/p\rfloor$. The leading unit of the displayed theta expression is $(-1)^{h_a} z^{b(1-2h_a)}$, with all omitted terms of the form $1+O(t)$ over the unramified splitting field. The product of the signs over all such labels, with their actual integral weights, is $(-1)^n$: there are $n$ values with $h_a=1$, and each row has odd total weight. Every remaining phase in these rows belongs to $\mu_p$. For $a=0$ pair $b,-b$; the root-of-unity phases cancel, and their product is
$$
      {\eta_{2b}\over\eta_b^4},\qquad
       \eta_b=(1-z^b)(1-z^{-b}).
$$
Since $b\mapsto2b$ permutes the indices modulo signs and $\prod_{b=1}^n\eta_b=p$, the product along the full axis is $p^{-3\chi(c)}$. Thus
$$
         W=(-1)^n \xi\, p^{-3\chi(c)}t^{-L\chi(c)}(1+O(t)),
                  \qquad \xi\in\mu_p .                   \tag{2}
$$
All displayed quantities except potentially $\xi$ and the error factor are in $\mathbf Q_q$. At $q=-1\bmod p$, reduction of its unit part forces $\xi=1$ since $\mu_p(\mathbf F_{q^2})\cap\mathbf F_q^\times=1$. At a split pole $\xi$ is a local $L$-th power because $(p,L)=1$. Raising the negative-valuation branch $W^{\chi(c)}$ to the $p$-th power removes it for either sign. Here $J=T^{-1}(1+O(T))$, and $W+W^{-1}=W^{\chi(c)}(1+O(t^{2L}))$. Hence
$$
             p^{3p}(W+W^{-1})^p/J^L=(-1)^n+O(t).
$$
This proves (1) at precision $q^{m_q}$ for all prime powers of $b$.

If $q=1\bmod 2L$, the sign in (2) is also an $L$-th power and all principal units are $L$-th powers. Consequently
$$
                Wp^3\ \ \text{or}\ \ Wp^{-3}
                       \quad\in\mathbf Q_q^{\times L}.       \tag{3}
$$
For odd $N\mid L$, $q=1\bmod N$ suffices for (3) with $N$ in place of $L$; in particular it suffices for the full odd part $N$. This step does not require a second exceptional prime, any extra divisibility of a pole order, or a real cyclotomic $p$-th residue at the inert pole.

## Prime sets and density

For the quantitative assertion let $B_0=M(\mu_p,\mu_{2L})$. All ground fields in this step are abelian over $\mathbf Q$. In $B_0^\times/B_0^{\times L}$ the order of $[p]$ is at least $L/2$. Indeed if $p^a\in B_0^{\times L}$, then $B_0$ contains its positive root $p^{a/L}$, since it contains $\mu_L$. By Bézout it contains $p^{1/e}$ with $e=L/\gcd(a,L)$. The polynomial $X^e-p$ is Eisenstein, and for $e>2$ its real root field is not normal, so cannot lie in an abelian extension. Thus $e\le2$. More precisely $L\mid2a$. For $D_\pm=W p^{\pm3}$, any automorphism acting nontrivially on $M$ sends $D_\pm$ to $W^{-1}p^{\pm3}$, so that a relation $[D_\pm]^a=1$ implies $L\mid12a$. Both Kummer classes therefore have order at least $L/\gcd(12,L)$.

Consider the full residue class $q=\varepsilon\bmod p,\ q=1\bmod 2L$ with $q$ splitting in $M$, $\varepsilon=\pm1$. If compatible it specifies a unique $\delta\in\operatorname{Gal}(B_0/\mathbf Q)$ fixing $M,\mu_L$. In a normal Kummer extension adjoining $L$-th roots of $W,p$ and their conjugates, write a lift of $\delta$ as $g$. For either $D_\pm$, evaluation $g(\sqrt[L]{D_\pm})/\sqrt[L]{D_\pm}$ takes values in $\mu_L$, and varying $g$ in the full coset varies this value on a coset of a subgroup of size $\operatorname{ord}[D_\pm]$ by Kummer duality. Relation (3) requires $g$ to fix a root, and in fact every root, since $\mu_L$ is in $\mathbf Q_q$. Thus the proportion of permitted lifts is at most twice $\gcd(12,L)/L$. Conjugation over the rationals can exchange the two signs or invert their classes, which preserves the union of these fixed-root conditions. Chebotarev proves the relative density bound stated above. At the finitely many primes dividing field discriminants the exact local condition (3) still holds for every true pole.

For a prime set independent of $W$, put $T=M(\mu_p,\mu_N)$, and let $V$ be the image in $T^\times/T^{\times N}$ of the minus part of the ordinary virtual $N$-units of $M$. This finite group is effective via the units and ideal class group of a real quadratic field. The odd integer $N$ is at least $(p-1)/2$: one of $p-1,p+1$ has 2-adic valuation exactly one. Thus $N>3$. The class of $p$ has full order $N$ in $T$ by the same pure-root argument and oddness. It is independent of $V$, since an automorphism nontrivial on $M$ negates $V$ and fixes $[p]$, and multiplication by two is invertible. This argument does not assume $N$ coprime to $[T:M]$.

If the target congruences and splitting in $M$ are compatible, take the unique automorphism $\delta$ of $T$ specified by $q=-1\bmod p,\ q=1\bmod N,\ q$ split in $M$. It has order two and acts trivially on $V,[p]$ and on $\mu_N$. In the normal Kummer extension $T((V+\langle[p]\rangle)^{1/N})$ it has a unique involutive lift: it centralizes the odd kernel, and squaring is bijective on that kernel. This lift fixes the roots of every representative in $M$ at issue, as its action on each has ratio in $\mu_N$, which it fixes, and its square is one. Now multiply this lift by kernel elements killing $V$ and taking a primitive value on $[p]$. The result is a nonempty conjugation-stable set of lifts (or take its union of conjugates); its proportion in the $\delta$-coset is $\varphi(N)/(N|V|)$. At the resulting unramified primes every possible $[W]$ gives trivial $N$-th-power value, whereas $[p]^3$ does not. Formula (3) forbids the prime as a pole for every curve with that $M$. If $\delta$ does not exist, all primes in the residue progression are already excluded by the necessary splitting in $M$. For $p=1\bmod4$, $M=\mathbf Q(\sqrt p)$ is fixed by complex conjugation at $p$, so the specified $\delta$ always exists. For $p=3\bmod4$ no uniformity across the varying real fields is claimed.

The preceding [absolute $p$-unit split-pole tests](R2119-curve-independent-forbidden-split-poles-and-global-denominator-tuple-densities.md) use residue characteristic order $p$ in $\mathbf F_q^\times$ and hence do not evaluate the inert poles. Here it is the exact quadratic-weight cusp divisor $L$ on the full set of linear norm labels that supplies the necessary distinct exponent. The inequalities describe effective necessary Frobenius packets, not a bound on the size of every pole or every exceptional coefficient.