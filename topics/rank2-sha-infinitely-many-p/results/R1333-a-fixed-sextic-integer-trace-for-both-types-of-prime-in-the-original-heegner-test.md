# R1333 — 两种分裂型共用的固定六次整数迹

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-fixed-sextic-integer-trace-for-both-types-of-prime-in-the-original-heegner-test.md)。以下保留全部证明正文。

# A fixed sextic integer trace for both types of prime in the original Heegner test

Use the unaveraged six physical branches and the horizontal coordinate $\tau=B(t)/A(t)$ of the [universal Ramanujan formula](R1330-a-universal-ramanujan-polynomial-at-the-six-fixed-physical-centers.md). Put $h_m=[\tau^m]\ell_{\rm six}$. Define
$$
 \begin{gathered}
 F=\mathbf Q(u,z),\quad u^2=2u+2,\quad z^3=9z^2+(69+120u)z+475+600u,\\
 A_4=-15(5+4u),\quad B_4=274+420u,\quad
 K=1429+2123u+154z+140uz-11z^2-7uz^2,\\
 X=3+6u+2z,\quad Y=3A_4+10z^2,\quad Z=-27(137+210u)+35z^3+21A_4z .
 \end{gathered}                                                     \tag{1}
$$
Starting with $S_0=1$ define integer polynomials in three independent variables by
$$
 S_{n+1}=\big((x^2-y)\partial_x+4(xy-z)\partial_y+6(xz-y^2)\partial_z+2x\big)S_n .
$$
For all $m\ge1$ put $a_m=\operatorname{Tr}_{F/\mathbf Q}(K S_{m-1}(X,Y,Z))\in\mathbf Z$. Let $\beta$ be the unique sixth root of $1944$ reducing to $43$ at the chosen place of the original ordered $71$ certificate. Then
$$
         3\mid m\quad\Longrightarrow\quad
          m!h_m=\frac{\beta\, a_m}{864\cdot72^{m-1}}.                 \tag{2}
$$
For $6\mid m$ the raw six-branch moment agrees with the complete old projected moment up to its fixed comparison scalar. Therefore if the entire usual $p$-primary group of $E_{24}$ is infinite, at every sufficiently large such $p$,
$$
          p^{\,2+\mathbf 1_{\{\varepsilon=-1\}}}\mid a_{p-\varepsilon},
                   \qquad \varepsilon=(\tfrac{-3}{p}).                \tag{3}
$$
Indeed the original necessary condition is $h_{p-\varepsilon}\in p^2\mathcal O$, as in [the joint fixed-series comparison](../notes/2026-12-08-the-complete-third-digit-at-conductor-three-from-two-fixed-series.md). For inert primes it follows also from $h_{B,p+1}=F_p(b^{p+1}-1)h_{E,p+1}$ with $h_{E,p+1}$ integral and $F_p$ in the square of the augmentation ideal if the primary group is infinite. The index $p-\varepsilon$ is divisible by six. Its factorial contains one $p$ when $\varepsilon=-1$ and none otherwise. All fixed comparison factors are units away from the original finite exceptional set. Formula (3) uses a single fixed integer sequence for both types of prime. Its failure at infinitely many $p$ has not been proved.

## The exact relative signs of the sextic trace

At $t=0$ the curve is $y^2=x^3+1$. For the order-four part of any of the original twelve-subgroups let $(e,0)$ be its unique order-two point. Then $e^3=-1$. Its order-four points have the common abscissa $eu$ with $u^2-2u-2=0$ by duplication. The four-quotient has coefficients $e^2A_4,B_4$. On it the horizontal three-line has abscissa $-9e$; removing this root of the three-division polynomial gives the three abscissas $ez$ of the descending lines with the cubic in (1). The universal formula verifies these statements, including the horizontal image by addition at $(0,1)$.

The further three-quotient by the two opposite points at abscissa $ez$ has coefficients $e^2 A_{12}, B_{12}$ with
$$
 A_{12}=-9A_4-30z^2,\qquad B_{12}=-27B_4+70z^3+42A_4z .
$$
This is short Vélu at the two opposite points with $e^3=-1$. Thus $\Delta_{12}=-16(4A_{12}^3+27 B_{12}^2)$. Write $D=X/6$, $q=-A_{12}/108$, $r=B_{12}/432$. The first three inputs in the universal formula become $((-e)D,e^2q,r)$. The number $D$ satisfies the irreducible degree-six polynomial of that formula, with leading coefficient $46656$ and constant term $41101$. It therefore generates the tower in (1), whose degree is at most six. All six embeddings occur. Indeed equal $u,z$ would give the same $A_{12},B_{12}$ and the same quotient $j$-invariant. The six original characteristic-zero $j$-invariants are distinct.

With $\Lambda=K/864$ one has the exact identity in $F$
$$
                       1944 K^6=12^6 \Delta_{12}.                     \tag{4}
$$
For a direct check use the ordered basis $(1,u,z,uz,z^2,uz^2)$. Multiply coefficient pairs using $u^2=2+2u$; reduce each higher $z^j$ in descending order using $z^{j-3}(475+600u+(69+120u)z+9z^2)$. Computing the difference in (4) gives the six integer coefficients $(0,0,0,0,0,0)$. The original fourth input is $G_i=-D_{2i}/(72D_{3i})$ and $D_{2i}^2=D_{3i}^3=\Delta_{12,i}$. Thus $W_i=c_iG_i$ for the actual multiplier $c_i$ satisfies $W_i^6=\Delta_{12,i}/72^6$, since $c_i^6=1$. Also $(-e_i)^6=1$. By (4), each of the six ratios $W_i/((-e_i)\Lambda_i)$ is a root of $T^6-1944$ in characteristic zero.

The next calculation matches these six roots in *one* marked residue field. At $71$ take the original basis $(\bar Q,\bar P)$ with $\bar P=(3\omega,40+9\omega)$ and $\bar Q=[\omega]\bar P$. In each twelve-kernel read $e$ as the abscissa of the unique nonzero point killed by two, and $eu$ from either point of order four. The original first scalar $Z_i=-s_i/6$ then gives $z=(-6Z_i/e-3(1+2u))/2$. Compute $\Lambda_i$ from (1) and $W_i$ from the same ordered two- and three-division roots as in the original certificate. Pairs denote the coefficients of $1,\omega$.

| branch | $e$ | $u$ | $z$ | $W_i/((-e_i)\Lambda_i)$ |
|---|---|---|---|---|
| 1 | $(0,70)$ | $44$ | $(4,0)$ | $43$ |
| 2 | $(70,0)$ | $44$ | $(39,2)$ | $43$ |
| 3 | $(1,1)$ | $44$ | $(37,69)$ | $43$ |
| 4 | $(0,70)$ | $29$ | $(60,0)$ | $43$ |
| 5 | $(70,0)$ | $29$ | $(18,16)$ | $43$ |
| 6 | $(1,1)$ | $29$ | $(2,55)$ | $43$ |

The displayed ratios are units by (4) and good reduction. The polynomial $T^6-1944$ has distinct roots modulo $71$, since its roots are units and $71\nmid6$. The six identically reduced values are consequently the same characteristic-zero root $\beta$. This fixes all relative signs, as well as the common sign in the chosen frame. One may also write $\beta$ as a sixth-root-of-unity multiple of $\sqrt6\,\sqrt[3]3$; it is $\sqrt{-3}$ times a sixth root of $-72$, the twist of the original common elliptic curve.

The polynomial $P_n$ is homogeneous of degree $n$ for weights $1,2,3$. The factor from its three inputs is $(-e_i)^{m-1}$, since $(-e_i)^3=1$. Together with $W_i=\beta(-e_i)\Lambda_i$ this gives factor one in the trace divided by $\beta$ whenever $3\mid m$. Hence $m!h_m/\beta=\operatorname{Tr}(\Lambda P_{m-1}(D,q,r))$. Using $S_n=12^nP_n$ and $(X,Y,Z)=(6D,36q,216r)$ proves (2).

All six basis elements in (1) are integral. Their trace row is $(6,6,18,18,918,2358)$: the cubic traces of $1,z,z^2$ are $3,9,219+240u$, and the quadratic traces of $1,u,u^2$ are $2,2,8$. Evaluation of the integer recurrence gives $a_3=-41472$, $a_6=638668800$, $a_{12}=254368877311387238400$, and $a_{72}\equiv20164=4\cdot71^2\bmod71^3$. This last integer reduction no longer chooses any prime-specific old division points. It agrees with the previously marked computation at the same prime.

## The actual common Frobenius scalar and the first divided Hasse values

At sufficiently large inert $p$ write $A=E_{p-1},B=E_{p+1}$ as polynomials in $Q,R$, and $w=(p-1)/2$. Use the actual normalized target inputs $(Z_i,Q_i,R_i)$ and the source inputs $Z_0=0,Q_0=0,R_0=4$. These are the ones computed in the universal formula, before passage to the sextic trace. Write $A_i=A(Q_i,R_i)$ and $B_i=B(Q_i,R_i)$, including $i=0$. Then
$$
       B_i\equiv12^{-w}B_0,\qquad
       B_0\,\frac{12^w A_i}{p}\equiv Z_i^p\pmod{\mathfrak p}.        \tag{5}
$$
Here $A_0=0$ in characteristic zero by the cubic symmetry and $p-1\equiv4\bmod6$. The scalar $B_0$ is a unit: the Hasse invariant on the source has a simple zero in $t$, since the coefficient of the first power of $t$ in the Hasse polynomial is a unit, and $dt/d\tau=1$ at the source. The derivative below identifies $B_0/12$ with this nonzero derivative in the chosen frame. In particular $v_{\mathfrak p}(A_i)=1$ at each of the six points, outside the finite prime support of the six fixed nonzero $Z_i$. This identifies a common supersingular scalar on the six branches.

At a fixed old cusp write the branch $z'=(az+b)/d$, $ad=12$. Denote the source modular form by $A^0=A(z)$ and the target form measured with the source differential by $A^\sharp=a^{p-1}A(z')$. The second lattice period on the target is $d/12=1/a$ times that on the source. Hasse functoriality under the differential-preserving, prime-to-$p$ isogeny gives $A^\sharp\equiv A^0$ on the fixed integral cover. In the normalized horizontal frame the two quantities are $12^wA_i$ and $A_0$. This uses the factor $\theta_i/\theta_0=1/12$ on the whole germ, from the equal-index Hodge calculation. Differentiate the reduced identity at the supersingular center. Only the first derivative of the coordinate is needed. The Serre derivative of $A$ is $B/12\bmod p$ by the ordinary $q$ expansions $A\equiv1$, $B\equiv E_2$. The Ramanujan derivative differs by $(p-1)ZA/12$, zero at all six supersingular points. This proves the first congruence in (5).

Define the integral form $\Gamma=(A^\sharp-A^0)/p$ and the modular weight-two form $D_{\rm old}=(a/d)E_2(z')-E_2(z)$. The latter is the logarithmic derivative of the ratio of the two discriminants. In the common horizontal frame its value is $Z_i-Z_0=Z_i$, as the additive Cayley corrections of the two variables are identical. Write $\Theta=q\,d/dq$. The Eisenstein coefficient formula and $pB_{p-1}^{\rm Bern}\equiv-1\bmod p$ give, in fractional Fourier expansions,
$$
                  12\Theta\Gamma\equiv D_{\rm old}-D_{\rm old}^p .
$$
Indeed the nonconstant coefficients of $A/p$ are $-2\sigma_{p-2}(n)\bmod p$. Differentiation deletes the terms with $p\mid n$; elsewhere $n\sigma_{p-2}(n)\equiv\sigma_1(n)$. Also $\sigma_1(pn)\equiv\sigma_1(n)$. Differentiating the target expansion includes the factor $a/d$ and its fixed root-of-unity phase. The constant terms on the right cancel modulo $p$. The homogeneous modular identity is consequently
$$
          12(A^0\Theta\Gamma-\Gamma\Theta A^0)
                       \equiv (A^0)^2D_{\rm old}-D_{\rm old}^p .
$$
The bracket is modular since the two forms have equal weights. The $q$-expansion principle applies in weight $2p$ on each connected determinant component, using the appropriate cusp and roots there. At the center $A^0=0$ and its Serre derivative equals $B_0/12$, so this identity gives $\Gamma=Z_i^p/B_0$ in the marked frame. This proves the second formula in (5).

For the corresponding undivided operator work in $\mathbf F_p[Z,Q,R]$, with the derivation $\mathcal D$ of the universal formula and $T=\mathcal D+Z/6$. One has
$$
 \mathcal D^p Z=(B^2-A^2Q)/12,\quad
 \mathcal D^p Q=(ABQ-A^2R)/3,\quad
 \mathcal D^p R=(ABR-A^2Q^2)/2 .
$$
Indeed $[\partial_Z,\mathcal D]$ is the weighted Euler operator divided by six. Hence the $Z$-derivative of $\mathcal D^p$ applied to any of these three generators vanishes in characteristic $p$: the commutator sum has coefficient divisible by $p$, and $\mathcal D^p(\partial_Z Z)=0$. The output therefore involves only powers of $Z^p$. For the $Z$ input its degree is $p+1$, and a coefficient of $Z^p$ would require degree one from $Q,R$, which is impossible. For the $Q,R$ inputs the only possible positive $Z$ power comes from raising the $Z$-degree at all $p$ steps, beginning with the original $Q$ or $R$. Its coefficient is respectively the rising product $(4)_p/12^p$ or $(6)_p/12^p$, both zero. The remaining three homogeneous modular identities follow by substituting the Eisenstein series in Ramanujan's equations and applying $\Theta^p=\Theta$ in their mod-$p$ Fourier expansions.

In characteristic $p$, the commutator $[T^p,h]$ is multiplication by $\mathcal D^ph$, and $T^p1=P_p\equiv AB/6$. Thus $T^p$ preserves the principal ideal $(A)$ and acts on its quotient as $B^2\partial_Z/12$. As $B$ is independent of $Z$,
$$
 P_{jp+k}\equiv(B^2/12)^j \partial_Z^j P_k\pmod A
       \quad\text{in characteristic }p,\qquad 0\le k<p .
$$
For $k=j-1<p$ this vanishes on every branch. By (5) the six $B_i$ are equal modulo $p$; the resulting powers cannot supply six distinct eigenvalues. The divided, weighted expression in (3) still contains all the terms of the actual integer trace.
