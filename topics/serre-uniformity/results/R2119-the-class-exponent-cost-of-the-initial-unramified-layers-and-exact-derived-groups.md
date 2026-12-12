# The class exponent cost of the initial unramified layers and exact derived groups

**Theorem (proved).** Keep all the hypotheses and notation of [the finite layer calculation](R2119-exact-unramified-projective-quotients-at-every-finite-anticyclotomic-layer.md). Put $k=\min(2a,t)-1$. The class group of the **original quadratic field** $K$ has a cyclic quotient of order
$$
                    p^{s_K+k-h}.
$$
If $s_K>0$ then $h=0$. The minus part of the ray class group modulo the product of all primes over the poles has a cyclic quotient of order $p^{s_K+2a-1-h}$. For integral $j$ both statements coincide. In that case $s_K>0$ costs at least one extra power of $p$ in the class exponent beyond the degree of the initial unramified layers, even for $a=1$.

In the notation $d=d_m,r=r_m,s=s_m$, the everywhere-unramified $p$-split quotient $G$ of that calculation has abelianization
$$
     (\mathbf Z/p^{\min(d,r-a)})^2
            \oplus \mathbf Z/p^{\min(2a,s)-d}.
$$
Consequently this is a quotient of the class group of $A_m$ modulo all primes above $p$ at each finite layer. Its two factors of equal length carry the plane action of the rotations. Set $x_0=a,y_0=d$, and
$$
             x_{i+1}=x_i+y_i,\qquad y_{i+1}=2x_i .
$$
Then the logarithm to base $p$ of the order of the $i$-th closed derived group, starting at $G$, is
$$
                2(r-x_i)_++(s-y_i)_+ .
$$
The group formulas also apply over the infinite base, interpreting an unbounded surviving coordinate as infinite.

## Proof of the exponent bound

Let $X$ be the minus quotient for conjugation on the Galois group of the maximal abelian pro-$p$ extension of $K$ unramified outside $p$. Global class field theory gives
$$
             0\longrightarrow I\simeq\mathbf Z_p
                   \longrightarrow X\longrightarrow {\rm Cl}(K)_p
                   \longrightarrow0 .
$$
Indeed $K_p$ is unramified quadratic, the global units have order prime to $p$, the local principal units have a rank-one minus part, and conjugation inverts all ideal classes. Complex conjugation has order invertible at $p$ so taking this summand is exact. The free quotient of $X$ gives $K^-_\infty$. Write $X=\mathbf Z_p x\oplus T$ with $T$ finite. A generator of $I$ has the form
$$
                     i=p^{s_K}x+\tau,\qquad \tau\in T
$$
after normalizing $x$.

The field $B$ is anticyclotomic of degree $p^{2a-1}$ and totally ramified at $p$. Its largest subextension unramified away from $p$ has degree **exactly** $p^k$. Indeed at potentially good primes the finite inertia away from $p$ has order prime to $p$. At each pole the axial projection of the nilpotent leading digit is nonzero, and the abelianization over $K$ records that axis modulo $p^{2a}$. Thus the image of inertia has order $p^{(2a-t_q)_+}$, and these groups are nested in the cyclic quotient. Call the subextension $B_0$. The intersection with the anticyclotomic tower is unchanged on replacing $B$ by $B_0$, so in particular $h\le k$.

Normalize the map $D:X\to\mathbf Z/p^k$ cutting out $B_0$ by $D(i)=1$, possible by total ramification. This convention is harmless for $k=0$. The quotient by $D(T)$ corresponds to $B_0\cap K^-_\infty$, so $D(T)$ has order $p^{k-h}$. If $s_K=0$ then $X/I\simeq T$, proving the assertion. If $s_K>0$, the degree $p$ layer of $K^-_\infty$ is unramified, proving $h=0$. For $k=0$ the free projection modulo $p^{s_K}$ suffices. For $k>0$, $D(\tau)=1-p^{s_K}D(x)$ is a unit. Send
$$
        x\mapsto \widetilde{D(\tau)},\qquad
        t'\in T\mapsto -p^{s_K}D(t')\pmod {p^{s_K+k}},
$$
where the tilde denotes any lift. This is a surjection killing $i$. The power $p^{s_K}$ in the torsion map makes it well-defined.

For the ray assertion use instead the minus group allowing ramification also at the poles. The kernel of the projection back to $X$ is finite by local class field theory at the additional primes. The free quotient and the index of the image of $I$ there are unchanged. Modulo $I$ one obtains the minus $p$-part of the stated ray class group since all extra ramification is tame, and now one can use $B$ itself throughout. This proves the first part.

## Proof of the group statements

For $1\le y\le2x$, the closed commutator subgroup of $U(x,y)$ is
$$
                         U(x+y,2x).
$$
The depth inclusions follow from the products of the two matrix spaces in the preceding calculation. More explicitly modulo the stated thresholds the scalar-normalized off-axis and axial components add separately. For the axial coordinate one uses the torus logarithm of the multiplication component up to scalars, as products of two off-axis errors vanish modulo $p^{2x}$. For the off-axis coordinate the error from the axial factor has depth $x+y$ and the cubic error has depth $3x\ge x+y$. This gives a surjective additive map with that kernel. In the opposite direction commutators of two plane elements give the first axial digit at depth $2x$, and commutators of axial and plane elements give both plane digits at depth $x+y$. In each such commutator the higher terms in ordinary depth do not affect the indicated leading digit. Taking powers and successive approximations gives the whole kernel. These arguments require no assumption of powerfulness at $y=2x$.

The derived groups in a quotient are the images of the derived groups upstairs by compactness. The pair of depths remains admissible under the recurrence since $2x\le2(x+y)$. Intersection with $U(r,s)$ takes coordinatewise maxima in the logarithm, giving the order formula. The additive description for the first commutator quotient gives the asserted abelianization after imposing the two further thresholds $r,s$. Ordinary class field theory at each finite base supplies the stated quotient with splitting conditions. No assertion about the size of the full unramified tower follows just from these internal quotient calculations.
