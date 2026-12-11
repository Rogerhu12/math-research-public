# Genuine ternary Hecke blocks and rational Mordell points for the second aligned family

**Proved.** Keep B2 and the actual level-six points $R_H$ of [the sextic trace construction](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md). The present assertions hold for both $p\equiv5$ and $11\pmod{12}$. Write
$$
 \begin{gathered}
 n=p+1=3^e m,\qquad 3\nmid m,\qquad
 M=\mathbf Q(\omega),\quad J=t^3=1728-3u^2,\quad Y=u/24,\\
 U=\mathbf Q(t),\quad T=MU,\qquad
                  \kappa=\left[(Y-1)/(Y+1)\right].
 \end{gathered}
$$
Let $L$ be the actual projective $p$-field, so $\operatorname{Gal}(L/M)=C_n$.

Partition the actual $p$-lines into the $3^e$ orbits $B_j$ of its subgroup $C_m$, and put
$$
                             S_j=\sum_{H\in B_j}R_H .
$$
Then every $S_j$ is nonzero. Every $S_j$ has infinite order whenever either of the following holds.

* The original rational $J$ is nonintegral.
* The original $J$ is integral and
  $$
                            h(J)>6p\log m+Cp                       \tag{1}
  $$
  for an absolute constant $C$.

In particular $h(J)>6p\log p+Cp$ is a sufficient integral threshold.

When $e=1$, let $k_p\in\mathbf Q^\times$ represent the cubic character of the actual $p$-Cartan field, so its unique cubic subextension over $M$ is $M(\sqrt[3]{k_p})$. Under either sufficient condition above, at least one of the two curves
$$
                     y^2=x^3+\xi^2,\qquad
                     \xi=J^2 k_p\ \text{or}\ J^2/k_p                \tag{2}
$$
has a rational infinite-order point constructed from the same three blocks. More precisely, for at least one of these two values there are rational $a,b$ with
$$
                             b^2=1+\xi a^3,                        \tag{3}
$$
and $(\xi a,\xi b)$ is that infinite-order point. Changing the representative $k_p$ by a cube only changes the displayed coordinates.

## 1. The exact field of the blocks

Choose a real $p$-line fixed by complex conjugation $s$. It exists because complex conjugation has two distinct eigenlines in characteristic $p$. Write $C_n=\langle c\rangle$, and take $B_0$ to be the orbit of this line under $\langle c^{3^e}\rangle=C_m$. Let
$$
              F_0=L^{C_m\rtimes\langle s\rangle},\qquad
              L_e=L^{C_m}.
$$
Then $[F_0:\mathbf Q]=3^e$, its normal closure is $L_e$, and $MF_0=L_e$. The field $L_e/M$ is cyclic of degree $3^e$.

The [explicit wild test](R2119-dyadic-depth-and-an-explicit-wild-test-for-the-common-eisenstein-field.md) proves
$$
                            T\cap M(E[2])L=M.                      \tag{4}
$$
Indeed the cubic character of $T$ is nonzero on wild inertia at three and is outside the line of the binary character. Every cubic character of the other compositum has its wild restriction in that line. At two the binary cubic is ramified and $L/M$ is unramified, so also $M(E[2])\cap L=M$. Consequently the binary cubic stays nontrivial after adjoining $TL$.

Take the real cube root $t$. The compositum $UF_0$ is contained in the fixed field of $s$ in $TL_e$, and
$$
                              [UF_0:\mathbf Q]=3^{e+1}.
$$
The point $S_0$ is in $A_1(UF_0)$, where $A_1$ denotes $y^2=x^3+1$. Its conjugates are the other $S_j$. The index-six correspondence gives
$$
                              \sum_{j=0}^{3^e-1}S_j=O.             \tag{5}
$$
This is the vanishing total Hecke trace proved in the sextic trace construction.

The independent necklace generator $\tau$, with $\tau(t)=\omega t$, acts by
$$
                                  \tau S_j=[\omega^{-1}]S_j.        \tag{6}
$$
This is the determinant reversal at three under the actual degree-$p$ isogeny, with the same labels as in that construction.

## 2. The cubic Kummer class excludes zero

The function $y-1$ on $A_1/M$ gives the $(1-\omega)$ Kummer map, with its usual extended value at the order-three points. Transport of the actual oriented binary marking gives
$$
                   [y(R_H)-1]=\kappa^2
$$
over the field of the kernel and $T$. Corestriction on a block now gives
$$
                           \delta_{1-\omega}(S_j)=\kappa^{2m}
                                          \quad\text{over }TL.    \tag{7}
$$
The binary cubic does not become trivial in $TL$ by (4) and its dyadic ramification. As $3\nmid m$, the class in (7) is nonzero. Thus $S_j\ne O$, without any height assumption.

## 3. The possible torsion is explicit

Every completion of $TL$ at two is $M_2=\mathbf Q_2(\omega)$. In fact $J$ is a cube in $\mathbf Q_2$, the projective $p$-field is unramified there, and its Frobenius is outside the Cartan, hence has projective order two. After passing to $M_2$ its local extension is trivial.

The torsion subgroup of $A_1(M_2)$ is
$$
                         A_1[2]\oplus\{O,(0,1),(0,-1)\}.            \tag{8}
$$
Here is a direct local verification. Over $M_2(\sqrt[3]2)$ the substitutions
$$
                      x_1=\sqrt[3]4\,x,\qquad y_1=2y+1
$$
identify $A_0\colon y^2+y=x^3$ with $A_1$. The curve $A_0$ has good reduction, its $\mathbf F_2$ trace is zero, and its squared Frobenius is $[-2]$. The residue field after this totally ramified cubic extension remains $\mathbf F_4$. Thus every prime-to-two torsion point over this extension has order dividing three. On $A_1$ the other three-torsion would require $x_1^3=-4$, impossible in the unramified field $M_2$. Its only rational three-torsion there is the displayed subgroup.

For the two-primary part, the full two-torsion is defined over $M_2$. The point $(-1,0)$ has rational two-isogeny descent value $3$, which is nonsquare in $M_2$, so it has no half there. The automorphism $[\omega]$ permutes the three nonzero two-torsion points, excluding halves of all of them. This proves (8).

All the points in (8) are already defined over $M$. If any $S_j$ were torsion, the independent generator $\tau$ would fix it. Equation (6) would then put it in the kernel of $1-\omega$. Together with (7), this gives the exact alternative
$$
                                  S_j=(0,1)\ \text{or}\ (0,-1).     \tag{9}
$$

## 4. A true pole excludes the torsion alternative

At a true pole $q$ of the original $J$, one has $q\ne2,3,p$. The exclusion at two and three follows from the original pole restriction, and at $p$ the potentially multiplicative representation would give a split projective inertia of order $p-1$, incompatible with this nonsplit normalizer for $p>37$.

The Tate uniformization shows that all cyclic $p$-quotients $E/H$ still have negative $j$-valuation at $q$. Therefore every
$$
                              x(R_H)=-\sqrt[3]{j(E/H)}/12
$$
has negative valuation. On $A_1$, which has good reduction at $q$, each $R_H$ reduces to $O$, so their sum $S_j$ does too. Neither of the points in (9) reduces to $O$. Thus each block has infinite order whenever $J$ is nonintegral.

## 5. The archimedean threshold for integral J

Use the fixed translation-invariant metric on the complex elliptic curve $A_1(\mathbf C)$. There is an absolute small cusp neighborhood in which the original Tate parameter satisfies
$$
                                  |q|\le C_0/|J|.
$$
The cyclic $p$-quotients have Tate parameters $q^p$ and $\zeta_p^i q^{1/p}$. Under (1), all these parameters are in that neighborhood after increasing the absolute constant $C$. The uniform invariant expansion gives
$$
             |j(E/H)|\ge c/|q_H|,\qquad
             |x(R_H)|\ge c'|q|^{-1/(3p)} .
$$
On the fixed Weierstrass curve, the local parameter at $O$ and its complex logarithm yield
$$
                      d(R_H,O)\le C_1|x(R_H)|^{-1/2}
                                    \le C_2|q|^{1/(6p)} .
$$
This estimate is uniform in all markings, whose different choices only change the coordinate by the fixed CM automorphisms. Addition is Lipschitz in this flat metric, so
$$
                            d(S_j,O)\le C_2m|q|^{1/(6p)}.
$$
Both nonzero points in (9) have a fixed positive distance from $O$. The last upper bound is smaller than that distance if
$h(J)>6p\log m+Cp$, proving the integral assertion.

## 6. Three blocks give rational Mordell points

Suppose $e=1$. Choose $\sigma$ so that $\sigma S_j=S_{j+1}$ and a real
$v=\sqrt[3]{k_p}$ with $\sigma v=\omega v$. Put
$$
 \begin{split}
       W_+&=S_0+[\omega]S_1+[\omega^2]S_2,\\
       W_-&=S_0+[\omega^2]S_1+[\omega]S_2 .
 \end{split}
$$
By (5),
$$
                                   W_++W_-=3S_0.                   \tag{10}
$$
Under the stated pole or height hypotheses $S_0$ has infinite order, so at least one of the two points in (10) has infinite order.

Their two cyclic actions are
$$
 \tau W_\pm=[\omega^{-1}]W_\pm,\qquad
 \sigma W_\pm=[\omega^{\mp1}]W_\pm .
$$
Complex conjugation sends the index $j$ to $-j$ and $\omega$ to $\omega^{-1}$, so it fixes each $W_\pm$. For a nontorsion choice these actions imply
$$
                        x(W_\pm)=a t^2v^{\mp1},\qquad
                        y(W_\pm)=b,\qquad a,b\in\mathbf Q.
$$
The equation of $A_1$ is consequently (3) with $\xi=J^2k_p^{\mp1}$.
Scaling gives the rational point in (2), and preserves infinite order.

The coefficients $\xi$ in (2) vary with the original point and its actual projective field. No fixed-rank theorem for those curves is assumed. The remaining integral interval below (1), and any stronger use of these simultaneous actual points, remain open.
