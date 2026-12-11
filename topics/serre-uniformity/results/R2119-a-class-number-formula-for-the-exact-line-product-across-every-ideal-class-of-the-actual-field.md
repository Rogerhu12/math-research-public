# A class-number formula for the exact line product across every ideal class of the actual field

**Proved.** Let $D=-d<0$ be any fundamental discriminant and $p>37$ inert in $K=\mathbf Q(\sqrt D)$. Put $p^*=(-1)^{(p-1)/2}p$. Of $p^*,p^*D$, denote the positive discriminant by $\Delta_+$ and the negative one by $\Delta_-$. Use ordinary class numbers $h(\Delta)$, real regulator $R(\Delta_+)$ and imaginary root count $w(D)=|\mathcal O_K^\times|$.

For an integral ideal $I$ representing each ideal class, use the CM elliptic curve of lattice $I$, marked by its CM Cartan. Give the line of $0\ne u\in I/pI$ the weight
$$
                      \chi_p\left(\frac{N_{K/\mathbf Q}u}{N I}\right)
$$
using any lift in $I$, with $\chi_p=(\cdot/p)$. Let $L(I)$ be the logarithm of the absolute line product with these weights. This convention removes the ambiguity of choosing the product or its reciprocal. Then
$$
   \boxed{\displaystyle
       \sum_{[I]\in\operatorname{Cl}(K)} L(I)=
          -\frac{w(D)}{4}\,h(\Delta_+)h(\Delta_-)\,R(\Delta_+).}          \tag{1}
$$
In particular the absolute value of the **single** exponent for a class-number-one reference of fundamental discriminant $D$ is
$$
 \begin{array}{ll}
  |\nu_D|=\dfrac{w(D)}4\,h(p)h(pD),&
                         p\equiv1\bmod4,\\[4pt]
  n_D=\dfrac{w(D)}2\,h(pd)h(-p),&
                         p\equiv3\bmod4 .
 \end{array}                                                            \tag{2}
$$
Here the first exponent is that of $|r|$ in [the odd index theorem](R2119-the-large-odd-pell-index-on-the-original-curve-at-every-prime-one-modulo-four.md), and the second uses the larger conjugate of $\rho^2/p$ in [the regulator theorem](R2119-a-uniform-height-for-the-oriented-trace-and-the-actual-regulator-at-integral-points.md). For $D=-7$ and $p\equiv1\bmod4$ this fixes the absolute values of **both** ordinary dyadic reference exponents by [the two-isogeny relation](R2119-an-exact-two-isogeny-calibration-and-logarithmic-dyadic-contact-with-both-ordinary-cm-points.md).

## 1. Sublattices and a partial zeta function

The norm form divided by $N I$ is integral, and its reduction is anisotropic at the inert prime. This is clear after taking a generator of the local ideal, or choosing a representative prime to $p$. Scaling $I$ by an element of $K^\times$ preserves the weights exactly. They sum to zero on the $p+1$ projective lines, since the norm from the residue field is surjective and the weights are constant under rational scalars. They are the weights of the marked line product up to simultaneous negation, since the CM Cartan is multiplication in the quadratic residue field.

Let $A_\Lambda$ denote lattice area and put, for $s>1$,
$$
                   E_\Lambda(s)=\sum_{0\ne x\in\Lambda}
                                    (A_\Lambda/|x|^2)^s .
$$
For a line $C$ let $I_C$ be the superlattice for the quotient by $C$, and $\omega_C$ its weight. Then $pI_C$ has area $p A_I$ and modulo $pI$ consists of the indicated line. In $\sum_C\omega_C E_{I_C}(s)$ the vectors in $pI$ cancel, and every other vector of $I$ occurs exactly once. Associating to $\alpha\in I\setminus\{0\}$ the ideal $\mathfrak a=(\alpha)I^{-1}$ gives
$$
 \sum_C\omega_C E_{I_C}(s)=
      (p\sqrt d/2)^s\,w(D)
       \sum_{\substack{\mathfrak a\ {\rm integral},\,\mathfrak a\ne0\\
                     [\mathfrak a]=[I]^{-1}}}
                  \frac{\chi_p(N\mathfrak a)}{(N\mathfrak a)^s}.         \tag{3}
$$
Indeed each such ideal occurs $w(D)$ times and $A_I=\sqrt d\,N I/2$. The omitted multiples at $p$ have zero character.

For clarity the limit formula with our normalization is
$$
        E_\Lambda(s)=\frac{\pi}{s-1}+C_0
               -\pi\log(y|\eta(\tau)|^4)+o(1),\quad s\downarrow1,
$$
where $\tau=x+iy$ is a period after scaling and $C_0$ is absolute. Here is a derivation of the lattice-dependent part. For $\Lambda=\langle1,\tau\rangle$ the terms with zero coefficient of $\tau$ are $2\zeta(2s)y^s$. Poisson summation over the integer translates of each nonzero $m\tau$ gives constant Fourier terms totaling
$$
            2\sqrt\pi\,\frac{\Gamma(s-1/2)}{\Gamma(s)}
                                    \zeta(2s-1)y^{1-s}.
$$
They supply the pole and $-\pi\log y$. The nonconstant terms converge absolutely and locally uniformly near $s=1$: in the transform of $(u^2+m^2 y^2)^{-s}$ one shifts by half the distance to the nearest singularity, bounding the nonzero Fourier coefficient at $l$ by $O((|m|y)^{1-2s}e^{-\pi|lm|y})$ for $1\le s\le3/2$. At one the transform is $\pi e^{-2\pi |lm|y}/(|m|y)$ by elementary integration. Summing both signs and using $\sum_{m>0}z^m/m=-\log(1-z)$ gives
$$
                 -4\pi\sum_{l\ge1}\log|1-e^{2\pi i l\tau}|.
$$
Together with $2\zeta(2)y$ this gives the claimed eta term.

All $I_C$ have the same area. Therefore their weighted limit is
$$
          -\frac{\pi}{6}\sum_C\omega_C\log|\Delta(I_C)|
                           =-4\pi L(I) ,                                \tag{4}
$$
using the weight-twelve discriminant and (4) of the two-isogeny calculation. The absolute product identity there applies also when $p\equiv3\bmod4$ since it is computed line by line.

## 2. The sum and the single exponents

Sum (3) over ideal classes. The resulting ideal Dirichlet series factors as
$$
                   L(s,\chi_{p^*})L(s,\chi_{p^*D})
$$
by the split, inert and ramified Euler factors, since $\chi_p=\chi_{p^*}$ and $p\nmid D$. By (4),
$$
        \sum_{[I]}L(I)=
          -\frac{p\sqrt d\,w(D)}{8\pi}
                         L(1,\chi_{\Delta_+})L(1,\chi_{\Delta_-}).
$$
The quadratic class number formulas give $2h(\Delta_+)R(\Delta_+)/\sqrt{\Delta_+}$ and $2\pi h(\Delta_-)/(w(\Delta_-)\sqrt{|\Delta_-|})$ for the two values, respectively. Since $|\Delta_+\Delta_-|=p^2d$ and $w(\Delta_-)=2$, this proves (1). When there is a single class, taking absolute values removes the orientation choice. For $p\equiv3\bmod4$ one has $|\rho^2/p|=|r|^2$, accounting for the factor two in (2).

## 3. Comparison with the actual integral index

For an integral non-CM point let $-d$ now be the discriminant of its actual Cartan field. The level prime is unramified and inert there: over a totally ramified good extension the large tame inertia subgroup of [the two-torus calculation, §1](R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori.md) lies in the Cartan. Its generator over that field has order at least $(p^2-1)/6>p-1$. Frobenius conjugates it to its $p$-th power, hence lies outside the Cartan. Thus (1) applies to this field.

By the same estimates as for (2) in the odd index and regulator theorems, the absolute actual logarithm $|\log |r(P)||$ is $(1+o(1))pH/24$ uniformly for $H=h(J)\gg p$. In particular
$$
  \frac{|\log |r(P)||}{|\sum_{[I]} L(I)|}
          \asymp
    \frac{H}{\sqrt d\,L(1,\chi_{\Delta_+})L(1,\chi_{\Delta_-})}
             \gg \frac{H}{\sqrt d\,\log^2(pd)} .                        \tag{5}
$$
When $\sqrt d\,\log^2(pd)=o(H)$ the original exponent in that same real quadratic field is therefore larger in absolute value than the entire signed CM exponent sum by an unbounded factor. For $p\equiv1\bmod4$ the real field is independent of $D$, so one can also compare with any fixed inert CM reference of class number one. Formula (5) concerns a sum when $h(D)>1$. It gives no equality of a single marked reduction with that sum and imposes no a priori upper bound on the actual exponent.
