# R2973 — A global trace-compatible measure on the opposite wild ray with decaying complex mean square and its unique trace-zero first primitive

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-global-trace-compatible-measure-on-the-opposite-wild-ray-with-decaying-complex-mean-square-and-its-unique-trace-zero-first-primitive.md)。以下保留全部证明正文。

# A global trace-compatible measure on the opposite wild ray with decaying complex mean square and its unique trace-zero first primitive

Keep the fixed cusp form, algebraic normalization, strong split prime $p=\pi\bar\pi$, old normal field $J$ and label choices of [the single integer congruence](../notes/2026-12-13-a-single-integral-opposite-ray-congruence-for-every-digit-of-the-ordinary-derivative-using-only-the-fixed-cusp-form.md). Write $L_a/J$ for the opposite wild ray of degree $n_a=p^{a-1}$ cut out by the second CM character, with $L_1=J$. We use $G_a=\mathbf Z/n_a$ additively. In the notation of that calculation define
$$
  H_a(j)=\sum_{i\bmod n_a}\sigma^i P_a(x)\,S_a(\gamma^{i+j}y_a),
  \qquad
  M_b(j)=\sum_{a=2}^b\frac{p^{a-b}H_a(j)}{p^a\bar\pi^a},
                       \qquad j\in G_b .                                \tag{1}
$$
At every level choose the additive phase to agree with the primitive cusp calculation. Equivalently take $y_a=x$ in its width-normalized labels, with the root convention fixed throughout. Put $M_1=0$. The $M_b(j)$ are actual elements of $L_b$, with no outside denominators: they are integral except possibly above $\bar\pi$. Choose the generator $\tau$ of the tower inducing $j\mapsto j+1$ in (1), possible since the remaining action is the square of the opposite character. Then
$$
        M_b(j)=\tau^j M_b(0),\qquad
        \operatorname{Tr}_{L_b/L_{b-1}}M_b(0)=M_{b-1}(0).                 \tag{2}
$$
In the marked embedding, $M_b(j)$ is precisely the coefficient at $j$ of the integral specialization of $\kappa\mathcal M_{F_B}(T)$ under $1+T\mapsto[\gamma]$ at level $b$. Thus this gives the masses themselves in global fields after the common differential normalization, including every imprimitive contribution. In particular the calibration uses no Eisenstein denominator.

Uniformly at every complex embedding $\iota$ of the old data (extended to the tower),
$$
       \left(\frac1{n_b}\sum_{j\in G_b}|\iota M_b(j)|^2\right)^{1/2}
                                   \ll p^{1-b/2}.                         \tag{3}
$$
For any integer $g$ prime to $p$ let $N_{b,g}$ be the unique element of trace zero to $J$ with
$$
                  (\tau^g-1)N_{b,g}=M_b(0).
$$
These too satisfy the trace law for compatible generators, and are integral away from $p$. At the marked place
$$
        \max(0,-v_p N_{b,g})=\max(0,b-1-v_p Q_0'(0)).                    \tag{4}
$$
Valuations of zero are infinite. This is the original ordinary criterion, independent of generator. At **each** place above $\bar\pi$, the least nonnegative integral denominator exponent of the primitive differs from that of $M_b(0)$ by at most one, uniformly in $g,b,p$.

## Masses, signs and the traces

Apply the descent and the local calculation of the integer congruence, replacing $V_a$ by $P_a$ and translating the second slope by $\gamma^j$. In particular each $H_a(j)$ lies in $L_a$, and is integral. On the chosen side the two slopes move together locally. By the Ramanujan sum we obtain
$$
      H_a(j)=p\kappa\bar\pi^a
          \sum_{\xi\ {\rm primitive\ of\ order}\ n_a}
                     \xi^{-j}\mathcal M_{F_B}(\xi-1).                     \tag{5}
$$
Indeed a term applying $\sigma^k$ to the primitive additive shell gives the sum of the $(k-j)$th powers of those roots times $p$. Summing (5) with the factors in (1) gives exactly full Fourier inversion at level $b$, as the omitted trivial evaluation is zero. This proves the mass formula, hence (2) both locally and globally by injectivity. The same descent uses $s_1s_2$ on the second factor and $s_1/s_2$ on the first, giving $s_2^2$ on the residual index. All embeddings above $\pi$ have the same integrality: changing the marked CM generators or the root convention translates the labels by a compatible unit, and the conjugate cusp row has integral measure and zero augmentation on the conjugate source as in the single integer calculation. One can use the original width translation labels at every level before descent, so the relative translation is compatible. No primes away from $p$ occur in the denominators of (1).

Define $N_{b,g}$ equivalently by the rational operator
$$
                  N_{b,g}=\frac1{n_b}\sum_{i=0}^{n_b-1}
                                               i\,\tau^{gi} M_b(0).
$$
Uniqueness on the trace-zero space, the group-ring identity for this operator, and (2) give the stated properties. On orbit vectors the action of $\tau$ on the value at $j$ takes the next coefficient, hence it corresponds on the measure to multiplication by $(1+T)^{-1}$. Locally the quotient
$$
                 W_g(T)=\frac{\kappa\mathcal M_{F_B}(T)}
                                      {(1+T)^{-g}-1}
$$
is integral. Subtracting the average $W_g(0)/n_b$ from every coefficient gives exactly the orbit of $N_{b,g}$. The subtracted scalar is $-\kappa\mathcal M_{F_B}'(0)/(g n_b)$. The original derivative $Q_0'(0)$ differs from $\mathcal M_{F_B}'(0)$ by a unit, proving (4). In particular the existence of a denominator at this marked place for some $b$ is equivalent to finiteness of the whole usual primary.

## The opposite local cost

At $w\mid\bar\pi$ the extension $L_b/J$ is totally ramified, and after completed unramified extension it is the wild subfield of the cyclotomic extension of level $p^b$ by the ordinary inertia character. The integer module there is the direct sum of the scalar line and the integral primitive additive shells at all $2\le a\le b$. Indeed powers of the primitive root span the whole integer ring, and averaging by the prime-to-$p$ tame group gives the sums $S_a$ and scalars. Independence between different shells follows over the fraction field by their exact character orders. The shell at $a$ is cyclic on $S_a(1)$ with the one cyclotomic relation $\Phi_{p^{a-1}}(\tau)=0$, since the orbit spans it and its rank is $\varphi(p^{a-1})$. The corresponding operator $\tau^g-1$ therefore has cokernel killed by $p$ on each nonscalar shell. On their sum this shows that the least nonnegative integer exponent clearing $N_{b,g}$ is at most one greater than that for $M_b(0)$, and at least as great since $\tau$ acts isometrically. There is no contribution from the scalar line by trace zero. For comparison the opposite Kloosterman estimate applied directly to $H_a$ gives
$$
                  v_w(M_b(0))\ge -b-\lceil b/2\rceil ,
$$
since the numerator in each term of (1) has valuation at least $\lfloor a/2\rfloor$.

## The complex mean and choice of generator

Write $\|\ \|_2$ for root mean square on a finite group. At each complex embedding the vector $P_a$ has $\|P_a\|_2\ll p^{1+a/2}$ by the cusp bound and the primitive projection. Unnormalized Fourier transformation of the second factor in $H_a$ gives zero off the primitive spectrum, and absolute value $p^{a/2}$ there by the primitive Gauss sum. Thus
$$
                   \|H_a\|_2\le p^{a/2}\|P_a\|_2\ll p^{1+a}.
$$
Lifting by repetition to a larger $G_b$ preserves this norm. The contribution of $a$ to (1) is bounded by $O(p^{1-b+a/2})$ since $|\bar\pi|=\sqrt p$. The geometric sum proves (3).

There is also an archimedean bound for the primitives which does not grow exponentially in the depth. The different terms in (1) have disjoint Fourier supports, and on the $a$th term the primitive operator divides by $\xi^g-1$ or its inverse-root counterpart, $\xi$ of order $n_a$. Averaging $|\xi^g-1|^{-2}$ over $g\in(\mathbf Z/n_b)^\times$ gives $O(n_a)$ since the sum over all nonidentity $n_a$th roots is $O(n_a^2)$ and $\varphi(n_a)\gg n_a$. Thus by Parseval and (3)'s termwise proof,
$$
   \mathbf E_g\left[\frac1{n_b}\sum_j|\iota\tau^j N_{b,g}|^2\right]
            \ll\sum_{a=2}^b p^{a-1}p^{2-2b+a}\ll p .                    \tag{6}
$$
The implied constant is uniform over all embeddings. For each depth at least half the generators have the average over all embeddings bounded by twice this uniform bound. Furthermore, for a fixed $p$, Haar-almost every compatible generator has this average $O_g(p b^2)$ for all $b$, by Markov's inequality and summability of $b^{-2}$. The index $j$ in these formulas is a true orbit index, so the average is also the normalized sum over the embeddings above the chosen base embedding, with repetitions if an element lies lower in the tower.

This separates the real size of actual global division by a difference from the possible denominator growth at the marked place. No estimate in (3) or (6) by itself forces that denominator to occur for infinitely many different $p$.
