# R2975 — Unbounded algebraic linear rank of the original wild first derivative on fixed old CM isogeny divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-unbounded-algebraic-linear-rank-of-the-original-wild-first-derivative-on-fixed-old-cm-isogeny-divisors.md)。以下保留全部证明正文。

# Unbounded algebraic linear rank of the original wild first derivative on fixed old CM isogeny divisors

Let $K=\mathbf Q(\sqrt{-3})$, let $\Omega$ cut out $K(\sqrt[3]{3})/K$, and let $g=\theta(\Omega)$ be the fixed normalized weight-one form. For a good split prime $p$ choose a Lie embedding into $\mathbf C_p$ and write $D_p$ for [the genuine logarithmic weight-one derivative](../notes/2026-12-13-the-original-wild-central-order-in-one-overconvergent-weight-one-cm-reading-at-the-study-prime-itself.md). All the CM points used below have fixed prime-to-$p$ markings and algebraic invariant differentials. The statement allows an arbitrary choice of the Lie embedding.

There is a single algebraically marked $j=0$ CM point $X$ and an infinite set of fixed rational primes $\ell$ such that the following holds. Write $\ell=(z_\ell)(\bar z_\ell)$, $a_\ell=a_\ell(g)$, and let $Z_\ell=(T_\ell-a_\ell)^*X$ be the weighted CM divisor dual to the indicated weight-one Hecke operator. For every sufficiently large split $p$, the values
$$
                            Z_\ell(D_p),\qquad \ell\ne p ,
$$
are linearly independent over $\overline{\mathbf Q}$ in $\mathbf C_p$. Linear independence of an infinite family means independence of every finite subfamily. The lower threshold on $p$ is independent of the number and choice of auxiliary primes. In fact, for a fixed generator $\pi$ of the Lie prime above $p$,
$$
 Z_\ell(D_p)=
 \frac{g^{[p]}(X)}{\log_p(1+p)}
       \big(\Omega((z_\ell))-\Omega((z_\ell))^{-1}\big)
                        \log_p(z_\ell/\bar z_\ell).                         \tag{1}
$$
Here $g^{[p]}$ is the deletion of the coefficients of indices divisible by $p$, evaluated on the canonical ordinary branch. Its value at $X$ is an algebraic number, nonzero for every sufficiently large split $p$.

## A point and a common algebraic factor

Take the standard complex CM point $\tau=(-1+\sqrt{-3})/2$ for the Tate-expansion convention of $g$, with the corresponding old marking, and transport it to an algebraic model of $B:y^2=x^3+2025$. Choose a fixed nonzero algebraic differential. These choices specify $X$. One has $g(X)\ne0$ without a numerical CM evaluation. Indeed each Fourier coefficient in absolute value is bounded by the number of ideals of the indicated norm, which is at most the divisor function and hence at most the index. Put $r=|\exp(2\pi i\tau)|=\exp(-\pi\sqrt3)<1/10$. The tail after the normalized linear term has absolute value at most
$$
                    \sum_{n\ge2}n r^n
                       =r\big((1-r)^{-2}-1\big)<r .
$$
The choice of algebraic differential only multiplies the value by a nonzero complex number.

Take the finite set of old level markings of this fixed curve at the chosen fine level, keeping its differential. At a split $p$ prime to that level the canonical quotient is given by the endomorphism $[\pi]$, which permutes these markings by an invertible old-level map $\tau_\pi$. In weight one the normalized $V_p$ with expansion $f(Q^p)$ has scalar $\pi/p=1/\bar\pi$ on this permutation. Indeed the quotient with pullback-normalized differential contributes $\pi$, and the Tate normalization contributes $p^{-1}$. The second canonical quotient repeats this rule. Thus, if $\alpha=\Omega((\pi))$ and $\beta=\Omega((\bar\pi))$,
$$
      g^{[p]}(X)=g(X)-\frac{\alpha+\beta}{\bar\pi}g(\tau_\pi X)
                    +\frac{\alpha\beta}{\bar\pi^2}g(\tau_\pi^2X).
                                                                            \tag{2}
$$
This follows by deleting the two local Euler roots. The identification of markings and the scalar together are independent of the global unit chosen for $\pi$. The fixed finite family of marked values of $g$ consists of algebraic numbers. In the original complex embedding (2) differs from $g(X)$ by at most $C(2/\sqrt p+1/p)$, where $C$ is the maximum absolute marked value in the family. This proves the asserted algebraic nonvanishing uniformly.

## A fixed good Hecke difference

Take any good rational prime $\ell$ that splits in $K$ with $\Omega((z_\ell))\ne1$. There are infinitely many by Chebotarev for the nontrivial cubic elements in the splitting field. For $\ell\ne p$ the unramified weight-one Hecke relation before differentiation is the usual one for the finite angular expansions with group-valued coefficient $[\langle a/\bar a\rangle]$. At $\ell$ the eigenvalue in the completed group ring is
$$
 \Omega((z_\ell))[\langle z_\ell/\bar z_\ell\rangle]
    +\Omega((z_\ell))^{-1}[\langle\bar z_\ell/z_\ell\rangle].
$$
The determinant character stays fixed because the angular character is trivial on rational ideals. Consequently it is the same $T_\ell$ in the constant and first coefficients. Extract the linear term in $T=[1+p]-1$ and use the constant form $g^{[p]}$ to obtain the identity of ordinary sections
$$
 (T_\ell-a_\ell)D_p
  =\big(\Omega((z_\ell))-\Omega((z_\ell))^{-1}\big)
       \frac{\log_p(z_\ell/\bar z_\ell)}{\log_p(1+p)}\,g^{[p]}.
$$
Equivalently this follows from the ideal expansion and the good Hecke recursion on prime powers. Evaluation proves (1). The weighted divisor $Z_\ell$ consists of $X$ and the old marked quotients by the order-$\ell$ cyclic subgroups, with the fixed algebraic differential normalization used in the weight-one Hecke correspondence. It is independent of $p$.

## Algebraic linear rank and the original projection

The norm-one elements $z_\ell/\bar z_\ell$ are units at $p$ for all $\ell\ne p$. Their divisors at the two primes above distinct $\ell$ have disjoint support. If an integral combination of their $p$-adic logarithms is zero, the corresponding product is a root of unity, since it is a unit in the split local field. The prime ideal valuations force every exponent to vanish. The logarithms are therefore rationally linearly independent. Raise the algebraic numbers to the power $p-1$ if necessary to use the power-series branch of logarithm. Brumer's $p$-adic logarithm theorem upgrades rational linear independence to independence over $\overline{\mathbf Q}$. Multiplication by the nonzero algebraic individual factors and the common nonzero factor in (1) proves the claim. See [Brumer, *On the units of algebraic number fields*](https://doi.org/10.1112/S0025579300003703).

For every fixed $m$, use $m$ of these divisors. Their finite union of individual CM points, chosen before varying $p$, has $D_p$-values of algebraic linear rank at least $m$ at every sufficiently large split prime. Some fixed $m$ individual points in that union have independent values on a set of split primes of positive upper relative density, by the finite choice of minors. For $m=1$ this gives a single fixed old CM point where the original logarithmic form is nonzero at infinitely many ordinary primes.

The specific $\mu_B$-weighted toric sum which computes the central derivative involves a further projection. Its evaluation on $g^{[p]}$ is zero by the vanishing original $A$ central factor. On that projection the displayed Hecke differences have zero right-hand side. Formula (1) computes fixed individual-point combinations and identifies the term lost upon passing to the original toric sum.
