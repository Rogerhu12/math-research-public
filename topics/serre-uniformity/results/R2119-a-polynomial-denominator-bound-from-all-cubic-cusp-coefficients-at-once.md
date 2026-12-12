# A polynomial denominator bound from all cubic cusp coefficients at once

**Theorem (proved).** Keep the actual small-inertia data $E,p,K,\eta,L,M$ of [R66](R66-cubic-conductor-nonvanishing-and-tate-primes.md). If $M<p$, put $R=\lfloor\sqrt{(p-1)/M}\rfloor$. Then with $J=j(E)$,
$$
 \log\!\left(\operatorname{den}(J)^{1/p}\right)
 \le\frac{p-1}{2R(R+1)}
       \log\left(\frac{(p-2)(2p+2)}{9(p-1)}\right)
 \le M\log p .                                                     \tag{1}
$$
The bound includes all primes in the denominator, to their full multiplicities. In particular for **nonintegral** $J$ and class number one of the actual $K$,
$$
                 M\ge (1/d-o(1))\frac{\log p}{\log\log p},
 \qquad d=[(K\mathbf Q(\mu_{(12,p+1)}))^+:\mathbf Q]\le4.           \tag{2}
$$
One can take $d=1$ under the actual CM comparison hypothesis of the [small split Frobenius theorem](R2119-superpolynomial-denominators-and-the-same-original-neighbor-packets.md). The argument does not assume that the three Fourier sums generate the unit ideal at any prime.

## 1. A torsion comparison for the actual point

The rotation subgroup modulo cubes has three orbits of lines of $E[p]$ in the following sense: the cubes in the nonsplit Cartan act with three orbits, each of size $(p+1)/3$. For one orbit $O$ let
$$
                   D_O=\sum_{C\in O}[(E,C)]\quad\text{on }X_0(p).
$$
The three divisors are defined over $L$ and permuted transitively over $K$. For any $g$ supporting the [integral initial coefficient forms](R2119-unimodular-initial-fourier-coefficients-for-the-actual-small-inertia-cubic-period.md), the image of $D_O-|O|[\infty]$ in $A_g(L)$ is torsion. Indeed the image is fixed by $\operatorname{Gal}(L/K)$ after tensoring with $\mathbf Q$ by that theorem. The sum over the three orbits is torsion by pullback of a principal divisor on the $j$-line and Manin–Drinfeld for the cusps. The original point is not elliptic since it is non-CM. Thus three times the common image vanishes rationally. We may replace each cusp subtraction by the actual cusp of specialization, again by Manin–Drinfeld.

For each of the forms $h_k$ of that theorem take $h_k|W_p$ on $X_0(p)$, with $W_p^2=1$. This stays on the same good factors. The sum over $C\in O$ of the local primitives from the respective cusps to $(E,C)$ therefore vanishes at any prime of good reduction of $X_0(p)$ where all these points lie in cusp discs. Indeed these are the logarithms of the individual divisor classes paired with the differential. Their sum vanishes after projection on each of the stated factors, since the logarithm kills torsion. No Mordell–Weil rank assertion over all of $L$ for unrelated factors is needed.

## 2. One expansion at a pole

Fix a pole $\ell$. We have $\ell\equiv\pm1\bmod p$, $\ell>p+1$, and $m=-v_\ell(J)/p$ is a positive integer. Take the split Tate model, harmless on projective lines since any quadratic twist acts by scalars on the marking comparison. Fix a primitive $p$th root $\zeta$ and a $p$th root $t$ of the Tate parameter, so $v_\ell(t)=m$. The distinguished line is $\mu_p$, and the other lines are indexed by $b\in\mathbf F_p$ via the generators $\zeta^b t$. We use the orbit $O$ containing the distinguished line. In this affine coordinate its finite labels have the form
$$
                      b_0+d_0 B_0,\qquad d_0\ne0 ,
$$
where a fixed nonsquare $\Delta\in\mathbf F_p$ and $\tau^2=\Delta$ give
$$
                B_0=\{b\in\mathbf F_p:1+b\tau
                                 \text{ is a cube in }\mathbf F_{p^2}^\times\}.
$$
In fact the identification of the space with the quadratic algebra can be scaled to send the distinguished vector to $1$. The other vectors are then $b+u+v\tau$ with $v\ne0$. Scaling all by $1/(v\tau)$ preserves the distinguished cube class since $\tau^2$ and $v$ are rational and every rational nonzero element is a cube there. This is the asserted affine change, unique choices of parameters being unnecessary. In particular $s=|B_0|=(p-2)/3$ and $B_0=-B_0$ by conjugation.

Put $U=\sum_{b\in B_0}\zeta^b$ and $\sigma_i(\zeta)=\zeta^i$. Up to the standard $dq/q$ normalization the differential pulled back from the finite line $b$ has expansion
$$
                  \sum_{n\ge1}a_n(h_k)\zeta^{bn}t^n\,dt/t .
$$
Indeed the Fricke involution sends the quotient by this line to the Tate curve with parameter $\zeta^b t$ and distinguished dual subgroup. Equivalently the analytic substitution is $z\mapsto(z+b)/p$. The distinguished line contributes $p\sum_{n\ge1}a_n(h_k|W_p)t^{pn}\,dt/t$. All coefficients are integral at $\ell$. The substitutions use one common $t$ and one common $\zeta$ for the entire orbit.

For $1\le k\le R<p$, only index $k$ survives through $R$ by interpolation. Its integrated term is
$$
                        \frac{\zeta^{b_0 k}}{k}
                                 \sigma_{d_0 k}(U)\,t^k.
$$
The remaining terms have valuations at least $(R+1)m$, since $nm-v_\ell(n)\ge(R+1)m$ for $n\ge R+1$ and $R+1<\ell$. For $n\ge\ell$ one may use $n-v_\ell(n)\ge\ell-1$. The vanishing in §1 forces, at the **same** prime $\mathfrak l$ above $\ell$ of $\mathbf Q(\zeta)$,
$$
             v_{\mathfrak l}(\sigma_{d_0 k}U)\ge (R+1-k)m
                    \qquad (1\le k\le R).                          \tag{3}
$$
Here $\ell$ is unramified in the cyclotomic field. Integrals may be taken in any larger coefficient field with valuation normalized by $v_\ell(\ell)=1$.

## 3. A single global norm

The primes $\sigma_{d_0 k}^{-1}\mathfrak l$ are distinct up to conjugation for $1\le k\le R$ since $2R<p$ and the decomposition group is generated by $\ell\equiv\pm1\bmod p$. In the split case complex conjugation doubles their total contribution since $U$ is real. In the other case each residue degree is already two. Therefore (3) over all poles gives
$$
         R(R+1)\sum_{\ell\ {\rm pole}}m_\ell\log\ell
                           \le\log|N_{\mathbf Q(\zeta)/\mathbf Q}U|.
$$
The affine shifts and primes chosen at different poles need not agree. The element $U$ is nonzero by the cyclotomic polynomial, and additive orthogonality gives
$\sum_{a\ne0}|\sigma_a U|^2=s(p-s)$.
The arithmetic-geometric mean inequality gives the first part of (1). The second follows from $(p-1)/M<(R+1)^2$ and $R\ge1$.

Finally if every pole order is divisible by $p^2$, the left side of (1) is at least $p\log(p-1)$ for a nonempty denominator. Otherwise the small split Frobenius theorem bounds it below by $(1/(2d)-o(1))(\log p)^2/\log\log p$ in class number one. For (2) it suffices to consider $M=O(\log p)$, where $(p-1)/(R(R+1))=(1+o(1))M$. Combining the inequalities proves (2).
