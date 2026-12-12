# Vanishing of the first lift source at both elliptic points, including ordinary elliptic points

Use the notation of [the complementary first bracket theorem](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md). Let $p>37$, $H$ be the Hasse invariant, $J$ the elliptic invariant normalized with elliptic values $0,1728$, and $f\in S_{p-1}$ over $K=\overline{\mathbf F}_p$. Write
$$
           R= f/H\in K(J),\qquad U_f=(\theta f-\partial f)/\beta .
$$

**Theorem (proved).** If all inert CM traces of $U_f$ vanish, then
$$
                           R(0)=R(1728)=0 .                        \tag{1}
$$
The same conclusion holds with $f$ replaced by any good Hecke translate. In particular, write $p-1=12t+4i+6j$ with $i,j\in\{0,1\}$. For the monic polynomial $S_*$ of the $t$ nonelliptic supersingular invariants, one must have
$$
                   R(J)=\frac{J(J-1728)P(J)}{S_*(J)},
                           \qquad \deg P\le t-3 .
$$
The point of (1) is that the conclusion includes both elliptic points even when one or both are ordinary.

## 1. The full lower projection in two complementary weights

Recall the trace identity and its triangular operators from §§2–3 of the complementary bracket theorem. For $r+l=p+1$, use the pair of blocks
$$
     \mathcal R_r(n),\quad n^{r-1}\mathcal R_l(n),\qquad
     \mathcal R_a(n)=
      \begin{pmatrix} A_{a+2}(n)&B_a(n)\\0&n A_a(n)\end{pmatrix}.
$$
Here $A_a$ is the raw quotient sum on the special framed weight $V_a$ and $B_a$ includes the factor $b_C$. The two lower actions are adjoint under the reciprocal-automorphism pairing with denominator $\beta$. If the lower spectra are disjoint from both upper spectra, take the idempotent with both lower diagonal actions the identity and both upper actions zero in the joint good Hecke image. Let $Y_r,Y_l$ be its off-diagonal actions. With $F=f/\beta$ and $C_0=\partial f/\beta$ the trace identity gives
$$
             \operatorname{Tr}(F Y_r)+\operatorname{Tr}(F Y_l)
                              -2\operatorname{Tr}_{V_r}(C_0)=0 .  \tag{2}
$$
This works also at $r=p-1,l=2$. The loop identity in the cited proof is purely a sum over endomorphisms with the two CM scalars and the trace hypothesis. Its proof, the operator relations and the duality use only the frame characters, $r+l=p+1$ and the stated transport rules, which apply unchanged at these endpoints.

For either weight $a=r,l$ the following two ways of evaluating the off-diagonal operator will be used. If $V_a$ is identified by evaluation with a Hecke-stable modular subspace in weight $a$, then on such a representative $g$
$$
                         Y_a(g)=-\partial g/a .                     \tag{3}
$$
If instead $S_{a+p+1}$ maps isomorphically to $V_a$ by $g\mapsto g/\beta$, then
$$
                Y_a(g/\beta)=-\partial g/((a+1)\beta).             \tag{4}
$$
Indeed the first formula is the intertwining identity of §5 of that theorem. For the second, $\beta_C=n\beta$ gives $A_a(n)(g/\beta)=(T_n g)/\beta$ and the Serre derivative quotient rule gives
$$
   A_{a+2}(n)(\partial g/\beta)
       =\partial(n T_n g)/\beta+(a+1)B_a(n)(g/\beta).
$$
These identities extend to the idempotent by linearity, with the same twist on all entries of the second block. The isomorphism on the representatives ensures that the derivative is applied to their genuine lower action before evaluation.

We use the following two pairs.

* For $r=p-1,l=2$, one has $V_r=S_{p-1}$, $V_l=S_{p+3}/\beta$ by the evaluation in §1 of the complementary bracket theorem, where the slash denotes division of values. The lower systems are $\ell^2 T_\ell$ on $S_{p-1}$, all ordinary by [the theorem on coincidences of the normalizer systems](R2119-all-normalizer-system-coincidences-and-the-two-possible-lift-degrees.md). The upper systems of the first block are $\ell T_\ell$ on $M_{p+1}$, disjoint by the weight-$2p$ comparison in [the full target disjointness theorem](R2119-hecke-separation-of-the-entire-normalizer-cohomology-from-the-special-fibre.md). On the other upper block $\ell^{-1}A_4(\ell)$ the ordinary inertia exponents are $\{0,3\}$, distinct from $\{1,2\}$ on the lower block. Nonordinary systems have strict niveau two. Here and below the inertia test follows from the complementary evaluation and the same Deligne and Fontaine formulas as in that theorem on coincidences.
* For $r=6,l=p-5$ take $p\equiv1\pmod{12}$. Here $V_r=S_{p+7}/\beta$ and $V_l=M_{p-5}$ by evaluation. For the first assertion the kernel on $S_{p+7}$ is $H S_8=0$, and for the second it is zero by weight. Both dimensions are $t$ by the polynomial presentation. On $M_{p-5}$ every system is ordinary since a nonordinary system would have a nonordinary companion of weight eight by the theta argument in §2 of the theorem on coincidences. The lower systems therefore have inertia exponents $\{2,7\}$, whereas the two upper blocks $A_8(\ell)$ and $\ell^5 A_{p-3}(\ell)$ have ordinary exponents $\{1,8\}$ and $\{3,6\}$ respectively. Hence the required separation holds.

## 2. Diagonal interpolation

The only possible poles of $R$ are simple poles at the nonelliptic supersingular invariants. Indeed the weight forces $f$ to vanish at the elliptic supersingular points and $H$ has only simple zeros in a transverse frame coordinate. The rational function $R$ also vanishes at infinity. At a supersingular elliptic point $a$, the inert CM trace of the corresponding order of discriminant $-3$ or $-4$ consists of the unique CM class with nonzero weight. The value of $U_f$ there is $-\partial f/\beta=-R(a)$. Thus
$$
                          R(a)=0\quad\text{if }a\text{ is supersingular elliptic}.      \tag{5}
$$
In particular $\partial f/\beta$ vanishes there. The meromorphic weight-two differential $\partial f/H$ has no cusp pole since $f$ is cuspidal. Its residues at supersingular points are proportional to $\partial f/(w_x\beta_x)$ as in the complementary bracket theorem. The nonelliptic weights $w_x$ are equal, so (5) gives
$$
                        \sum_{x\text{ nonelliptic SS}}
                                  \partial f(x)/\beta_x=0 .        \tag{6}
$$
Write the summation variable $x$ also for the invariant $J(x)$ when no confusion can arise. For any $a=0,1728$, partial fractions give
$$
           \sum_{x\text{ nonelliptic SS}}
              \frac{f(x)\partial J(x)}{\beta_x(x-a)}=-R(a) .       \tag{7}
$$
Indeed the coefficient at the simple pole $x$ is $f(x)\partial J(x)/\beta_x$ since $J$ is étale transversally there.

Let $G_x=H/(J-x)$, a cusp form of weight $p-1$. Its value at the chosen special frame at $x$ is nonzero and its values at all other nonelliptic special classes are zero. Since $\partial^2 H$ vanishes at $H=0$, the product rule applied twice to $H=(J-x)G_x$ gives
$$
            \partial G_x/G_x=-\partial^2J/(2\partial J)
                       \quad\text{at }x .
$$
Put $D_4=\partial E_4/E_4$, $D_6=\partial E_6/E_6$. At the nonelliptic classes the identities $J=E_4^3/\Delta$, $J-1728=E_6^2/\Delta$ and $\partial\Delta=0$ give
$$
      D_4=\frac{\partial J}{3J},\qquad
      D_6=\frac{\partial J}{2(J-1728)},\qquad
       \frac{\partial^2J}{2\partial J}=D_4+D_6/2 .                 \tag{8}
$$
For the last formula use $\partial J=-E_4^2 E_6/\Delta$.

In the first pair of §1 use diagonal bases represented by $G_x$ and $E_4G_x$, respectively, with the second evaluated after division by $\beta$. They span since both spaces have dimension $t$ with only the nonelliptic frames contributing. In (2) each diagonal entry is obtained by taking the value of the output at $x$ divided by that of the basis vector there. Negating (2), using (3)–(4) and removing the terms in (6), gives
$$
          0=\sum_x \frac{f(x)}{\beta_x}
                \left(-\frac{\partial G_x}{G_x}
                       +\frac{\partial(E_4G_x)}{3E_4G_x}\right)(x)
            =\frac13\sum_x\frac{f(x)}{\beta_x}(3D_4+D_6)(x).
$$
Thus $R(0)+R(1728)/2=0$ by (7)–(8). If either elliptic invariant is supersingular, (5) gives (1).

In the remaining case $p\equiv1\pmod{12}$ use the second pair of §1 with representatives
$$
                          E_4^2G_x,\qquad E_4^2G_x/\Delta .
$$
The first is evaluated after division by $\beta$, and the second is a holomorphic form since $G_x$ vanishes at the cusp. Their weights are $p+7,p-5$ as required. Their logarithmic Serre derivatives at $x$ coincide, with value $D_4-D_6/2$ by (8). Equation (2) now yields
$$
           0=\left(\frac17-\frac15\right)
                            \sum_x \frac{f(x)}{\beta_x}(D_4-D_6/2)(x).
$$
Thus $R(0)/3-R(1728)/4=0$. The two relations are independent since $p>37$, proving (1) in all cases.

The polynomial assertion follows from the partial fractions and vanishing at infinity. The Hecke assertion holds since the CM annihilator is stable and $U_f$ intertwines the good actions as in [the first lift theorem](R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md).
