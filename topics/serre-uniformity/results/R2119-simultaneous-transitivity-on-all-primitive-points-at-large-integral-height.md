# Full simultaneous transitivity on primitive torsion points at large integral height

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM with integral $J=j(E)$ and sufficiently large $H=h(J)$. For every $n\ge1$ the Galois action on points of exact order $n$ is transitive, **before** quotienting by signs. Consequently every such point $P$ has
$$
              [\mathbf Q(P):\mathbf Q]=n^2\prod_{\ell\mid n}(1-\ell^{-2}).
$$
For $n>2$ the degree of $x(P)$ is half this number. These assertions include integral sources with a sufficiently large actual exceptional prime. They concern single primitive vectors on a simultaneous composite level, without asserting transitivity on bases.

Use [the theorem on simultaneous transitivity on all cyclic degrees](R2119-simultaneous-transitivity-on-all-cyclic-isogeny-degrees-at-large-integral-height.md), including the uniformity in the degree. We first prove that if every line set is transitive and $n$ is the least degree with more than one orbit of primitive vectors modulo sign, then
$$
                                H\ll\sqrt n.                        \tag{1}
$$

## 1. A unit-weight Fourier vector

In the analytic marking put $V=(\mathbf Z/n)^2$, $V^*$ its set of primitive vectors and $G$ the Galois image enlarged by $-I$. The scalar group $(\mathbf Z/n)^\times$ acts transitively on the set of $G$-orbits of $V^*$ by transitivity on lines. Its quotient by the stabilizer of one orbit is therefore a nontrivial abelian group acting regularly on those orbits. Choose a nontrivial character of this quotient, regarded as an even character $\chi$ modulo $n$. There is a $G$-invariant complex-valued function $f$ on $V$, supported on $V^*$, with
$$
         |f(v)|=1\ (v\in V^*),\qquad f(tv)=\chi(t)f(v)
                                 \quad(t\in(\mathbf Z/n)^\times).
$$
Indeed give one orbit value one and extend by scalars. In particular $\sum_v f(v)=0$.

Use the unnormalized finite transform $\widehat f(w)=\sum_v f(v)e^{2\pi i w^tv/n}$. At an imprimitive frequency $w$ it vanishes. Such a frequency factors through a proper divisor level, and the sum of $f$ over each fibre of primitive vectors at that level is zero. The fibre sums are constant by minimality, and their total is zero. At primitive frequencies the absolute value is constant, since $\widehat f$ is invariant under the contragredient action of $G$ and its modulus is invariant by scalars. The projective contragredient action is conjugate to the original one by the alternating form; thus it too is transitive on lines. Parseval gives
$$
                     |\widehat f(w)|=n\qquad(w\in V^*).
$$
Now extend $\chi$ by zero on nonunits. For $v=(x,y)$ the absolutely convergent Bernoulli series gives
$$
        \sum_v f(v) B_2(x/n)=\frac{\widehat f((1,0))}{\pi^2}
                                 L(2,\bar\chi).                     \tag{2}
$$
Indeed the nonunit Fourier indices vanish, the two signs agree, and at unit indices $k$ the transform scales by $\bar\chi(k)$. No primitivity of the Dirichlet character is required. Its Euler product gives absolute value at least $\zeta(4)/\zeta(2)$ at two, and (2) has size $\gg n$.

## 2. The archimedean estimate

Let $Y=-\log|q|$ for the Tate parameter in a standard fundamental domain, so $H=Y+O(1)$. Use the same rational Siegel products and integrality as in §2 of the cyclic-degree theorem. Here the labels are the points of the chosen analytic basis. In particular on vectors one uses the action on points themselves. To see the convention, writing labels as rows, precomposition by a determinant-one modular substitution sends the row to its product on the right by that matrix. The determinant action $\zeta_n\mapsto\zeta_n^u$ on Fourier coefficients sends $(x,y)$ to $(x,uy)$ by the product expansion after taking the $12n$th power. These are precisely the two changes of the labelled basis, generating the full action. Equivalently on the moduli of ordered bases the functions attached to the first point are fixed by the change of the second point alone, with arbitrary unit determinant. The sum of $\log|g_{(x/n,y/n)}|$ over each $G$-orbit in $V^*$ is nonnegative, since raising its product to $12n$ gives a nonzero rational integer. Their total is $\log\Phi_n(1)\le\log n$. Hence
$$
                  \left|\sum_v f(v)\log|g_{(x/n,y/n)}|\right|
                          \le\log n,
$$
where all Siegel sums run only over $V^*$. The zero-exponent terms on the vertical line have total absolute logarithm at most $\sum_{j=1}^{n-1}|\log|1-\zeta_n^j||\ll n$. Each positive exponent $k/n$ occurs at most $2n$ times, and the total absolute logarithm of the remaining factors is $O(n^2/Y)$ by the geometric series estimate. Combining with (2) yields
$$
                             nY\ll n+n^2/Y,
$$
proving (1).

## 3. The linear form of the prime-factor argument

We detail the changes to §§3–6 of the cyclic-degree theorem, since scalars now act nontrivially. In each application of transitivity on a proper divisor, vectors can be matched up to one common sign, after which the independent fibre operations preserve all the other components of that vector.

* As there, a full-image prime $\ell>37$ would have an independent $\mathrm{SL}_2(\mathbf Z/\ell^a)$ even in the joint **linear** image. This acts transitively on primitive vectors, by completing a given primitive column to a matrix of determinant one. Such a factor is impossible by minimality.
* At a remaining large prime $\ell$ the valuation calculation there gives an orbit of each order-$\ell^a$ point under good-model inertia of size divisible by $\ell^{2a-2}$. Its reduction to level $\ell$ has orbit size prime to $\ell$, and there are exactly $\ell^{2a-2}$ lifts of a fixed nonzero vector. Thus the subgroup fixing that vector is transitive on its lifts, with the other prime-power vectors fixed. Again $a=1$.
* For the large squarefree part $P$, the actual linear action contains the independent subgroup $(\mathbf F_{\ell^2}^\times)^{12}$ at each $\ell\mid P$, by taking twelfth powers of inertia as before. For a linear outer element $z\mapsto u\bar z$ the twelfth power is $(u\bar u)^6=u^{6(\ell+1)}$, a twelfth power in $\mathbf F_{\ell^2}^\times$. Thus the twelfth power of every element of the actual small-prime projection can again be realized independently of all large factors, now on vectors.
* At every small prime $r\le37$ the same fixed-prime and Chinese remainder argument therefore gives upper and lower elementary matrices supported just at $r$, with parameters in $r^b\mathbf Z/r^a$ for a bounded $b=b(r)\ge1$. They contain every diagonal $\operatorname{diag}(u,u^{-1})$ with $u\equiv1\bmod r^{2b}$. Indeed write $u=1+xy$ with $x,y\in r^b\mathbf Z/r^a$ and multiply the elementary matrices in positions $12,21,12,21$ with entries $x,y,-x/u,-yu$. For $a>2b$ they act transitively on the lifts of any primitive vector modulo $r^{2b}$. If the first coordinate is a unit, first adjust it by the diagonal and then the second coordinate by a lower elementary matrix. The other chart uses an upper elementary matrix. The small part of the least bad degree is therefore absolutely bounded.

The R1838 period estimate as in the cyclic-degree theorem gives $n\ll_\epsilon(1+H)^{1+\epsilon}$. This contradicts (1) for large $H$.

## 4. Removing the common sign

Complex conjugation on the integral period lattice is an involution with determinant $-1$. Its negative eigenspace contains a primitive integral vector, by clearing denominators and dividing by the gcd. Dividing this lattice vector by $n$ gives an exact-order-$n$ point sent to its negative by the actual complex conjugation. Its orbit under the original Galois image is therefore already stable under negation. Since transitivity after adjoining $-I$ has just been proved, this is the entire set of primitive vectors. The degree assertions follow by orbit-stabilizer and the fibres of the $x$-coordinate map.
