# A cubic cuspidal torus norm with an extra prime

This finite group calculation tests one norm identity for the cubic cuspidal line used in the rational Mordell target height bounds. It does not test any elliptic curve for an exceptional residual representation.

Let $p=2\bmod 3$, $p>3$, let $\psi(u)=\zeta_p^u$, let $u_x=\left(\begin{smallmatrix}1&x\\0&1\end{smallmatrix}\right)$, and choose a nonsquare $D$ in $\mathbf F_p$. The nonsplit projective torus consists of $1$ and $c_v=\left(\begin{smallmatrix}v&D\\1&v\end{smallmatrix}\right)$, $v\in\mathbf F_p$. For the cuspidal character $\chi$ attached to the order-three character of $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$, put $T_a=\sum_{x,c}\psi(-ax)\chi(u_x c)$. For $a\ne0$ these are mutually conjugate real algebraic integers, with $T_{-a}=T_a$.

For any invertible matrix $g$ of determinant $d$ and trace $t$, put $b=d^{(2p-1)/3}$. Then

$$
 \chi(g)=1-\#\{w\in\mathbf F_p:w^3-3bw=t\}+p\, [g\text{ scalar}].

$$
Indeed, write $w=z+b/z$. Then the cubic equation is equivalent to $z^3$ being a root of $X^2-tX+d$. If the eigenvalues are distinct split elements, cubing is bijective on $\mathbf F_p^\times$, giving exactly one rational $w$. For nonsplit eigenvalues $\lambda,\lambda^p$, rational $w$ corresponds to $z^p=b/z$. There are three such $w$ when $\lambda$ is a cube in $\mathbf F_{p^2}^\times$, and none otherwise. Indeed for a cubic root of $\lambda$, its norm is the unique cubic root of $d$. For a repeated eigenvalue the cubic has two distinct rational roots. These four counts give respectively the split, nonsplit and repeated-root entries in the cuspidal character table, including degree $p-1$ at the identity.

For $c=1$ the nonzero Fourier coefficient is $p$. For $c=c_v$ the determinant is $v^2-D$ and the trace is $2v+x$. This gives the following certificate. The added constant $p$ in all coefficients of the Fourier polynomial is immaterial at nontrivial $p$-th roots.

~~~python
p, D, ell = 53, 2, 107
h = [p] * p
h[0] += p
for v in range(p):
    b = pow((v*v-D) % p, (2*p-1)//3, p)
    for w in range(p):
        h[(w**3-3*b*w-2*v) % p] -= 1
assert all(h[i] == h[-i % p] for i in range(p))
z = 4
assert pow(z,p,ell) == 1 and z != 1
product = 1
for a in range(1,(p+1)//2):
    value = sum(c * pow(z,a*x,ell) for x,c in enumerate(h))
    product = product * value % ell
assert product == 12
assert pow(3,(p-1)//2,ell)*pow(p,(p+1)//6,ell) % ell == 23
~~~

Since $107=1\bmod53$, the product computes the real cyclotomic norm reduced at 107. This disproves the proposed equality $ |N(T_1)|=3^{(p-1)/2}p^{(p+1)/6}$ (also $12\ne-23\bmod107$). In fact $N(T_1)=3^{26}53^9\,14627^2$. To verify the extra rational prime without a large determinant, reduce $\sum h_x X^x$ and $\Phi_{53}(X)$ modulo 14627. Their monic gcd is $X^2+6602X+1$. Weighting each $c_v$ by $((v^2-D)/53)$ gives the determinant-twist torus sum, whose gcd with the same cyclotomic polynomial is 1. Thus the extra prime does not kill the second line in this example. No assertion of uniform coprimality of the two torus lines follows.


## Reproduction and the remaining question

The four character values used above are also listed in [R169, §6](../results/R169-cuspidal-whittaker-lattices-and-the-specified-cusp-row.md). The elementary root-count proof supplies the required normalization for this specific order-three parameter.

For a full integer check, define $S_0=2$, $S_1=t$, $S_{r+1}=tS_r-S_{r-1}$ and
$$
 F(t)=1+\sum_{r=1}^{26}S_r(t).
$$
This is the monic minimal polynomial of $\zeta_{53}+\zeta_{53}^{-1}$. Reduce $h_0+\sum_{r=1}^{26}h_rS_r(t)$ modulo $F$ and form the matrix of multiplication by it in $1,t,\ldots,t^{25}$. Fraction-free integer elimination gives
$$
 1794510368153795918587623013593715653=3^{26}53^9\,14627^2.
$$
Adding a constant to all 53 Fourier coefficients, as in the short program above, does not change this result. To reproduce the two gcds, form the actual untwisted coefficients by starting each at $p-1$ and adding $p$ at zero, then subtracting one at each index $w^3-3bw-2v$. For the twisted coefficients start each at $-2$, add $p$ at zero, and subtract the Legendre symbol of $v^2-D$ at each such index. Ordinary polynomial Euclid modulo 14627 against $1+X+\cdots+X^{52}$ gives respectively the coefficient lists $[1,6602,1]$ and $[1]$.

The root agent independently executed the root-count, the norm modulo 107, both Euclidean gcds, and the degree-26 integer determinant. These are fixed finite-representation calculations, not a search for original exceptional elliptic curves. The extra prime is in an allowed pole congruence class, but the calculation supplies no original curve, no pole order, and no simultaneous vanishing of the two lines. General coprimality of the two different Cartan-character lines remains unproved.
