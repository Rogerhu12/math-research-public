# The original Miller class on the modular curve and on the residual weight-four middle grade

**已证明。** 原全部有限轨道给模曲线上一条三次 étale 上同调类。它在原辅助素数的几何留数是实际有限域上的零次除子类。模 $p$ 后，两张真正的退化映射和同一 Iwahori 系数格的中间商，把此类送进原 $W_p=-1$ 权四局部化分量。自然的比较在这一处给出模 $p$ 的源和目标。

Keep $X=X_0(32)$ with rational origin $O=\infty$, $E=E_{137}$ and the finite level $n=p^a$ of [the full Miller symbol and fixed rational divisor](R1082-original-miller-milnor-symbol-and-the-fixed-mordell-weil-regulator.md). Put $W=X[n]$, $\epsilon=\chi_{-4}\chi_{137}$. Before the Gaussian self-twist and the fixed prime-to-$p$ isogeny, the inverse orbit class has coefficient $W^\vee(1)\epsilon$. Its cup with $\kappa_n(qr)$ therefore has coefficient $W^\vee(2)\epsilon$. Use arithmetic Frobenius and the right-uniformizer residue convention of the preceding result.

### An actual class on the original modular curve

Over the sign field $k_0$ and the stabilizer field $k_U=k_0(U)$, push out the finite étale torsor $[n]:X\to X$ by $w_a^\vee(U):W\to\mathbf Z/n$. The homomorphism is defined over $k_U$. The result defines
$$
          \lambda_U\in H^1(X_{k_U},\mathbf Z/n).
$$
Its pullback at $O$ is zero because $0$ is a lift of $O$, and its geometric class is the chosen functional on $X[n]$, using the monodromy of $[n]$ for the identification $H^1(\bar X,\mathbf Z/n)=W^\vee$. For a nonprimitive label the map already contains its prescribed power of $p$.

With $\pi:X_{k_U}\to\operatorname{Spec}k_U$, form
$$
 \sum_{[U]}\operatorname{Cor}_{k_U/k_0}
       \bigl(\pi^*(\kappa_n(b_U)\smile\kappa_n(qr))\smile\lambda_U\bigr).
$$
The transfer is on the curve via the finite étale extension of constants. Use sign descent to get $\Xi_a\in H^3(X_\mathbf Q,\mu_n^{\otimes2}\epsilon)$. Conjugation sends $b_U$ to $b_{\sigma U}^{\epsilon(\sigma)}$ and the pushout torsors transform by the full semilinear Gaussian rule. Quadratic descent is exact because $2$ is invertible. The idempotent $\pi_X^1=\Delta-(O\times X)-(X\times O)$ has identity action on geometric $H^1$ and zero action on degrees zero and two. On that summand the Hochschild–Serre spectral sequence in total degree three gives
$$
 \pi_X^1 H^3(X_\mathbf Q,\mu_n^{\otimes2}\epsilon)
        =H^2(\mathbf Q,W^\vee(2)\epsilon).
$$
Indeed only geometric degree one remains, and there is no possible incoming differential from geometric degree two. Under this isomorphism $\pi_X^1\Xi_a$ is precisely the finite orbit cup before the two fixed identifications. There is no interchange sign here: the field cup has degree two and is written first. The construction retains every orbit and every field norm.

At the good auxiliary prime work over the integers of the unramified quadratic completion and its residue field $\mathbf F_Q$, $Q=q^2$. All $W$-labels split over this completion and have finite étale extensions over its integers. The units $b_U$ and the torsors $\lambda_U$ are unramified there, and $v_q(qr)=1$. In the residue of the displayed product one moves its uniformizer past the geometric degree-one factor $\lambda_U$. In the stated convention the resulting special-fiber class is
$$
        -\pi_X^1\sum_U\kappa_n(\bar b_U)\smile\bar\lambda_U
        \in\pi_X^1 H^2(X_{\mathbf F_Q},\mu_n)\epsilon .
$$
The two exceptional terms of the actual signed Miller value are retained. On a smooth proper geometrically connected curve over a finite field the Brauer group is zero, by Tsen, vanishing of the Brauer group of a finite field, and Lang's theorem for its Jacobian. Kummer therefore identifies this projected group with $\operatorname{Pic}^0(X)(\mathbf F_Q)/n$, with the already split sign understood. Its degree-one Hochschild–Serre edge is the genuine finite-field Kummer evaluation. Thus the vertical class has order $p^a$. This also follows from the explicit fixed-divisor representative of the preceding theorem.

### The two level maps and the physical sign

First reduce the constructed class modulo $p$. The half difference $(J^*-(J^{-1})^*)/2$ on the $\pi_X^1$ summand implements the original $[i]$ self-twist of the cotangent Galois label, in the dual orientation used for the fixed Weil identification. Indeed $J$ induces multiplication by $i$ on $X$ with $O$ as origin, up to translation which acts trivially on geometric $H^1$. Thus $J^{-1}$ induces its negative, and conjugating $J$ through $G_\mathbf Q$ changes the sign by $\chi_{-4}$. This gives an isomorphism to the $\chi_{137}$-twisted coefficient. An opposite initial Weil orientation changes the common sign throughout. The fixed isogeny between the Jacobian and $E_1$ has degree prime to the study primes.

Let $\pi_1,\pi_2:X_0(32p)\to X$ be the forgetful and quotient degeneracies with the tame subgroup transported. Use the residual good Hecke primary space for $E_1[p]$ before twisting the coefficient by $\chi_{137}$. On this space $\pi_1^*+\pi_2^*$ has image in the geometrically positive $W_p$ part and admits a left inverse $(\pi_{1*}+\pi_{2*})/(2(p+1))$. In fact each diagonal transfer is $p+1$, the two off-diagonal transfers are $T_p$ and its transpose, and $a_p(E_1)=0$. The original two old copies at level $32p$ each occur with multiplicity one. The pullback therefore identifies the whole positive part. The two maps and their transfers are defined over $\mathbf Q$ and commute with specialization at $q$.

Use the actual intersection lattice $L_\cap$ in $\operatorname{Sym}^2\mathbf Z_p^2\det^{-1}$ from [the fixed-weight calculation (58)](R1082-integral-fixed-weight-components-before-division-by-p2.md). On the open modular curve $Y_0(32p)$, or equivalently on the modular stack, this is an étale local system with its determinant normalization. Automorphism stabilizers of orders $2$ and $3$ cause no $p$-coefficient loss. The Iwahori middle map $L_\cap/p\to\mathbf F_p$ is a map of arithmetic local systems. The calculation with the two basis vectors in (58) uses an arbitrary upper triangular reduction, so it also respects the determinant part of the Galois action. Its kernel has only the two nonmiddle characters in its composition series. On compact geometric cohomology these characters have zero degree-one localized contribution, and the boundary, degrees zero and two have only Eisenstein systems. The same assertions hold with the overall Tate and finite twists on both sides. Compact scalar cohomology and proper scalar cohomology coincide on this localization by the exact sequence at the cusps.

These sheaf maps give the comparison on arithmetic cohomology as well. Apply their functorial maps to the Hochschild–Serre spectral sequence and take the good primary summand. This operation is exact: on the finite geometric cohomology choose the good Hecke projector separating the residual primary systems, and take that local factor on the terms of the bounded spectral sequence. A good Hecke polynomial annihilating all unwanted geometric grades acts nilpotently on the corresponding total filtration, so the same primary splitting holds on the total group. Equivalently localize for the good Hecke action; the calculation on each geometric group commutes with Galois cohomology because it is a finite direct summand. In degree three only the bidegree $(2,1)$ group remains. Consequently the localized middle map, followed by the comparison to the proper scalar curve, is an isomorphism in that total degree. On finite-field degree two the same argument leaves just $(1,1)$. For compact supports one uses the usual cohomology over the geometric curve with compact supports, followed by continuous cohomology of the ground field. This construction does not postulate a section of the middle map on its underlying Iwahori representation.

On this middle quotient the coefficient involution is $-1$, while the geometric edge is reversed by $W_p$. Thus the geometrically positive scalar summand corresponds to the physical $W_p=-1$ summand for $L_\cap$. In particular the actual class
$$
  (\mathrm{mid}_{\mathfrak m,-})^{-1}
       (\pi_1^*+\pi_2^*)\,
       \frac{J^*-(J^{-1})^*}{2}\,\pi_X^1\bar\Xi_a
$$
lies in the degree-three arithmetic compact cohomology of $Y_0(32p)$ with $L_\cap/p(2)\chi_{137}$. Its vertical class at the auxiliary prime is the image of the preceding finite-field Picard class by the same indicated maps, with the Tate twist reduced by one. This follows from the projection formula for the two finite degeneracy correspondences, purity at the good prime $q$, and the naturality of the arithmetic edge for the lisse middle map. On the smooth compactification the cusps have good finite étale support after the fixed tame level is split; the compact-to-proper comparison costs only Eisenstein terms. The tame $W_{32}$ and the physical $W_p$ signs are those of $h_1$. On the $G_\mathbf Q$ module this gives the exact residual class in $H^2(\mathbf Q,T_{h_1}\chi_{137}/p)$, with the established weight-four normalization $T_{h_1}/p\simeq X[p](1)$. After multiplying by $u$ its field class equals the physical Bockstein. The argument does not supply a lift of the Iwahori middle map to coefficients modulo $p^2$, nor an identity with the complete central toric period of $h_1$.
