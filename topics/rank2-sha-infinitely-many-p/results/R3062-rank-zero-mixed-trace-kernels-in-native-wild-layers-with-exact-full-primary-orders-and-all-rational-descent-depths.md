# R3062 — Rank-zero mixed trace kernels in native wild layers with exact full primary orders and all rational descent depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-rank-zero-mixed-trace-kernels-in-native-wild-layers-with-exact-full-primary-orders-and-all-rational-descent-depths.md)。以下保留全部证明正文。

# Rank-zero mixed trace kernels in native wild layers with exact full primary orders and all rational descent depths

Use the fixed curves $A:y^2=x^3+225$ and $B=A^\delta$, the positive-density primes $p$, and the two reflection towers $J_{1,i},J_{2,j}$ of the [two-axis theorem](../notes/2026-12-13-two-separately-selmer-zero-towers-for-one-fixed-curve-and-the-full-rational-descent-in-their-mixed-kernel.md). In particular the two individual towers have zero usual $p$-Selmer for $B$, both completions at each $p$-place of their biquadratic base agree, and the full square of reflection fields has a mixed Selmer kernel. We select actual abelian varieties in this square for which the mixed groups have no points or divisible classes.

Write $I=[i_0+1,i_1]$, $J=[j_0+1,j_1]$ for nonempty intervals of positive integers, $a=|I|$, $b=|J|$, and
$$
       d_I=\frac{p^{i_1}-p^{i_0}}2,\qquad d_J=\frac{p^{j_1}-p^{j_0}}2 .
$$
On $\mathbf Z[\Gamma_1/\Gamma_1^{p^{i_1}}]$, with translations and its coordinate reflection acting by inversion, take the kernel $W_I$ of projection onto the level-$i_0$ group ring. Equivalently this is the kernel of the map on the free permutation groups of embeddings of the two fields $J_{1,i_1},J_{1,i_0}$, meaning the map sending an embedding upstairs to its restriction. Use the same construction for $W_J$ in tower two. The abelian variety
$$
                         P_{I,J}=(W_I\otimes_{\mathbf Z}W_J)\otimes_{\mathbf Z}B
\tag{1}
$$
is the integral finite-Galois lattice twist (descent of a power of $B$ by the actual integral Galois matrices). Its dimension is $4d_Id_J$. It is equivalently the simultaneous kernel of the two norm projections on $\operatorname{Res}_{J_{1,i_1}J_{2,j_1}/\mathbf Q} B$. The individual quotient lattices are free, so the simultaneous kernel is connected, as can be checked after base change to the splitting field using splittings of the two surjections of abelian groups.

**Theorem.** For each of these $p$, there are constants $C_p$, $\mu\ge0$, $s\ge0$, $t\ge0$, with $\mu,s,t$ integers, such that whenever
$$
                   j>C_p,\qquad i-j>C_p
                   \quad\text{for all }(i,j)\in I\times J,          \tag{2}
$$
the varieties $P=P_{I,J}$ and $P^\vee$ have analytic rank zero and Mordell–Weil rank zero. The entire usual $\Sha(P^\vee/\mathbf Q)[p^\infty]$ is finite and its length is
$$
                       \mu\, d_I d_J+s\,a\,d_J+t\,b\,d_I.           \tag{3}
$$
Its simultaneous correspondence kernel is, including all elementary divisors,
$$
        \Sha(P^\vee/\mathbf Q)[p^\infty][u_1,u_2]
                    \ \simeq\ \operatorname{Sel}_{p^{\min(a,b)}}(A/\mathbf Q),
\tag{4}
$$
where $u_i=((\gamma_i-\gamma_i^{-1})/2)^2$. The correspondences act on the dual by the dual endomorphisms. The denominator $4$ is harmless on $p$-primary groups, and $4u_i$ is integral. In particular thickness $a=b=m$ records full rational descent modulo $p^m$ for every $m$. The top levels can be taken to be $2m+O_p(1)$ and $m+O_p(1)$, respectively. The bounds and the three invariants in (3) need not be uniform in $p$.

## Two-variable specialization of the actual trace lattices

Put $F_1=\mathbf Q(\sqrt{Dp})$, $F_2=\mathbf Q(\sqrt{\delta Dp})$, $L=F_1F_2$, and $\Gamma=\Gamma_1\times\Gamma_2$. The compact ordinary complex for $A/L$ in the product tower has the model $\Lambda\otimes_R C$ of the two-axis theorem, where
$$
 \Lambda=\mathbf Z_p[[t_1,t_2]],\quad t_i=(\gamma_i-\gamma_i^{-1})/2,\quad
 R=\mathbf Z_p[[u_1,u_2]],\quad u_i=t_i^2 .
$$
The two reflections act independently by $t_i\mapsto-t_i$ and trivially on the two-term free $R$-complex $C$. Its two terms have the same rank since the residual usual Selmer group and its dual have equal dimensions. Let $G(u_1,u_2)$ be the determinant of its differential. This determinant is nonzero: set $u_2=0$, and specialize the first variable at a character of large exact order. On this coordinate the usual rational Selmer of $A/F_1$ in the new character is zero. Indeed $p$ is good for $A$, the discriminant of $F_1$ is prime to $N_A$, $3$ is inert, the pair is definite and the CM field $K$ differs from $F_1$. Cornut–Vatsal Theorem 1.4 and Nekovář Theorem A apply as in the [one-tower proof](../notes/2026-12-13-the-entire-second-augmentation-kernel-of-a-rank-zero-twist-recovers-usual-rational-descent-at-every-depth.md). The former permits ramification of the good study prime in $F_1$. The rational group has all conjugates of a primitive character simultaneously since the Hecke field of $A$ is $\mathbf Q$ and the primitive characters are a single $\mathbf Q_p$-orbit. For the required Galois element in Nekovář one can use an infinite-order diagonal $(1,1+p^h)$ in the open CM Cartan, with nontrivial restriction to $F_1$ ensured by a prime of $D$ outside $pN_A$. This proves the nonzero determinant assertion. [Cornut–Vatsal, Theorem 1.4](https://webusers.imj-prg.fr/~christophe.cornut/papers/part1.pdf), [Nekovář, Theorem A](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf).

Write $w_k=(\gamma^{p^k}-\gamma^{-p^k})/2=t f_k(u)$ in a single coordinate. There is a distinguished polynomial up to a unit
$$
                 h_I(u)=w_{i_1}/w_{i_0},\qquad h_I(0)=p^a,
\tag{5}
$$
and similarly $h_J(0)=p^b$. Indeed the quotient is the symmetric Laurent sum $(x^N-x^{-N})/(x-x^{-1})$ for $x=\gamma^{p^{i_0}}$ and $N=p^a$ odd. It is an even polynomial in $(\gamma-\gamma^{-1})/2$ with unit leading coefficient as a polynomial in $u$, of degree $d_I$, and its roots are precisely the values $((\zeta-\zeta^{-1})/2)^2$ for $\zeta$ of exact order $p^i$, $i\in I$, with $\zeta,\zeta^{-1}$ counted once. These are distinct since a further identification would require multiplication by $-1$ among odd-order roots. All roots reduce to zero. Multiplication by $w_{i_0}$ identifies $W_I\otimes\mathbf Z_p$ with $\mathbf Z_p[[\gamma-1]]/(h_I)$ as a translation module, since $(w_{i_0})=(\gamma^{p^{i_0}}-1)$. It changes reflection sign since $w_{i_0}$ is odd. There is one such sign in each coordinate.

The tensor in (1) therefore corresponds to specialization at $(h_I,h_J)$, followed by the required reflection component. The two character signs of $B=A^\delta$ are both negative, and cancel the two signs of the kernel generators. The positive component of $\Lambda/(h_I,h_J)$ is $R/(h_I,h_J)$. In fact multiplication by an appropriate product of the $t_i$ gives the same underlying free $R/(h_I,h_J)$ for each of the four components, since both relations are even. Equivariant Shapiro and projection applied to the compact complex thus give
$$
                H^2\bigl(C\otimes_R R/(h_I,h_J)\bigr)
                        \simeq \operatorname{Sel}_{p^\infty}(P^\vee/\mathbf Q)^\vee .
\tag{6}
$$
Here the compact lattice is $T_p(P)$, so the elliptic Weil pairing in the base model does not justify replacing the dual variety on the right by $P$ integrally. One way to check the specialization for these nonpermutation lattices is to use cochains with universal induced coefficients, tensor over the completed group ring by the quotient lattice above, then impose both reflections. Derived scalar extension computes the actual local and global cochains. The free resolution is the Koszul complex for the two coordinate polynomials; successively taking their cones gives the same calculation. If induced coefficients use inverse translations, simultaneous inversion leaves the even relations and $u_i$ unchanged.

We check the local comparison in (6). The finite representation $W=(W_I\otimes W_J)\otimes\mathbf Z_p(\delta)$ has finite image, and after the biquadratic base change to $L$ the image is a $p$-group. At $p$ work with $T_pA\otimes W$ and its ordinary submodule $T^+_pA\otimes W$. The ordinary quotient of its residual representation and the Cartier dual of the ordinary submodule have no invariants: over $L$ a filtration of $W/p$ has trivial subquotients, and the ordinary unramified unit eigenvalue is different from one. The residual formal line also has no invariants, by tame cyclotomic inertia over the ramified quadratic completion. The statements hold for $W^*$ too. Rationally the ordinary subspace $V^+$ has all Hodge–Tate weights $-1$ and is de Rham, as the twist has finite image. Its dual with twist has no invariants, so $H^1_f(\mathbf Q_p,V^+)=H^1(\mathbf Q_p,V^+)$ by the Bloch–Kato dimension formula and local Euler characteristic. The image is the full finite subspace of the total representation: the full dimension is $\dim V^+$ by that same formula and absence of invariants, and $H^0(\mathbf Q_p,V^-)=0$. Integrally $H^1(\mathbf Q_p,T^-)$ is torsion-free by residual invariant vanishing; the ordinary compact condition is therefore the saturated rational finite condition. On discrete coefficients the ordinary formal-line classes lift from the rational formal line since $H^2(\mathbf Q_p,T^+)=0$. Thus they are precisely the discrete Kummer subgroup, also for the dual variety. This argument uses the one-dimensional actual decomposition group at each of the two primes over $p$ and does not require separate local disjointness or surjectivity of two successive integral norms on the twisting lattices.

At the fixed old places the residual full local cohomology vanishes after passage to $L$, using the fixed-prime exclusions in the two-axis theorem, the filtration of $W/p$ and local duality. At every further prime away from $p$ the coefficients come from good reduction and an unramified twisting lattice, so the unramified condition is the usual one. At infinity $2$ is invertible. This proves the dual Selmer identification (6).

Reducing the top cokernel in (6) modulo $(u_1,u_2)$ replaces its coefficient ring by $\mathbf Z_p/(p^a,p^b)$, by (5). The original specialization of $C$ at both zeros gives the compact dual of $S(A/\mathbf Q)$. Hence the full mixed kernel on the discrete dual of (6) is $\operatorname{Sel}_{p^{\min(a,b)}}(A/\mathbf Q)$. This calculation precedes any selection of high orders.

## A deformation estimate in separated conductor ranges

For a nonzero power series $H(X,Y)$ with coefficients in the valuation ring of a finite extension of $\mathbf Q_p$, put $\mu_H=\min v_p(c_{rs})$. Among terms attaining this value, take the least second exponent $t_H$, and for that exponent take the least first exponent $s_H$. If $x,y$ in the maximal ideal satisfy $v_p(y)$ sufficiently small and $v_p(x)/v_p(y)$ sufficiently small, then
$$
       v_p(H(x,y))=\mu_H+s_Hv_p(x)+t_Hv_p(y).                       \tag{7}
$$
Indeed arrange $s_Hv_p(x)+t_Hv_p(y)<1/e$ for the coefficient ramification index $e$, and $s_Hv_p(x)<v_p(y)$. Every coefficient above the minimum then gives larger valuation. Among coefficients at the minimum a larger second exponent costs at least $v_p(y)$, and with the same second exponent a larger first exponent costs at least $v_p(x)$. This singles out a unique term. Convergence permits the same comparison for the entire series.

At a root of exact order $p^i$ the $u$ coordinate has valuation $2/\varphi(p^i)$. In (7) for $G$ put $(\mu,s,t)=(\mu_G,s_G,t_G)$. Condition (2) suffices. For each $(i,j)$ the number of conjugate root pairs of $(h_I,h_J)$ counted with multiplicity in the scalar norm is $\varphi(p^i)\varphi(p^j)/4$. The finite free ring $R/(h_I,h_J)$ is étale over $\mathbf Q_p$ after inverting $p$. Cokernel length for its specialized square matrix is the valuation of the norm of its determinant. Summing (7) over all root pairs gives (3) exactly. There is no integral splitting into character idempotents involved in this length calculation. Since the cokernel is finite, (6) gives rank zero and closure of its full primary Selmer in the usual Sha. The dual has the same rational rank by isogeny. Now (4) follows as well. If $C_p$ is rounded up to an integer $c$, take $J=[c+1,c+m]$ and $I=[2c+m+1,2c+2m]$ to get the claimed levels.

## Genuine complex central values on the same ranges

We verify analytic rank zero independently of any converse for a higher-dimensional representation. Put $F^+=\mathbf Q(\sqrt\delta)$, a totally real field, and let $\pi$ be the base change of the modular form of $A$ to $F^+$. It is a cuspidal parallel weight-two form with trivial central character since the base change is different from the CM field. Characters of $\Gamma$ give ring-class characters of the CM extension $L/F^+$: pull the two imaginary-quadratic characters back by the norms to $F_1,F_2$ and multiply them. On the adeles of $F^+$ both norms are rational norm ideles, so these characters are trivial there. They are unramified away from the two $p$-places.

There exists a character of high order on the first global axis, trivial on the second, for which $L(A/L,\chi,1)\ne0$. In fact quadratic induction from $F_1$ gives
$$
          L(A/L,\chi,1)=L(A/F_1,\chi_1,1)L(A^\delta/F_1,\chi_1,1).
\tag{8}
$$
For each curve the rational conductor is coprime to $\operatorname{disc} F_1$, the root sign in this anticyclotomic family is positive, and the pair is nonexceptional. For $A^\delta$ the rational conductor is $N_A\delta^2$ since $\delta$ is good, odd and prime to $N_A$; the square factor does not change the generic Rankin sign. The good $p$ has no obstruction to Cornut–Vatsal's definite theorem even though $p$ ramifies in $F_1$. By rationality of normalized central values and the single Galois orbit, Theorem 1.4 gives nonzero for every sufficiently high primitive character on each axis in (8). Equivalently, in the definite toric formula the arithmetic Galois conjugates of a nonzero toric period are nonzero, using a rational quaternionic form for each rational eigenform. Choose one such $\chi_1$. Its pullback to $L$ is primitive at both $p$-places, of the same positive conductor, by the diagonal and antidiagonal local description in the two-axis theorem.

For clarity we construct the bounded two-variable distribution needed to propagate (8). Take the definite quaternion algebra and Jacquet–Langlands transfer over $F^+$ for the nonzero toric period in (8). It is split at both $p$-places: $\pi$ is unramified principal series there and the local toric functional is on the split algebra. At both real places the trivial infinity character and discrete series of weight two give the definite algebra. The global period formula gives a nonzero period for some pure tensor. Away from the two $p$-places fix such test data; the away vector can be chosen algebraic, since the definite quaternionic form has an algebraic structure on finite double-coset spaces and translations of algebraic vectors span. At each $p$-place use the spherical newvector translated to the vertex giving optimal embedding of the local order of the character's conductor. It is a local test vector by the unramified case of Gross–Prasad. The nonsplit torus acts transitively on the vertices at this conductor, so this choice can be made on a fixed outward ray in the Bruhat–Tits tree. The same newvector is used at all further vertices on that ray. Absolute normalization of the period is immaterial for nonvanishing. [File–Martin–Pitale, §1.2.3 and the Waldspurger formula](https://msp.org/ant/2017/11-2/ant-v11-n2-p01-s.pdf).

Here are details ensuring boundedness as the two conductor exponents vary. At a ramified quadratic local field the maximal order stabilizes the central edge of the tree, and the vertices at distance $r\ge0$ from its endpoints are parametrized modulo the torus stabilizer of conductor $p^r$ (including the two sides, interchanged by the torus uniformizer). One verifies this using lattices $\mathbf Z_p+p^r\mathcal O_{L_w}$ viewed inside $L_w$: their multiplicative stabilizers modulo scalars are the order units, the uniformizer interchanges the adjacent maximal-order lattices, and going outward changes this stabilizer by index $p$. Each vertex at $r\ge1$ has one inward neighbor and $p$ outward neighbors. The latter are the orbit of the preceding stabilizer modulo the new stabilizer. All statements hold independently at the two places.

For depths $(r,s)$ take the finite torus class sum of the fixed quaternionic form evaluated at the two selected vertices, with the class as group-ring coefficient. Outside $p$ use a sufficiently small fixed compact subgroup of the torus which fixes the chosen data and is killed by the axis character. Quotient also by the central $F^+$ ideles and the rational torus points. These class groups are finite, and transition maps from depth $r+1$ to $r$, or $s+1$ to $s$, have kernels of size $p$ at sufficiently large depths. For this last statement, a rational element $z\in L^\times$ lying locally in the compact relative torus outside $p$ satisfies $v(z)=v(\bar z)$ at every such prime, using its conjugate prime in this equality. At the two ramified $p$-places the equality is automatic. Thus $z/\bar z$ is a global unit of absolute value one at every archimedean embedding and is a root of unity. By the injective local map $z\mapsto z/\bar z$ from the torus modulo scalars, its $p$-local classes are torsion. The ramified quadratic completion has no nontrivial $p$th roots of unity for $p>3$, so these classes cause no identifications in the pro-$p$ steps. The local indices are precisely $p$ independently in the two coordinates. The norm projection to $\Gamma$ is surjective because the two independent local classes map onto the diagonal and antidiagonal, with determinant a $p$-unit.

Call the unregularized sums $T_{r,s}$. In either coordinate the spherical Hecke relation on the tree gives
$$
             \mathrm{pr}\,T_{r+1,s}
                 =a_p T_{r,s}-\mathrm{Ver}\,T_{r-1,s}.
$$
Here the transfer simply repeats the coefficient on every lift, and the corresponding formula holds in the second variable. Choose the ordinary unit root $\alpha$ of $X^2-a_pX+p$. In each coordinate replace the level-$r$ entries by $\alpha^{-r}(T_{r,s}-\alpha^{-1}\mathrm{Ver}\,T_{r-1,s})$, performing the analogous commuting operation also in the second coordinate. Since projection of transfer at the current level multiplies by $p$, these sums are compatible under both projections. The quaternionic function on the fixed compact double-coset set has bounded denominators, so after one scalar normalization they define an integral measure, pushed forward to a series $\Theta\in\mathcal O[[\Gamma]]$ for a finite extension of $\mathbf Z_p$. The auxiliary high character in (8) evaluates nontrivially: its two local conductors are primitive, the transferred lower evaluations vanish, and the chosen toric integral is nonzero. Thus $\Theta$ is nonzero. For any finite character at which $\Theta$ is nonzero, at least one of the finitely many unregularized class sums used to evaluate it has a nonzero toric period. Its Rankin central value is therefore nonzero by Waldspurger.

Apply (7) directly to $\Theta$ in coordinates $\gamma_1-1,\gamma_2-1$. Their valuations at exact orders are $1/\varphi(p^i),1/\varphi(p^j)$. Enlarging $C_p$ makes every character in the stated separated ranges nonzero, including all independently inverted characters. Finally the rational representation in (1), over $\mathbf C$, decomposes in these ranges into the inductions from $G_L$ of the pairs of nontrivial characters, taking one per independent sign orbit. This is the tensor product of the two usual two-dimensional irreducible dihedral inductions. Twisting by $\delta$ preserves each such representation, since it is trivial on $G_L$. Its Hasse–Weil factor is therefore exactly the Rankin factor just treated. All are nonzero at the center, proving the analytic assertion for $P$ and $P^\vee$.

Formula (3) gives three integral invariants of the two-variable Selmer complex for each $p$. The construction neither estimates these invariants uniformly in $p$ nor supplies an upper bound of rank two on the group in (4). The fixed rank-two curve in the latter formula is the original $A$, whereas the ambient finite group belongs to the explicit rank-zero trace variety.
