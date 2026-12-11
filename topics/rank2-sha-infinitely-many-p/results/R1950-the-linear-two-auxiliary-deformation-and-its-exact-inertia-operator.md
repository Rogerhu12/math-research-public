# R1950 — The linear two-auxiliary deformation and its exact inertia operator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-linear-two-auxiliary-deformation-and-its-exact-inertia-operator.md)。以下保留全部证明正文。

# The linear two-auxiliary deformation and its exact inertia operator

Keep the old full level $M=24N$, $N=24300$, the fixed modular map $Y$ clearing all cuspidal images, and a study prime $p>11$. Let $q,r$ be distinct auxiliary primes satisfying
$$
            q\equiv r\equiv-1\pmod {120p},\qquad
                        p\parallel q+1,\quad p\parallel r+1 .
$$
In particular $a_q(E)=a_r(E)=0$. Use the coefficient field $k$, the retained odd cuspidal coefficient rings $A_q,A_r$, and their Morita columns $P_q,P_r$ from R1926. Put
$$
       A=A_q\otimes_k A_r,\qquad P=P_q\otimes_k P_r,\qquad
                  V=E[p]\otimes_{\mathbf F_p}k .
$$
All constructions below can be made over a finite extension fixing $V$ and the old Weil pairing component. They retain their natural Galois equivariance before that extension.

There is a genuine square-zero deformation whose linear term uses the actual points
$$
                       Y_{U,W}=Y\bigl(x/(U+W)\bigr),
$$
where $U$ and $W$ range over the $q$ and $r$ cyclic subgroups. Its angular coefficient is linear in these points and contains both logarithm weights. Inertia at $q$ reads the matrix
$$
             M_r(x)=\Phi_r\left(
                    \big([(q+1)/p]Y_W(x^{(q)})\big)_W\right),       \tag{1}
$$
and inertia at $r$ reads the analogous $M_q$. These are the correct operators for the linear two-auxiliary construction. The product of two one-auxiliary Kummer deformations has a different coefficient type and a different arithmetic moment.

## 1. Simultaneous normalization of the division points

The quotient by $U+W$ is independent of the order of the two isogenies. Transport the original cyclic marking along both. The Hecke relations and the choice of $Y$ give exact equalities of elliptic points
$$
              \sum_U Y_{U,W}=0,\qquad
              \sum_W Y_{U,W}=0.                                  \tag{2}
$$
There are no remaining cuspidal constants in these formulas.

Choose points $Q_{U,W}$ with $pQ_{U,W}=Y_{U,W}$ and normalize them by
$$
              \sum_U Q_{U,W}=0,\qquad
              \sum_W Q_{U,W}=0.                                  \tag{3}
$$
Such choices always exist. Starting with arbitrary division points, their row and column sums lie in $V$, and the sums of those two lists agree. A matrix with entries in $V$ having prescribed row and column sums exists whenever that single compatibility holds. For example, fill one distinguished row and one distinguished column and correct their intersection. Subtracting this matrix establishes (3).

Let $\mathrm{Aug}_q$ and $\mathrm{Aug}_r$ denote the augmentation kernels of the two line permutation modules. The matrix of Kummer differences, indexed at the transported lines, is then a cocycle
$$
  \kappa(\sigma)_{g_qU,g_rW}
            =\sigma Q_{U,W}-Q_{g_qU,g_rW},
   \qquad
       \kappa\in Z^1\bigl(\pi_1,\mathrm{Aug}_q\otimes_k
                                      \mathrm{Aug}_r\otimes_k V\bigr).
                                                                    \tag{4}
$$
The identification of matrices with zero row and column sums with the displayed tensor product is exact over the field $k$. Changing the normalized division points changes (4) by a coboundary.

For each auxiliary prime use the already constructed equivariant angular map
$$
 \Phi_q(v)=\sum_U v_U R_{q,\xi_*}(U,U_0),\qquad
 \Phi_r(w)=\sum_W w_W R_{r,\xi_*}(W,W_0).
$$
Each kills the constant line in the augmentation kernel. Define
$$
        \Phi_{q,r}=\Phi_q\otimes\Phi_r,\qquad
        B(\sigma)=\Phi_{q,r}(\kappa(\sigma))
                       \in\operatorname{End}_A(P)\otimes_k V .
$$
With the commutative square-zero ring
$$
                   A_V=A\oplus(A\otimes_k V)
$$
the formula
$$
            \rho_V(\sigma)=\bigl(1+B(\sigma)\bigr)
                                  \bigl(\rho_q(g_q)\otimes\rho_r(g_r)\bigr)
                                                                    \tag{5}
$$
is a representation. This follows directly from the cocycle law and equivariance. There is no second-order lifting assumption in (5).

In a fixed-point trace, its linear coefficient is
$$
 \sum_{U,W}\kappa(\sigma)_{U,W}\,
       \operatorname{tr}_{A_q}\!
          \bigl(R_{q,\xi_*}(U,U_0)\rho_q(g_q)\bigr)
       \operatorname{tr}_{A_r}\!
          \bigl(R_{r,\xi_*}(W,W_0)\rho_r(g_r)\bigr).                  \tag{6}
$$
Thus the two angular factors multiply while the Kummer point occurs once. Under the same torus-coordinate comparison used in the one-auxiliary trace, (6) is the complete two-logarithm moment of the actual double-quotient points. It does not insert a product of two Kummer points. All normalizations of the two logarithms are the original ones in their respective $R$ operators. Applying a linear form on $V$ gives the corresponding scalar statement.

As with the one-auxiliary construction, passing from a sum on fixed points to a vanishing assertion for all Galois traces still requires the applicable complete CM-orbit and descent identity. Formula (5) does not add such a vanishing assertion or change its required sign.

## 2. Exact calculation on a supersingular $q$ disc

Work over a completed maximal unramified base at $q$. Fix an old full-level supersingular point $x$ and a local ordered $r$ basis. The $r$ level is étale here. All the $q$ quotients with a fixed $W$ reduce to the same point
$$
                              y_W=Y_W(x^{(q)}),
$$
where the $r$ line and old marking are transported through the relative Frobenius. Choose $p$ divisions $Q_W$ of the $y_W$ with $\sum_WQ_W=0$.

On the full Drinfeld $q$ deformation choose the unique $p$ divisions $Q^0_{U,W}$ reducing to $Q_W$. Strict Henselian lifting is applicable because $p\ne q$. They are $G_q$ equivariant before imposing the column normalization. Their row sums are already zero. Their column sums are
$$
          \sum_UQ^0_{U,W}=(q+1)Q_W
                       =[(q+1)/p]y_W=:c_W\in V .                  \tag{7}
$$
The equality follows by specialization of the étale $p$ torsion, exactly as in R1943. The target curve is supersingular at $q$ and the cyclicly marked supersingular quotient points are defined over $\mathbf F_{q^2}$, so $(q+1)y_W=0$. Moreover $\sum_Wc_W=0$.

The simultaneous normalization can therefore be chosen as
$$
                    Q_{U,W}=Q^0_{U,W}-{\bf1}_{U=U_0}c_W .
$$
For local $g\in G_q$ the cocycle becomes
$$
                  \kappa(g)=(e_{U_0}-g e_{U_0})\otimes(c_W)_W .
$$
Applying $\Phi_q\otimes\Phi_r$ gives the exact local representation
$$
       \boxed{\quad
       \rho_V(g)=\rho_q(g)\otimes1
                   -\partial_q\rho_q(g)\otimes M_r(x),\qquad
                    M_r(x)=\Phi_r((c_W)_W).
                     \quad}                                     \tag{8}
$$
The entries of $M_r(x)$ lie in $A_r\otimes_kV$. Products of two such entries vanish in the chosen coefficient ideal. In particular the scalar coefficient change
$$
                 a\longmapsto a\,1-\partial_q(a)M_r(x)
$$
is a well-defined homomorphism from $A_q$ into the matrix algebra over $A_V$. This proves (8) without extending a square-zero construction to higher order.

The formula is independent of the distinguished $r$ origin because $\sum_Wc_W=0$. Changing the local $r$ basis conjugates both $M_r(x)$ and the $r$ coefficient fiber. Thus (8) is intrinsic as an operator on that fiber.

## 3. Its action on actual cohomology

Let $\mathcal H_{q,r,V}$ be the compactly supported first cohomology of (5) on one old Weil pairing component, and write $\mathcal H_{q,r}$ for its reduction. Both other compactly supported degrees vanish. Indeed each residual coefficient module has no geometric invariants, and at a cusp the two auxiliary unipotent groups have orders prime to $p$ and no invariants in the retained columns. The usual derived coefficient argument gives the required projectivity and coefficient change in degree one.

Apply the semistable calculation of R1947 at $q$, treating the $r$ full level as prime-to-$q$ old level and then extracting its coefficient column. The Igusa terms and both graph weight terms are killed by the $q$ cuspidal projector. Hence
$$
        \mathcal H_{q,r}|_{I_q}
            \simeq\bigoplus_x H_{x,q}\otimes_k(P_r)_x .              \tag{9}
$$
The coefficient tensor products in (9) use $A_q\otimes_kA_r$, with $H_{x,q}$ free of rank two over $A_q$ and $(P_r)_x$ free of rank $r-1$ over $A_r$. The same common unramified framing as in R1947 identifies the $q$ inertia representations at all $x$. The deformed summands are given by (8).

For every $a\in A_q$ choose the element $z_a\in k[I_q]$ whose undeformed action is the scalar $a$ on all $H_{x,q}$. Define
$$
                   \mathcal M_r|_x=1_{H_{x,q}}\otimes M_r(x).
$$
Then on the actual cohomology
$$
              \boxed{\quad
                \sigma_V(z_a)=a\,1-\partial_q(a)\mathcal M_r .
                       \quad}                                    \tag{10}
$$
There is a symmetric formula at $r$ with $\mathcal M_q$. The two decompositions are those at two different arithmetic places. They are not identified with a common pointwise product decomposition.

Suppose an applicable complete two-auxiliary arithmetic comparison has proved the vanishing of the linear trace for every $\gamma$ in the open subgroup fixing $V$ and the old roots of unity. As in R1935, choose the old operator $D'$ of prime-to-$p$ order and make it constant in a trivialization. Applying that trace identity to $z_a\gamma$ and subtracting $a$ times the identity at $\gamma$ gives
$$
          \operatorname{tr}_A\!
                   \bigl(D'\mathcal M_r\sigma(\gamma)\bigr)=0
                                \quad\hbox{for every }\gamma ,     \tag{11}
$$
since $\partial_q(a)$ may be chosen to be a unit on every local factor of $A_q$. The analogous equality holds for $\mathcal M_q$.

This is a linear trace condition for the genuine double-quotient construction. It has not been turned into a nonzero trace. A nonconstant list $(c_W)$ makes $M_r(x)$ nonzero on every retained residual $r$ block, by the angular injectivity already proved in R1926. That assertion is local. It does not show that its projection to a diagonal global Hecke block is nonzero.

One further exact feature is
$$
                        \operatorname{tr}_{A_r}M_r(x)=0.           \tag{12}
$$
The trace of $\Phi_r$ would be a $G_r$ invariant linear functional on the augmentation module. Such a functional is zero. The differences $e_W-e_{W'}$ span that module, and an element interchanging the two lines sends each such difference to its negative. Since $p$ is odd, invariance forces its value to vanish. Thus taking only the unweighted local $r$ matrix trace cannot establish the missing global assertion.

## 4. Why the product deformation gives a different moment

Take the two separate one-auxiliary Kummer deformations and tensor them. After choosing scalar coordinates on $V$, this gives a genuine representation over
$$
                         k[\epsilon,\eta]/(\epsilon^2,\eta^2).
$$
There is no obstruction for this particular tensor construction because the two matrix actions occur in different tensor factors. Before choosing coordinates, its $\epsilon\eta$ term takes values in $V\otimes_kV$. In the fixed-point formula it multiplies the Kummer difference of $Y_U$ by that of $Y_W$. It is quadratic in $Y$. The raw mixed moment in (6) is linear in the single point $Y_{U,W}$.

This difference persists even if both constructions happen to be written with two formal variables. One may place (5) in the square-zero ideal $(\epsilon\eta)\otimes V$, with both single-variable terms zero. Its mixed coefficient is then (6), while no product of the single-variable inertia operators appears.

For all sufficiently large study primes there is also no Galois-equivariant linear map
$$
                              V\otimes V\longrightarrow V .
$$
The CM image contains a nontrivial scalar $\lambda$ with $\lambda^2\ne\lambda$ for such primes. Equivariance would make the displayed map intertwine the actions of $\lambda^2$ and $\lambda$, forcing it to be zero. Passing to an open subgroup fixing $V$ permits arbitrary coordinate-dependent maps, but gives no comparison with the original moment. Likewise an admissible rescaling $Y\mapsto mY$ scales the raw moment by $m$ and the product construction by $m^2$.

For two first-order deformations acting on the same module, an additional lifting problem is present. With normalized cocycles $a,b$, a putative representation
$$
             (1+\epsilon a(g)+\eta b(g)+\epsilon\eta c(g))\rho(g)
$$
must satisfy
$$
 c(gh)=c(g)+g c(h)+a(g)\,g b(h)+b(g)\,g a(h).                       \tag{13}
$$
Thus the sum of the two matrix cup products must be a coboundary. A claim of a genuine higher-order theta or Heisenberg realization must supply this lift and identify its arithmetic fixed-point coefficient. Neither condition follows from the existence of the two separate first-order classes.

The present construction pays the linear two-auxiliary representation and its actual inertia operators. Excluding (11), including its diagonal Hecke-block projection as $r$ varies, remains an arithmetic nonvanishing problem.
