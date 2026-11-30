# R1082：原CM伴随的primitive整杯积、真实有限Sha分量与完整残余局部条件

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条保留同一指定η、同一Robert类、原Betti/微分框和全部通常局部条件。完整整测试等于原全迹c0的固定p单位倍数，其估值等于一个真实有限Sha特征分量的O长度；该分量的p阶生成元数恰为原E/Q的通常p-Selmer维数。需要的跨p上界尚未取得。

Use the actual curve $E:y^2=x^3-137^2x$, $I=\mathbf Q(i)$, $f=(2+2i)137$, and the physical differential $\omega=dx/(2y)$ with period lattice $\Omega\mathbf Z[i]$. Let $p>137$ be sufficiently large and inert in $I$, $\Phi=I_p$, $\mathcal O=\mathcal O_\Phi$, $k=\mathbf F_{p^2}$, $q=p^2$, $m=p+1$. Fix the specified coefficient embedding of $\eta=[\bar\psi_p/\psi_p\bmod p]$, where $\psi((a))=a/\epsilon(a)$ is the Grossencharacter of $E$. Put $h=\psi\eta$, $T=\mathcal O(\bar\psi_p\eta^{-1})$, $T'=\operatorname{Hom}_{\mathcal O}(T,\mathcal O(1))=\mathcal O(\psi_p\eta)$, and $A'=T'\otimes_{\mathcal O}\Phi/\mathcal O$. Let $L/I$ be the cyclic extension cut out by $\eta$. The global group $\Delta$ has order $m$ and the place over $p$ is unique, totally ramified of degree $m$. Put $B=L_w$. We use the finite local condition coming from $E$ after restriction to $L$ and descent in the displayed characters. All excluded fixed primes can be omitted once for the fixed CM data.

The [earlier fixed-curve integral global comparison](R1082-original-cm-companion-integral-index.md) applies when $L(\bar h,1)\ne0$. It gives an actual $(5)$-smoothed class $z\in H^1(G_{I,S},T)$, a free global line, finite $H^2$, and
$$
 [H^1(G_{I,S},T):\mathcal O z]_{\rm length}
       =\operatorname{length}_{\mathcal O}H^2(G_{I,S},T).
$$
Here $S$ consists of the places over $2,137,p$ and the infinite place. Good inert primes with this nonvanishing have relative density one. The [previous complete CW estimate](R1082-full-companion-cw-integral-bound.md) is
$$
 v_p(L(\bar h,1)/\Omega)\ \ge s-1+1/m,
 \qquad s=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q).
$$
The formulas below identify an integral local test of this very class and the full residual finite condition at the varying prime.

## The primitive lattice and the four normalizations

Take the common strict Honda coordinate on the source with $[-p]s=-ps+s^q$ and $ds(O)=\omega(O)$. Under the chosen complex and $p$-adic embeddings use $P_1=\Omega/p$, $s_1=s(P_1)$, and $t=s_1^{p-1}$. Then $s_1^{q-1}=p$, $t^m=p$, $B=\Phi(t)$, and $\sigma t=\eta(\sigma)t$. These identifications use the true local action $\sigma s_1=[\psi_p(\sigma)\bmod p]s_1$ on $E[p]$. The complete first torsion field is $M=\Phi(s_1)$, of degree $q-1$. Over $B$ its subgroup has order $p-1$ and acts on $E[p]$ by all $\mathbf F_p^\times$. Thus $E(B)[p]=0$. The reduction group over $k$ has order $(p+1)^2$, so the $p$-completed local points form the formal group.

The finite local lattice for $T'$ is $E(B)^\wedge_{\eta^{-1}}$ via restriction, since $m$ is a $p$-unit. This assertion uses the twist on both the coefficient and the Galois action. In the Honda coordinate the $\eta^{-1}$ condition on a point is literally $\sigma s(P)=\eta(\sigma)^{-1}s(P)$, since each Teichmüller scalar acts linearly. The integral solutions are $t^{m-1}\mathcal O$, by the Eisenstein basis $1,t,\ldots,t^{m-1}$. On this particular eigenspace every point is in the usual exponential convergence range, as $(m-1)/m>1/(p-1)$. Both the normalized formal logarithm and its inverse preserve the lattice bijectively. For example the logarithm has derivative integral with constant one and its degree-$n$ coefficient has denominator dividing $n$; on this disc the nonlinear part is strictly contracting. In particular $P_*=\exp_{E,\omega}(t^{m-1})$ is a primitive integral generator after untwisting. This argument does not assume a small absolute ramification index for all of $B$.

Use the $\mathcal O$-valued evaluation pairing between the CM Tate line and its $\mathcal O$-linear dual with twist. Its composition with $\operatorname{Tr}_{\Phi/\mathbf Q_p}$ identifies the usual linear dual since the different of $\Phi/\mathbf Q_p$ is a unit. Use the cup order for which the Bloch--Kato dual exponential is adjoint to the exponential on $T'$. Write $\mathcal J(z)$ for this $\mathcal O$-valued local Tate test at $P_*$. This means that testing $aP_*$ gives the scalar trace of $a\mathcal J(z)$ for every $a\in\mathcal O$. It retains both $\mathbf Z_p$ coordinates. Choose the fixed Betti CM-dual basis $\gamma$ which evaluates to one on the homology generator corresponding to $\Omega$. Then $\operatorname{per}_\psi(\omega)=\Omega\gamma$. This is a generator of the $\mathcal O$-linear dual lattice via Betti--étale comparison. A fixed fractional Gaussian choice of the initial homology model may equivalently be changed to this physical one at the outset.

To compute the restricted $z$, take the fixed $\psi$-class over $L$ and corestrict after tensoring the character line $\eta^{-1}$. Restriction back to $L$ gives $\sum_{\sigma\in\Delta}\eta^{-1}(\sigma)\sigma z_L$, with the same $(5)$-smoothed Robert system. This is the unnormalized norm, not its average. It follows either on the finite norm-compatible tower by restriction of corestriction, or by specialization of its group-algebra pushforward. The basis of the twist is $1$. Apply Kato, Proposition 15.9 and (15.9.1), **with the fixed** $\psi$, extension $K'=L$ and character $\chi=\eta^{-1}$. The sum with precisely this weight is his period formula. The smoothing is $N(5)-\psi((5))\chi((5))^{-1}=25-5=20$, and the missing Euler primes divide the conductor of $h$. In the fixed differential, it gives
$$
 \exp^*(\operatorname{res}_w z)
      =20\,\iota_p(L(\bar h,1)/\Omega)\,\omega.
$$
All conjugate coefficients in this equation use the chosen physical embedding. The coefficient on the right is the $\eta$-line in $B$. Upon pairing with $t^{m-1}$, the product is $\Delta$-invariant. Local restriction multiplies the invariant map by $m$, whereas the de Rham pairing over $B$ takes the trace to $\Phi$. Thus
$$
 \mathcal J(z)=m^{-1}\operatorname{Tr}_{B/\Phi}
       \left(20t^{m-1}\iota_p(L(\bar h,1)/\Omega)\right)
       =20t^{m-1}\iota_p(L(\bar h,1)/\Omega).
$$

For a direct physical comparison use $U_-$ with divisor $\sum_{a\bmod f}^\times\bar\epsilon(a)[-\Omega a/f]$ and $F=d\log U_-/\omega$. Write
$$
 C_p=(q-1)^{-1}\sum_{u\in k^\times}[u]^{1-p} F([u]P_1).
$$
The full Eisenstein series on the classes $pa+fu$ gives $L(\bar h,1)/\Omega=-(q-1)i C_p/(4fp)$, with $\bar\epsilon(p)=-1$, $[f/\bar f]=i$ and the four Gaussian generators counted once per ideal. For each line $H\subset E[p]$ use the invariant differential of $E/H$ with cotangent $d(\operatorname{Norm}_H s)(O)$. If the line is generated by $[u]P_1$, its pullback scalar is $-[u]^{p-1}t$. Write $F_H=d\log(\operatorname{Norm}_H U_-)/\omega_H$. The [actual cyclic-quotient norm identity](R1082-actual-cyclic-quotient-norm-trace.md) and $F(O)=0$ give $C_p/t=-\sum_H F_H(O)/(q-1)$. For the line of $P_1$, write $F_H(O)=\sum_{j=0}^{m-1}c_jt^j$ in the integral power basis. Its trace is $m c_0$. Combining these three exact equalities and $t^m=p$ gives
$$
 \boxed{\mathcal J(z)
   =-\frac{5i(q-1)}f\,\frac{C_p}{t}
   =\frac{5i}f\sum_{H\subset E[p],\,|H|=p} F_H(O)
   =\frac{5im}f\,c_0.}
$$
The factor $1/p$ in the complex-to-division formula is canceled by $t^m$, not discarded. In particular $v_p(\mathcal J(z))\ge s$. A value at most three would suffice for finiteness at $p$.

## The length of the genuine finite eigenspace

The residual characters of the local dual pair at $p$ are $\tau$ and $\tau^p$ up to ordering. Both are nontrivial on inertia, so the two local $H^0$ groups modulo $p$ vanish. Integral local Tate duality then gives perfect pairings on the two free rank-two $\mathcal O$ cohomology modules. More explicitly, the local $H^2$ groups vanish by duality, the $H^1$ groups have no $p$-torsion by the residual $H^0$ assertion, and finite-coefficient local Tate duality gives perfection at each exponent. The local Kummer lattice on the $T'$ side is saturated; Kummer followed by local duality or the exact sequence with the torsion-free Tate module of $H^1(B,E)$ proves this, then one applies the prime-to-$p$ idempotent. Testing its primitive basis $P_*$ consequently maps $H^1(\Phi,T)$ *onto* $\mathcal O$, with kernel the primal finite local condition. At $2,137$ the residual finite inertia character and its dual are nontrivial, of order prime to $p$. Their local cohomology vanishes, including integral $H^2$. Indeed the only inertia cohomology possibly contributed by tame pro-$p$ is in degrees zero and one, and in each degree the prime-to-$p$ inertia character remains nontrivial. The wild inertia of these places is pro-prime-to-$p$. The local conditions at all remaining primes are unramified.

For nonzero $L(\bar h,1)$ write $x$ for a generator of the global free line $H^1(G_{I,S},T)$. The finite local test of $x$ is nonzero. Poitou--Tate for the two complementary finite local conditions, or its usual comparison of relaxed and finite Selmer structures, gives an exact sequence
$$
 0\longrightarrow\mathcal O/\mathcal J(x)\mathcal O
 \longrightarrow\operatorname{Sel}_f(I,A')^\vee
 \longrightarrow H^2(G_{I,S},T)\longrightarrow0 .
$$
The maps here use the full integral local modules. The absence of the possible final local $H^2$ term follows from the preceding inertia checks. On a compact dual use the trace pairing to identify the integral $\mathcal O$-dual, or its conjugate under the opposite scalar convention; the lengths agree. Combining this sequence with the earlier signed-minor equality gives
$$
  v_p(\mathcal J(z))=\operatorname{length}_{\mathcal O}
   \operatorname{Sel}_f(I,A').
$$
Restriction to $L$ identifies the finite group on the right with the $\eta^{-1}$-eigenspace of the usual Selmer group of the fixed $E/L$. The idempotent is integral and commutes with all the local Kummer conditions, since the extension degree is prime to $p$. Finiteness kills the divisible Mordell--Weil summand of this component, hence this group is $M_\eta=e_{\eta^{-1}}\Sha(E/L)[p^\infty]$. This conclusion does not assume finiteness on any other character.

Its elementary divisors have paired multiplicities over $\mathcal O$. Indeed the Rosati involution on $\mathcal O$ is the Gaussian conjugation, and the adjoint of $\sigma\in\Delta$ is $\sigma^{-1}$. Since $\bar\eta=\eta^{-1}$, the idempotent is self-adjoint for the ordinary Cassels--Tate pairing. Its summand is finite and has no divisible radical, hence has a perfect alternating $\mathbf Z_p$-pairing. Complex conjugation acts semilinearly and preserves this summand: it inverts $\Delta$ and conjugates $\eta$ simultaneously. It is an isometry of the global Cassels--Tate pairing by functoriality and the invariance of the sum of local invariants. Its two signs are orthogonal as $2$ is a unit. Thus $M_\eta^+$ alone has a perfect alternating pairing, and $M_\eta=\mathcal O\otimes_{\mathbf Z_p}M_\eta^+$ since $i$ exchanges the signs. Finite symplectic groups have paired elementary divisors. In particular the valuation of $c_0$ is even whenever finite.

## An exact residual comparison at the inert prime

Let $\bar T_E=E[p]$ as a $k$-line with action $\tau$. At the specified place $T'/p$ has character $\tau^p$, even globally if $\tau$ denotes the full residual character of $T_p E$. Use the semilinear isomorphism $\xi\mapsto\xi^p$ after taking the basis $P_1$ of $E[p]$ and the basis $1$ of the character twist. We show this isomorphism carries the actual residual $E$-Kummer condition at $\Phi$ onto that of $T'/p$. It is insufficient to compare the tame characters alone.

Take points in the common Honda group with $s(P)=p$, $s(P')=t^p$. The first is a primitive local Kummer generator over $\Phi$. The second is a primitive member of the $\eta^{-1}$ lattice over $B$, and differs from the preceding logarithmic generator at most by an $\mathcal O^\times$-multiple. Over $M$ the twists are trivial. Give $M$ the valuation $v(s_1)=1$, so $v(p)=q-1$. Divide $P$ by the actual $[-p]$, writing its preimage in coordinate $s_1 X$. Then
$$
 X^q-X=s_1^{-1},\qquad v(X)=-1/q .
$$
For $P'$ the corresponding equation is $Y^q-Y=s_1^{-p}$. In the field $M(X)$ the element $X^p$ is an approximate root: by expansion of $(X+s_1^{-1})^p$ the mixed terms have valuation at least $q-1-(p-1)-1>0$. The derivative of $Y^q-Y$ there is a unit. To apply Hensel integrally, shift the variable by $X^p$. For $1\le j<q$, $\binom qj$ is divisible by $p$ and the coefficient $\binom qj(X^p)^{q-j}$ has valuation at least $q-1-p>0$. The linear coefficient after subtracting $Y$ is $-1$ modulo the maximal ideal. The leading coefficient is one. Thus there exists $Y=X^p+\varepsilon$ with $v(\varepsilon)>0$ solving the second equation.

For $\sigma\in G_M$, label the translation of the first division point by $u_\sigma P_1$, $u_\sigma\in k$. In the Honda addition law the mixed terms, after dividing coordinates by $s_1$, have positive valuation since $v(s_1X)>0$ and each mixed monomial has a torsion argument of valuation at least one. Consequently $\sigma X-X$ is integral and has residue $u_\sigma$. Similarly the residue of $\sigma Y-Y$ is the label on the second division point. Applying $\sigma$ to $Y=X^p+\varepsilon$ gives
$$
 \overline{\sigma Y-Y}=u_\sigma^p:
$$
in expanding $(X+(\sigma X-X))^p-X^p$ every mixed binomial coefficient is divisible by $p$ and $\lvert v(X)\rvert=1/q$. This identifies the *cocycles* on $G_M$, up to the common sign for division by $-p$ versus $p$. Restriction is injective because $[M:\Phi]=q-1$ is a $p$-unit. Scalar extension and Frobenius on $k$ transport the two entire one-dimensional finite conditions at the original place. At the remaining places of $I$, ramified residual cohomology is zero at $2,137$ as above, and unramified cohomology is carried to itself at the good places.

Global and local Kummer sequences now yield
$$
 \dim_k M_\eta[p]
   =\dim_k\operatorname{Sel}_p(E/I)
   =\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q).
$$
For the first equality, $A'(I)[p]=0$ by the nontrivial inertia at $p$, so finite-coefficient descent identifies the $p$-torsion of the $p^\infty$ Selmer group with the residual Selmer group having the preimage local conditions. At $p$ local invariants likewise vanish, so this preimage is the reduced finite Kummer lattice just matched. At other good primes the unramified residual condition is exactly the local preimage: this follows from the ordinary good-reduction Kummer sequence for $E$ over $L$, followed by the prime-to-$p$ idempotent. For the last equality use restriction from $\mathbf Q$, the two signs of actual complex conjugation, and multiplication by $i$ interchanging them. Thus an upper bound of two on the number of generators of this explicit, finite, relative Tate--Shafarevich summand implies already $\Sha(E/\mathbf Q)[p]=0$. Its scalar length is the valuation of the displayed integral trace. The result above does not bound that length or number of generators as $p$ varies.

Primary references for the integral global input and the normalized period: Johnson-Leung--Kings, Theorem 5.2 and Lemmas 4.7 and 6.1, [source](https://arxiv.org/pdf/0804.2828); Kato, Proposition 15.9 and (15.9.1), [source](https://www.numdam.org/article/AST_2004__295__117_0.pdf). For exponential adjunction see Berger, *Bloch and Kato's exponential map: three explicit formulas*, §§I–II, [source](https://arxiv.org/abs/math/0209283); for the two-Selmer-structure global duality sequence see Mazur--Rubin, Theorem 2.3.4, [source](https://doi.org/10.1090/memo/0799); for the Cassels--Tate pairing and its divisible kernel see Poonen--Stoll, [source](https://arxiv.org/abs/math/9911267).
