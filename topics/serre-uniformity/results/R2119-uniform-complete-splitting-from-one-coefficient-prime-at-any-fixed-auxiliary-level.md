# Uniform complete splitting from one coefficient prime at any fixed auxiliary level

Fix any finite list of primes $r\ge17$. Let $E/\mathbf Q$ be non-CM with a sufficiently large actual exceptional prime $p$, and put $J=j(E)$ and $H=h(J)$. For each fixed $r$ write $L_r$ for the original projective $r$-division field. Take **every** newform orbit $f$ on $X_0(r)$, with coefficient field $M_f$, ring of integers $O_f$ and associated simple quotient $A_f$. Use a representative with $O_f$ acting integrally, obtained by composing the quotient with a fixed isogeny as in [the scalar Frobenius calculation](R2119-scalar-frobenius-or-many-distinct-residue-kernels-on-the-split-binary-poles.md).

For the $r+1$ lines let $y_i\in X_0(r)(L_r)$ be the corresponding points. Write
$$
             B_{f,i}=\pi_f\big([(r+1)y_i-\textstyle\sum_j y_j]\big)
                        \in A_f(L_r).
$$
At any $\lambda\mid p$ in $O_f$ use the $\lambda$-factor of $A_f(L_r)\otimes\mathbf Z_p$ as an $O_{f,\lambda}$-module. We take $p$ unramified in all the fixed coefficient fields.

**Theorem.** For each of these levels $\operatorname{Gal}(L_r/\mathbf Q)=\mathrm{PGL}_2(\mathbf F_r)$ and the $B_{f,i}$ have exactly the sum-zero relation over $M_f$ modulo torsion. If the $\lambda$-component of one of them belongs to $p$ times its local module, then, writing $g_f=[M_f:\mathbf Q]$ and $f_\lambda=[O_f/\lambda:\mathbf F_p]$,
$$
 \begin{split}
              H&\gg p^{2f_\lambda/g_f},\\
 \sum_{\substack{q:\ v_qJ<0\\q\text{ not completely split in }
                L_r\mathbf Q(A_f[\lambda])}}
                         (-v_qJ)\log q&=o(H).                      \tag{1}
 \end{split}
$$
All bounds are uniform with the auxiliary list fixed. In particular the successful division conditions, even when their coefficient primes vary with $p$, hold with simultaneous complete splitting outside the same $o(H)$ mass, by taking a finite union of exceptions. For each such division the split primes satisfy
$$
        rp\mid-v_qJ,\qquad q\equiv1\bmod rp,\qquad
          \lambda^2\mid(q+1-a_q(f)),\qquad
                         (\sqrt q+1)^{2g_f}\ge p^{2f_\lambda}.       \tag{2}
$$
When the division condition is met at every $f,\lambda$ for a fixed $r$, Frobenius acts as the identity on $J_0(r)[p]$ there. The level-$r$ Jacobian is new since $X(1)$ has genus zero, and the product isogeny to the fixed factors has degree prime to large $p$.

## 1. The fixed label maps

The proof of fullness for [the two fixed elliptic levels](R2119-uniform-complete-splitting-from-division-on-the-two-fixed-non-cm-elliptic-modular-curves.md) applies verbatim. In particular the lower bound for the genus of the remaining non-Borel proper-image curves after the determinant test is
$$
                1+(r-1)(r-6)/24-(r+1)/4>1
$$
for every $r\ge17$. The Borel case is excluded by Lemos as there. Faltings and Serre are used only for a finite list of fixed levels.

Let $C$ be a component of the full projective basis curve at $r$ over its quadratic determinant field. The actual marked point $x\in C(L_r)$ has absolutely bounded degree for fixed $r$. Write $f_i:C\to X_0(r)$ for the line maps and $d$ for their common degree. The homomorphism
$$
                   J_C\longrightarrow J_0(r)^r
$$
given by the first $r$ pushforwards is surjective geometrically. In fact $\sum_i f_i^*=0$ on the Jacobian since the sum over a full fiber factors through $X(1)$. More explicitly the correspondence sending a point on $C$ to the divisor of its $r+1$ label points induces zero, and we may dualize. By double transitivity of the geometric deck group $\mathrm{PSL}_2(\mathbf F_r)$, all $f_{i,*}f_j^*$ with $i\ne j$ are equal. The diagonal entries are $[d]$, so the off-diagonal entries are $[-d/r]$ up to isogeny. On the first $r$ indices this matrix is invertible, proving the assertion. It follows that the first $r$ centered maps to $A_f$ induce a surjection onto $A_f^r$.

In particular each centered map is nonconstant. Its values at cusps are torsion by Manin–Drinfeld. Its value at $x$ is nontorsion once $p$ is large, since bounded-degree torsion on each fixed target is finite and only finitely many exceptional primes occur for each fixed non-CM invariant. The projective group acts doubly transitively on the labels, so the augmentation is absolutely irreducible, and the asserted $M_f$-independence follows. Write $H_f=\widehat h(B_{f,1})\ll1+H$ by height comparison on this fixed curve, using a symmetric ample height on $A_f$. The Rosati involution fixes the totally real field $M_f$ since $\operatorname{End}_{\mathbf Q}^0(A_f)=M_f$.

## 2. From one coefficient division to balanced small lifts

Suppress $f$ in the notation. The division condition implies that for all $i$,
$$
        \lambda^{-1}B_i\subseteq A(L_r)/A(L_r)_{\rm tors}
                              \quad\text{in }A(L_r)\otimes\mathbf Q .
$$
Indeed the inclusion can be checked locally on the Mordell–Weil lattice, and the only possible denominator is at $\lambda$. Equivalently at $p$ all other completed factors of the inverse ideal are integral, and $p$ generates the ideal at $\lambda$. Choose $c$ killing the cuspidal images and $t$ killing torsion over degree at most $r(r^2-1)$. Set $U_i=tc B_i$ as maps. Choose $\alpha\in\lambda$ with
$$
       0<\|\alpha\|_\infty\le D_M^{1/(2g)} p^{f_\lambda/g}
$$
by Minkowski, with $D_M$ the discriminant and $g=[M:\mathbf Q]$. Then $(\alpha)=\lambda\mathfrak h$, $s=\mathrm N\mathfrak h\le\sqrt{D_M}$ and every real absolute value of $\alpha$ is $\gg_M p^{f_\lambda/g}$ by its norm. Let $P_i$ be $tc$ times any representative of $(s/\alpha)B_i$. They have the same permutation law and sum zero, and
$$
          \alpha P_i=sU_i(x),\qquad
                      \widehat h(P_i)\ll (1+H)p^{-2f_\lambda/g}.
$$
The height estimate uses self-adjointness on the real Mordell–Weil space. The fixed positive lower bound for nontorsion height in bounded degree proves the first line of (1). For large $p$ the ideal $\mathfrak h$ is prime to $p$. The reductions of $P_i$ at the true poles are in $A[\lambda]$, since every element of $\lambda$ takes $s/\alpha$ into $O$ and the $U_i$ vanish there. This also holds modulo the full cusp depth $b_q=-v_q J/r$ on the marked curve. These primes satisfy $q\ge2p-1$ and $p\mid-v_qJ$.

## 3. Fixed exterior tests and uniformity

Put $\Gamma=\mathbf Z^{r+1}/\mathbf Z\mathbf1$. Use the first $r$ permutation classes as basis. At each chosen place over a true pole define a character on $\bigwedge^2\Gamma$ by
$$
         \chi_q(e_i\wedge e_j)=e_\alpha(\overline P_i,\overline P_j),
$$
where $e_\alpha$ is the squared polarized pairing of [the Poincaré bound, §3](R2119-small-division-points-and-the-total-pole-mass-with-trivial-poincare-pairing.md). Its values have order dividing $p$, since the inputs lie in $A[\lambda]$. This character is equivariant for the local Galois group.

For every fixed nonzero integral wedge $v$ extend its entries $v_{ij}$ skew-symmetrically, put $T_j=\sum_i v_{ij}P_i$ for $1\le j\le r$ using the chosen basis, and use the line bundle
$$
                  \bigotimes_{j=1}^r
                        \mathscr P(T_j,sU_j(y))^{\otimes2}
$$
on $C$. It is nontorsion by the surjection on Jacobians and the independence of the first $r$ points. Exactly as in [the ternary exterior-square comparison, §2](R2119-a-large-common-division-of-the-ternary-augmentation-forces-complete-splitting-on-the-pole-mass.md), at $x$ the rigidified isomorphisms moving $\alpha$ between the two variables give a vector of norm one at all places. Its reduction equals $\chi_q(v)$ up to inversion, and the comparison modulo depth $b_q$ is killed by $p$. Since $q\ne p$, when the residue value is one so is the value modulo that entire depth. The line-bundle lemma of the Poincaré bound on $A^r$, with the fixed degree and field of $C$ as in the ternary comparison, gives
$$
             \sum_{\chi_q(v)=1} b_q\log q
                 \le\epsilon H+
                    C_{\epsilon,v,r,f}\big(1+(1+H)p^{-2f_\lambda/g}\big)

$$
for every fixed positive $\epsilon$. The second term divided by $H$ tends to zero, so the sum on the left is $o(H)$. All constants are independent of $\lambda,p$, since $s$ has bounded choices and $\alpha$ occurs only in defining the norm-one vector and the small points. No constant is taken from a curve of level depending on $p$.

The finite permutation test of the two fixed elliptic levels now applies. Every nonidentity permutation in the label group fixes a nonzero integral exterior vector and has a nonzero integral exterior difference, since $r\ge3$ and the permutation on the augmentation is not scalar. If it occurs in inertia, the difference has value one. If it occurs as Frobenius, either the invariant has value one or $q\equiv1\bmod p$, which again makes the difference have value one. Thus almost all mass splits completely in $L_r$.

Use also $v=e_1\wedge e_2$. When its value is nontrivial the two reduced points are independent over $O/\lambda$, since the squared pairing is alternating and balanced and is trivial on a single cyclic $O/\lambda$-line. Indeed moving any scalar across before squaring identifies the diagonal pairing with its inverse. The geometric $\lambda$-torsion has dimension two over $O/\lambda$, by the modular Tate-module description, and on the split set both points are rational over the residue field. Thus Frobenius acts trivially on that whole torsion. This proves (1). The Tate characters and translation at $r$ give the $r$-conditions of (2), and trace, determinant and the determinant of $1-\operatorname{Fr}_q$ on the $\lambda$-adic representation give the stated coefficient divisibility. Taking norms and using Deligne yields the size bound.
