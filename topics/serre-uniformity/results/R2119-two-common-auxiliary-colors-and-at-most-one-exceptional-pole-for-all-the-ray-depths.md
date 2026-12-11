# Two common auxiliary colors and at most one exceptional pole for all the ray depths

Keep the notation of [the logarithmic range of ray depths](R2119-a-logarithmic-range-of-simultaneous-ray-congruences-for-one-nonintegral-invariant.md), with $0<\epsilon<1/4$ fixed and $p$ sufficiently large. Set
$$
                     L=\lfloor(1/4-\epsilon)\log_2 p\rfloor.
$$
Use the sets $B_l$ from §1 there, including the nonsquare restriction if $p\equiv1\bmod4$. Let $D_i$ be the first coefficient for an individual color as in [the exact contact theorem](R2119-exact-contact-at-every-true-pole-for-individual-colors-and-the-recovery-of-a-common-parameter.md). We keep the pole-only ideals of the first result, without using $J-t$.

**Theorem.** There exist two colors $b,c$ outside all rows $1,\ldots,L$, nonsquare if $p\equiv1\bmod4$, with
$$
                       \Delta=v_b-v_c\ne0,\qquad
                \Delta\equiv24\bmod48,\qquad |\Delta|\ll p^{3/2}.
$$
For each $i\in B_l$, $1\le l\le L$, the weight
$$
          w(i)=\Delta e_i+(v_c-v_i)e_b+(v_i-v_b)e_c                   \tag{1}
$$
gives the simultaneous ray relation (1) of the logarithmic range theorem with **only** $\mathfrak A_h$, $h\ne1$, in the associated fractional ideal. For $p\equiv1\bmod4$ the relation holds at the full modulus $\mathfrak A^l$. All these fractional ideals are multiplicatively independent, their exponents are $O(p^3)$, and every color in the indicated sets is used as the unique first occupied color of its weight.

For all these relations simultaneously one has
$$
    v_{\mathfrak q}\big(Z(w(i))/\sigma_{a_q}G(w(i))-1\big)
                  =l m_q+v_q(\Delta)
                      \qquad\text{if }m_q>v_q(\Delta).               \tag{2}
$$
At most **one** rational pole can divide $\Delta$, and there with valuation one. Thus even the possible failure of (2) is confined to one pole of depth $m_q=1$. The candidate exceptional prime depends only on the coefficient data and the chosen auxiliary colors, not on the invariant. The uniformity across all the rows and weights in (2) is obtained at the expense of allowing larger weights.

## 1. A parity test on the orders

Write $\lambda=\lambda_0$ for the reference nonsquare, $s=(p-1)/2$ and $\chi$ for the quadratic character. Parameterize the allowed colors by $i=[\lambda x^2]$ for $x\in\mathbf F_p^\times$. This gives every color when $p\equiv3\bmod4$ and exactly the nonsquares otherwise. Let $n_i(u)$ count the $y$ for which $[y^2-\lambda u^2]=i$. For $1\le u\le s$,
$$
   n_i(u)=2+\chi(\lambda(u^2+x^2))+\chi(\lambda(u^2-x^2)).
$$
The order formula using opposite rows is
$$
          v_i=2p(p+1)-\frac{24}{p}\sum_{u=1}^s n_i(u)\frac{u(p-u)}2.
$$
In particular $v_i$ modulo $48$ depends only on the parity of the sum, using $p$ odd. The contributing rows are precisely those with $u^2=x^2$ or $u^2=-x^2$, since otherwise $n_i(u)$ is even.

On representatives $0\le u<p$ put $f(u)=(-1)^{u(p-u)/2}$. This is well defined as a function on the field by this convention and satisfies $f(-u)=f(u)$. The sign of the parity just found is
$$
                 F(x)=
       \begin{cases}
            f(x)& p\equiv3\bmod4,\\
            f(x)f(\iota x)&p\equiv1\bmod4,\quad\iota^2=-1 .
       \end{cases}                                                    \tag{3}
$$
On the other hand these colors avoid every row up to $L$ exactly for
$$
                 \chi(j^2+x^2)=\chi(j^2-x^2)=1
                                \quad (1\le j\le L).                  \tag{4}
$$
We show both signs occur on (4).

## 2. Fourier support of the parity

Normalize additive Fourier coefficients by $p^{-1}$ and write $\|\widehat f\|_1$ for the sum of absolute values. As a sequence on the integer representatives, $f$ is periodic of period four with $f(u+2)=-f(u)$ whenever both representatives are in range. It is a bounded linear combination of $\exp(\pm 2\pi i u/4)$. Thus
$$
                  \|\widehat f\|_1\ll\log p,\qquad
                  |\widehat f(0)|\ll 1/p
$$
by summing the geometric progression bound
$$
 |\widehat f(a)|\ll
       \sum_{\pm}\frac{1}{1+\operatorname{dist}(a,\pm p/4+p\mathbf Z)} .
$$
For $p\equiv1\bmod4$, the function $F$ has Fourier norm $\ll\log^2p$ by convolution. Also $|\widehat F(0)|=o(1)$. To see this, let $S$ consist of frequencies within $\sqrt p/10$ of either of the two indicated centers, modulo $p$. The squared $\ell^2$ norm of $\widehat f$ off $S$ is $O(p^{-1/2})$. No $a,b\in S$ have $a+\iota b=0$ in $\mathbf F_p$: the least absolute representatives of $4a,4b$ would each have magnitude at most $2\sqrt p/5$, and the sum of their squares, divisible by $p$, would have to vanish. This is impossible since $0\notin S$. In the convolution at zero, one frequency is therefore in the tail. Cauchy–Schwarz and Parseval give $|\widehat F(0)|\ll p^{-1/4}$.

Let $P(x)$ be any nonempty product of the distinct quadratic factors in (4). It has only simple roots over the algebraic closure: $j$ is nonzero and $2L^2<p$. For every additive frequency $a$, the mixed Weil bound gives
$$
       \left|\sum_{x\in\mathbf F_p}\chi(P(x))\exp(2\pi i ax/p)\right|
                                                    \ll L\sqrt p .
$$
Here at zero one uses the ordinary multiplicative bound, and at nonzero frequency the additive phase is linear with a simple pole at infinity, while the multiplicative polynomial has at most $4L$ roots and is not a square. More explicitly the rank-one Kummer sheaf tensored with the linear Artin–Schreier sheaf on the affine line with the roots removed is pure of weight zero there. Compactly supported degrees zero and two vanish by affineness and geometric nontriviality respectively. The conductor formula gives dimension $\deg P$ in degree one for nonzero frequency, with Swan conductor one at infinity and zero at the finite roots. The trace formula and the Weil bound in degree one give the estimate. Thus the same sum against $F$ is $O(L\sqrt p\log^2p)$ by the Fourier norm bound.

Expanding the indicator of (4) by products of $(1+\chi)/2$ with $O(L)$ corrections at zeros and at $x=0$, its count and signed count are respectively
$$
          p4^{-L}+O(L\sqrt p),\qquad
          p4^{-L}\widehat F(0)+O(L\sqrt p\log^2p).
$$
The second is little-oh of the first since $p4^{-L}\ge p^{1/2+2\epsilon}$. This proves existence of $b,c$ with opposite signs (3), giving the congruence on $\Delta$. The size bound follows from the conic order estimates.


## 3. No exceptional set depending on the row

The weight (1) has sum zero and zero order in the reference embedding by direct multiplication. Its first occupied row is $l$ from the color $i$ alone. In the notation of the logarithmic range theorem the first coefficient is exactly
$$
                                D_l(w(i))=\Delta D_i .
$$
This works also for negative exponents since the extracted series start with one. The leading product $G(w(i))$ is a unit for $p\equiv3\bmod4$ by zero sum and is one for $p\equiv1\bmod4$ by the nonsquare restriction. The same order and valuation argument as in that theorem gives the ray relations. In the local expansion after division by the leading product the coefficient of $T^l$ has valuation exactly $v_q(\Delta)$ since $D_i/24$ is an ordinary unit and $q\nmid24$. All higher coefficients are integral, proving (2). The exponents in the fractional ideal are $O(p^3)$ by (1) and the individual order bound. Each weight has a private nonzero coordinate $i$ since the auxiliary colors are outside the first $L$ rows. Independence follows from the injectivity of the order matrix on the augmentation lattice and disjointness of the conjugate pole supports.

Finally $q\ge p-1$ for each pole by complete splitting, and for large $p$ we have $0<|\Delta|<(p-1)^2$. Consequently two pole factors counted with multiplicity cannot divide $\Delta$. This proves the simultaneous exceptional-prime assertion.
