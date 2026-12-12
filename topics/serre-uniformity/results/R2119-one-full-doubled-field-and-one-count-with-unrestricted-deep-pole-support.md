# A full-depth field and one count for integral and sufficiently deep rational sources

Keep $p>37,K,h$ and the notation $N=p^h$, $m=p^{h-1}$, $F=K(\mu_N)$, $M_i$, $L=F M_{h-1}$ of [the full doubled field theorem](R2119-the-full-doubled-anticyclotomic-field-of-an-integral-source.md). Allow rational invariants with arbitrary pole set $S$. Write $s_q=v_p(-v_q(j))$ for $q\in S$. The local Tate calculation of [the weighted lattice theorem](R2119-the-weighted-unit-lattice-through-all-attained-depths.md) gives $s_q\ge h$ and $q\equiv\epsilon_K(q)\bmod N$. In particular $M_{h-1}/K$ is unramified away from $p$ by [the doubled character theorem](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). We use $D=\mu_{p-1}$ for the tame cyclotomic subgroup fixing $M_{h-1}$, with idempotent $e_\omega$ on the completed multiplicative and divisor groups.

**Theorem (proved).** Suppose each pole satisfies
$$
              s_q\ge 2h,\qquad
              p^{s_q-2h} e_\omega[\mathfrak q]=0
              \quad\text{in }\operatorname{Cl}(L)\otimes\mathbf Z_p          \tag{1}
$$
for a prime $\mathfrak q$ of $L$ over $q$. Then **one** degree-$p^{2h-1}$ diagonal field over $K$ suffices for all such sources, including integral ones. The sets $S$ and multiplicities can vary. A version with a smaller class requirement is given below.

There is a sufficient depth independent even of the intermediate field. Take $a$ to be the maximum of the $p$-adic exponent lengths of the $e_\omega$ class groups of $F M$, over all cyclic anticyclotomic $M/K$ of degree $m$ unramified off $p$ and totally ramified at $p$. Use zero for a trivial group or an empty family. The family is finite by local class field theory and finiteness of ray class groups: a local character of exponent dividing $m$ kills $1+p^h\mathcal O_{K_p}$ by the logarithm. It suffices that every pole have $s_q\ge 2h+a$. The following count is independent of the value of this threshold.

For any $1\le n\le h$, $\max(n,2)\le k\le2n$, if
$$
   12(p+1)h_K/w_K < \frac7{1600}(1-p^{-2})p^{2n+k},
                 \qquad w_K=[\mathcal O_K^\times:\{\pm1\}],
                                                                      \tag{2}
$$
the number of distinct rational invariants in the family is at most
$$
                         \frac{43}3 p^{2n+k-2}(p-1).                    \tag{3}
$$
One may minimize this bound over all qualifying pairs. In particular $n=h,\ k=2h$ gives a count of order $p^{4h-1}$ throughout $h_K=o(p^{4h-1})$, with no $p$-class factor.

## 1. Clearing the restricted radical

Use the Miller product on $E[N]$ **before** taking the norm to $F$. With $H=K(E[N])$, the degree $[H:L]$ is prime to $p$. Norm from $H$ to $L$ and correct by a unit scalar as in §1 of the full doubled field theorem. The $e_\omega$ projection $x$ represents $\eta|_{G_L}/m$ modulo $N$ for the actual normalized character $\eta$. It is a completed $S$-unit: the $p$-prime has trivial tame action. At each prime over $q\in S$ its valuation is divisible by $p^{s_q-h}$ by the Tate formula before the norm in the weighted lattice theorem. The valuation normalization on $L$ has $v(q)=1$, since $L$ is unramified there. The field $L/\mathbf Q$ is Galois and $D$ is central, so (1) holds for every conjugate of $\mathfrak q$. Thus
$$
                        \operatorname{div}(x)/N
$$
has zero class over $L$ in the $p$-completed class group. By the divisor sequence tensored with $\mathbf Z_p$ it is the divisor of a completed $S$-unit. Subtracting $N$ times that element, projected by $e_\omega$, gives an ordinary completed unit with the very same Kummer class. This is equivalent to an ordinary unit representative modulo $N$ since the unit group is finitely generated.

Now its norm to $F$ supplies the primitive order-$N$ eigensubgroup generator of the middle-depth theorem. The field $M_h$ and hence $L$ are consequently common, without ever assuming they were common at the outset. The fields $M_{2h-1}$ are unramified away from $p$ by $s_q\ge2h$. The proof of the full doubled field theorem from (1) there onward uses precisely this unramifiedness, the ordinary unit over $L$, local surjectivity and the common intermediate field. In particular its torsion norm uses a root of that unit, and the bottom line is obtained from its norm by reduction to exponent $p$ (the unit radical for $M_1$ over $F_1$ also follows from (5) there by descending its ideal class). More explicitly, the degree-$p$ unit character over $F$ has weight $\omega\epsilon_K$ and is the restriction of the bottom character over $F_1$. The latter has valuations divisible by $p$ away from $p$, and at the unique $p$-prime as well since its weight is nontrivial. Its ideal class capitulates in $F$ and hence is zero by the free cyclotomic lattice. This gives the required ramified ordinary line at the bottom. Thus the uniqueness proof applies unchanged to the combined family.

The order-$p^{k-1}$ character in [the doubled-level gonality theorem](R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth.md) is a truncation of this common character, with the same orientation fixed by local reciprocity. The pole conductor there is one. For $d=p^{k-1}$ the primitive-order inequality there is exactly (2). Formula (3) follows from [the single-character count](R2119-a-height-free-count-from-one-rotation-character-on-all-markings.md). This uses the level $p^n$ marking and the doubled diagonal modulo $p^k$.

## 2. A weaker condition using the leading divisor

For a less restrictive version put $\delta_q=s_q-2h\ge0$. Let $\mathfrak q_F$ be the prime below $\mathfrak q$ in $F$, $D_q$ its decomposition subgroup in $\operatorname{Gal}(F/\mathbf Q)$, and set
$$
    C_q^*=\sum_{g\in\operatorname{Gal}(F/\mathbf Q)/D_q} l_g\, g\mathfrak q_F,
             \qquad l_g\equiv(\chi_{\rm cyc,N}\epsilon_K)(g)^{-1}\pmod N .
$$
The residues are well-defined by the pole congruence. Let $i$ denote extension of divisors to $L$. In place of (1) it suffices that
$$
        p^{\delta_q} e_\omega [i C_q^*]=0,\qquad
        p^{\delta_q+h} e_\omega[\mathfrak q]=0                         \tag{4}
$$
in the completed class group of $L$. The second condition makes the first independent of the lifts. In particular the first can be imposed already in $F$.

Indeed at a fixed place the valuation of the Miller product modulo $N(-v_q(j)/N)$ equals
$$
          (-v_q(j)/N)(d y_P^2-y_Q^2)
$$
in the notation of the weighted lattice theorem. The factor in parentheses is a unit, and its value for a conjugate product is multiplied modulo $N$ by determinant times Cartan sign. All conjugates entering the norm from $H$ to $L$ give the same leading coefficient since they fix $F$. This norm has degree prime to $p$ and the tame projection preserves the leading coefficient. Reading valuations at conjugate primes uses inverse action. Consequently the part over $q$ of $\operatorname{div}(x)/N$ differs from $p^{\delta_q}$ times a unit multiple of $e_\omega i C_q^*$ by an element of $p^{\delta_q+h} e_\omega\operatorname{Div}_q(L)\otimes\mathbf Z_p$, where $\operatorname{Div}_q$ denotes divisors supported over $q$. Here all ramification indices in $L/F$ above $q$ are one. This proves the sufficiency of (4).
