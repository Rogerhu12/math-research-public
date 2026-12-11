# R2005 — The unique local coefficients of the rank-one companion and the leading repeated inert derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-unique-local-coefficients-of-the-rank-one-companion-and-the-leading-repeated-inert-derivative.md)。以下保留全部证明正文。

# The unique local coefficients of the rank-one companion and the leading repeated inert derivative

Retain [R1996](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md), [R2002](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md) and [R2003](../notes/2026-12-11-repeated-inert-derivatives-the-exact-old-prime-correction-and-strict-rank-bounds.md). Thus
$$
 K=\mathbf Q(\lambda),\quad \lambda=\sqrt{-3},\quad
 R=\mathcal O_K/p,\quad
 A:\ y^2=x^3+225,\qquad B:\ y^2=x^3+2025 ,
$$
and $Q=(-9,36)$ generates the free $R$-line $\operatorname{Sel}_p(B/K)$ outside the fixed exceptional primes. Write $V=B[p]$, and keep the fixed points $P_1,P_2$ of $A$, the scalar $c_p\in\mathbf F_p$ and the fixed $\xi\in K^\times$ of R2002. We choose the compatible auxiliary generators of R2003.

Fix a single inert auxiliary $r$, put $m=p^{v_p(r+1)}$, and let
$$
                 \chi:G_K\longrightarrow\mathbf Z/m
$$
be the ring class quotient sending the generator $\sigma_r$ to one and killing the old torus. This exists by the old torus description in R1996. The kernel over the old class group is cyclic of order $r+1$, the old torus maps onto the old group, and the sixfold overlap has order prime to $p$. The character is anticyclotomic, ramified only at $r$, totally ramified there. At any other inert auxiliary $s$, the prime $(s)$ is principal in the order of conductor $90r$, so $\chi$ is locally zero there.

Use the notation $a_r(z), b_r$ of R2002 for the finite values of $z,Q$. We construct a sequence of local vectors $q_j\in V$, beginning with $q_0=b_r$. If the entries before $j$ are zero, the next entry exists and is uniquely determined for every
$$
                              1\le j\le m-2 .
$$
No choice of a global lift affects this assertion. They satisfy $F_r q_j=(-1)^j q_j$, where $F_r$ is arithmetic Frobenius. For a rational Selmer class $z$ on $A$, define
$$
 M_j(z)=
 \begin{cases}
 \langle\tau_{d_{2,r}}F_r a_r(z),[\lambda]q_j\rangle_r,&j\text{ even},\\
 \langle\tau_{d_{2,r}}F_r a_r(z),q_j\rangle_r,&j\text{ odd}.
 \end{cases}                                                     \tag{1}
$$
We use the exact Tate coordinates of R2002 and a place with $\bar u\in\mathbf F_r$. In particular $M_0=L_r$.

Let $\beta_r^{[j+1]}$ mean the descent of the Kummer class of
$$
                       \tfrac16 D_r^{(j+1)} W_{1,r}
                                     \pmod p
$$
as in R2003. The unit $1/6$ gives $\beta_r^{[1]}=\beta_r$. Whenever $q_0,\ldots,q_{j-1}$ are zero, this class exists and
$$
 \boxed{\quad
    \beta_r^{[j+1]}=(-1)^j\lambda^{j\bmod2}\,\xi c_p
                    \bigl(M_j(P_1)P_2-M_j(P_2)P_1\bigr).
       \quad}                                                     \tag{2}
$$
The first case $j=0$ is R2002. In particular for $b_r=0$ the **entire second class** is given by (2) with $j=1$, including its factor $-\lambda$. The formula is independent of any assumption on $c_p$. It does not compute that global scalar.

## 1. The finite character deformation and the local conditions

Put
$$
  D_j=\mathbf F_p[T]/T^{j+1},\qquad
  V_j=V\otimes_{\mathbf F_p}D_j,\qquad
         g(v\otimes f)=gv\otimes(1+T)^{\chi(g)} f.
$$
We distinguish this coefficient ring from the indexed binomial derivative $D_r^{(i)}$. The action is well defined since $(1+T)^m=1$ in these rings. Use $V_j^-$ for the inverse character. The coefficient involution
$$
                         *:\ T\longmapsto(1+T)^{-1}-1
$$
identifies $V_j$ with $V_j^-$. On the top coefficient its sign is $(-1)^j$. We use the $D_j$-bilinear extension of the Weil pairing between $V_j$ and $V_j^-$, with values in $\mu_p\otimes D_j$. The associated local cohomology pairing is symmetric under interchange of the two arguments with their coefficient modules, since both the Weil pairing and degree-one cup products have a minus sign.

Away from $r$ the character is unramified. At every good place $v\ne r$ use the classes on $V_j$ whose restrictions to a finite unramified extension splitting $\chi$ have all coordinates in the ordinary Kummer space. We call this condition finite. It is independent of the chosen such extension. Here are the exact facts needed.

* Ordinary Kummer membership on $V$ is detected over any finite unramified extension at a good place. This follows by local duality from surjectivity of the point norm. The special fiber norm is surjective by Lang's theorem and cyclic cohomology of the finite-field points. The formal filtration uses the surjective residue traces on its successive quotients, followed by completeness.
* Each finite class for $V_j$ is a corestriction of classes with Kummer coordinates over any such splitting extension. To prove this, reduce to $V$ and choose a preimage under the point norm. Its Kummer class, placed in coefficient one over the splitting extension and corestricted, has that reduction. The difference comes by multiplication by $T$ from $H^1(K_v,V_{j-1})$. After restriction to the splitting extension one sees that this preimage again has Kummer coordinates, since the map of split modules is the coefficient inclusion by $T$. Induction proves the assertion. It also proves the independence above, or one may use the first fact in a common extension.
* Finite lifts exist from level $j-1$ to level $j$ by the corestriction description. The two finite conditions for the mutually inverse characters are orthogonal, by the projection formula and local Kummer isotropy after restriction. If a class is in the image of the top inclusion $T^jV\to V_j$, then its finiteness is equivalent to finiteness of any ordinary preimage, by the split-coordinate test. This also holds for an inclusion by $T$ from $V_{j-1}$.

These arguments include all places above $p$, even when the local unramified character is nontrivial of $p$-power order. At the fixed bad places $H^1(K_v,V)=0$ for our primes as in R1996. The successive coefficient sequences give $H^1(K_v,V_j)=0$ there as well. At complex places there is no condition to check.

At $r$, $V$ is trivial as a module of $G_{K_r}$. We call the local condition zero **strict**, and an unrestricted local condition **relaxed**. When $j\ge1$, if a local class on $V_j$ has zero projection to $V_{j-1}$, then it has a unique expression
$$
                       T^j f,\qquad f\in H^1_f(K_r,V)=V,         \tag{3}
$$
using arithmetic $r^2$-Frobenius for the unramified coordinate. In fact the connecting image from $H^0(K_r,V_{j-1})=T^{j-1}V$ in $H^1(K_r,V)$ is precisely $\bar\chi V$, where $\bar\chi=\chi\bmod p$. The latter maps isomorphically onto the singular quotient. This proves (3), including uniqueness. Locally complex conjugation acts on $V$ by $F_r$ after passing to the residue-field model. Equivalently one can represent the nonidentity automorphism of $K_r/\mathbf Q_r$ by arithmetic Frobenius. The cohomological action does not depend on the lift.

## 2. Existence of a finite lift one step past a strict one

Here and below the global action of conjugation on a deformed class is combined with the coefficient involution $*$, because conjugation inverts $\chi$. This gives an involution $J$ on cohomology with the original character deformation. On the top local unramified coordinate at $r$ it acts by $(-1)^j F_r$.

Suppose $j\ge1$ and that $Q_{j-1}$ lifts $Q$ in $H^1(K,V_{j-1})$, is finite outside $r$, is strict at $r$, and satisfies $JQ_{j-1}=Q_{j-1}$. We prove there is a lift $Q_j$ finite outside $r$, also fixed by $J$. Its local value has the form $T^j q_j$ by (3). In this step $q_j$ is allowed to be nonzero.

We use Poitou–Tate duality for finite modules, in particular the duality of the everywhere locally trivial groups in degrees two and one, and the local prescription criterion in degree one. These follow from [Milne, Arithmetic Duality Theorems, I, Theorem 4.10](https://www.jmilne.org/math/Books/ADTnot.pdf). In the local prescription below the ordinary Kummer spaces are self-annihilating. Equivalently one can take the exact localization sequence at a finite set containing all bad places, places above $p$, and all places where modifications are prescribed. The local classes modulo Kummer spaces come from a single global class if and only if their total pairing with the ordinary dual Selmer space is zero.

Every $x\in RQ$ has a prescribed lift $x_{j-1}$, by multiplying $Q_{j-1}$ by its coefficient in $R$. A global lift $z(x)$ to level $j$ without local constraints exists. Indeed the obstruction is in $H^2(K,V)$ and vanishes locally by Section 1 and strictness at $r$. The everywhere locally trivial $H^1(K,V)$ is zero. A nonzero class restricts to a nonzero homomorphism on $G_{K(V)}$ since the CM image over $K$ has order prime to $p$, and this homomorphism is detected by a Frobenius with trivial action on $V$. Duality and the Weil pairing give the required degree-two vanishing.

Choose local reference lifts $z_v^0(x)$ finite away from $r$ and zero at $r$. Write
$$
         z(x)_v-z_v^0(x)=T^j X_v(x),\qquad
                             X_v(x)\in H^1(K_v,V).
$$
The right side means the cohomology map induced by the top inclusion. Form the bilinear obstruction on $RQ$
$$
                         H_j(x,y)=\sum_v\langle X_v(x),y_v\rangle_v .
                                                                  \tag{4}
$$
Only finitely many terms contribute, by unramifiedness outside a finite set. The ambiguities in the ordinary preimages away from $r$ are finite by Section 1, and $y_r=0$. The same observations handle changing reference lifts. Changing the global lift adds a global pairing, hence zero. This proves well-definedness and bilinearity.

There are three identities
$$
 \begin{split}
             H_j(x,y)&=(-1)^{j+1}H_j(y,x),\\
 H_j(\iota x,\iota y)&=(-1)^j H_j(x,y),\\
             H_j(a x,y)&=H_j(x,\bar a y),\qquad a\in R ,
 \end{split}                                                       \tag{5}
$$
where $\iota$ acts on $RQ$ by conjugating the scalar. For the first identity apply global reciprocity to $z(x)$ and $z(y)^*$ with mutually inverse characters. The reference terms pair to zero by Section 1 and the zero condition at $r$. The product of two correction terms is zero. The coefficient of $T^j$ is exactly $H_j(x,y)+(-1)^jH_j(y,x)$. For the second identity apply $J$ to all choices, using $JQ_{j-1}=Q_{j-1}$, the factor $(-1)^j$ on the top coefficient and invariance of local pairings under field transport. The last identity is the CM adjoint for the Weil pairing, since the prescribed lifts are $R$-linear.

These identities force $H_j=0$. For odd $j$, symmetry and the conjugation sign kill the diagonal at $Q$ and the CM adjoint kills $H_j(Q,\lambda Q)$ by symmetry. For even $j$, skew symmetry kills the diagonal and the conjugation sign kills $H_j(Q,\lambda Q)$. The remaining entries follow by the same adjoint relation.

We may take the preimage $X_r(x)$ finite by (3). Apply the local prescription criterion to the cosets of the $X_v(x)$ modulo ordinary Kummer spaces. Equation (4) gives zero against the full dual Selmer space $RQ$ by R2002. Subtract the top inclusion of a global class realizing those cosets from $z(x)$. For $x=Q$ this gives a lift finite outside $r$, as claimed. Averaging with its image under $J$ keeps the prescribed lower lift. In particular
$$
                                 F_r q_j=(-1)^j q_j .            \tag{6}
$$

## 3. Uniqueness of the local vector

The freedom in the global lift includes classes allowed to be ramified at $r$. We show that this freedom cannot change (3) when a strict lift exists at the preceding level.

For $0\le h\le m-3$, write $\kappa(g)=(1+T)^{\chi(g)}$ and
$$
               d_+(g)=\frac{\kappa(g)-1}{T},\qquad
               d_-(g)=\frac{\kappa(g)^{-1}-1}{T}
                                              \quad\bmod T^{h+1}.
$$
These are polynomials obtained before truncation, using lifts of $\chi(g)$ to integers. The expressions are independent of those lifts, since changing an exponent by $m$ changes the numerator by a multiple of $T^m$. Locally each $d_\pm$ is a cocycle in its corresponding deformation. For $H^1(K_r,V_h)$ the two coordinates are
$$
       S_h(x)=d_+ x,\qquad U_h(f)=T^h\operatorname{unr}(f),
                                 \qquad x,f\in V .               \tag{7}
$$
Here $\operatorname{unr}(f)$ sends arithmetic $r^2$-Frobenius to $f$. For $h=0$ this is the decomposition into the $\bar\chi$ and unramified directions. For $h\ge1$, projection to the residual class of a lift must lie in $\bar\chi V$. Indeed already the degree-one lifting obstruction is cup product with $\bar\chi$, whose kernel on ordinary local cohomology is exactly that subspace by local duality. The displayed cocycles supply all these residual values. The kernel of projection to the residual level is the image of multiplication by $T$ from level $h-1$. That map kills the $S$ coordinate since $T d_+ x=(\kappa-1)x$ is a coboundary, and carries $U_{h-1}(f)$ to $U_h(f)$. This proves (7) by induction, with independence by (3). In this notation
$$
            JS_h(x)=S_h(-F_r x),\qquad
                    JU_h(f)=U_h((-1)^h F_r f).
$$
For the first identity use the inversion of the character and $T$ times the ramified direction being zero in cohomology.

Under the pairing with the inverse character the two $U$ spaces are orthogonal. The $S$ spaces are also orthogonal in the stated range. In fact the scalar cup product of $d_+$ and $d_-$ on a pair of arguments $g,k$ is
$$
                     d_+(g)\kappa(g)^{-1}d_-(k)
                          =-d_-(g)d_-(k).
$$
It is the coboundary, with trivial action, of
$$
                  g\longmapsto\frac{d_-(g)+\bar\chi(g)}{T}.
$$
This last division is made before truncation. It is independent of the exponent lift because $h\le m-3$, and the identity follows by expanding the product of the two inverse characters. The operation $*$ sends $d_+$ to $-(1+T)d_-$, so the same orthogonality holds against the starred $S$ space. The mixed pairings in the coefficient of $T^h$ are the ordinary singular and finite pairings, since $d_+\bmod T=\bar\chi$.

Suppose there are strict lifts of $Q$ through level $h$ finite outside $r$, beginning at $q_0=0$. We claim that **every** global class in $H^1(K,V_h)$ finite outside $r$ has at $r$ only an $S_h$ component. Prove this by induction on $h$. First the local image intersects $U_h(V)$ trivially. At $h=0$ this follows because such a global class would be in $R Q$ and $b_r=0$. At $h>0$, a class with purely $U_h$ value reduces to a member of $R Q$. Subtract a multiple of the strict lift at level $h$. The difference is $T$ times a class at level $h-1$, still finite outside $r$ by the split test of Section 1. By induction its local image at $r$ is killed by $T$.

Thus the local image is a graph over a subspace of $S_h(V)$. That subspace is stable under $R$ and $J$. It is zero or all of $V$, since $V$ is free of rank one over $R$, and the two lines for the split algebra are interchanged by $F_r$. If it is all of $V$, write the graph as $S_h(x)+U_h(a x)$ for $a\in R$. Stability under $J$ gives
$$
                             -a=(-1)^h\bar a.
$$
Global reciprocity applied to two such classes, the second starred, gives isotropy of the local image at $r$, since all other places are finite. In the coefficient of $T^h$ the mixed terms are
$$
             (-1)^h \langle x,a y\rangle_r+
                             \langle y,a x\rangle_r .
$$
The coordinate pairing is a nonzero scalar multiple of the Weil pairing by R2002. Hence $\bar a=(-1)^h a$. In odd characteristic the two relations imply $a=0$. This proves the claim, including the base case.

Two lifts through level $j$ of the same residual $Q$, finite away from $r$ and strict through level $j-1$, differ by $T$ times a class at level $j-1$ finite outside $r$. Applying the claim with $h=j-1\le m-3$ shows that their values at $r$ coincide. This proves uniqueness of $q_j$ without any assumption on $c_p$. If $q_j=0$, the lift furnished in Section 2 is strict and the construction can continue.

## 4. An actual polynomial of Kummer points

For $j\le m-2$ put
$$
                  \mathcal D_{r,j}
                    =\sum_{k=0}^{j} T^k D_r^{(k+1)} .
$$
Let $s\ne r$ be a fresh auxiliary. Over $H_{crs}$ use the Kummer image, with coefficients in $D_j$, of the point polynomial
$$
             \tfrac16\,\mathcal D_{r,j}D_s^{(1)}W_{2,rs}.
                                                                  \tag{8}
$$
All point coefficients are taken modulo $p$. On this splitting field the coefficient module is the constant deformation of $V$ in the $T$ direction. Equation (2) of R2003 gives
$$
        (1+T)\sigma_r\mathcal D_{r,j}D_s^{(1)}W_{2,rs}
                   =\mathcal D_{r,j}D_s^{(1)}W_{2,rs}
                                                      \pmod p .
$$
Here the initial norm is zero and every binomial correction is zero since $k+1<m$. The expression is invariant under $\sigma_s$ and the old torus as well. Thus (8) gives a class
$$
                        \Gamma_{rs,j}\in H^1(K,V_j)
$$
for the **positive** deformation character. Inflation–restriction applies because $V(H_{crs})=0$. Its residual class is exactly $\gamma_{rs}$. Outside $r,s$ it satisfies the finite conditions of Section 1 by restriction to this unramified splitting field at good places. At bad places the local group vanishes.

Now suppose all lower derivatives $\beta_r^{[k]}$, $1\le k\le j$, have descended and vanished, so $\beta_r^{[j+1]}$ descends by R2003. At $s$ the deformation character is trivial. Its singular coordinate on (8) is
$$
              \partial_s\Gamma_{rs,j}
                   = T^j\,\tau_{d_{2,s}} F_s\,
                                  a_s(\beta_r^{[j+1]}).           \tag{9}
$$
To see this on each coefficient, apply $\sigma_s-1$ to (8). The result is $s+1$ times the same expression with $D_s^{(1)}$ removed. The correcting division is therefore multiplication by $(s+1)/p$ on that point, without any ambiguity from $p$-torsion in the ring class field. The local character is trivial on the decomposition group at $s$. On reduction the old isomorphisms give $\tau_{d_{2,s}}F_s$ times the corresponding $A$-point at conductor $90r$, term by term as in (13) of R1996. This gives the ordinary finite evaluation with precisely that transport. The lower coefficients are zero by hypothesis. The whole localization in (9) has zero projection to $V_{j-1}$ for $j\ge1$, since the restriction of each coefficient in (8) to the totally ramified extension has zero Kummer class locally. Indeed the $s$-weights sum to $s(s+1)/2$ and all their quotients coincide on reduction. Thus every unramified lower coefficient is zero.

At $r$ only the residual singular value of (8) will be needed. It is
$$
          \partial_r\gamma_{rs}
                   = \tau_{d_{2,r}} F_r\, a_r(\beta_s)           \tag{10}
$$
by R1996. Formula (9) never replaced the repeated singular value at $r$ by a first-order formula.

## 5. The two local contributions and the leading coefficient

Proceed by induction in $j$. For $j=0$, (2) is (1) of R2002. If $q_0,\ldots,q_{j-1}=0$, the earlier cases of (2) give all the lower vanishings needed for Section 4.

Pair $\Gamma_{rs,j}$ by global reciprocity with $[v]Q_j^*$ for any $v\in R$. Only $r,s$ can contribute. At $s$ the first argument is in the top coefficient by Section 4, so the second argument uses only $v b_s$. At $r$ the second argument is the top unramified coefficient $(-1)^j T^j [v]q_j$, so the first uses only (10). The resulting equality is
$$
 \begin{split}
 0={}&\big\langle\tau_{d_{2,s}}F_s\,
                    a_s(\beta_r^{[j+1]}),[v]b_s\big\rangle_s\\
     &+(-1)^j \big\langle\tau_{d_{2,r}}F_r\,
                    a_r(\beta_s),[v]q_j\big\rangle_r .             \tag{11}
 \end{split}
$$
All transports here are those at the places chosen in R2002, with $\bar u$ in the ground residue field.

Extend $M_j,L_s$ by $R$-linearity. In applying $L_s$ to classes finite outside $r$, take the same formula on each rational coordinate, which is defined at $s$. The first term of (11) is $\operatorname{coeff}_\lambda(v L_s(\beta_r^{[j+1]}))$ by (4) of R2002. For even $j$ the second pairing without the sign is $\operatorname{coeff}_\lambda(v M_j(\beta_s))$ by (6). For odd $j$ the vector $q_j$ is negative, so the coefficient becomes $\operatorname{coeff}_1(v M_j(\beta_s))$. Indeed the positive rational coordinate pairs directly with $q_j$, the negative one transfers its $\lambda$ to the second slot by Frobenius and adjointness, and two negative vectors pair to zero. In the basis $1,\lambda$,
$\operatorname{coeff}_1(x)=\operatorname{coeff}_\lambda(\lambda x)$.
Varying $v$ in (11) therefore gives
$$
        L_s(\beta_r^{[j+1]})
          =-(-1)^j\lambda^{j\bmod2} M_j(\beta_s).                \tag{12}
$$

Put
$$
         P(M_j)=\xi c_p
                    \bigl(M_j(P_1)P_2-M_j(P_2)P_1\bigr).
$$
The alternating formula of R2002 gives $M_j(\beta_s)=-L_s(P(M_j))$. Thus (12) proves (2) after applying every fresh row $L_s$. This detects equality in global cohomology, even before knowing that the repeated class is finite at $r$. Indeed either nonzero rational coordinate of the difference can be detected simultaneously with $Q$ by Section 7 of R1996 at a fresh $s$, giving a nonzero row value by (3) of R2002. This completes the induction.

## 6. Consequences and signs

Suppose $q_j$ is the first nonzero entry, with $j\le m-2$. By the opposite Frobenius lines in (1), the repeated class is nonzero exactly when $c_p\ne0$ and $a_r$ is nonzero on the rational plane of $P_1,P_2$. In that case the coefficient of the indicated alternating vector is a unit in $R$, also for split $p$. If all $q_0,\ldots,q_{m-2}$ vanish, all the indicated derivatives through index $m-1$ vanish. The proof does not require existence of an entry of either kind.

There is no opposite sign forced by conjugating (2). For a pure derivative of index $j+1$, inversion of the auxiliary generator on the binomial weights gives the leading coefficient $(-1)^{j+1}$ times the original weight, plus lower weights. This follows by expanding $(1+T)^{-a}$ in the binomial basis, valid also for indices at least $p$ by integral substitution of $(1+T)^{-1}-1$. Changing an exponent by $r+1$ does not affect these coefficients modulo $p$ through index $m-1$. The norm and the preceding vanishing derivatives remove all lower terms and origin changes. The old scalar $m_0\in K^\times$ of (7) of R2002 therefore requires conjugation by $(-1)^{j+1}m_0$ on the class. Since $\bar\xi=-m_0\xi$ and $\bar\lambda=-\lambda$, (2) has exactly this sign.

The coefficients $q_j$ come solely from the rank-one companion and its strict lifts. Although (2) identifies the same scalar in all these tests, it does not show $c_p\ne0$ for infinitely many study primes.
