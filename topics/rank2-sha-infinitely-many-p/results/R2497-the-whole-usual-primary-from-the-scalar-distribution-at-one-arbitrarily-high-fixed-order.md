# R2497 — The whole usual primary from the scalar distribution at one arbitrarily high fixed order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-whole-usual-primary-from-the-scalar-distribution-at-one-arbitrarily-high-fixed-order.md)。以下保留全部证明正文。

# The whole usual primary from the scalar distribution at one arbitrarily high fixed order

Let $r$ be a sufficiently large study prime of either type for $E:y^2=x^3+225$. Use the inert primes and successive relative densities of [the joint distribution theorem](../notes/2026-12-12-the-joint-distribution-on-every-inert-brandt-subproduct-with-independent-borders-at-both-types.md). Fix **one even order** $n\ge d=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. For each $j\ge0$ use only
$$
       P_j=\Pr\big(r^{2j+1}\mid M_{\{1,\ldots,n\}}\ \big|\
                       q_i\equiv-1\bmod r^{2j+1}\text{ for all }i\big).
$$
Here all $q_i$ are good and inert and the integer is the full diagonal Brandt moment at these $n$ primes. The sequence determines the isomorphism type of the entire usual $\Sha(E/\mathbf Q)[r^\infty]$. No mixed statistics of distinct moments, no lower orders and no reference values are required. In particular, the test can be used without any two-place reading.

Write $a_1,\ldots,a_d$ for the lengths of the usual discrete Selmer group, assigning $\infty$ to a divisible copy. Put $b_l=\#\{i:a_i\ge l\}$ for $l\ge1$. The two known Mordell–Weil copies are included. For $j\ge1$, suppose only $b_1,\ldots,b_j$ are known and set $P_j^*$ equal to the matrix prediction below in which all lengths at least $j$ are set to infinity. Then
$$
 \boxed{\displaystyle
 P_j^*-P_j=
 r^{-2n}u_n(d-2)\,
 r^{\sum_{l=1}^{j-1}(b_l-2-n)}
 \frac{(r^{b_j}-r^{b_{j+1}})(r^{b_j}-r^{b_j-1})}
      {(r^2-1)(r^2-r)} .}                                          \tag{1}
$$
Here $u_n$ is (2) of the joint distribution theorem, with the same formula in dimension zero. The first step is $1-P_0=u_n(d)$, strictly decreasing through the even $d\le n$. Formula (1) then uniquely determines $b_{j+1}$. It quantifies the small frequency difference needed at high orders.

## The prediction

Use the alternating matrix
$$
              B=\begin{pmatrix}A&C\\-C^{\rm t}&D\end{pmatrix}
$$
over $\mathbf Z_r$, with independent Haar borders $C,D$, the latter alternating, and $A$ the direct sum of planes with upper entries $r^{a_i}$, taking one plane per equal pair and $r^\infty=0$. All claims about these random matrices are finite counts modulo the indicated powers. By the joint distribution theorem $P_j$ is the probability that $\operatorname{Pf}(B)$ is zero modulo $r^{j+1}$, since the moment ideal is the determinant ideal at precision $2j+1$. The same count with the modified block $A^*$ defines $P_j^*$. It only uses the data already recovered. Couple the borders identically, so that $A\equiv A^*\bmod r^j$.

## The only residual kernels contributing a difference

Write $k=\mathbf F_r$ and $V=k^d$ for the old coordinates. If the residual matrix is invertible, neither event holds. If it has corank at least four, all first Pfaffian derivatives vanish modulo $r$ by the principal sub-Pfaffian formula, so the events agree. If it has corank two with kernel $K_0$, the linearization of the Pfaffian is a nonzero scalar times restriction of the varying two-form to $K_0$. This follows by splitting off the nonsingular complement. Unless $K_0\subset V$, at least one entry in the random borders has nonzero derivative: two independent vectors whose wedge lies in $\bigwedge^2 V$ span a plane in $V$. Conditional on all entries modulo $r^j$, the fresh digit of that border makes the last Pfaffian digit uniform for both laws. Their probabilities agree.

For each fixed plane $K_0\subset V$ the probability it is the exact kernel is
$$
                           r^{-2n}u_n(d-2).                         \tag{2}
$$
Indeed the two border rows must vanish modulo $r$, and the complementary matrix must be nonsingular. Choose fixed integral lifts $v,w$ of a basis of $K_0$ and a complementary old summand $H$. Given a complementary matrix
$$
              W=\begin{pmatrix}A_H&C_H\\-C_H^{\rm t}&D\end{pmatrix}
$$
invertible modulo $r$, the two cross columns to $W$ have the form $(a,x),(b,y)$ with $a,b$ in $rH^\vee$ fixed by $A$ and $x,y$ independent uniform in $r\mathbf Z_r^n$. Schur elimination leaves one alternating plane with upper entry, in consistent column conventions,
$$
           z=A(v,w)+(a,x)^{\rm t} W^{-1}(b,y).                    \tag{3}
$$
The Pfaffian differs from $z$ by a unit, so we count $z=0\bmod r^{j+1}$. In (3) changing $A$ to $A^*$ affects only the first term at this precision, because both columns are multiples of $r$. The complementary inverse also changes by a multiple of $r^j$.

## Primitive characters and the old radical

In the character sum for $z=0\bmod r^{j+1}$ only primitive additive characters can distinguish the two cases. For such a character, integration in $y$ gives zero unless the bottom component of $W^{-1}(a,x)$ vanishes modulo $r^j$. The top component is already divisible by $r$. Hence a necessary condition for a nonzero integral is
$$
                      a\in A_H(rH)+r^jH^\vee ,
$$
and integrating first in $x$ gives the corresponding condition for $b$. These conditions are identical in the two models. When they hold, change $v,w$ by elements of $rH$ to arrange $a=b=0\bmod r^j$. This only translates the two Haar variables by known multiples of $r$ with $W$ fixed. It does not alter the event or the residual plane.

We now have $z=A(v,w)+x^{\rm t}(W^{-1})_{\rm bot,bot}y\bmod r^{j+1}$. Every primitive character of the bilinear term has expectation equal to the same positive probability
$$
 \Pr\big((W^{-1})_{\rm bot,bot}y=0\bmod r^j\big)
   =\frac{\#\{z_0\in rH/r^jH:A_H z_0=0\bmod r^j\}}{r^{(j-1)n}}.    \tag{4}
$$
Indeed the relevant $y\bmod r^j$ are in bijection with $z_0$ by $W(z_0,0)=(0,y)$ at that precision. Summing primitive characters of $A(v,w)$ gives zero unless $r^j\mid A(v,w)$, by subtraction of the sum over characters of conductor dividing $r^j$ from the full sum. These reductions show that a difference requires $K_0$ to be contained in
$$
             V_j=\operatorname{im}\big(\ker(A\bmod r^j)
                                             \longrightarrow V\big).
$$
In fact after the changes of lifts all their pairings with $H$ vanish modulo $r^j$, so the last condition is precisely the remaining radical condition for these lifts.

Conversely, for $K_0\subset V_j$ take both lifts inside the span of the old planes of length at least $j$, and take $H$ to include all shorter planes. Then (4) is exactly $r^{\sum_{l=1}^{j-1}(b_l-2-n)}$: on those levels the complementary old lengths are obtained by deleting two lengths at least $j$. The form $r^{-j}A\bmod r$ on this long summand induces an alternating form on $V_j$ with radical of dimension $b_{j+1}$. The corresponding form for $A^*$ is zero. At an isotropic plane nothing changes. At a nonisotropic plane the primitive sum for the zero constant minus that for the nonzero multiple of $r^j$ equals $r^{j+1}$, canceling the normalization of the character sum. The conditional probability difference is therefore precisely (4).

There are $(r^{b_j}-r^{b_{j+1}})(r^{b_j}-r^{b_j-1})$ ordered pairs with nonzero pairing. Divide by the number $(r^2-1)(r^2-r)$ of bases per plane, and multiply by (2) and (4). This proves (1), including $j=1$ with the empty sum.

The differences $b_l-b_{l+1}$ give all finite multiplicities. The eventual value of $b_l$ minus two gives the divisible corank of the usual primary by Kummer theory and divisibility of the two Mordell–Weil copies. Thus one needs $b_l=2$ at some finite step for infinitely many different study primes. It is not enough merely to have abundant unit moments at a high order.
