# R2781 — Near-quadratic height in all solvable minimal fields and a uniform bound with the torsion block size

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-near-quadratic-height-in-all-solvable-minimal-fields-and-a-uniform-bound-with-the-torsion-block-size.md)。以下保留全部证明正文。

# Near-quadratic height in all solvable minimal fields and a uniform bound with the torsion block size

Let $E/K$ be a CM elliptic curve over a fixed number field with all its endomorphisms defined there. Let $X$ be any torsor under $E$ and $R$ a point of degree $d$ over $K$. Partition the orbit into $e$ blocks by equality modulo torsion, each of cardinality $b=d/e$. Put $F=K^{\rm ab}$. For a fixed $R$ let $b_0$ be the size of its orbit under elements of $G_F$ preserving its block. Thus $1\le b_0\le b$, and $b_0$ is independent of the member by normality. Write $H$ for the centered canonical height as in [R2777](../notes/2026-12-12-a-sharp-height-exponent-without-a-normality-condition-and-large-relative-degrees-for-every-pair-of-conjugates.md).

**Theorem.** Suppose that the permutation group on the $e$ blocks is solvable. For every $\epsilon>0$ there are $c>0$ and $e_0$ depending only on $E,K,\epsilon$ such that
$$
            H\ \ge\ \frac{c}{b_0 d^\epsilon}\qquad(e\ge e_0).       \tag{1}
$$
It suffices more generally that in a maximal chain of intermediate blocks for that permutation group, each successive primitive group of degree $u$ have order at most $u^C$, for any fixed $C$, allowing dependence on $C$. For $X=E$ and $R$ nontorsion, the same lower bound holds for the absolute height $\widehat h(R)$ for **all** $e$, including one.

In particular:

* A nontorsion point in the maximal solvable extension with distinct conjugates modulo torsion satisfies $\widehat h(R)\gg_\epsilon [K(R):K]^{-\epsilon}$. The size of the normal closure is unrestricted.
* On the $n$-covering of any original rational CM usual class of order $n=p^m$ as in [R2762](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md), every degree-$n$ point with solvable normal closure has image of height $\gg_\epsilon n^{2-\epsilon}$. This covers **all powers**, even for a fixed sufficiently large $p$. Indeed $b=1$ in the cited result, and the centered height is multiplied by $n^2$. One can use the indicated fixed CM base change. For a degree-$n$ point over the original rational field its degree remains $n$ there by the period and the prime-to-$p$ base degree.
* For a covering by an isogeny of degree $D$, if $e$ tends to infinity and the centered image height is at most $D d^{-1+o(1)}$, then solvability forces $b_0=d^{1-o(1)}$ and $e=d^{o(1)}$. In particular the simultaneously small mixed points of [R2773](../notes/2026-12-12-one-minimal-degree-point-of-logarithmic-height-in-the-largest-factor-for-many-simultaneous-split-cm-lifts.md) cannot have such solvable permutation groups for large degree.

## A bounded-degree tuple inside a possibly very large normal closure

Let $\Omega$ be the transitive set of $e$ distinct classes modulo torsion. Every subset that is a block of imprimitivity for the action has a transitive setwise stabilizer. Identify its members with points modulo torsion on the torsor and form the $\operatorname{End}^0(E)$-span of their pairwise differences. The induced permutation group acts faithfully on this span: fixing all differences implies a common translation, which vanishes by summing over the finite set. By the fixed-dimensional finite group bound of R2777, for every fixed $t$ there exists $M(t)$ such that a block with at least $M(t)$ members supplies $t$ independent differences, all based at one member. This uses distinctness in $\Omega$, so no condition on torsion within one original class is needed.

Take a maximal chain of blocks, from a singleton to $\Omega$, and take the first block $\Delta$ of size $m\ge M(t)$. The previous block has size $s<M(t)$ and its translates inside $\Delta$ form $u=m/s$ subblocks. The group induced by the stabilizer of $\Delta$ on these $u$ subblocks is primitive, since an intermediate block would contradict maximality. With solvability its order is at most $u^4$ by the Pálfy–Wolf theorem, recalled for example before [Theorem 1.5 of Guralnick, Maróti and Pyber](https://www.renyi.hu/~maroti/pyber19.pdf). In the general case take the assumed exponent $C$, enlarged to at least one.

Choose the $t+1$ members of $\Delta$ giving the independent differences. The orbit of this ordered tuple under the full permutation group has size at most
$$
                (e/m)\,u^C\,s^{t+1}\le M(t)^{t+1} e^C .              \tag{2}
$$
Indeed there are $e/m$ choices of the image of the entire block, at most $u^C$ choices for the simultaneous subblock images, then at most $s$ choices inside each. The exponent of $e$ in (2) stays fixed as $t$ increases. Taking the entire normal closure instead could lose this property.

Lift the tuple to arbitrary actual members of the degree-$d$ orbit. Over $F$, its projected orbit still satisfies (2). The stabilizer over $F$ of the projected tuple lies in each of the individual class stabilizers over $F$, so each actual lift adds a factor of at most $b_0$ to the count. The resulting tuple of independent differences $U_1,\ldots,U_t$ satisfies
$$
        [F(U_1,\ldots,U_t):F]\le M(t)^{t+1}e^C b_0^{t+1}.
$$
Each difference has height at most $4H$ by centering. The relative Lehmer estimate (3) of R2777, from [Carrizosa, Theorem 0.2 and its following paragraph](https://www.numdam.org/item/CRMATH_2008__346_23-24_1219_0.pdf) and [the full paper](https://doi.org/10.1093/imrn/rnp042), gives
$$
                 H\gg_{t,\delta}
              e^{-C(1/t+\delta)} b_0^{-(t+1)(1/t+\delta)} .
$$
First take $t$ large, then $\delta$ small, so the exponent cost beyond $b_0^{-1}$ is at most $d^\epsilon$, using $e b_0\le d$. This proves (1). When $X=E$ the absolute height dominates the centered height. For $e<M(t)$ one has $[F(R):F]\le e b_0$, so the one-dimensional relative bound for a nontorsion point gives the remaining assertion with a constant depending on $M(t)$.

The size factor cannot simply be omitted for arbitrary elliptic points. For example take $m$-divisions of a fixed nontorsion $K$-point on the CM curve. Their normal closures are solvable by CM and Kummer theory, the heights are a fixed constant times $m^{-2}$, and the degrees are at most $m^2$. All conjugates belong to a single torsion block. For the actual minimal fields in the second application, that mechanism is excluded by the two independent translation slots or the inert irreducibility. A construction of solvable minimal points of smaller height for putative divisible classes is still missing.
