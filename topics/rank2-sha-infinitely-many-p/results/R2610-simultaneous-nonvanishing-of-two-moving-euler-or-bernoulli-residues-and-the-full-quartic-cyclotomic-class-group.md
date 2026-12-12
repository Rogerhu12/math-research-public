# R2610 — Simultaneous nonvanishing of two moving Euler or Bernoulli residues and the full quartic cyclotomic class group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-simultaneous-nonvanishing-of-two-moving-euler-or-bernoulli-residues-and-the-full-quartic-cyclotomic-class-group.md)。以下保留全部证明正文。

# Simultaneous nonvanishing of two moving Euler or Bernoulli residues and the full quartic cyclotomic class group

Let $H/\mathbf Q$ be any fixed multiquadratic extension. For $p\equiv1\bmod4$ let $C_p$ be the unique cyclic quartic subfield of $\mathbf Q(\zeta_p)$ and put $h=(p-1)/4$. Each of the following assertions holds on a set of primes of positive natural density.

1. One can take $p\equiv1\bmod16$ with $(p/3)=(p/13)=-1$ and $(2/p)_4=-1$, such that
$$
              \operatorname{Cl}(H C_p)[p^\infty]=0,\qquad
                         p\nmid E_h E_{3h}.                                      \tag{1}
$$
Here $E_j$ is the signed Euler number defined by $\operatorname{sech}t=\sum E_jt^j/j!$.
2. One can instead take $p\equiv5\bmod8$ such that
$$
             \operatorname{Cl}(H C_p)[p^\infty]=0,\qquad
                         p\nmid B_{h+1}B_{3h+1},                                 \tag{2}
$$
with ordinary Bernoulli numbers; valuations at $p$ are meant. Both Bernoulli indices are even and strictly between zero and $p-1$ for sufficiently large $p$.

The same two statements can each impose any **compatible fixed abelian Frobenius conditions over $\mathbf Q(i)$** whose conductor is fixed, by omitting its finitely many ramified primes from the Euler-factor prescription below. When the extra conditions distinguish the two prime ideals over a split rational prime, it suffices that one chosen place satisfies them. These are simultaneous moving-index results, not assertions about all Euler or Bernoulli indices at a given prime.

In case (1) the fixed rank-two $E:y^2=x^3+39x$ has a further consequence in its actual original division fields. The two primitive cyclotomic quartic characters in its two-axis quartic quotient have zero entire class components on **every** wild layer. Its whole two-axis quartic field has either zero $p$-class group or precisely $(\mathbf Z/p)^2$, in the latter case supported on a pair of conjugate mixed characters. This improves the three-generator bottom bound of [R2606](R2606-strict-primitive-class-number-bounds-in-the-original-split-and-inert-cm-division-fields.md). The proof uses the exact imaginary cyclic quartic relative class number and finite local prescriptions for all members of a family of $L$-values at one. Bounds which are merely logarithmic in $p$ do not suffice for the imaginary quartic step.

## Making a whole finite list of quartic values small

Let $\mathcal B$ be any nonempty fixed Frobenius class or union of classes in a fixed abelian extension of $K=\mathbf Q(i)$, together with one of the above rational congruences. We count degree-one Gaussian prime ideals in it; fix a compatible class if needed. For $\mathfrak p=(\pi)$ over $p$ put $\eta_\pi(n)=(n/\pi)_4$ for positive rational integers $n$. This is a primitive quartic Dirichlet character modulo $p$, the other choice of place giving the inverse. For any finite list of fixed real quadratic Dirichlet characters $\psi_1,\ldots,\psi_s$ (including the trivial character if desired), and any constant $\kappa>0$, a positive proportion of these prime ideals satisfy
$$
                      |L(1,\eta_\pi\psi_j)|<\kappa\quad(1\le j\le s).            \tag{3}
$$

Here are the details of both the finite prescription and the tail estimate. Include all primes ramifying in the fixed conditions or any $\psi_j$, as well as $2$, in a finite set $S_0$. For a fixed large $y$ prescribe the value $\eta_\pi(r)$ for every prime $r\le y$ outside $S_0$. When all $\psi_j(r)=1$ take $-1$; otherwise take $i$. These prescriptions can be realized simultaneously with $\mathcal B$, by Chebotarev over $K$: the symbol is the Frobenius action on $\sqrt[4]r$, and each new rational prime supplies a fresh inertia axis of order four, disjoint from the old extension and all other axes. For the small primes taking value $i$, every local Euler factor of every character has absolute value at most one. Those with all $\psi_j(r)=1$ contribute $(1+1/r)^{-1}$ for every character. These $r$ include the primes splitting completely in a fixed multiquadratic extension, whose reciprocal sum diverges. The primes in $S_0$ cost a fixed bounded factor regardless of their values. The product up to $y$ consequently becomes arbitrarily small for the full list as $y$ grows. Write $\mathcal B_y$ for the fixed positive-density prime-ideal condition after the prescriptions.

To control the intervening and large rational primes, take $X/2<p\le X$. As in the short logarithmic Euler product proof of [R2602](R2602-the-whole-study-primary-ideal-class-group-vanishes-in-a-growing-quartic-radical-field-for-density-one-primes.md), outside $O(\sqrt X)$ rational primes for the present finite list, one has
$$
 \log L(1,\eta_\pi\psi_j)
     =\sum_{r,m\ge1}\frac{(\eta_\pi\psi_j)(r)^m}{m r^m}\exp(-r^m/Z)+o(1),
                   \qquad Z=(\log X)^{C_0}.                                     \tag{4}
$$
Here $r$ ranges over primes, $C_0$ is a fixed sufficiently large constant, and the logarithm is continued from the Euler product. Use [Thorner–Zaman, Theorem 1.2](https://arxiv.org/pdf/1906.07717) now over $\mathbf Q$; the primitive characters have conductor $p$ times a fixed integer and identify $p$. A zero-free rectangle of fixed width and height $4(\log X)^2$ outside the stated exceptional set permits shifting the Mellin integral for $\log L(1+w)\Gamma(w)Z^w$ to a fixed negative real part. There $\log L\ll\log X$ by Borel–Carathéodory and convexity; taking $C_0$ large makes the error $o(1)$. The finitely many small-prime Euler factors in (4) tend to their unsmoothed logarithms. Powers $m\ge2$ with $r>y$ have total absolute contribution $O(1/y)$.

For the first powers $r>y$, restrict the sum to $r\le Z(\log X)^2$, with negligible error. Conditional on $\mathcal B_y$, its mean square over the degree-one prime ideals in this dyadic interval is at most
$$
                        \sum_{r>y}r^{-2}+o_y(1).                                \tag{5}
$$
Indeed the diagonal gives this bound. For $r\ne r'$ beyond $y$, the cross-character in the varying Gaussian prime is the fourth-root Kummer character of $r/r'$. Expand the indicator of the fixed abelian class condition $\mathcal B_y$ by finite character orthogonality. Every resulting cross-character has exact order four on inertia over $r$, where all fixed characters are unramified. It is therefore nonreal, with conductor norm at most a constant depending on $y$ times $(rr')^2$. This is polylogarithmic in $X$. The uniform prime ideal theorem for these nonreal Hecke characters gives cancellation $O_y(X\exp(-c\sqrt{\log X}))$ for the logarithmically weighted prime-ideal sum, and partial summation gives arbitrarily high log savings for the unweighted sum. No possible real exceptional character is present. The number of pairs is polylogarithmic, so the off-diagonal terms divided by the number of prime ideals in $\mathcal B_y$ tend to zero for each fixed $y$. Prime ideals above inert rational primes contribute only $O(\sqrt X)$ before normalization. This proves (5). [Maynard, Primes represented by incomplete norm forms, Lemmas 4.4–4.5](https://doi.org/10.1017/fmp.2019.8)

Choose $y$ so large that the prescribed finite products are below $\kappa e^{-2}$ and the sum of the $s$ variance bounds in (5) is below $1/4$. Chebyshev and (4) show that a positive proportion of $\mathcal B_y$ satisfies (3) simultaneously. In particular the resulting rational primes have positive lower natural density, as there are only two prime ideals over each. If a positive-natural-density set is desired directly, the vector of real logarithms in (4) has a limiting distribution conditional on the fixed class by the same argument: every fixed truncation has one by finite Chebotarev, and (5) with the fixed initial class bounds the tail in probability uniformly as $y\to\infty$. Choose a threshold slightly below $\log\kappa$ avoiding the at most countably many atoms of the marginals; the strict-box event then has a positive limiting probability, using (3) first with a smaller threshold. For rational conditions invariant under conjugation the absolute values are identical at the two places. For a class not invariant under conjugation one may include its conjugate, with a fixed multiplicity one or two over each rational prime. This proves the density assertion.

## Real and imaginary quartic class numbers

We can enlarge the fixed $H$ to contain $\mathbf Q(i)$. For large $p$ prime to its conductor it is disjoint from $C_p$, since every nontrivial subfield of $C_p$ is ramified at $p$. The order-four characters of the compositum are $\varphi=\eta_\pi\psi$ and their inverses, with $\psi$ among the quadratic characters of $H$. Each cuts out a cyclic quartic field $F$ with unique quadratic subfield $k=\mathbf Q(\sqrt p)$, and has conductor $f=p f_\psi$ (the trivial character has $f_\psi=1$). One has
$$
                \zeta_F/\zeta_k=L(s,\varphi)L(s,\bar\varphi),\qquad
                |\Delta_F|/|\Delta_k|=f^2 .                                     \tag{6}
$$
The class number $h_k$ is odd by quadratic genus theory for the prime discriminant $p$, and $h_k\ll\sqrt p\log p<p$ for large $p$. In particular extension of ideals $\operatorname{Cl}(k)\to\operatorname{Cl}(F)$ has zero kernel, since any kernel element is killed by two.

If $\varphi$ is odd, $F$ is a CM cyclic quartic field and $w_F=2$ for all large $p$. Indeed its unique quadratic subfield is real, and quartic fields generated by exceptional roots of unity have bounded conductor. Its Hasse unit index is one. To see this, every unit $u$ has $u/\bar u\in\mu(F)=\{\pm1\}$ by its archimedean absolute values. If $u/\bar u=-1$ then $u^2$ is a unit of $k$ and $F=k(\sqrt{u^2})$, unramified at every odd finite prime. But $p$ is totally ramified in the cyclic quartic field because $\varphi$ has order four on inertia at $p$. Thus all units come from $k$, giving $R_F=2R_k$. The residue identity in (6) with the full archimedean factors gives the exact positive integer
$$
                \frac{h_F}{h_k}=\frac{f_\psi p}{2\pi^2}|L(1,\varphi)|^2
                                  =\frac{|B_{1,\varphi}|^2}{2}.                 \tag{7}
$$
In the second equality use the functional equation of a primitive odd character, $|L(1,\varphi)|=\pi|B_{1,\bar\varphi}|/\sqrt f$. Formula (7) is the classical imaginary quartic relative class number in this setting. For related explicit quartic formulas see [Hudson, Class numbers of imaginary cyclic quartic fields and related quaternary systems](https://msp.org/pjm/1984/115-1/pjm-v115-n1-p09-s.pdf).

Take (3) with $\kappa$ sufficiently small that $f_\psi\kappa^2/(2\pi^2)<1$ for all the finitely many choices of $\psi$. Thus the integer in (7) is less than $p$ and $p\nmid h_F$ for every odd quartic companion.

If $\varphi$ is even, $F$ is totally real of unit rank three, while $k$ has unit rank one. The subgroup of units of relative norm one has rank two; every non-torsion element of it generates $F$, since it cannot belong to the sole proper subfield $k$. All such units have height $\gg\log p$, uniformly for this fixed $H$: bound the discriminant by the discriminant of the integral unit generator as in R2602. Hence the two-dimensional Euclidean logarithmic lattice of norm-one units has covolume $\gg(\log p)^2$ by packing. Its real subspace is orthogonal to the embedded $k$-unit lines. Their lattice product has index bounded absolutely in the full unit lattice since for each unit $u$, $u^2=(u\bar u)(u/\bar u)$ where the bar now denotes the nontrivial automorphism over $k$. The conventional regulator normalizations differ by constants of fixed degree only. It follows that $R_F/R_k\gg(\log p)^2$. By (6) the relative class number is $\ll_H p |L(1,\varphi)|^2/(\log p)^2=o(p)$ on the same set (or on a density-one set by (4)). This proves vanishing for every even companion too.

The quadratic characters of $H C_p$ have fixed conductors or fundamental discriminants of size $O_H(p)$, so their quadratic class numbers are less than $p$ for large $p$ by the usual quadratic class number bound. Taking the integral character idempotents now proves the full class group assertion: the $p$-class component for each character descends to the cyclic field cutting it out, by prime-to-$p$ norm and extension. The trivial one comes from $\mathbf Q$. These arguments also show vanishing for every subfield of the compositum.

## Reading the two moving Euler and Bernoulli indices

First suppose $p\equiv1\bmod16$. Enlarge $H$ by $\mathbf Q(i)$ and use the odd companion $\varphi=\eta_\pi\chi_{-4}$ from (7). The defining sum for its first generalized Bernoulli number is
$$
 B_{1,\varphi}=\frac1{4p}\sum_{a=1}^{4p}a\,\eta_\pi(a)\chi_{-4}(a)
             =-\frac12\sum_{x=1}^{p-1}(-1)^{\lfloor x/2\rfloor}\eta_\pi(x).
                                                                                 \tag{8}
$$
Indeed group the lifts $x+jp$, $0\le j<4$, and use $\sum_j\chi_{-4}(x+jp)=0$. Since $p\equiv1\bmod4$, $\sum_j j\chi_{-4}(x+jp)$ is $-2$ for $x\equiv0,1\bmod4$ and $2$ for $x\equiv2,3\bmod4$.

For $0\le m<p$ the $m$th exponential coefficient of $\sum_{x=0}^{p-1}(-1)^{\lfloor x/2\rfloor}e^{xt}$ modulo $p$ is $E_m$. In fact the four-term blocks and last term give
$$
    \frac{1+e^t}{1+e^{2t}}\bigl(1-e^{(p-1)t}\bigr)+e^{(p-1)t}
       \equiv \frac{2e^t}{1+e^{2t}}\pmod{p,t^p}.
$$
The exponential series here are truncated below $p$ and the denominators with constant term two are invertible. Under the two embeddings of $\mathbf Z[i]$ at $p$, the character $\eta_\pi(x)$ reduces respectively to $x^h$ and $x^{3h}$. Therefore (8) reduces to $-E_h/2$ and $-E_{3h}/2$. As $p$ does not divide (7), the norm of (8) is prime to $p$. This proves both nonvanishings in (1).

Now suppose $p\equiv5\bmod8$. The primitive $\eta_\pi$ itself is odd, so (7) with $f_\psi=1$ proves that $B_{1,\eta_\pi}$ is a unit at each of the two Gaussian places. Under the two $p$-adic embeddings write this character as $\omega^a$ for $a=h,3h$, with $\omega$ the Teichmüller character. For these positive odd $a$, $k=a+1$ is even and $2\le k<p-1$. The elementary congruence
$$
                         B_{1,\omega^a}\equiv B_k/k\bmod p                      \tag{9}
$$
may be checked as follows. In $\mathbf Z_p$, $\omega(x)\equiv x^p\bmod p^2$, so the left side reduces to $(1/p)\sum_{x=1}^{p-1}x^M$ for $M=1+pa$. Faulhaber's formula reduces the latter to $B_M\bmod p$: its next term has $B_{M-1}=0$, and for later terms the powers of $p$ dominate their possible denominators by the von Staudt–Clausen theorem. Explicitly the coefficient with shift $j\ge3$ is $\binom{M}{j-1}p^{j-1}B_{M+1-j}/j$, of valuation at least $j-2-v_p(j)\ge1$ for $p\ge5$. Finally the classical Kummer congruence for $M\equiv k\bmod(p-1)$ gives $B_M/M\equiv B_k/k\bmod p$, and $M\equiv1\bmod p$. This proves (9), and hence both nonvanishings in (2).

## The residual two-axis quartic group

Take $H\supseteq K$ in (1). The two characters $(1,1)$ and $(3,3)$ in the notation $(a,b)=\lambda^{ah}\bar\lambda^{bh}$ of R2606 are the two primitive powers of the fourth-order cyclotomic character $\omega^h$. Their class components in the actual two-axis quartic field vanish by $p$-class vanishing for $KC_p$, and both ramify at the two study places. The local inflation–restriction argument of R2606 propagates both integral vanishings to every $K(E[p^m])$. Intersect the positive-density set with the density-one set of R2606. The only possible bottom classes in the two-axis field are now in the inverse pairs
$$
             (1,2),(3,2),\qquad (2,1),(2,3).
$$
Each pair has total length at most one by R2606. Complex conjugation exchanges the two pairs and matches their components, so if any one is nonzero there are precisely two conjugate components of order $p$ and the full group is $(\mathbf Z/p)^2$. Under $(2/p)_4=-1$ the four pure quartic axis characters also vanish integrally throughout the wild tower, as do the three nontrivial anticyclotomic quartic characters. Thus at least eleven of the fifteen nontrivial characters vanish there; each of the at most four remaining nontrivial characters needs at most one generator. Those statements concern tame characters of order dividing four. The isogeny character of the original rank-two elliptic curve has order $p-1$, and its entire usual primary group is still unbounded by this argument.
