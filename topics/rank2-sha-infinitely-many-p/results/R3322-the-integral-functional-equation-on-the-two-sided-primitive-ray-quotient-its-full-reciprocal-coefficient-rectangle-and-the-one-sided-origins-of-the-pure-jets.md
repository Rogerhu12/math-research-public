# R3322 — The integral functional equation on the two-sided primitive ray quotient, its full reciprocal coefficient rectangle and the one-sided origins of the pure jets

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-integral-functional-equation-on-the-two-sided-primitive-ray-quotient-its-full-reciprocal-coefficient-rectangle-and-the-one-sided-origins-of-the-pure-jets.md)。以下保留全部证明正文。

# The integral functional equation on the two-sided primitive ray quotient, its full reciprocal coefficient rectangle and the one-sided origins of the pure jets

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $\psi$ the arithmetic CM character of $E$. Fix a sufficiently large ordinary or supersingular study prime $p$, a split good rational prime $q=\mathfrak q\bar{\mathfrak q}$ with $p^B\mid q-1$, and $B\ge1$. Set $n=p^B$. Identify the residue fields at the two marked primes with $\mathbf F_q$ using their rational coordinates and use the same generator for the two cyclic quotients of order $n$. Thus conjugation exchanges the two generators $\sigma_1,\sigma_2$ of the ray group $\Gamma=C_n^2$. Write
$$
  N_i=\sum_{a=0}^{n-1}\sigma_i^a,\qquad
  \iota(\sigma_1)=\sigma_2^{-1},\quad
  \iota(\sigma_2)=\sigma_1^{-1}.
$$
We use a common CM period $\Omega$ for every character. Let $\Theta$ be the actual integral ray element whose evaluation at $\eta$ is $L^{(q)}(\psi\eta,1)/\Omega$, with both marked Euler factors omitted. On a character ramified at both primes this is the primitive central value. Write $D_1,D_2$ for the corresponding one-sided elements with only their own prime omitted.

**Theorem.** Over the integers $\mathcal O$ of a finite unramified extension of $\mathbf Q_p$ containing the coefficients and the $q$th roots of unity, set $R=\mathcal O[\Gamma]$. There is an explicit unit $Z=(1+U)/2$ in $R$, with augmentation $1\bmod p$, such that
$$
           \Theta/Z=\iota(\Theta/Z)\qquad\text{in }R/(N_1,N_2).
           \tag{1}
$$
Here $U$ is the product of the two conductor-one Gauss elements, a single old and uniformizer group element, and the scalar $q^{-1}$. This normalization preserves all primitive valuations. Modulo $p$, in the coordinates $T_i=(\sigma_i-\sigma_i^{-1})/2$, the complete coefficient rectangle $0\le i,j<n-1$ of $\Theta/Z$ satisfies
$$
                    h_{ij}=(-1)^{i+j}h_{ji}.
                    \tag{2}
$$
Equation (1) also compares the actual one-sided primitive elements multiplied by their opposite Euler factors modulo $(p^B,N)$ in $\mathcal O[C_n]$, to the full indicated precision.

Put $\alpha=\psi(\mathfrak q)$ and $\bar\alpha=\psi(\bar{\mathfrak q})$, so $\alpha\bar\alpha=q$. Let $a_1,a_2$ be the respective quadratic coefficients modulo $p$ of the one-sided $D_i$ at the identity. Let $C_+,C_-$ denote the quadratic coefficients of the primitive Dirichlet-base-change and ring class specializations of $\Theta$, respectively, with the multipliers $(1,1)$ and $(1,-1)$ in the two ray coordinates. These are read in the common raw Hecke normalization. The raw two-variable quadratic term and its coefficients satisfy
$$
 \Theta^{[2]}=A(T_1^2+T_2^2)+H T_1T_2,\qquad
 \frac{C_++C_-}{4}=A=(1-\bar\alpha/q)a_1=(1-\alpha/q)a_2,\qquad
 H=\frac{C_+-C_-}{2}.
 \tag{3}
$$
This relates the complex central values of absolute auxiliary conductor $q$ on the one-sided rays to the quadratic readings on the two full conductor-$q^2$ lines. If $q$ splits completely in $\mathbf Q(E[p])$ then $A=0$ and the two primitive readings have exactly opposite residues. At any pair of primitive local exponents $(u,v)$ of order $p^b$, $1\le b\le B$, the residue of the corresponding primitive central value divided by $(\zeta_{p^b}-1)^2$ in this fully split case is
$$
                 uvH\qquad\bmod(\zeta_{p^b}-1).
                 \tag{4}
$$
By the [one-prime transfer](../notes/2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md), $H\ne0$ here precisely when $\Sha(E/\mathbf Q)[p]=0$ and a rank-two rational point basis spans $E(\mathbf F_q)/p$.

There is a further single-place formula at a fully split $q$. Write $t$ for the discrete exponent of $\bar{\mathfrak q}$ in the $\mathfrak q$-ray quotient, with the same choice of local quotient on both sides. Equivalently it is the exponent of $a_q(E)\bmod q$ in $\mathbf F_q^\times$ on this quotient, counting a principal ideal by its generating residue. Then the two pure cubic coefficients of the full raw element are $-t a_1$ and $-t a_2$. They are negatives of one another. More generally the complete pure row and pure column follow from the two one-sided elements by the Euler identity below, including when $t$ vanishes modulo $p$. The centering in (1) is essential to the higher *mixed* coefficient symmetry.

## Integral partial values and the two Euler factors

For precision we recall one construction of the raw elements. Take the fixed CM conductor $\mathfrak f$ and let $d$ generate $\mathfrak f\mathfrak m$ for $\mathfrak m=q\mathcal O_K,\mathfrak q,$ or $\bar{\mathfrak q}$. All units of $K$ have order prime to $p$. For $\psi((a))=\epsilon(a)a$ with $\epsilon$ the fixed old finite character, summing over units of $a\bmod d$ counts each prime-to-$d$ ideal exactly $w=|\mathcal O_K^\times|$ times when one unfolds the full lattice sum. For $\bar\psi$ at $s=1$ its summand is $\overline{\epsilon(a)}/a$. Grouping into classes $u\bmod d$, and using $\mathcal L=\Omega\mathcal O_K$, gives the partial coefficients prior to grouping by the ray:
$$
     \frac{\overline{\epsilon(u)}}{wd}\,
           E_1^*(\Omega u/d,\mathcal L).
     \tag{5}
$$
The continued lattice sum follows by grouping at $\Re s$ large and specializing the Eisenstein–Kronecker series at $s=1$; the displayed simple-pole kernel includes the usual real-linear correction. To use $\psi$ itself, conjugate the indexing ideals, giving the same construction on the conjugate modulus with the two ray labels interchanged. Use the evaluation on ideals, so that an unramified omitted prime contributes its arithmetic Euler polynomial. The fixed bounded period conventions in (5) are those of the invariant differential. [Goldstein–Schappacher, *Séries d'Eisenstein et fonctions $L$ de courbes elliptiques à multiplication complexe*, §5](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1981_CGNSchCrelle.pdf).

Formula (5) is integral over an unramified $p$-adic coefficient field. Indeed every torsion mark has nonzero order prime to $p$. Choose an integer $l$ congruent to one modulo its order with $p\nmid l(l-1)$, which is possible by the Chinese remainder theorem. At such a mark $W$ the elliptic division function $\Psi_l$ has integral unit value, and the invariant logarithmic derivative has integral value: the good reduction of the mark avoids both the poles at the origin and the zeros at the nonzero $l$-torsion. The division formula for the Weierstrass zeta, whose linear corrections cancel in its multiplication formula, gives
$$
             (1-l)E_1^*(W)=l^{-1}D\log\Psi_l(W).
$$
This also gives algebraicity over the prime-to-$p$ division field of a good curve, unramified at $p$. The factors $w,d$ are $p$-units. Group into the requested ray quotient by addition. A single $\mathcal O$ suffices for fixed $p,q$. The archimedean sizes before grouping obey $\sum_u |c_u|\ll_E |d|$ and $\sum_u |c_u|^2\ll_E 1+\log |d|$ for the coefficients in (5). To see this, take nearest representatives to the zero lattice point. There are $O_E(k+1)$ of them in each annulus $k\le |u|<k+1$ up to $O_E(|d|)$. The pole and the bounded smooth remainder give $|c_u|\ll_E (1+|u|)^{-1}$ away from the excluded zero representative. Thus the one-sided ungrouped mass is $O_E(\sqrt q)$ and the two-sided mass is $O_E(q)$. These coarse estimates serve only to distinguish the conductors in (3); they do not bound the residue $H$ from below.

Let $t_1$ represent $\bar{\mathfrak q}$ in the first cyclic quotient and $t_2$ represent $\mathfrak q$ in the second. The two exact distribution identities in $\mathcal O[C_n]$ are
$$
 \Theta(\sigma,1)=(1-\bar\alpha\,\sigma^{t_1}/q)D_1(\sigma),
 \qquad
 \Theta(1,\sigma)=(1-\alpha\,\sigma^{t_2}/q)D_2(\sigma).
 \tag{6}
$$
Here $\Theta(\sigma,1)$ denotes the projection setting the second group generator to the identity. Evaluate at every character of the first quotient: the opposite prime contributes exactly its removed local Euler factor, including the trivial character. Fourier uniqueness proves the integral identity and similarly on the other side. Under the compatible choice of generators, $t_1=t_2$. Indeed $\bar\alpha$ generates $\bar{\mathfrak q}$ and $\bar\alpha\bmod\mathfrak q=\alpha+\bar\alpha=a_q(E)\bmod q$, and conjugately on the other side; changing the generator of a principal ideal by a global unit has trivial $p$-projection. The trace is nonzero in $\mathbf F_q$ since the prime ideals are distinct. These Euler identities retain all the one-sided coefficients even if the opposite Euler factor has nonunit augmentation.

## The two Gauss elements and the exact quotient

Use the unitary character $\nu=\psi/|\cdot|_{\rm ideal}^{1/2}$ in the arithmetic-ideal convention, so its center is at $1/2$. Its complex-conjugate Hecke central value with twisting character $\eta^{-1}$ is, after conjugating ideals, the central value for $\nu(\eta^c)^{-1}$. The completed conductor and gamma factors on the two sides agree at the center. Both values are divided here by exactly the same period. The sign of the untwisted curve is $+1$. Take on $\mathbf Q_q$ the standard additive character of conductor zero and identify both places above $q$ with $\mathbf Q_q$ via the rational subfield. At each $v\mid q$, for a character ramified there the local root factor, relative to the old unramified one, is a uniformizer monomial times
$$
      \nu(v)\,q^{-1/2}\sum_{a\in\mathbf F_q^\times}
                        \zeta_q^{a}\,\eta_v(a)^{-1}.
 \tag{7}
$$
The uniformizer monomial includes $\eta_v(\varpi_v)$ in the idelic convention for (7). A change in the additive identification amounts to another fixed monomial; the statement only uses a single fixed convention throughout. The product of the fixed factors $\nu(\mathfrak q)\nu(\bar{\mathfrak q})$ is one. At all old places the twist is unramified and its epsilon contribution relative to the original one is evaluation at a fixed idele, with exponents determined by the old conductor and additive different. The archimedean factor is unchanged. Consequently for all $\eta$ nontrivial on both local groups the global root number is the evaluation of
$$
    U=q^{-1}[\gamma]\,\mathcal G_1\mathcal G_2,\qquad
    \mathcal G_i=\sum_{a\in\mathbf F_q^\times}\zeta_q^a
                                [\operatorname{rec}_{v_i}(a)^{-1}].
 \tag{8}
$$
Here $\gamma$ is the image in $\Gamma$ of the product of the two uniformizer monomials and the old ideles just specified. Formula (8) also defines an element at the axes without asserting equality there with the primitive local root number. Its augmentation is $q^{-1}$, a $p$-adic unit congruent to one. Since $\Gamma$ is a finite $p$-group, both $U$ and $Z=(1+U)/2$ are units in the integral group ring. [Tate, *Fourier Analysis in Number Fields and Hecke's Zeta-Functions*, local calculation in §2.5](https://renaissancenerd.github.io/assets/Tate_s_thesis.pdf) and [the preceding one-sided Gauss calculation](../notes/2026-12-10-the-one-sided-functional-equation-and-a-rational-polynomial-for-the-whole-marked-primary-orbit.md).

At every pair of nontrivial characters, of any orders dividing $n$, the completed functional equation gives $\eta(\Theta)=\eta(U\Theta^\iota)$. Applying the two primitive functional equations successively gives $\eta(UU^\iota)=1$. The latter identity concerns the epsilon factors themselves, so it also holds when a central value vanishes: apply the functional equations of the meromorphic $L$-functions in a variable before taking the center. Over characteristic zero the quotient $R/(N_1,N_2)$ retains exactly these pairs. Over $\mathcal O$ it is free of rank $(n-1)^2$ as a tensor product of the two monic quotients $\mathcal O[\sigma_i]/(1+\cdots+\sigma_i^{n-1})$. Thus in this very integral quotient one has $\Theta=U\Theta^\iota$ and $UU^\iota=1$. It follows that $UZ^\iota=Z$, proving (1). Project the first identity in its centered form to the first axis. Since $N_2$ maps to $n$ and $N_1$ maps to $N=1+\cdots+\sigma^{n-1}$, it gives
$$
 \frac{(1-\bar\alpha\,\sigma^{t_1}/q) D_1(\sigma)}
             {Z(\sigma,1)}
 =
 \frac{(1-\alpha\,\sigma^{-t_2}/q)D_2(\sigma^{-1})}
             {Z(1,\sigma^{-1})}
 \quad\bmod (n,N).
 \tag{9}
$$
The residues of $Z$ at both axes are units.

Modulo $p$, $N_i=(\sigma_i-1)^{n-1}$. The centered coordinate $T_i$ equals $\sigma_i-1$ times a unit with constant term one, so it gives a coordinate on the truncated polynomial ring, by inverse substitution with unit linear term. In fact $\iota(T_1)=-T_2$ and $\iota(T_2)=-T_1$ exactly. Thus the reduction of the quotient in (1) has independent monomials $T_1^iT_2^j$, $0\le i,j<n-1$. Comparing all coefficients gives (2), including degrees exceeding $p$. No factorial needs to be inverted.

## Low derivatives and primitive one-sided values

Write $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge2$. Each nontrivial ray character on a one-sided quotient of order $p^b$ satisfies $v_{\zeta_{p^b}-1}(L(\psi\eta,1)/\Omega)\ge s$. For inert study primes this is the [arbitrary-character valuation bound](../notes/2026-12-10-a-common-valuation-bound-for-every-prime-to-p-character-of-p-power-order.md). In either splitting type the short argument needed here is the following. The two finite structures on the residual CM component over $K$ coincide off the sole marked prime, including at $p$ by unramified finite-flat comparison. If the original local Frobenius has no invariant, the old Selmer of dimension $s$ survives and the local component is a unit. If it has an invariant, the old localization has rank at most one, and at least $s-1$ old directions survive. There is actual component length one from tame inertia of exact order $p^b$, since the residual Frobenius is one and the residue norm $q$ is one modulo $p$. Rank-zero equivariant BSD then gives the inequality at a nonzero center. For the coefficient conjugate in its statement the conjugate inverse ray is again one-sided, with the same bound; a zero center satisfies the inequality automatically. The same comparison with two marked places gives valuation at least $s$ for all characters nontrivial of the same order on both sides: each old localization can lose at most one dimension when the corresponding component contributes one. [Burungale–Flach, Theorem 1.2](https://arxiv.org/pdf/2206.09874#page=6) and [the ordinary and supersingular one-prime local computation](../notes/2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md).

In particular $D_i$ has zero constant and linear terms modulo $p$. Its augmentation is exactly zero since $L(E,1)=0$; alternatively the residual lower bound on order-$p$ characters suffices for the terms of degree below two. To see the linear assertion evaluate on an order-$p$ generator: the coefficient field is unramified, so an initial unit in degrees zero or one would give valuation that degree, since $v_{\zeta_p-1}(p)=p-1>3$. Equation (6) gives vanishing of both linear coefficients of $\Theta$ modulo $p$ as well. Since $Z(1,1)\equiv1\bmod p$, the raw and centered quadratic terms coincide. Equation (2) implies equality of their pure quadratic coefficients. Projecting to the axes in (6) gives the two expressions for $A$. On the two specializations $(\sigma,\sigma)$ and $(\sigma,\sigma^{-1})$, the centered coordinates become $(T,T)$ and $(T,-T)$. Consequently their raw quadratic terms are $2A+H$ and $2A-H$. This proves (3), with no assumption on the old residual division Frobenius except $p\mid q-1$ and the splitting of $q$ in $K$.

At full division splitting, $\alpha\equiv\bar\alpha\equiv1\bmod p$ at the marked coefficient place, so both pure quadratic terms vanish. At any double primitive evaluation with $\sigma_1\mapsto\zeta_{p^b}^u$, $\sigma_2\mapsto\zeta_{p^b}^v$, the two centered coordinates divided by $\zeta_{p^b}-1$ have residues $u,v$. The lower coefficients divisible by $p$ contribute zero after division by $(\zeta_{p^b}-1)^2$ since $\phi(p^b)>2$. This proves the evaluation statement (4), including $H=0$. If the cyclotomic value is instead taken in the usual modular-symbol normalization containing the Dirichlet Gauss sum, the conversion includes its residue $-1$: for a nontrivial $p$-power character $\chi$, $\tau(\chi)=\sum_{a\ne0}\chi(a)\zeta_q^a\equiv-1\bmod(\zeta_{p^b}-1)$. Fixed choices of real period should likewise be converted before comparing the two signs.

Finally at a fully split conductor, the opposite Euler polynomial in the first axis starts with $-t_1 T_1\bmod(p,T_1^2)$ and that on the second starts with $-t_2 T_2$. Multiplying in (6) gives the pure cubics stated above. On both axes the degree is at least three, so multiplication by $Z^{-1}$ leaves those cubic coefficients unchanged modulo $p$. Now (2) in odd degree makes them negatives of one another. More generally if $t\in\mathbf Z/n$ is nonzero with $v_p(t)=h$, the reduced opposite Euler factor on that axis has order exactly $p^h$, with initial coefficient $-(t/p^h)\bmod p$ in the coordinate $T$. This follows by writing $\sigma^t=(1+X)^{p^h(t/p^h)}$ in characteristic $p$ and using $X=T+O(T^2)$. If $t=0\bmod n$ the full reduction of the opposite Euler factor vanishes. Therefore each first visible degree in the one-sided primitive series moves by exactly $p^h$ on the raw full axis, as long as the sum of degrees is less than $n$; otherwise that axis vanishes in the truncated ring. This handles arbitrarily large cross Frobenius exponents without imposing primitive opposite splitting.

The prior [full split ray pencil](../notes/2026-12-10-the-full-split-ray-pencil-and-the-integral-galois-lattice-of-a-single-marked-value.md) realizes equal valuations on selected acyclic conductors with Frobenius $-I$. The [one-sided functional equation](../notes/2026-12-10-the-one-sided-functional-equation-and-a-rational-polynomial-for-the-whole-marked-primary-orbit.md) compares a single primitive ray element with its complex conjugate and describes its omitted Euler factor. Here both local Gauss sums act in the same integral double quotient. The reciprocal array and the Euler identities compare the actual values on the two degree-$q$ conductors with the Dirichlet and ring class specializations on every split conductor, including the singular $+I$ case.
