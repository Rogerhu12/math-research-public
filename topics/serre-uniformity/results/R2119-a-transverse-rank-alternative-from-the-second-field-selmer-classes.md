# A transverse rank alternative from the second-field Selmer classes

Use [the bad second-field Selmer calculation](R2119-global-selmer-classes-and-a-weighted-rank-bound-at-the-bad-second-level.md), including its condition on the auxiliary prime. Keep one indicated simple sibling type $W=W_l$ and count per copy of it. Let $G=\operatorname{Gal}(H_2/H_1)=\mathfrak{sl}_2(\mathbf F_p)$, and let $P\subset G$ be the plane complementary to the nonsplit axis. Write $Q$ for the completed free Mordell–Weil quotient by $S_1$ in the chosen type, $D$ for the relative Tate–Shafarevich kernel defined there, and $V_0$ for the kernel of $V\to D$. Its injection to $H^1(G,Q)[p]$ is that of §4 of the Selmer calculation.

**Theorem.** Restriction
$$
                               V_0\longrightarrow H^1(P,Q)[p]
$$
has kernel of multiplicity at most one. Consequently at least one of the two inequalities holds in the chosen type.
$$
 \begin{split}
            \dim_{\mathbf F_p}D &\ge (n/3-2)\operatorname{rank}W,\\
       \dim_{\mathbf Q_p}\left((Q\otimes\mathbf Q_p)/
                         (Q\otimes\mathbf Q_p)^P\right)
                     &\ge \frac{n(p-1)}2\operatorname{rank}W .
 \end{split}                                                               \tag{1}
$$
Here $n=p+1$. The second bound concerns external rational characters nontrivial on the plane.

## 1. Lifting invariants for the plane

Identify the residual two-dimensional space with $\mathbf F_{p^2}$. The plane consists of maps $z\mapsto b z^p$, $b\in\mathbf F_{p^2}$. Choose $A\in P$ with $\operatorname{Norm}(b)$ nonsquare, so $A$ has no rational eigenline. We use $\langle A\rangle$ for the corresponding order-$p$ subgroup. Restriction
$$
                       H^1(P,S_1)\longrightarrow H^1(\langle A\rangle,S_1)
$$
is an isomorphism by the exact argument of §4 of the Selmer calculation. On the first lattice $\mathcal L_1$ every cyclic summand is detected by $A$, and $S_1/\mathcal L_1$ is free trivial. The target has dimension three per sibling copy. Indeed $H^1(\langle A\rangle,\mathcal L_1)$ has dimension $n$ from the $n$ cyclotomic summands. The connecting image from $S_1/\mathcal L_1$ has dimension $p-2$, since the invariant lattice of $S_1$ under $A$ is the saturated root lattice and its sum with $\mathcal L_1$ has index $p^{p-2}$ per copy by [the elementary-divisor theorem](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md).

Reduction modulo $p$ followed by multiplicative projection gives an injection
$$
             H^1(\langle A\rangle,S_1)
                    \longrightarrow \mu\bar S_1/(A-1)\mu\bar S_1 ,          \tag{2}
$$
using values on the generator. In fact the $n$ generators of $H^1(\langle A\rangle,\mathcal L_1)$ can be represented by one marking at every first vertex, since their norm is zero and each marking generates the cyclotomic lattice there. Their multiplicative projections are independent on the first sphere. That sphere is fixed by $A$, and $\dim\mu\bar S_1=2n-3$ by the integral lower-bound calculation of [the good multiplicative theorem](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md), §1. Thus the image after quotienting has dimension at least $n-((2n-3)-n)=3$, proving (2).

Take a class in the claimed kernel. By the coefficient sequence it lifts to $Q^P$. Represent this lift by a Mordell–Weil element $R$. Its reduction differs from an additive combination by an element of $\bar S_1$, so we can subtract an element of $S_1$ to make that reduction additive. The cocycle $(g-1)R$ for $g\in P$ takes values in $S_1$, and its image under (2) on restriction is zero. This uses saturation, so the reduction in $S_1$ is the same as that computed in the ambient lattice. Consequently the cocycle is a coboundary over $P$. Subtracting another element of $S_1$ we obtain a $P$-invariant representative in $B_2+\bar S_1$ of our class modulo $\bar S_1$.

## 2. The plane invariants modulo the first lattice

A $P$-invariant element of $B_2+\bar S_1$ has multiplicative projection on the first sphere. To see this, represent the boundary part of its projection by a function on the second sphere modulo constants, using the elementary-divisor theorem, §§1–2. For each $g\in P$ its difference under $g$ is constant. The constant vanishes for elements fixing a line since they fix the entire set of second children on that initial line. These elements span $P$. The kernels in $P$ of $\ell_y(A)=\det(P_y,AP_y)$ are distinct as $y$ varies modulo antipodes. Explicitly for a line represented by $\alpha_y\in\mathbf F_{p^2}^\times$ the condition is $b\alpha_y^{p-1}\in\mathbf F_p$. Thus the function itself is invariant, hence constant on the children of each initial line by the nonsplit element $A$ above.

Write its projection as $\sum_x u_x\beta_{1,x}$. The coefficients are unique. Use the corrected classes $X'_x$ of [the neighbor calculation](R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module.md), §1, as in §3 of the Selmer calculation. The difference between the invariant element and $\sum u_x X'_x$ is in $B_2$. Fix a line $y$. Choose a nonzero $A_y\in P$ along its kernel just described, so that $A_y$ fixes $y$. On the $y$ subtree the additive correction has zero change under $A_y$. The nonzero common coefficient in the corrected marking formula thus gives
$$
                    \sum_{x\ne y}u_x\,
                           \frac{\ell_x(A_y)}{\det(P_y,P_x)^2}=0 .           \tag{3}
$$

Label the lines by $\eta_x=\alpha_x^{p-1}\in\mu_n$, with $\alpha_x$ the coordinates of $P_x$. The other eigenline $z$ of $A_y$ has $\eta_z=-\eta_y$ since the eigenvalues are opposite. Up to a nonzero scalar depending only on $y$, its determinant quadratic form is $\det(P_y,Z)\det(P_z,Z)$. The determinant of two vectors $v,w$ is a common nonzero multiple of $vw^p-v^p w$. Hence (3) becomes
$$
                  \sum_{x\ne y} u_x
                       \frac{\eta_x+\eta_y}{\eta_x-\eta_y}=0 .
$$
On the Fourier vector $\eta_x^k$, $1\le k<n$, the eigenvalue is
$$
                  \sum_{\substack{z\in\mu_n\\ z\ne1}}z^k\frac{z+1}{z-1}
                                      = n-2k .
$$
Indeed $\sum_{z\ne1}1/(z-1)=-(n-1)/2$ by pairing inverses, and expanding $(z^k-1)/(z-1)$ evaluates the sum. Since $n=p+1$, the only zero in this range is $k=n/2$. The constant vector also has zero eigenvalue. Thus the admissible projections have dimension at most two, spanned by the root sum and the quadratic character. The root marking is $P$-fixed in $\bar S_1$. The additive kernel of the projection on $P$-invariants is $B_1\subset\bar S_1$, by the transitive action of $A$ in each initial subtree. This proves the kernel bound.

## 3. The cost of a transverse character

If $Q\otimes\mathbf Q_p$ is trivial under $P$ then $H^1(P,Q)=0$ since $Q$ is torsion free. By (3) of the Selmer calculation this gives the first bound in (1). Otherwise a rational irreducible for $G$ in this space has nonzero linear functional on $P$, considered up to $\mathbf F_p^\times$, and dimension $p-1$. The global residual group contains all nonsplit rotations by [Bisatt–Furió–Lombardo, Theorem 1.1](https://arxiv.org/pdf/2603.04021). They act on the plane by all norm-one scalars, and on its dual by the inverse scalars. The orbit of a nonzero functional on the plane up to $\mathbf F_p^\times$ has size $n/2$, since the scalar intersection is $\{\pm1\}$. The full rational $G$-type therefore has at least $n/2$ conjugates. Each occurs with the chosen sibling factor since the two Galois groups are independent and the marking lattice is stable. This proves the second bound in (1).
