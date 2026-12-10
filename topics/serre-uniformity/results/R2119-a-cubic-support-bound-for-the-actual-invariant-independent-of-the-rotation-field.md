# A cubic support bound for the actual invariant independent of the rotation field

**Proved.** Let $J=j(E)$ for a non-CM $E/\mathbf Q$ with an actual exceptional prime $p>37$. Put $M=\mathbf Q(\sqrt{-3})$, $\epsilon=\chi_{-3}(p)$, $A_t:y^2=z^3+t^2$, and take
$$
                    x=J^{-\epsilon}.
$$
If the binary sign field is $M$ take also, separately, $x=U^{-\epsilon},V^{-\epsilon}$ for $U+V=16,\ J=27UV$. Define
$$
 R_x=\prod_{\substack{q\ge5,\ q\ne p\\3\nmid v_qx}}q,\qquad
 e_x=v_3 N(A_x),\qquad
 w_x=-\epsilon^{e_x} W_2(A_{4x})W_3(A_x)
                                  \left(\frac{-3}{R_x}\right).
$$
Here $N$ denotes rational conductor. For some absolute $C$ and each $\eta>0$,
$$
 \log^+|J|>Cp\log(2p),\quad w_x=+1
             \quad\Longrightarrow\quad p\ll_\eta(1+R_x)^{1+\eta}. \tag{1}
$$
There is **no** condition on the rotation field $K$ in (1). In the $J$ row $R_x$ is the product for the original rational $J$ itself, using the numerator and denominator, with no enlargement by primes of $K$. For integral $J$ and $h_K=1$ the size condition can be dropped, absorbing bounded primes by the large-cusp result below.

## The sign of the particular CM type

With the notation and half orbit of [the rotation-independent large-cusp theorem](R2119-removing-the-actual-rotation-field-from-the-large-cusp-cm-comparison.md), put
$$
       D=(O_M/p)^\times/\mathbf F_p^\times,\quad n=p-\epsilon,
       \qquad \Phi_\theta=\psi_{A_x}\Xi_\theta.
$$
By that theorem, in the size range, **every** member has nonzero point space in the specified CM type for $(\Phi_\theta/\psi_0)^{-1}=\kappa_x\Xi_\theta^{-1}$.

At two $\Xi_\theta=\kappa_4^{-1}$, because its restriction to the cubic units is inversion and the remaining projective part of the good reference $A_4$ is trivial. At three it is unramified over $M$ with value $\epsilon$ on $\sqrt{-3}$: apply reciprocity as in [the two-sided rank theorem, §1](R2119-both-original-integral-cardano-sides-have-positive-rational-rank.md). The $p$-component on that element is $\theta$ or its inverse on the involution of $D$, giving $-1$ for faithful order $p+1$ and $+1$ for order $(p-1)/2$. The dyadic cubic gives one on that element since its square is rational. Thus the $2,3$ signs are $W_2(A_{4x})$ and $\epsilon^{e_x}W_3(A_x)$, the latter by unramified twisting on the rational induction.

At $p$ the extra cubic changes the order on units by a factor of at most three and is trivial on the involution. In the inert case the sign is $+1$ by the inert computation of that same §1. In the split case the unitarized induction is a pair of reciprocal characters of conductor one, so its sign is their first character evaluated at $-1$, again $+1$ by even exponent. This follows also by multiplying the two conjugate finite Gauss sums. At $q\ge5$ away from $p$ the sign product is $(-3/R_x)$ by the same tame cubic calculation, and infinity gives $-1$. This proves the formula for $w_x$, including $3\nmid v_px$. The common rational level is $p^2 C_x^2$, $C_x\asymp R_x$: the other tame bad primes have exponent two, and the two fixed small places have only finitely many cube classes. The nebentype is trivial by transfer.

## Averaging the correct positive orbit

Assume $w_x=+1$. Choose one genuine member $\theta_*$ as anchor. For $\epsilon=-1$ use the proof of [the two-sided rank theorem, §2](R2119-both-original-integral-cardano-sides-have-positive-rational-rank.md) with $k=1$. For $\epsilon=+1$ the orbit consists precisely of $\theta_*^{1+3j}$ with $j\bmod n/6$, excluding one residue $1+3j=0\bmod\ell$ for each prime $\ell\ne3$ dividing $n/2$, **including two if applicable**. Each such prime divides $n/6$. The varying ratio character $\Theta=\Xi_{\theta_*}^3$ is unramified outside $p$: at two its cubic is killed and at three the value is already one. On ideal generators it is the character induced by $\theta_*^3$ of the projective residue, of order $n/6$ and kernel of size six. Multiplication by a unit does not affect it, so this description also holds on ideals above two if the product character has good reduction there. Equivalently use the ray character of the generator modulo $p$; agreement off $6p$ determines the character.

Here are the details allowing use of [the primitive central-value proof, §§1–3](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md) at a split $p$. The ambient residue lines in that proof are now the $p-1$ unit lines in $O_M/p$, omitting the two coordinate axes of $\mathbf F_p\times\mathbf F_p$. The two omitted lines consist entirely of nonunits, whose ideals are not present in the central series since both primes at $p$ divide the conductor. On the cyclic group of unit lines the normalized orthogonality weights (4)–(6) of that proof hold with $t_0=n/6$, $a=6$.

Each inverse image lattice still has index $p$. On a noncentral shortest line of quotient order $d$, a shortest vector $\alpha$ still satisfies $\alpha^{6d}\equiv\bar\alpha^{6d}\bmod p$ with unequal sides in $O_M$, since its sixth-power multiple in the residue group becomes scalar after raising to $d$. Fourfold products of the designated primitive vectors in §2 there remain on unit lines in the same subgroup. Equality of two product lines means divisibility of their determinant by the rational integer $p$ in either splitting. The size bound $O(R^8)<p$ and the factor distribution bound are unchanged. Hence the weighted shortest-vector estimate (7) there holds. The off-line estimate uses just the lattice index and its shortest vector, also unchanged.

All six unit multiples in projective directions of $1,\sqrt{-3}$ are still unit lines. The latter three shortest directions are deleted at three, and the real directions give the same main term since the coefficient at rational $(h)$ prime to the conductor is $h\chi_{-3}(h)$. More explicitly, with $m=\operatorname{rad}(C_x^2p)$, $D_0=1+\log\log(3 C_x^2)$, the mean equals
$$
 2L(1,\chi_{-3})\prod_{\ell\mid m}(1-\chi_{-3}(\ell)/\ell)
 + O\!\left(D_0(\log p)^{-1/8}
          +2^{\omega(n/6)}\sqrt{C_x/p}+p^{-1/2}\right)
$$
by §3 there. The main term is $\gg1/D_0$, so for $p>c_\eta(1+C_x)^{1+\eta}$ at least one retained member has nonzero central value.

The rank-zero implication in §2 of the two-sided rank theorem uses only CM induction, the quadratic self-twist, the modular rank-zero theorem and the isogeny theorem. It applies to this same $\Phi_\theta$ regardless of splitting of $p$: the specified inverse finite character point space restricts to the Tate line of $\Phi_\theta$, so it must vanish. This contradicts the actual large-cusp point space and proves (1).

The bound is separate for each passing $x$. Negative signs, unbounded supports and points of small archimedean size are not excluded by it.
