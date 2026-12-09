# A denominator bound for the rational Artin value of the fixed division point

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $R=(-6,3)$, an inert prime $p$, and $q=p^2$. Write $Y_n=K(p^{-n}R)$ for the field of a chosen division point, and $V_j=K(E[p^j])$. The algebraic Hecke character is $\psi$ for the fixed elliptic differential. Let $A_n(1),A_n(2)\in\mathbf Q_{>0}$ be the primitive values in [the affine Artin formula](2026-12-09-the-affine-artin-quotient-of-the-fixed-division-point-and-its-two-rational-critical-values.md). At the right endpoint we use $\bar\psi^2$; at the left we may conjugate and use $\psi^2$, since the virtual value is real. With $d_F=v_{(p)}(\operatorname{disc}_{F/K})$ put
$$
       D_j=(q-1)q^{j-1},\quad
       m=\max(0,n-e_p(R)),\quad c_m=(q^m-1)/(q-1).
$$
There is a constant $C>1$, depending only on the fixed curve and the $648$ old points, such that for all sufficiently large inert $p$ and all $n\ge1$,
$$
\begin{split}
 v_p A_n(2)&\ge-\tfrac32d_{Y_n}-2n-
                              (q^n-1)\frac{\log C}{\log p},\\
 v_p A_n(1)&\ge-\tfrac32d_{Y_n}+2c_m-2n-
                              (q^n-1)\frac{\log C}{\log p}.            \tag{1}
\end{split}
$$
Here $d_{Y_n}=2c_m+\sum_{j=1}^n(jD_j-q^{j-1})$. Thus (1) bounds the exponent of the study prime in the reduced denominator of the actual rational critical value. The restriction to sufficiently large $p$ includes removal of the finite support of the fixed nonzero algebraic critical value for $K$ itself.

## A fixed denominator for all entries of the torsion matrices

Use the functions $F_j(P)=\sum_{A\in\mathcal A_j}x(P+A)$ and primitive $T_j$ of [the two resolvent matrices, equations (2)–(4)](2026-12-09-the-two-elliptic-resolvent-matrices-on-the-fixed-division-fiber-and-the-integral-period-of-the-artin-quotient.md). Thus $\mathcal A_j$ consists of $648$ points of exact order $90$, obtained by multiplying the fixed marks by $p^{-j}$ **inside $E[90]$**. Let $N=p^j$ and $G_j=(\mathcal O_K/N)^\times$. For every $v\in G_j$ and $A\in\mathcal A_j$ the point $[v]T_j+A$ has exact order $90N$.

There exists a positive rational integer $c$, independent of $p,j$, such that all the $c\,x([v]T_j+A)$ are algebraic integers. At a prime of good reduction this holds with $c=1$: if the coordinate has negative valuation, the point specializes to the origin, whereas its prime-to-residue-characteristic component is nonzero. The latter assertion holds at every residue characteristic because the order has at least two distinct prime factors. At each of the finitely many primes of bad reduction the fixed elliptic curve is potentially good, since $j(E)=0$. Take a single local extension and a fixed change of Weierstrass coordinates to a good model there. The new $x$-coordinate is integral by the same specialization argument. The old coordinate is a fixed scalar times the new one plus a fixed constant. A rational prime power clears both denominators, uniformly in the points and in all further extensions. The product of the finitely many choices gives $c$.

Write
$$
             B_j=\det\big(F_j([uv^{-1}]T_j)\big)_{u,v\in G_j}.
$$
It is nonzero by the true critical-value identity (3) of the linked proof. Hence $c^{D_j} B_j$ is a nonzero algebraic integer. For a Galois automorphism over $K$, the matrix changes by a row permutation, since the sum defining $F_j$ is $K$-rational and $T_j$ transforms by a unit. Consequently $B_j^2\in K$.

## The complex bound on the full determinant

On the fixed complex torus for $E$ there is a uniform bound
$$
                    |x(z)|\le C_0\big(1+
                             \operatorname{dist}(z,0)^{-2}\big).
$$
Use any fixed flat metric. The primitive points $[v]T_j$ are a subset of the full $N$-grid on this torus. After shifting by an old point $A$, the distance to zero is at least $c_0/N$ with an absolute $c_0>0$: the shifted grid lies inside the $(90N)$-grid and avoids zero. The number of grid points at distance between $k/N$ and $(k+1)/N$ from zero is $O(k+1)$ with a constant independent of $A,N$. This follows by putting disjoint disks of radius $c_1/N$ about the grid points and using the area of the thickened annulus on the torus, or by lifting to finitely many planar fundamental cells. The innermost disk has $O(1)$ points and the same $c_0/N$ lower bound. Therefore
$$
                 \sum_{v\in G_j}|x([v]T_j+A)|^2=O(N^4).
$$
The sum over annuli with $k\ge1$ is bounded by $O(N^4\sum k^{-3})$. The contribution of the bounded part is $O(N^2)$. Cauchy–Schwarz for the fixed $648$ summands gives a single constant $C_1$ such that
$$
       \left(\sum_{v\in G_j}|F_j([v]T_j)|^2\right)^{1/2}\le C_1 N^2.
$$
This estimate applies at every complex embedding: conjugation preserves the complex curve, sends the $N$-grid to itself and the finite set of old marks into $E[90]$ of exact order $90$. Every row of the group matrix is a permutation of this one row. Hadamard's determinant inequality bounds every conjugate of $c^{D_j}B_j$ in absolute value by $(cC_1 N^2)^{D_j}$.

Take the norm from $K$ of $(c^{D_j}B_j)^2$. This is a nonzero rational integer and its archimedean absolute value is at most $(cC_1 N^2)^{4D_j}$. Since $p$ is inert, all embeddings of $B_j^2$ have the same $p$-adic valuation. For $p\nmid c$, the ordinary integer valuation of the norm is exactly $4v_p B_j$. It follows, enlarging a fixed $C>1$ if needed, that
$$
                 v_p B_j\le 2jD_j+D_j\frac{\log C}{\log p}.        \tag{2}
$$
For instance (4) of the linked proof now bounds the length of the actual normal-basis lattice quotient by the right hand side of (2) minus $d_{V_j}/2$. All tame and wild characters have contributed to (2).

## Restoring the Euler factors and the left critical integer

The marked denominator formula says
$$
 \Omega^{-2D_j} L_{V_j}^{(90p)}(\bar\psi^2\circ N_{V_j/K},2)
                            =(90N)^{-2D_j}B_j .
$$
At an old prime $v\mid90$ for which the primitive Euler factor is present, the reciprocal polynomial is $1-\lambda_v/(Nv)^2$ with $\lambda_v$ an algebraic integer and $Nv$ a $p$-unit. Its valuation is nonnegative. Dividing by this polynomial can only lower the valuation. At $p$ there is exactly one prime of $V_j$, with residue norm $q$ and residue degree one over $K$. The factor omitted in the depleted series is $1-p^{-2}$, since $\psi((p))=-p$. Restoring this Euler factor raises the valuation by exactly two. It follows from (2) that
$$
       v_p\big(\Omega^{-2D_j} L_{V_j}(\bar\psi^2\circ N,2)\big)
                       \le D_j\frac{\log C}{\log p}+2.             \tag{3}
$$

Write $Z_F=\tau^{[F:K]} L_F(\psi^2\circ N,1)$ in the period convention of [the unsplit integral norm tensor](2026-12-09-the-unsplit-integral-norm-tensor-for-the-adjoint-critical-values-on-the-inert-division-fields.md), with $\tau=2\pi i/(\Omega\Omega^\vee)$. For the real curve and the two choices of CM type one may choose conjugate period generators; exchanging those generators changes the comparison by a fixed algebraic factor that is a $p$-unit for sufficiently large $p$. Over $V_j$ the finite conductor of the Hecke character is trivial, as verified in the linked proof. Its archimedean gamma factor is $(2(2\pi)^{-s}\Gamma(s))^{D_j}$. Its primitive functional equation relates the normalized value on the left and that in (3) by a root number, the square root of the absolute discriminant of $V_j$, and a $D_j$-th power of a fixed algebraic $p$-unit. Indeed the fixed factor is $\tau\Omega^2/(2\pi)=i\Omega/\Omega^\vee$ up to the fixed change of period. This is algebraic because a polarization of the fixed CM elliptic curve identifies the two period generators up to algebraic factors. The root number has valuation zero: at unramified finite places the epsilon factor after unitary normalization evaluates the unitary CM character on the different. At the unique place over $p$ that character is already trivial on a uniformizer, since $\psi((p))^2/q=1$. At all places over other primes the values of $\psi/\bar\psi$ on these ideals are $p$-units. The infinite-place phases are roots of unity. As $K/\mathbf Q$ is unramified quadratic at $p$, one has $v_p(\sqrt{|\operatorname{disc} V_j|})=d_{V_j}$. Thus
$$
                   v_p Z_{V_j}\le d_{V_j}
                              +D_j\frac{\log C}{\log p}+2.         \tag{4}
$$

The virtual period factors cancel between $Y_n$, $K$, and $V_1,\ldots,V_n$ because $q^n=1+\sum_jD_j$. Our integral bound gives $v_p Z_{Y_n}\ge-d_{Y_n}/2$. The fixed value $Z_K$ is algebraic and nonzero, hence is a unit for all sufficiently large $p$. Subtract (4) from that numerator bound in the actual Artin quotient. Since $d_{Y_n}=\sum_jd_{V_j}+2c_m$, this yields the second inequality of (1). Finally $A_n(1)=p^{2c_m}A_n(2)$ gives the first. Neither direction bounds above the strict Selmer classes on the division field; (1) controls the denominator of the analytic ratio.
