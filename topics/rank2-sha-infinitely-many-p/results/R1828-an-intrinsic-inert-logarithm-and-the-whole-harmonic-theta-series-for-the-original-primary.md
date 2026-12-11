# R1828 — An intrinsic inert logarithm and the whole harmonic theta series for the original primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md)。以下保留全部证明正文。

# An intrinsic inert logarithm and the whole harmonic theta series for the original primary

Take $E:y^2=x^3+225$, $N=24300$ and the fixed marked map $\phi:X_0(N)\to E$. Take $p\equiv2\bmod3$ sufficiently large. Fix **one** rational prime $q$ with
$$
                   q\nmid pN,\qquad q\equiv-1\bmod p,\qquad
                   q\equiv2\bmod3 .
$$
In particular $a_q(E)=0$ exactly. The field of discriminant $-pB$ will vary below. Use $k=\mathbf F_{p^2}$ and the lattice and harmonic weight $\Lambda_x,Q,P_x$ of [the even horizontal logarithm](../notes/2026-12-10-the-even-horizontal-logarithm-as-a-harmonic-ternary-theta-weight-and-its-full-affine-line-of-values.md), at each geometric supersingular marked vertex $x$. Thus $Q=\operatorname{Nrd}/p$ on the trace-zero lattice with its radical condition at $p$. The even logarithm $\varepsilon$ on a preceding CM point means the even part of the formal logarithm of its image, after removing the prime-to-$p$ torsion lift of the reduction, divided by $p$ and reduced.

We construct a weight-$7/2$ congruence theta series with coefficients in $k$. For each nonzero index $B$ prime to $p$ which enters this series, its coefficient is the **entire sum** of the actual $q$-logarithm tests at the orders of discriminants dividing $-pB$ by squares. There is no class number condition. The main implication is
$$
  \boxed{\qquad
     \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3
         \quad\Longrightarrow\quad
         \Theta_{p,q,\rho}=0
          \quad\text{for every marking residue }\rho .
       \qquad}                                                       \tag{1}
$$
Thus one nonzero coefficient proves $\Sha(E/\mathbf Q)[p^\infty]=0$. This uses a fixed prime $q$ throughout a series, with **all** indices and all imprimitive vectors accounted for.

## 1. An inert conductor functional without a class number restriction

Let $F$ have fundamental discriminant $-pb$, $p\nmid b$, with $2,3,5$ split and $q$ inert. For any preceding order of conductor $c$ prime to $pNq$, write $\Gamma_c=\operatorname{Pic}(\mathcal O_c)$ and
$$
           I_q=\ker(\Gamma_{cq}\longrightarrow\Gamma_c)
                 =(\mathcal O_F/q)^\times/\mathbf F_q^\times .
$$
Fix a nonzero additive functional $\lambda:I_q\to\mathbf F_p$. For compatible CM points $Y[cq]$ on $E$, form the point class
$$
           D_q(c)=\sum_{h\in\Gamma_c}\sum_{\sigma\in I_q}
                 \lambda(\sigma)\,\sigma\widetilde h Y[cq]
                                      \quad\bmod p .                 \tag{2}
$$
The lifts $\widetilde h$ are arbitrary separately for every $h$. Indeed $N_{I_q}Y[cq]=a_qY[c]=0$ up to fixed cusp torsion. We may clear such torsion throughout. This works even if $\lambda$ does not extend to $\Gamma_{cq}$.

Under the Selmer hypothesis of (1) one has $D_q(c)=0$. If $\lambda$ extends this follows at once from [the two vanishing moments](../notes/2026-12-11-two-vanishing-moments-for-every-ring-class-character-of-order-p-without-tame-acyclicity.md). In general take the compensating split prime $s$ from Section 4 of that proof, so $\lambda$ extends to an additive character on $\Gamma_{qs}$, with $a_s-2\ne0\bmod p$. Pull this character back to $\Gamma_{cqs}$. Its first moment vanishes. In that moment group by the $q$-kernel first. The constant part of the weight on each such fiber disappears by $a_q=0$. Thus we obtain the relative expression (2) over the extra level. To remove $s$, choose the lifts over $c$ and first transport each over $s$ by the full conductor kernel at $s$. This is permitted by the separate local kernels. The relative expression is then (2) applied to $(a_s-\Phi_s-\Phi_s^{-1})Y[cq]$ with the two split Artin elements at $s$. Translating the input in (2) leaves the result unchanged, by reindexing the old classes and using independence of their lifts. We get $(a_s-2)D_q(c)=0$ after extension of the point field. Restriction on point classes is injective here by the absence of residual elliptic torsion over abelian extensions of $F$, as in the two-moment proof. This proves the assertion.

At $p$ the fields of these preceding conductors are unramified over $F$. The even logarithm factors through local points modulo $p$ after its indicated division, since the even part of every logarithm is already divisible by $p$ over the unramified base. Applying it to (2) gives zero under (1). In particular the same argument covers preceding discriminants with arbitrary old square factors away from $pNq$.

## 2. A local rule depending only on the vector modulo q

Choose once an additive logarithm
$$
                           l:\mathbf F_{q^2}^\times/\mathbf F_q^\times
                                        \longrightarrow\mathbf F_p
$$
onto $\mathbf F_p$, and a square root $\beta_D\in\mathbf F_{q^2}$ for each nonsquare $D\in\mathbf F_q^\times$. For each line $L$ on the $q$-torsion of the marked elliptic curve at $x$ let $g_L$ be the degree-$q$ quotient and $y_L$ its marked target. Choose a basis of the $q$-torsion for matrix notation. If $v\in\Lambda_x$ has $D=-pQ(v)$ nonsquare modulo $q$, its matrix $A=v\bmod q$ has trace zero and $A^2=D$. The group
$$
                  T_A=\mathbf F_q[A]^\times/\mathbf F_q^\times
$$
acts simply transitively on the $q+1$ lines. Define $w_A$ up to an additive constant by
$$
             w_A\big((a+bA)L\big)-w_A(L)=l(a+b\beta_D).
                                                                         \tag{3}
$$
No eigenvector or choice of logarithmic origin is required. The local polynomial weight for this class modulo $q$ is
$$
           \mathcal P_x(v)=
             \sum_L w_A(L)\ \overline{P_{y_L}}(g_L v g_L^{-1}).       \tag{4}
$$
The arguments of the polynomials in (4) are taken at $p$, where each $g_L$ is an isomorphism of the local lattices. On a fixed residue class at $q$ the polynomial has a harmonic lift at $p$ since conjugation is a rational isometry for $Q$. We take (4) zero for split and singular $A$.

For use also with other line weights, the identity
$$
                    \sum_L\overline{P_{y_L}}(g_L v g_L^{-1})=0        \tag{5}
$$
holds for every local vector. If $Q(v)=0\bmod p$ then $C=D'=0$ in the matrix coordinates $A',C,D'$ of (3) in the harmonic calculation, since the nonsingular binary part of the reduced form is an anisotropic norm. Each weight is then zero. For a unit direction choose a global representative of this same class modulo $p\Lambda_x$ by the Chinese remainder theorem, imposing split discriminant prime to $2,3,5$ and nonsquare at $q$. Locally at $2,3,5$ one may impose the trace-zero diagonal matrix with entries $1,-1$ to sufficient precision, and at $q$ take any nonsplit trace-zero matrix. The lifting argument in Section 3 below gives an actual CM point for this vector. The sum over all its $q$-neighbors of the corresponding $\varepsilon$ is zero by $a_q=0$. Each term in (5) is the same multiple $Q(v)$ of that even logarithm, as verified below. Since (5) depends only on the direction modulo $p$, this proves the identity. Thus (4) is independent of the additive constant, as well as of the chosen $q$-basis.

## 3. All oriented vectors and their multiplicities

Choose a residue $B_0\bmod 4N$ such that $-pB_0$ is a square unit at $2,3,5$ in the local discriminant sense, namely $1\bmod8$ and a nonzero square modulo $3,5$. Choose $\rho\bmod N$ satisfying
$$
                  \rho^2-\rho+(1+pB_0)/4=0\bmod N .
$$
Retain vectors with $B=Q(v)\equiv B_0\bmod 4N$ and with $\gamma=(1+v)/2$ acting by $\rho$ on the cyclic marking. Here $\gamma$ is integral in $\mathcal R_x$ by the lattice definition and the odd discriminant condition. These are fixed congruence tests at the level primes. We include the choice of $B_0$ in the symbol $\rho$.

Suppose first that $p\nmid B$ and that $-pB$ is nonsquare modulo $q$. Write
$$
                     -pB=-pb\,m^2
$$
with $-pb$ fundamental. Thus $(m,pNq)=1$. Choosing the CM type once, the pairs $(x,v)$ satisfying these conditions with exact norm $Q(v)=B$ are in bijection with the disjoint union of the marked CM orbits at conductors $c\mid m$ with this orientation. At order $c$ the specified element is $m\sqrt{-pb}$. The cyclic marking at $N$ is determined by $\rho$, since at the level primes the order generated by $\gamma$ is maximal and split and the chosen root determines its cyclic factor. This avoids summing the two opposite orientations inadvertently.

Here is a lifting and uniqueness proof of the bijection. The endomorphism $\gamma$ has degree prime to $p$. Its action on the residual deformation disk has difference from the identity of exact order two. Indeed the matrix of $v$ in the crystalline coordinates of the harmonic calculation has reduction $\left(\begin{smallmatrix}0&D'\\0&0\end{smallmatrix}\right)$ with $D'$ a unit since $Q(v)$ is a unit. In a horizontal Hodge parameter, inverse projective action of $1+v$ therefore has linear coefficient one and nonzero quadratic coefficient. The scalar $1/2$ does not change that action. Deform the prime-to-$p$ kernel of $\gamma$ and lift the target marking from the special fiber, possible by étaleness. A fixed point of the correspondence gives a lift of $\gamma$ preserving the marking. This can be done on the deformation functor with identified special fiber. The marked automorphisms at the present level are just scalars $\{\pm1\}$, and fixing the reduction of the endomorphism fixes its sign.

By Weierstrass preparation the fixed equation has degree two over the completed unramified base. At any characteristic-zero root the lifted $v$ acts on the Hodge line by a square root of $-pB$. This generates a ramified quadratic field, so the two roots are distinct and conjugate with the two different types. Exactly one has the chosen type. The lifted curve has CM by an order containing $\mathbf Z[\gamma]$, hence by the order of conductor some $c\mid m$. The marking is stable under that order since the two orders agree at $N$. Conversely reducing each such CM point and its indicated element gives precisely this fixed lift on choosing the type. Compatibility of reduction with the prime-to-$p$ kernel gives the inverse construction. In particular a vector that is imprimitive away from $p$ is counted at the correct larger order. There are no extra automorphism factors at this level.

For a $q$-quotient the resulting conductor is $cq$, since $q$ is inert. Its discriminant generator is $cq\sqrt{-pb}$ transported to that quotient. The argument in (4) is $m/(cq)$ times this generator. By homogeneity and formula (5) of the harmonic calculation,
$$
                    \overline{P_{y_L}}(g_L v g_L^{-1})
                              =B\,\varepsilon(Y_L).                 \tag{6}
$$
This proves the scaling used in (5). The isogenies act on the new markings as usual. For all old classes within an order, (3) gives the same functional on the conductor kernel, up to the common reciprocity convention. Indeed the identifications by the chosen root send the same CM element to $\beta_D$ throughout the orbit, and ideal isogenies intertwine it. Origins can differ by (5).

## 4. The theta series and every coefficient

Define, with the congruence tests just given,
$$
          \Theta_{p,q,\rho}(\tau)
                  =\sum_{x\in\mathcal X}
                     \sum_{\substack{v\in\Lambda_x\\
                             Q(v)\equiv B_0\bmod 4N,\ \gamma|_{C_N}=\rho}}
                       \mathcal P_x(v)\,\mathbf e\big(Q(v)\tau\big),
                  \qquad \mathbf e(t)=\exp(2\pi i t).
$$
We use this notation for the reduced Fourier series. More explicitly, subdivide by cosets modulo $4Nq\Lambda_x$, so all residue tests and the line weights are fixed. On each coset the polynomial weight is the reduction of an integral harmonic quadratic at $p$ by (4). Algebraic lifts can be taken by approximation in the rational harmonic subspace as in the harmonic calculation. Poisson summation on the sublattice, with these cosets, gives the usual weight-$7/2$ vector-valued harmonic theta components. The sum here is a fixed linear combination of those components reduced at $p$. No selection of a growing family of levels with the index $B$ is involved.

The zero index is absent. Indices with $p\mid B$ vanish term by term as in (5). The split and singular classes at $q$ are excluded by definition. For every other retained $B$, Sections 2 and 3 give
$$
       [\mathbf e(B\tau)]\Theta_{p,q,\rho}
                  =B\sum_{c\mid m}\varepsilon\big(D_q(c)\big),       \tag{7}
$$
where at each $c$ use the logarithm specified by (3), with the same choice of left or inverse class action as in (2). The notation on the right denotes the linear even logarithm applied to the weighted point class. This equality includes every Hilbert and old ring class and every downward line. Section 1 proves (1).

Conversely, for any fixed $p,q$ vanishing of all the indicated series forces the even logarithm totals (2) to vanish for each individual preceding order in this discriminant family. Induct on $m$ in (7), varying $B_0,\rho$ as needed. Each lower order already occurs with the corresponding marking and a nonzero conductor functional at its own index. All nonzero additive functionals on the cyclic kernel are multiples by a unit of $\mathbf F_p$, so changes of root and generator do not affect this argument. This equivalence is with the indicated weighted logarithm tests. It does not prove their nonvanishing at infinitely many study primes.