# R2097 — Uniform minimal analytic rank on every bounded-index tame orbit at all prime-power conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-uniform-minimal-analytic-rank-on-every-bounded-index-tame-orbit-at-all-prime-power-conductors.md)。以下保留全部证明正文。

# Uniform minimal analytic rank on every bounded-index tame orbit at all prime-power conductors

Let $K=\mathbf Q(\sqrt{-3})$, with ring of integers $\mathcal O$. Fix a finite list of old finite characters $\epsilon$ on $(\mathcal O/\mathfrak f)^\times$, allowing the primitive old modulus $\mathfrak f$ to vary in a fixed list. In the following formula take $p$ a large rational prime outside the old data, $k\ge1$, and
$$
    G_{p,k}=(\mathcal O/p^k)^\times/(\mathbf Z/p^k)^\times,\qquad
    |G_{p,k}|=p^{k-1}(p-\chi_K(p)),\qquad
    \chi_K=\left(\frac{-3}{\cdot}\right).
$$
This group is cyclic. At a split prime take the ratio of the components, and at an inert prime use the residue field quotient and the logarithm on the principal units. Assume that
$$
          \Psi((z))=z\,\epsilon(z)\beta(z),\qquad
                       \beta\in\widehat G_{p,k}                       \tag{1}
$$
is an arithmetic Hecke character of conductor $\mathfrak f p^k$ with $\Psi((m))=m\chi_K(m)$ for positive rational integers prime to the conductor. In particular the entire product in (1) is trivial on units. Its two individual finite factors need not be trivial on units. The conjugate infinity type is covered by conjugation of the lattice variable. Assume
$$
                   \frac{|G_{p,k}|}{\operatorname{ord}\beta}\le H          \tag{2}
$$
for a fixed $H$, that is, $|\ker\beta|\le H$. In particular the wild order is exactly $p^{k-1}$ for $p>H$. The case of an ordinary ring class character of full order at conductor $p^k$ uses the quotient by the image of $\mu_6$, of order three in $G_{p,k}$. A full local character before this quotient, with its compensating old character, is allowed as well.

**Theorem.** Uniformly in $k\ge1$ and in both splitting types, for every sufficiently large $p$ each character (1)–(2) satisfies
$$
      \operatorname{ord}_{s=1}L_K(\Psi,s)=
                \begin{cases}0&\text{if the sign is }+1,\\
                              1&\text{if the sign is }-1 .
                \end{cases}                                         \tag{3}
$$
The assertion includes simultaneously any fixed finite number of such old characters. There is no sifting assumption on $p-1$ or $p+1$.

Here is the more precise average. Fix $D$ divisible by six and by the conductor of the maximal abelian subfield of a fixed Galois field containing $K$ and all old character values. Additional fixed divisibility of $D$ is allowed. Average over exponents $a$ uniformly in $(\mathbf Z/\operatorname{lcm}(D,\operatorname{ord}\beta))^\times$ with $a\equiv1\bmod D$, replacing $\beta$ by $\beta^a$, and write the resulting character as $\Psi_a$. Put
$$
     S_{p,\mathfrak f}=
         L(1,\chi_K)\prod_{\ell\mid pN\mathfrak f}
                           (1-\chi_K(\ell)/\ell).
$$
Then, according to the common sign, the average of $L_K(\Psi_a,1)/2$ or of $L_K'(\Psi_a,1)/(2\log(p^k))$ equals
$$
                              S_{p,\mathfrak f}+o(1).                \tag{4}
$$
The error tends to zero uniformly in $k$ and the main term stays bounded away from zero. This is a different range from [the wild theorem with trivial tame part](../notes/2026-12-11-individual-positive-values-at-every-odd-wild-index-from-three-onward.md): retaining an angle of bounded index changes the kernel of the character projector even at $k=1$.

## 1. Projective directions and the coefficient of a given order

The old conductor is invariant under conjugation. Indeed $\Psi(\mathfrak a)\Psi(\bar{\mathfrak a})=N\mathfrak a$ on ideals avoiding both conductors, by the rational restriction and the fact that $\chi_K(N\mathfrak a)=1$ there (away from the different). Thus $\Psi^c=\bar\Psi$ as Hecke characters. The primitive theta newform is of weight two and trivial nebentype by the same rational restriction. The rational prime $3$ divides the old norm of the conductor: otherwise the restriction of the finite part on rational units away from $pN\mathfrak f$ could not be $\chi_K$, by the Chinese remainder theorem. In particular the primitive integral ideals prime to the conductors, after removing positive rational integer factors, are supported on split primes outside $pN\mathfrak f$. For each such split prime only one of its two ideals can occur in a primitive ideal.

Write $g$ for the corresponding vector of signed exponents as in [the folded moment calculation](../notes/2026-12-11-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md). A primitive generator $z$ is determined up to $\mu_6$, and
$$
            H(g)=|z|=\prod_{\ell}\ell^{|g_\ell|/2}.
$$
The trivial vector is denoted by $1$. To avoid any loss of the unit compensation, for a nontrivial vector use **any** associate $z$. Let $t$ be the order of $\beta(z)$ with this choice. The absolute value of the averaged coefficient in the central Dirichlet series is at most
$$
                  \frac{C_D}{H(g)\varphi(t)}.                       \tag{5}
$$
Moreover it vanishes unless $t\mid D\,\operatorname{rad}((p-\chi_K(p))p)$ for $p\nmid D$. Indeed on each prime-power factor $\ell^u$ of $t$, the exponents vary independently. If $\ell\nmid D$, averaging a primitive root over units gives zero for $u\ge2$ and absolute value $1/(\ell-1)$ for $u=1$. If $\ell\mid D$, the average is zero for $u>v_\ell D$ and is a root of unity otherwise. This proves (5) with a fixed constant. Although the order may change with an associate, the full coefficient is independent of the choice. We may overcount by allowing all six associates.

For each admissible $t$ let $N_t(T)$ count directions of height at most $T$ for which some associate has $\beta(z)^t=1$. The set of their residues in $G_{p,k}$ is covered by at most $Ht$ classes. One such class specifies a primitive line modulo $p^k$ in a fixed integral basis of $\mathcal O$. Its inverse image is a lattice of index $p^k$. Thus
$$
          N_t(T)\ll_H t(1+T^2/p^k).                                \tag{6}
$$
For example choose a shortest lattice vector of length $\lambda$. On its line there are $O(1)$ primitive directions, and the other parallel rows meeting the ball number $O(T\lambda/p^k)$, each with $O(1+T/\lambda)$ points, when $\lambda\le T$. This proves (6) also for thin lattices.

The weights $1/\varphi(t)$ must be retained in the short-product estimate below. The crude estimate
$$
       \sum_t \frac{t}{\varphi(t)}\le \exp(C_0 L/B),\qquad
                  L=\log p,\quad B=\log L                          \tag{7}
$$
holds for a fixed $C_0$. Here and throughout we sum only over admissible divisors as in (5). Indeed the number of distinct primes dividing $p-\chi_K(p)$ is $O(L/B)$ by the factorial lower bound on a product of distinct primes. The extra factor $p$ and fixed powers from $D$ do not affect the estimate.

## 2. A short-product bound after summing the orders

Put $T_0=L^{1/2}$ and $T_1=\exp(K_0 L/B)$, where $K_0>2C_0+10$ is fixed. We show
$$
           \sum_t \frac{N_t(T)}{T\varphi(t)}
                    \ll \exp(-c B/\log B)
                  \qquad(T_0\le T\le T_1)                          \tag{8}
$$
with an improved exponent proportional to $\log T$ in place of $B$ when $T$ is larger. We give the estimate in detail since counting all order divisors with (7) alone loses the short range.

Choose $h=\lfloor c_0 B\rfloor$ for a small fixed $c_0>0$, and $\sigma=1/2-1/\log B$. Require $2c_0K_0<1/2$. In one fixed orthant of the signed prime coordinates all $h$-fold products of the retained vectors are primitive. Choose one eligible associate for each input. The product has an associate in the same subgroup $\ker(\beta^t)$ and height at most $T^h$. Thus there are $O_H(t)$ distinct product directions, since $T^{2h}\le p^{1/2}$. With the signs fixed, the ordered norms of the $h$ inputs determine their directions. The multiplicity of a product of norm $m$ is consequently at most $\tau_h(m)$.

For $1/3\le \sigma\le1/2$,
$$
          \log\tau_h(m)\le\sigma\log m+
                                      O(h^{1/\sigma}/\log h).
$$
Indeed at a prime $l>h^{1/\sigma}$ assign its labelled factors to the $h$ positions, giving at most $h^e\le l^{e\sigma}$ choices for its exponent $e$. At the smaller primes use the local Euler factor $(1-l^{-\sigma})^{-h}$ after multiplication by $l^{-e\sigma}$, and sum the logarithms by the prime counting upper bound. In the present range $h^{1/\sigma}\ll h^2$ with absolute implied constant for $0<c_0\le1$. The $h$th root estimate in a fixed orthant is therefore
$$
        \ll_H t^{1/h}T^{2\sigma}\exp(C_1 c_0 B/\log B).              \tag{9}
$$

A direct restoration of all signs at $T_0$ can cost a substantial part of this saving. We reduce that cost as follows. The orientation loss by independent random signs is at most $2^{\omega(m)}$ for the norm of an individual **input**, $m\le T^2$. The inequality $\omega(m)!\le m$ gives, writing $u=\log T\ge B/2$,
$$
       2^{\omega(m)}
             \le\exp\big((2\log2+o(1))u/\log u\big)
             \le\exp(1.5u/\log B)
$$
for large $p$, uniformly in $T$. Choose $c_0$ still smaller so that $C_1 c_0<1/16$. Since $2\sigma u=u-2u/\log B$, we obtain
$$
               N_t(T)\ll_H t^{1/h}T\exp(-u/(4\log B)).              \tag{10}
$$

Finally
$$
                  \sum_t\frac{t^{1/h}}{\varphi(t)}
                            \ll_{D,c_0} B^{C_2}.                      \tag{11}
$$
Indeed for primes $l\le L^2$ we have $l^{1/h}\le\exp(4/c_0)$ for large $p$, so the corresponding Euler product is polynomial in $B$ by Mertens' estimate. For larger primes the sum of $l^{1/h}/(l-1)$ is $o(1)$ since there are $O(L)$ primes available and the summand is $O((L^2)^{-1+1/h})$. The fixed primes of $D$ have bounded exponents. Combining (10) and (11) proves (8) with upper bound $O(B^{C_2}e^{-\log T/(4\log B)})$. In particular its sum over dyadic shells in the stated range tends to zero.

## 3. The actual central value or derivative

The theta newforms associated to $\Psi_a$ are coefficient conjugates: extend the power automorphism to fix the indicated old Galois field, using the choice of $D$. The finite character of the ideals in the theta coefficients changes exactly as in (1). All conductors are the same. The sign is constant, since the Fricke involution at this level acts rationally on weight-two cusp forms of trivial character and its eigenvalue is rational. We use the classical Hecke theta-series theorem for a primitive imaginary quadratic arithmetic character of positive infinity degree: in degree one this gives the normalized newform of weight two, level $3N\mathfrak f\,p^{2k}$ and nebentype the rational finite restriction times $\chi_K$. See also T. Miyake, *Modular Forms* (1989), §4.8.

Set $P=p^k$, $c=2\pi/\sqrt{3N\mathfrak f}$ and take
$$
   W_+(x)=e^{-x},\qquad W_-(x)=\frac1{\log P}\int_1^\infty e^{-ux}\frac{du}{u}.
$$
With the sign of the form, put
$$
  S(t)=\sum_{(m,pN\mathfrak f)=1}\frac{\chi_K(m)}m W_\pm(tm^2).
$$
Splitting the Mellin integral at the symmetry point gives in each case the corresponding quantity of (4) for $\Psi_a$ as
$$
          \sum_g\frac{\Psi_a((z_g))}{H(g)^2}\,S(c H(g)^2/P),        \tag{12}
$$
where $z_g$ is a primitive generator. Indeed, with the newform evaluated on $iy/\sqrt{3N\mathfrak f\,P^2}$, the two pieces carry weights $y^{s-1}$ and $\pm y^{1-s}$ for $y\ge1$. In the positive case at one they add. In the negative case they cancel at one and their derivatives add to $2\log y$. The derivative of the archimedean factor multiplies the zero central value. Integrating a Fourier term with this logarithm by parts gives the integral displayed for $W_-$. Removing positive rational contents gives precisely the common $\chi_K(m)/m$ in (12).

The partial sums of $\chi_K(m)1_{(m,pN\mathfrak f)=1}$ are bounded uniformly by inclusion-exclusion. Consequently for $t=cT^2/P$, $T\ge1$,
$$
              |S(t)|\ll e^{-t/2},\qquad
                  S(c/P)=S_{p,\mathfrak f}+o(1).                   \tag{13}
$$
For the first assertion use decreasing weights and the bounds on $W_-$ from its integral: at $t\le1$ the numerator is at most $O(1)+\log(1/t)$, and at $t\ge1$ it is at most $e^{-t}/t$. For the second, for either weight and each fixed $m$, $W_\pm(cm^2/P)\to1$. The tails past any fixed $m_0$ are $O(1/m_0)$ uniformly by the same partial summation, also for the unweighted sum at one.

It remains to bound all nontrivial directions in the average of (12). For $1<H(g)\le T_0$ the order $t$ of the chosen residue satisfies
$$
                         t\gg_H L/\log T_0.
$$
Indeed its class in $G_{p,k}$ has some order $h_1\le Ht$. The algebraic integer $z^{h_1}-\bar z^{h_1}$ is divisible by $p$ and nonzero. Equality to zero would make the two ideals have identical prime factors, impossible for a nonempty primitive direction. Thus $p\le2T_0^{h_1}$. Since $\varphi(t)\gg t^{1-o(1)}$, and the sum of $1/H(g)$ up to $T_0$ is $O(T_0)$ by ordinary lattice counting, (5) and (13) give a total error $O(L^{-1/2+o(1)})$ here. The range up to $T_1$ is covered by (8)–(11), with the last dyadic shell truncated at $T_1$. Above $T_1$ use (6), (7) and (13) in dyadic shells, giving total error
$$
            \ll \exp(C_0 L/B)\big(T_1^{-1}+P^{-1/2}\big)=o(1).
$$
Only the empty direction remains, which proves (4).

## 4. The passage to every character

We recall the Galois argument for the two signs to make explicit what is concluded from an average of derivatives. In the positive case nonvanishing of the central value of a weight-two newform of trivial character is stable under conjugation, by Shimura's algebraicity theorem (G. Shimura, *On the periods of modular forms*, 1977, Theorem 1), or by the rational modular symbol from zero to infinity and its newform projections.

For sign minus let $f$ be one of the conjugate newforms for which $L'(f,1)\ne0$, which exists by (4). Choose a negative fundamental discriminant $\Delta$ prime to twice the level, split at every level prime and at two, such that $L(f\otimes\chi_\Delta,1)\ne0$. This is the prescribed-local-conditions nonvanishing theorem of S. Friedberg and J. Hoffstein, [*Nonvanishing theorems for automorphic L-functions on GL(2)*](https://annals.math.princeton.edu/1995/142-2/p04), 1995. The local conditions admit negative fundamental discriminants by congruences and Dirichlet's theorem, and give positive root number since the twist contributes $\chi_\Delta(-\operatorname{level}(f))=-1$. This use of the theorem is for an individual form, with no demand for uniformity in its level. The Heegner hypothesis for $\mathbf Q(\sqrt{\Delta})$ holds. The base-change Rankin product
$$
                  L(f,s)L(f\otimes\chi_\Delta,s)
$$
has a simple zero. By B. Gross and D. Zagier, [*Heegner points and derivatives of L-series*](https://math.bu.edu/people/svh/GZ1.pdf), 1986, Chapter V, §1, Corollary (1.3), the simple zero of this product for the trivial class character persists for every coefficient conjugate. Equivalently the Heegner projection in the rational point space tensored with the coefficient field is nonzero, and its conjugate projections are nonzero. Since the first factor has negative sign for all conjugates, each first factor has a simple zero. This proves (3).

For example the three original curves $E_{225},E_{25},E_{5625}$ with every full-order ring class character of conductor $p^k$ satisfy this theorem. The bounded-index requirement is essential to the short-product estimate. Pure wild characters with unbounded tame kernel, and the order of vanishing at the trivial character of the study-prime Iwasawa algebra, are separate questions.
