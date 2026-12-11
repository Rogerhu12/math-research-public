# R2089 — Two angular characters of the entire ordinary table and its exact possible valuation strata

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md)。以下保留全部证明正文。

# Two angular characters of the entire ordinary table and its exact possible valuation strata

Use $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, $\mathcal O=\mathbf Z[\zeta]$, $\zeta=(\lambda-1)/2$. Write $A=E_{225}, C=E_{25}$. This result concerns **the actual two sections** in [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). Put
$$
 D(a,b)=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix},
 \qquad N(a)+N(b)\equiv1\bmod720 .
$$
Use $F(D)=e^{\otimes2}\mathcal W(D)(S_A\boxtimes S_C)$ and $w(a,b)=d\,{\rm Tr}_{K/\mathbf Q}(\lambda F(D))$ from (3) there, where $e$ is evaluation at zero and $d$ clears the table. An index outside the indicated support has weight zero. The following restrictions are **pointwise**, before summing the full shell.

* If $F(D)\ne0$, both $a,b$ are units at five. Exactly one coordinate is divisible by $\lambda$, and its $\lambda$-valuation is **one or two**.
* Consider the case $\lambda\mid a$. Put
$$
 T=T_2\times T_3\times T_5
      =\{z\in(\mathcal O/180)^\times:Nz=1\},
$$
where the three moduli are $4,9,5$. Both $T_3/\{1+\lambda^3 c\}$ and $T_5$ identify with $\mu_6$ by the images of global roots of unity. The quotient at three is denoted by $z_3^0$, the component at five by $z_5$. In rotations of a coordinate by $z\in T$, take a norm-one lift to the old level $720$. There are characters $\theta_2,\theta_6$ of $T$ of the form
$$
               \theta_i(z)=\kappa_i(z_3^0/z_5),\qquad
                         {\rm ord}(\kappa_i)=i.
$$
There is also the fixed order-three ratio $\Omega$ of the two unary old characters, nontrivial on $1+\lambda^3 c$. Then
$$
  F(D(a,b))=F_2(a,b)+F_6(a,b),\qquad
  F_i(za,tb)=\theta_i(z)\,\theta_i(t)\Omega(t)\,F_i(a,b).
                                                               \tag{1}
$$
Only $F_2$ can occur if $v_\lambda(a)=2$. No nonvanishing on an allowed stratum is assumed. The choice of order-six character and that of $\Omega$ below are made by the old unitary actions themselves.
* The case $\lambda\mid b$ follows by exchanging the slots and conjugating the arguments as in the right unit $D(0,1)$. For $w$ take the same difference of $F$ and its complex conjugate as above. In particular, the [uniform classical tests](../notes/2026-12-11-a-uniform-weight-two-projection-of-the-entire-old-logarithmic-table-and-its-classical-first-tests.md) can restrict the two norms $N(a),N(b)$ to units modulo five and the divisible norm to exact three-adic valuation one or two. They keep only the angular terms in (1), their exchanged terms and conjugates.

## 1. The unary actions and the finite Heisenberg spaces

The sections of degree $360$ are simultaneous pullbacks by two of the degree-$90$ sections
$$
             f_A=-27s_{225}/64,\qquad f_C(z)=G_{25}(\lambda z).
$$
The table evaluation on them equals that on the latter sections. Indeed for every old residue take the special unitary lift with denominator supported at an auxiliary prime on the ray as in Section 1 of the two differences. In the translation sum, multiplication by two permutes the entire finite translation subgroup. A degree-$360$ translation on the pullback is exactly the pullback of the degree-$90$ translation by the doubled lift. Both are in the prescribed lift lattice, and the scalar normalizations are identical. This proves the assertion also for an integral representative. Thus one may use the norm-one residue at level $180$ on the two degree-$90$ spaces. At two and five the norm map on principal units in the unramified quadratic ring is onto, by the residue trace at each digit. At three the norm-one lifts are obtained by scalar correction in principal units. This also verifies the lift convention for $T$.

Use the operators $L(z)$ on the unary space corresponding to the argument $z$, in the pullback order of $\mathcal W$. For $z\equiv1\bmod3$ take the fractional lift $\bar\rho/\rho$ of (6) of the two differences, where $\rho$ is a primary split generator. Complete the lifts by global rotations, since the six roots represent all units modulo three. These operations on the old space may equivalently be read from [the oriented unary representation](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md) with this choice of argument. We use the ratios of eigencharacters for operators of the same argument, so a common scalar normalization of $L(z)$ has no effect. Write $\alpha,\beta$ for the characters on $f_A,f_C$. In particular set $\Omega=\beta/\alpha$.

Here and below the single-coordinate conjugations use the full correspondence action. In particular multiplication of $D$ on the left by ${\rm diag}(1,t)$ and on the right by ${\rm diag}(1,t^{-1})$ acts on its operator by precomposition with $1\otimes L(t)$ and postcomposition with $1\otimes L(t)^{-1}$. One can also multiply on the left by ${\rm diag}(t,1)$ with the same right factor, using $L(t)\otimes1$ for the precomposition. For these identities take the denominator of $D$ on one prime of the ray and the two unary arguments on fresh distinct split primes, as in the coprime product law of the two differences. The resulting norm-one determinant **residue** has the same action as the specified special unitary residue, by the common finite normalization (19) of [the uniform Brandt identities](../notes/2026-12-08-one-ordinary-brandt-table-at-every-study-prime-and-the-complete-good-hecke-identities-of-the-original-theta-sections.md). More explicitly the common intertwiner is determined up to scalar by the Heisenberg operators. The two scalar representatives for inverse arguments multiply to the identity by the same normalization, by comparing with the trivial residue. The finite-order scalar ambiguity is removed by evaluating on the two copies of the section with center one in that normalization. Global rotations act by actual substitution and preserve that section. This argument also shows that $L(t)\otimes L(t)$ commutes with $\mathcal W(D)$, using coprime lifts of the commuting rational arguments.

For the primary lifts the individual eigenvalues are $\psi_A((\rho))/\rho,\psi_C((\rho))/\rho$, by the one-slot proof of (6) there. Their ratio is a cubic character from $K(\sqrt[3]3)$. It is trivial away from three on units. It is nontrivial on the last norm-one subgroup $1+\lambda^3 c\bmod9$. Indeed the local extension at three is totally ramified of order three. A uniformizer is $(\sqrt[3]3)^2/\lambda$, and subtracting its image by either nonidentity automorphism gives valuation four in the upper field. The sole lower and upper break is three, giving conductor exponent four. On $1+\lambda^3 c\bmod\lambda^4$ the quotient of conjugate by original is an automorphism, so the last character remains nontrivial on the indicated arguments. Rational units have trivial cubic character. In particular $\alpha$ and $\beta$ agree at two and five. Both sections are invariant under the global six rotations.

We recall the finite coordinates used next. The unary degree-$90$ Heisenberg space is a tensor product of local dimensions $2,9,5$. The factors follow by the Chinese remainder decomposition of the primitive Weyl pairs and irreducibility. The actions of the separate local norm-one groups act only on their own factors, up to scalars. The same statement applies to the unitary two-slot operations, since each local pair of factors is characterized by its Weyl operators. Use the multiplicity-one argument of [the full torus on the degree-90 space](../notes/2026-12-11-the-physical-mixed-theta-is-entirely-dihedral-cuspidal-and-its-first-norm-shell-gives-the-horizontal-exponent.md). Conjugation on Weyl labels bounds the three commutant dimensions by $2,9,5$ respectively, by the orbit counts there. Each bound is attained for a commuting unitary action, so local character lines have multiplicity one. The action is commuting even if first defined up to phases, because of the common eigenline. Character equalities below can thus be interpreted as ratios to the fixed eigencharacter $\beta$.

At two the two characters differ by a nontrivial order-three character. In fact the element $-1$ acts trivially by conjugation on the dyadic Weyl operators, including their half-area sign, since an order-two displacement and its negative coincide with the same lift sign. Thus the quotient of the two characters is trivial on $-1$. The local torus has order six, so the assertion follows by multiplicity one.

At odd places use the coordinates of the finite Schrödinger representation. At three a label $x+\lambda y\bmod9$ uses position $x$ and momentum $y$. The alternating form is a unit multiple of the standard one. An odd local inversion acts up to scalar by $h(x)\mapsto h(-x)$. In the two-slot action a matrix $D$ acts on the labels by the indicated unitary matrix or its inverse according to the intertwining direction. For the consequences below one can use either direction: the depth permutations are self-inverse, and the shears will be used with either sign. The same calculations hold with coordinatewise conjugation, which negates the off-axis parameter in each multiplier.

## 2. The two sectors at three

On functions of $x\bmod9$ the element $1+\lambda^3 c$ preserves position and shears momentum by $-3cx$ with $c\in\mathbf F_3$. It acts by multiplication by $\zeta^{u c x^2}$ up to scalar, for some nonzero $u\bmod3$. This is the direct Weyl intertwiner: taking the ratio of this quadratic multiplier at $x+h$ and $x$ gives the linear and half-constant phases of the shear on a displacement $h$. Thus the two sectors have dimensions three and six, respectively supported on $x=0\bmod3$ and $x\ne0\bmod3$. We call the former the shallow sector.

The section $f_C$ belongs to the **odd** line of the shallow sector. To check the support, the pullback of $G_{25}$ by $\lambda$ is fixed by the kernel of this isogeny. In the degree-$90$ representation the kernel corresponds to the direction generated by $3\lambda\bmod9$, acting by the modulation $\zeta^{u' x}$ for a unit $u'$. There is no additional phase: writing the translation on the pullback as the degree-$30$ translation by the multiplied lift gives a lattice translation, and the Weyl lift on the odd primary group is the one with the odd-order half-product. Equivalently it is the order-three lift, as the degree-$30$ translation already fixes the section. This gives exactly the shallow sector.

For parity, the degree-$30$ section is killed by $1+D_v+D_{-v}$ for every line of three-torsion, by (4) and (9) of [the five-adic old vector](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). On pullback the translations on the descended space are the subgroup orthogonal to the kernel modulo the kernel, by the Weyl commutator, or directly by multiplying lifts by $\lambda$. Thus the resulting local operators on $x=3t,\ t\bmod3$, are the three-dimensional Heisenberg operators. The modulation-line trace forces the value at $t=0$ to vanish. The translation-line trace forces the sum to vanish, leaving precisely the odd line. In particular this identifies the actual choice among the three shallow characters.

The other two shallow characters are even. One has the same cubic rotation as the odd line, and the other has a different cubic rotation. Indeed on the quotient with position $t=x/3$, momentum $r=y\bmod3$, multiplication by $\zeta$ gives
$$
                 (t,r)\mapsto(t-r/2,r).
$$
Here $-1/2=1\bmod3$ and the $x$-term in the new momentum is zero modulo three. In Fourier coordinates $r$ the intertwiner is multiplication by a primitive third root raised to the power $r^2$, up to scalar. Thus the two even lines are the $r=0$ line and the symmetric line on $r=\pm1$, with the latter sharing its cubic eigenvalue with the odd line. The nontrivial deep ratio $\Omega$ now places $f_A$ in the six-dimensional sector. Its local parity need not be chosen in this argument.

## 3. The actual evaluation and both independent rotations

At three, one of $a,b$ is a unit and the other divisible by $\lambda$, since each unit has norm one modulo three. Suppose $\lambda\mid a$. The two position coordinates modulo three are exchanged up to signs under $D(a,b)$. Indeed multiplication by $x+\lambda y$ on positions reduces to the scalar $x$ there. Under the Heisenberg intertwiner the supports of the two position coordinates modulo three therefore exchange. One can read this solely on the simultaneous eigenspaces of the modulation group with momentum labels $3\lambda$ in each slot. It follows that the first output slot is shallow and the second is deep.

Decompose the evaluation $e\otimes e$ into character-line evaluations with output characters $\gamma,\nu$. Only pairs satisfying $\gamma\nu=\alpha\beta$ can contribute by the commuting central operators of Section 1. At two they must both equal the common dyadic character of $\alpha,\beta$, since the other available character differs by order three. A visible output line in each slot must have the same global rotation character as $f_A,f_C$, since evaluation at zero is invariant under rotation. Thus once the shallow line at three in the first slot has been given, its character at five is also determined: global rotations map bijectively to the local $T_5$. This fixes $\gamma$ and hence $\nu$, with no further multiplicity.

The original shallow line of $f_C$ cannot contribute. It gives $\gamma=\beta,\nu=\alpha$, and $e(f_A)=0$. The two remaining shallow possibilities have character quotient $\theta=\gamma/\beta$ trivial at two, of sign $-1$ at local inversion at three, and of order two or six on $T_3$ by Section 2. They are both trivial on the deepest subgroup as quotients. At five the character is inverse to the one at three by the global rotations. This gives exactly the stated $\theta_2,\theta_6$ possibilities, taking the order-six exponent from the $r=0$ line relative to the odd line. An unavailable partner or vanishing evaluation contributes zero.

For each such pair the rotations are read using
$$
 \begin{aligned}
       D(za,b)&={\rm diag}(z,1)D(a,b){\rm diag}(1,z^{-1}),\\
       D(a,tb)&={\rm diag}(1,t)D(a,b){\rm diag}(1,t^{-1}).
 \end{aligned}
$$
The precomposition and postcomposition in Section 1 give the factors $\alpha/\nu=\gamma/\beta=\theta$ and $\beta/\nu=\theta\Omega$ respectively. This proves (1). At five the sign of either angular character on $-1$ is negative. If either entry is zero modulo five its individual sign fixes the old matrix and negates the corresponding summand, so that summand vanishes.

## 4. The last two possible valuations

Suppose $v_\lambda(a)\ge2$. At three $b$ now has norm one modulo nine. Rotating $b$ by its inverse at that place alone, we may assume $b=1\bmod9$. After a signed swap the local matrix is
$$
                \begin{pmatrix}1&-\bar a\\a&1\end{pmatrix}
                          \quad\text{or its signed variant}.
$$
Writing $a=3c+3\lambda c'$ modulo nine, the two parts compose independently since their products are zero modulo nine. The $\lambda$-part preserves both positions and adds a multiple of $3x_2$ to the first momentum and of $3x_1$ to the second. The multiplier is a third root raised to a multiple of $x_1 x_2$. It is identically one on the mixed shallow and deep sector. All these assertions are up to a common scalar, harmless for vanishing.

The rational part is the position change
$$
            (x_1,x_2)\mapsto(x_1-3cx_2,x_2+3cx_1),
$$
with the same change on momenta since this matrix is orthogonal modulo nine. Its Weyl intertwiner is substitution by this position change or its inverse. With the shallow variable second, it preserves $x_1$ and translates $t=x_2/3$ by $\pm c x_1\bmod3$. It therefore preserves the space supported on $r=\pm1$ in the shallow Fourier coordinate, which contains the original odd line. It cannot give the $r=0$ output. This excludes $F_6$. If $v_\lambda(a)\ge3$ then also $c=0\bmod3$, and the original odd line is unchanged, so the full evaluation is zero. The swap in this argument transports the shallow factor and its Fourier support without changing the parity. Finally $D(a,b)D(0,1)=D(-\bar b,\bar a)$, and right units preserve the evaluation. This gives the opposite stratum and proves the pointwise assertions.

The old angular restriction has used the evaluation at zero in both slots. Keeping all abstract right characters of the quaternion group without these evaluations would allow extra terms. Conversely, support of the actual evaluation on these strata gives no assertion that their projected logarithmic coefficients are nonzero after $U_p^2-1$.
