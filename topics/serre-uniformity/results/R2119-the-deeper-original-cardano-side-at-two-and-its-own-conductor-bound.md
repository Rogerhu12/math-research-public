# The deeper original Cardano side at two and its own conductor bound

**Proved.** Assume $J=j(E)$ integral and non-CM, with the true nonsplit-normalizer and binary sign fields both $M=\mathbf Q(\zeta)$, $\zeta=\zeta_3$, at a sufficiently large exceptional $p$. Use exactly the normalization and order of [the two Cardano sides and the true symplectic sign](R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md):
$$
 E[p]\simeq A_b[p],\quad A_b:Y^2=X^3+b^2,\quad
 \Delta=-3s^2,\quad[s]\in\{[1],[-3]\}\subset\mathbf Q^\times/\mathbf Q^{\times2},
 \quad U=8+c_6/(9s),\quad V=8-c_6/(9s).
$$
The two choices of sign of $\sqrt{-\Delta/3}$ are distinguished by their squareclasses in $M$; the displayed $s$ is a square there. Neither a global two-division congruence with $A_b$ nor a global four-division congruence is imposed. Let $R_x=\prod_{q\ge5,\ q\ne p,\ 3\nmid v_qx}q$. Write $j_2=v_2J$.

**Theorem.** One has $j_2\ge13,\ v_2U=4,\ v_2V=j_2-4$. If $3\nmid j_2$, then for every $\eta>0$
$$
                           p\ll_\eta (1+R_V)^{1+\eta}.               \tag{1}
$$
Only the **deeper** factor on the original curve occurs on the right. More generally, for every $x=Zb^h,\ h=0,\pm1$, the remaining residue in the [reciprocal Cardano theorem](R2119-a-reciprocal-cardano-character-with-the-quadratic-twist-by-minus-one-at-an-original-eisenstein-prime.md) is explicitly $0$ for $Z=U$ and $1$ for $Z=V$:
$$
 p\ll_\eta(1+R_x)^{1+\eta}
 \quad\text{unless}\quad
 e_x=v_3 N(A_x)\ {\rm odd},\quad
 W_3(A_x)(-3/R_x)=+1,\quad
 v_2(4^{1-h}x)\equiv{\bf1}_{Z=V}\pmod3.                           \tag{2}
$$

## The orientation on a genuine four-frame

Choose a basis $P,Q$ of the four-torsion, writing $e_1,e_2,e_3$ for the $X$-coordinates of $2P,2Q,2P+2Q$ on a rational short equation. Use the orientation
$$
 \delta=4(e_1-e_2)(e_2-e_3)(e_3-e_1)=s d_0,\qquad d_0=1+2\zeta=\sqrt{-3}.
$$
It can always be achieved by reordering the binary frame. Write $R=\left(\begin{smallmatrix}0&-1\\1&-1\end{smallmatrix}\right)$, so $R$ induces the cycle $e_1,e_2,e_3$ in that order. On the preimage $H$ of $A_3$ at level four let the inflated cubic character satisfy $\rho(R)=\zeta$.

The resolvents $L=e_1+\zeta e_2+\zeta^2e_3,\ L'=e_1+\zeta^2e_2+\zeta e_3$ have
$$
 L^3=(c_6+72s)/64,\qquad (L')^3=(c_6-72s)/64 .
$$
Indeed their sum is $-27B=c_6/32$ for the constant coefficient $B$ of the short equation; their difference is $-3d_0(e_1-e_2)(e_2-e_3)(e_3-e_1)=9s/4$. Their ratio of cubes is $-U/V$. The indicated positive cycle multiplies $L,L'$ by $\zeta^{-1},\zeta$, respectively. Hence on the actual $G_M$-marking $\rho=\kappa_{U/V}$. The signed width $12p$ has true three-partition pullback $\kappa_J$. Thus the binary cubic factor $\rho$ in the pullback gives effective cubic factor $\kappa_J^{-1}\rho^{-1}=\kappa_U$, whereas $\rho^{-1}$ gives $\kappa_V$.

Here is the identification of the two depth-one quadratic lines in the same basis. On $1+2X$ the two characters have parameters $R,R^2$ via $(-1)^{\operatorname{tr}(\,\cdot\,X)}$, as follows from the unramified quadratic compact type for $\eta(4\tau)^6$ and its Frobenius conjugate. They agree on the order-three lifts at residue level before the nontrivial tame changes. The line which acts on $\sqrt{\delta}$ has parameter $R^2$. Indeed the deck element $\operatorname{diag}(-1,1)$ changes $P$ to $-P$ while keeping $Q$ fixed. For the halving of the first binary point one can choose $a_{12}^2=e_1-e_2,\ a_{13}^2=e_1-e_3$ so that
$$
 x(P)=e_1+a_{12}a_{13},\qquad y(P)=-a_{12}a_{13}(a_{12}+a_{13}).
$$
With the ordered roots these two signs are specified by $P$; negating $P$ changes both. The corresponding choices $a_{21},a_{23}$ for $Q$ are fixed. The determinant character sends $i$ to $-i$, so $a_{31}=\pm i a_{13}$ is fixed as well. Since $\sqrt\delta=\pm2a_{12}a_{23}a_{31}$, it changes sign. For $X=\operatorname{diag}(1,0)$ one has $\operatorname{tr}(RX)=0,\ \operatorname{tr}(R^2X)=1\bmod2$. This verifies the assertion on the universal frame; specialization simply restricts these marked characters. The other line has character $\chi_{-\delta}$, differing by the determinant character $\chi_{-1}$.

Embed $O_{M_2}$ in the local matrix algebra by $\zeta\mapsto R$. The conductor-two character $\chi_{d_0}$ on $1+2z$ has trace-one parameter $\zeta$, rather than $\zeta^2$. Indeed at $z=\zeta$ its value is
$(d_0,d_0)_{M_2}=(d_0,-1)_{M_2}=(3,-1)_{\mathbf Q_2}=-1$; here the two trace-one candidates give opposite results. The compact inducing line with this original parameter therefore has matrix parameter $R$. In the true source $\psi_A\widetilde\Xi^r\chi_{d_0}$ its tame value on $R$, relatively to $r=1$, is $\zeta^{r-1}$. To specify the inverse convention, use arithmetic reciprocity: the Artin symbol of the unit $\zeta$ acts on $\sqrt[3]4$ by $\zeta^{-2}=\zeta$, by the tame norm-residue formula in residue field $\mathbf F_4$. Since $A_4$ is good, the reference on inertia is $\kappa_4$, and $\Theta(\zeta)=\zeta^{-1}$. The arithmetic Galois value of the relative tame factor is thus $\zeta^{1-r}$. On the right-marking compact row one takes its inverse: the motivic CM Hecke character on a positive ideal gives the Galois value at arithmetic Frobenius, while the finite theta coefficient on a principal generator varies by the inverse of the unit idèle component, as seen by multiplying the uniformizer idèles of that principal ideal. Equivalently the compact right action on a finite theta coefficient $h(a)$ is by $h(za)$; the correction making a principal generator primary is the inverse of the unit idèle coefficient. This normalization is the same one giving $\Theta^r$ on the $p$-factor when the arithmetic unit acts on reference division by its inverse. The tame change in the compact induction is the same as this finite coefficient change; its rectifier is unchanged. At $r=1$ its value on $R$ is one (the two unmodified four-lines are quadratic). Conjugating exchanges $R,R^2$ and inverts this cubic value.

It follows that for $r=3,5$ the two true binary pullbacks, in this fixed frame, are
$$
        \chi_{-\delta}\rho^{r-1},\qquad \chi_{\delta}\rho^{1-r}.
$$
The external source factor $\chi_{d_0}$ makes the second line have residual rational quadratic twist $D=1$, because $\delta=s d_0$ and $s$ is a square over $M$. Its cubic pullback is $\rho$ for $r=0\bmod3$, hence gives $Z=U$; for $r=2\bmod3$ it gives $Z=V$. Thus the permutation in the reciprocal theorem, in precisely the order of the symplectic-sign theorem, is $r_U=0,\ r_V=2$. Substitution gives (2). A change of frame preserving the specified $\delta$ preserves these identities; changing both the primitive cubic root and its compatible CM identification conjugates the calculations together.

## The normalization of the deeper dyadic factor

At two the signed module of the normalized $E$ has inertia of order at most three by comparison with $A_b$, which becomes good after adjoining $\sqrt[3]{b/4}$ over the maximal unramified extension. By [R2102, the complete dyadic table](R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) the possibilities below 13 are now very restricted: $j_2=0$ requires splitting of two in $M$, $1,2,5,7,10,11$ are excluded, $3,6,9$ require larger inertia or a split or ramified field, and $12$ requires splitting. Values $4,8$ remain in that general table. For $j_2=4$ the equality $U+V=16$ forces $v_2U=v_2V=2$: if the two valuations differ their minimum is four. Their ratio is then a dyadic unit, hence a cube, so the true binary cubic is unramified above two. [R2079, the unramified binary row](R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md) requires $j_2\ge14$, a contradiction. For $j_2=8$ differing valuations cannot have minimum four and sum eight, while both valuations equal four would give $v_2(U+V)\ge5$. This proves $j_2\ge13$.

On any rational short equation $Y^2=X^3+A X+B$ of the normalized $E$, both $A,B$ are nonzero. Put $t=4A^3/(27B^2)$, so $J=1728t/(1+t)$. Then $v_2t=j_2-6\ge7$, as is also immediate from $t=J/(1728-J)$. There is exactly one choice $H=\sqrt{1+t}$ congruent to one modulo four; it is in fact $1\bmod 2^{j_2-7}$ and is a square in $\mathbf Q_2$.

The squareclass of $B$ is unramified at two. To see this, twist further by $B$, giving linear coefficient $AB^2$, constant coefficient $B^4$. With $Y=2 B^2Y'+ B^2,\ X=(2B^2)^{2/3}X'$, the equation becomes
$$
                Y'^2+Y'=X'^3+AB^2(2B^2)^{-4/3}X'.
$$
The last coefficient has valuation $(j_2-12)/3>0$, so this has good reduction over an extension of the maximal unramified local field of degree one or three. Both the original normalized curve and this twist therefore have inertia order at most three on the same $p$-module. Their quadratic discrepancy cannot ramify: the determinant-one cubic inertia is killed on a subgroup of odd index in each representation, and multiplying by a nontrivial quadratic inertia would give an even-order image (alternatively compare the two representations on wild inertia at two). Thus $B$ is a square in the unramified quadratic $M_2$.

Now $\Delta=-432B^2(1+t)$. Of $12BH,-12BH$ it is the **second** that is a square in $M_2$: $B,H,-3$ are squares there, while $-1$ is not. By the global sign convention $s=-12BH$ locally. Since $c_6=-864B$, we obtain
$$
           U=8(1+H^{-1}),\qquad V=8(1-H^{-1}).
$$
Thus $v_2U=4,\ v_2V=j_2-4$, as asserted; in particular the order agrees with the true symplectic-sign theorem even on the additive dyadic branches. If $3\nmid j_2$, the necessary missing residue for $x=V,\ h=0$ in (2) would require $2+j_2-4\equiv1\bmod3$, or $3\mid j_2$. This proves (1).

## Further unit tests on the good dyadic branch

If $3\mid j_2$, the original cyclic inertia of order at most three has trivial projectivization: a nontrivial cubic inertia acts faithfully on the three-partition of the three-torsion, whose local field is $M_2(\sqrt[3]J)$, as in R2102. Such inertia is then trivial. Thus $A_b$ has good reduction at two and $v_2b=2\bmod3$. Conversely good reduction implies $3\mid j_2$ since $j(E)=c_4^3/\Delta$ on a good model. In (2) the dyadic valuations are now $0$ on $U$ and $1$ on $V$ for every $h$; the residual dyadic tests all hold in the necessary direction. The congruence $U/16\equiv1\bmod 2^{j_2-8}$ follows from the exact formulas above. By itself it does not change this conclusion about the cubic unit classes: all rational dyadic units are cubes.

There is a further consumer using the two original labels together, including this good dyadic branch. Write $u=U/2,\ v=V/2$, so $u+v=8,\ [uv]=[J/4]$ in rational cube classes. Suppose that, for a sign $\tau=1$ or $-1$,
$$
             [b]=[\xi(uv)^\tau],\qquad
     3\mid v_q\xi\quad(q\nmid6p),\qquad
                 \xi\in\mathbf Q_3^{\times3}.                       \tag{3}
$$
For each of $z=u,v$ separately one has
$$
 z\notin\mathbf Q_3^{\times3}\quad\text{or}\quad
 \left(\frac{-3}{R_{2z}}\right)=-1
     \qquad\Longrightarrow\qquad
             p\ll_\eta(1+R_{2z})^{1+\eta}.                           \tag{4}
$$
In particular it applies when $b=(uv)^{-1}$ modulo cubes, and also when
$b=uv/(4p^\sigma)$ modulo cubes with $(p+1)/3\equiv\sigma=\pm1\bmod3$: here $4p^\sigma$ is a local cube at three because $p=3n-1$ gives $[p]_3=n[2]_3$ and $\sigma n=1\bmod3$. The second case uses only a unit supported at $2,p$. These are, in particular, the [two global-cube degeneracies](R2119-reciprocal-cubic-splitting-on-the-two-actual-supports-and-the-two-rational-mordell-targets.md) of the classes $D=Jb/4,\ e=4^n p\,(J/(4b))^{-n}$ when $3\nmid n$. At $3\mid n$ only the first can degenerate, since then $[e]=[p]$.

To prove (4) apply (2) at $x=2z$ on its own side and at $x'=2z'b^{-\tau}$ on the other, where $zz'=uv$. At three the latter class is $2/z$, and away from $6p$ its valuations modulo three are the negatives of those of $2z$. Hence the two actual prime products and their quadratic symbols are identical. If $v_3z\ne0\bmod3$, the two signs $W_3(A_{2z}), W_3(A_{2/z})$ are opposite by the explicit ternary table: a valuation one class gives minus, a valuation two class gives plus. One of the two rows therefore passes. If $v_3z=0\bmod3$ and $z$ is not a cube, its remaining 3-adic unit class is one of $2,4$. One of $2z,2/z$ is then a cube, giving an even ternary conductor in (2). Finally if $z$ is a cube, both classes at three are $2$, of sign $+1$; the negative quadratic symbol gives the bound. This proves (4) with one and the same $R_{2z}$. Each unbounded radical in the conclusion is an original factor, irrespective of the size of the other one.

To locate the cubic hypothesis in (4), the original binary comparison at three gives $[b]_3=[u/v]_3^{\pm1}$ by the inertia and Frobenius argument in the reciprocal theorem. Under (3) this implies that at least one of $u,v$ is a 3-adic cube: equality of $\pm(u+v)$ and $\pm(u-v)$ in the additive notation for cube classes kills either $2u$ or $2v$. If the binary cubic ramifies locally, precisely one is a cube and (4) unconditionally pays the radical of the other factor. Where the original ternary and quadratic signs permit a small product on the good dyadic branch and (3) fails, (1) does not remove that possibility.
