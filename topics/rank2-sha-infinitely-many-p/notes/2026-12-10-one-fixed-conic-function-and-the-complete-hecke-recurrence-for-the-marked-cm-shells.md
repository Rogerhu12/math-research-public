# One fixed conic function and the complete Hecke recurrence for the marked CM shells

Use the maximal order $\mathcal R=\mathcal O_K+j\mathcal O_K$ and the conic $X$ of [the optimal embedding formula](2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md), with the same old integer weights $w_c$. We exhibit a single rational function on a fixed finite union of curves. For every good inert $p$ its genuine Hecke correspondences produce the full primitive products of that formula. The signed limiting logarithm can be read at a single point, independent of the chosen argument in the central residue domain. The finite old state is retained by the correspondences.

## The function and its correspondences

Write $G=(\mathcal R/180\mathcal R)^\times$ and $H=\mathcal R^\times$. The norm on $\mathcal R$ is $N\alpha+N\beta$, so $H$ consists of the twelve diagonal and antidiagonal unit quaternions. Regard $w_c$ on $G$ with its stipulated zero extension. One has $w_c(su)=\epsilon(u)w_c(s)$ for $u\in H$, with $\epsilon=1$ on diagonal matrices and $-1$ on antidiagonal matrices. Indeed right diagonal multiplication rotates both quaternion coordinates by units, while right multiplication by $j$ replaces the pair by $(-\bar\beta,\bar\alpha)$. Interchanging coordinates preserves the weight, since left multiplication by the unit $j$ fixes evaluation at the origin and its old marking; simultaneous conjugation negates the weight. These statements include the support conditions, as all the transformations are by integral units. The identities are also contained in the [original divisor calculation](2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md).

Form the fixed variety $\mathcal X=(X\times G)/H$, where $(z,s)\cdot u=(u^{-1}z,su)$. The right action on $G$ is free, with distinct images of the twelve units. Over $K$ use the conic coordinate $z$ and put
$$
                  f_c(z,s)=z^{-6 w_c(s)}.                          \tag{1}
$$
This is a rational map to the norm-one torus defined over $\mathbf Q$. Diagonal units rotate $z$ by squares of sixth roots, and antidiagonal units invert it as well, so (1) is invariant on the orbits in $\mathcal X$. Conic descent $z\mapsto-1/\bar z$ sends its value to the inverse conjugate, as required. At fixed $c$, (1) is completely independent of the study prime.

Use additive notation for the abelian group of nonzero rational functions with multiplication as group law, so that an integer acting as an endomorphism means the corresponding power. At a good inert $p$ let $\mathcal Q_k$ be the integral quaternions of norm $p^k$ not divisible by $p$, set $\mathcal S_0=1$ (identity operator), and for $k\ge1$ use the rational correspondence
$$
       (\mathcal S_k f)(z,s)=
            \prod_{Q\in\mathcal Q_k/H}f(Q^{-1}z,sQ),\qquad
                  T_p=\mathcal S_1,\qquad ([p]f)(z,s)=f(z,ps).      \tag{2}
$$
Here and in products of correspondences the right unit quotient uses one representative of each orbit, and matrices in the state are reduced modulo $180$. Replacing $Q$ by $Qu$ changes neither term on $\mathcal X$; changing the input by $u$ reindexes the complete norm shell. All transformations are algebraic on the fixed variety. The central operator $[p]$ is invertible and commutes with each $\mathcal S_k$.

The order is right norm-Euclidean: rounding each $K$-coordinate in $\mathbf C$ to an Eisenstein integer gives norm error at most $2/3<1$. Right ideals are therefore principal. At $p$ the maximal order is $M_2(\mathbf Z_p)$. The cosets $QH$ correspond to right ideals $Q\mathcal R$; the local lattice has elementary divisors $(1,p^k)$ exactly in the primitive case. Away from $p$ these ideals give the full order locally. Containment gives paths on the $(p+1)$-regular tree of homothety classes of local lattices. Factoring a product of two integral generators amounts to specifying its intermediate lattice: at each step the $p+1$ index-$p$ sublattices are exactly the norm-$p$ correspondence. Every cyclic endpoint at distance $k+1$ has one geodesic path from the origin. To backtrack from distance $k$ to an endpoint at distance $k-1>0$ there are $p$ possibilities for the preceding edge; for return to the origin there are $p+1$. As actual lattices (and actual generators in the state), one backtrack contributes the central factor $p$. This proves the endomorphism identities
$$
   T_p\mathcal S_1=\mathcal S_2+(p+1)[p],\qquad
   T_p\mathcal S_k=\mathcal S_{k+1}+p[p]\mathcal S_{k-1}\quad(k\ge2).
                                                                    \tag{3}
$$
They can also be checked by multiplying the two generators monotonically down a chain of right ideals. The representatives differing at a vertex by a unit are identified by the action defining $\mathcal X$.

In an indeterminate $t$ the complete normalized even-depth identity is
$$
 \sum_{h\ge0}[p]^{-h}\mathcal S_{2h} t^h
       =\frac{(1-t)(1+pt)}
               {(1+pt)^2-[p]^{-1}T_p^2 t}.                          \tag{4}
$$
Indeed the full series $\sum_{k\ge0}\mathcal S_k x^k$ is $(1-[p]x^2)/(1-T_p x+p[p]x^2)$ by (3). Taking its even part and substituting $t=[p]x^2$ gives (4). All inverse power series have unit constant term. In particular only one two-step operator at $p$ acts on the same fixed function $f_1$, at every depth.

## The exact product and the full central residue domain

For a torus-valued rational function $g(z,s)$ defined at the two marked arguments, put $e(g)=g(0,1)g(\infty,1)$. At positive depth the terms of $e([p]^{-h}\mathcal S_{2h}f_1)$ are regular and nonzero since every primitive quaternion has both coordinates $p$-units. Because $w_1(p^{-h}Q)=w_{p^h}(Q)$, the fixed input in (4) yields exactly
$$
        \frac{u_{p^{2h},p^h}}{u_{p^{2h-2},p^{h-1}}}
                =e([p]^{-h}\mathcal S_{2h}f_1)^2,\qquad h\ge1.     \tag{5}
$$
For each representative $Q$ its two arguments in (2) are $P_Q=\bar\beta/\alpha$ and $P'_Q=-\bar\alpha/\beta$. Thus the right side contributes $(\alpha\beta/\overline{\alpha\beta})^{12w_{p^h}(Q)}$. On the left, the full orbit of twelve right units contributes that same quantity: the six rotations affect the ratio only by $e^4$ for $e\in\mu_6$, whose product over all six is one. The antidiagonal coset inverts the ratio, up to the same rotations, and negates its weight. The quotient deletes exactly the quaternions divisible by $p$. This verifies both the exponent and the old normalization in (5).

Here is a precise single-point reading. Use the unramified quadratic $K_p$ and the central residue domain consisting of $z\in\mathbf P^1(K_p)$ whose reduction is not on the norm-minus-one circle $N\bar z=-1$ in the residue field; in this description $\bar z$ denotes reduction only. The domain includes $0,\infty,1,-1$ for $p>2$. If $Q\in\mathcal Q_k$, then
$$
             Q^{-1}z=\frac{\bar\alpha z+\bar\beta}{\alpha-\beta z}.
$$
The zero and pole of this expression reduce to points of the norm-minus-one circle, by $N\alpha+N\beta=0\bmod p$. For any two centrally reducing arguments $z,z'$ choose primitive homogeneous coordinates. The two numerators and denominators in the homogeneous formula are units. The difference of the cross-products is $\det Q$ times the determinant of the two argument vectors. It follows that
$$
          (Q^{-1}z)/(Q^{-1}z')\equiv1\pmod {p^k}.                  \tag{6}
$$
This includes pairs with $\infty$. The same estimate holds in an unramified extension for arguments avoiding the reductions of the zeros and poles; these reductions are still in the original circle. Taking the product, multiplying by the integral exponents in (1), and applying the normalized unit logarithm gives for any such $z$
$$
 \log_p\frac{u_{p^{2h},p^h}}{u_{p^{2h-2},p^{h-1}}}
       \equiv 4\log_p\big(([p]^{-h}\mathcal S_{2h}f_1)(z,1)\big)
                                              \pmod {p^{2h}} .     \tag{7}
$$
At $z=1$ every value on the right is the value of a rational function over $K$ at a fixed algebraic argument. On inserting (7) into the original first-moment formula the error tends to zero after division by $p^{h-1}\log_p(g_p)$, of valuation $h$. The same limit results everywhere in this central domain. The statement concerns the argument $z$ on the conic. The finite state $s$, including the factor $p^{-h}$ in (4)–(7), is still present in every summand.

The conic and correspondences here are over a fixed number field (and the marked torus map descends to $\mathbf Q$). By contrast a Drinfeld quotient for the group from $\mathcal R[1/p]$ would have discriminant depending on $p$. Formula (4) makes the old state explicit before any such quotient. A nonvanishing theorem across study primes for the signed logarithmic return in (7) is still needed.
