# Dyadic depth and an explicit wild test for the common Eisenstein field

**Proved.** In case 2 of [the excess-order reduction](R2119-excess-central-orders-at-all-original-points-outside-two-aligned-quadratic-families.md), write $K=D=M=\mathbf Q(\sqrt{-3})$ and $J=1728-3u^2$. Then
$$
          v_2u=3,\qquad v_2 J\in 3\mathbf Z,\qquad v_2J\ge12 .
$$
The original projective $p$-field is unramified at two, whereas the binary image has inertia of order three there. Put
$$
                 A=(u-24)/(u+24),\qquad B=J.
$$
The two wild restrictions at three in that reduction are, up to inversion, those of the two Kummer classes $A,B$ over $M$ respectively. In particular the exact condition on the excluded noncube at three is
$$
     [B]\ne0,\quad [B]\notin\mathbf F_3[A]
         \quad\text{in }\mathbf Q_3^\times/\mathbf Q_3^{\times3}.   \tag{1}
$$
Here the condition includes a trivial first class. The following is an explicit test.

* If $v_3u=0$, (1) always holds.
* Otherwise $u=3z$, $z$ a three-adic unit. Change the sign if necessary to have $T=z-8$ divisible by three and $U=z+8$ a unit. If $3\nmid v_3T$, (1) is equivalent to $U\not\equiv\pm1\bmod9$. If $3\mid v_3T$, (1) is equivalent to $[T]=[U]\ne0$.

## 1. The two-adic bound

At two the field $K$ is inert and $J$ is integral by the denominator bound for exceptional points. If $J$ is a unit, the potentially good ordinary special fibre has only sign automorphisms, so projective inertia is trivial. In this situation the trace of a Frobenius lift on the $p$-torsion is, up to sign, an ordinary trace over $\mathbf F_2$: the good special fibre is isomorphic over the algebraic closure to one over $\mathbf F_2$ and the descent isomorphism differs by a sign. Such a trace is odd of absolute value at most two. But the lift acts outside the nonsplit torus, hence has trace zero modulo $p$. Thus $v_2J>0$.

Since $3\mid v_2 J$, the number $J$ is a cube in $\mathbf Q_2$ by Hensel on the units. Write $t^3=J$ locally. The group on the three pairings of the three-lines is then the unramified group of order two from $M_2/\mathbf Q_2$. Thus projective three-inertia lies in the Klein four group of double transpositions and identity. It is cyclic: both the projective three-inertia and the projective $p$-inertia identify with the same group of automorphisms of the good special fibre modulo sign. Indeed the potentially good inertia action is through automorphisms of that fibre, and the action on full prime-to-two level at least three is faithful. A scalar in this inertia action has determinant one and so is a sign. The $p$-image of inertia lies in the cyclic rotations since $K$ is unramified.

Consequently Frobenius centralizes the inertia on the four lines. Its image in the pairing group is the transposition fixing the pairing from $t$. A transposition in the pairing group fixes just one nonidentity element of the normal Klein four, namely the double transposition within those two blocks (the three elements are naturally indexed by pairings). Hence inertia fixes the two blocks **individually**. By the block-sum calculation of [the opposite-direction theorem, §1](R2119-prescribed-positive-central-zeros-from-the-two-opposite-ternary-directions-of-a-rational-cube.md), valid also locally, the square class
$$
                         P=t^2+12t+144
$$
must be unramified or trivial.

Integrality makes $u$ two-integral. Valuations $0,1,2$ are impossible since they give $v_2J=0,2,4$. Thus $x=t/4$ is integral. If $v_2u\ge4$, then $x^3=27-3(u/8)^2\equiv3\bmod4$, giving $x\equiv3\bmod4$. But then $P/16=x^2+3x+9\equiv3\bmod4$, ramified. Therefore $v_2u=3$. This forces $v_2J\ge9$ since odd squares are one modulo eight. If $v_2J=9$ then $x\equiv2\bmod4$ and again $P/16\equiv3\bmod4$. This proves the claimed lower bound.

In fact $4\mid x$. Over $M_2$ apply the same sum calculation to all three roots $t\zeta_3^i$. Their three square classes are
$$
                 x^2\zeta_3^{2i}+3x\zeta_3^i+9\equiv1\bmod4 .
$$
Each is unramified or trivial: for $1+4a$ one adjoins a root of $X^2+X-a$ with unit discriminant. Thus inertia fixes the blocks in every pairing individually, hence fixes the four three-lines. By the common inertia identification the projective $p$-image is unramified as well.

## 2. Recovering the first cubic

Take a short equation $y^2=x^3+a x+b$ with $\Delta=-3h^2$, $h\in\mathbf Q^\times$. Choose the sign of $h$ to have $c_6=3hu$, possible since $c_6^2=\Delta(J-1728)$. Then the Cardano radical for the binary equation has cube
$$
       -b/2+\sqrt{b^2/4+a^3/27}
             = (c_6+72h)/1728=h(u+24)/576 .
$$
The other radical has product $-a/3$ with the first. Since $c_4^3=-3Jh^2$, the class of $h$ modulo cubes equals that of $-3J$. Substitution of $J=-3(u-24)(u+24)$ gives precisely $[A]$, since the discarded factor is $(u+24)^3/64$. Thus the binary splitting field over $M$ is $M(\sqrt[3]A)$, by Cardano and the inverse Fourier sums of the roots. At two the two terms $u/8\pm3$ have valuations one and $v_2J-7$ in some order. Hence $v_2 A=\pm(v_2J-8)$ is prime to three. This proves the assertion about binary inertia.

At three, potentially good reduction again holds. The wild subgroup acting on the good fibre is a three-group. Its images on binary torsion and on projective $p$-torsion have exactly the same kernel: the kernels of reduction from the two-adic and $p$-adic Tate modules are respectively pro-two and pro-$p$, and the further scalar kernel for determinant one has order at most two. The Tate-module actions of the automorphism group are faithful. Thus its order-three character on the rotation group, when nontrivial, is the one from $A$ up to inversion. The ternary pairing character is the one from $B$ by the resolvent.

The map from rational local cube classes to characters of wild inertia over $M_3$ is injective. A class becoming a cube over a quadratic extension was already a cube by norm. Any remaining nontrivial class gives a splitting field of group $S_3$ over $\mathbf Q_3$ with the quadratic acting by inversion. If it were trivial on wild inertia, the cyclic cubic over $M_3$ would be unramified. Such an extension is obtained by base change from the unramified cubic of $\mathbf Q_3$, giving abelian group over $\mathbf Q_3$, impossible. This proves (1), including the case of a zero first character.

## 3. The local test

At three $u$ is integral. If it is a unit then $v_3B=1$ and $A$ is a unit, giving (1). If $9\mid u$, $B$ is a cube since $B=12^3(1-(u/24)^2)$ with the second factor in $1+9\mathbf Z_3$. In the remaining case $[A]=[T]-[U]$ and $[B]=[T]+[U]$. When $3\nmid v_3T$, the two classes are independent exactly when the unit $U$ is not a cube, and $[A]$ cannot vanish. The unit criterion is reduction modulo nine since cubing sends $1+3\mathbf Z_3$ onto $1+9\mathbf Z_3$. When $3\mid v_3T$ both classes lie in the one-dimensional unit line, so (1) requires $[A]=0$ and $[B]\ne0$. This gives the last stated test.
