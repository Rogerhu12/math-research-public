# A second original positive Selmer class from the mixed Hall points, using a prescribed length-two evaluation

**已证明。** 假设在所取研究素数 $p$ 处，固定 $E_{137}/\mathbf Q$ 的 usual $\Sha[p^\infty]$ 无限。对原大素因子一标 $q$，可以选择无穷多个额外真辅助素数 $t$。在同一个 $L_q L_t$ 的 $p-1$ 条满导子方向中，非挠原 Heegner 迹至多一条具有奇数增广阶。至少 $p-2-r$ 条给出与原 $y_q$ 线性无关的正号、在 $q,t$ 均严格为零的 usual Selmer 类；这些新方向之间未要求线性无关。至少一条非挠迹的阶不超过原 $r$。

## The fixed ordinary and transverse local conditions

Retain the original $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$, $E=E_{137}$, the original prime-degree ring class field $L_q/K$, and all the markings of [the one-prime Selmer class](R1082-the-first-surviving-original-hall-binomial-is-positive-usual-and-strict-at-q.md). Put $V=E[p]$, $k=\mathbf F_p$. The old positive class $y=y_q$ is strict at $q$. Fix $P_+\in E(\mathbf Q)$ with nonzero finite localization at $q$, and the negative point $Z\in E(K)^-$ with nonzero finite localization at $q$. The entire usual negative residual Selmer over $K$ is $kZ$. The positive part contains $E(\mathbf Q)/p$, of dimension at least two. The hypothesis on $\Sha$ makes its dimension at least three.

For any degree-$p$ cyclic field $C$ under discussion let $A_C=\ker(\operatorname{Res}_{C/K}E\to E)$. Put $z=s^{1/2}-s^{-1/2}$, for the fixed generator $s$ of its quotient circle. This is a uniformizer of $\mathcal O=\mathbf Z_p[\zeta_p]$. The physical $A_C[z]$ is the diagonal copy of $V$ in $E^p$. At $v=q$, and later at $t$, one has $E(\mathbf F_{v^2})[p^\infty]=V$ since $F_v^2=[-v]$ and $p\parallel v+1$. If $C$ is totally ramified here, its local points of $p$-power order in the norm kernel are precisely diagonal $V$; the formal pro-$v$ part does not enter the Kummer image. For a diagonal point $D$ take a $z$-divisor in the split group over the ramified extension using a linear polynomial in the label with successive difference $D$ (the sum of its entries is zero modulo $p$). Its Kummer cocycle at tame inertia gives a unit multiple of $D$ and at a lift of Frobenius fixing the ramified field gives zero. Thus the exact $z$-condition is the transverse plane. The same transverse plane works for every nonzero slope at a given place: all the local ramified degree-$p$ fields here are the one actual ring-class field, the other prime splitting there because its ideal is rational principal. At places away from ramification the residual $z$-condition is the usual one on $V$. To see this, pass to the common finite unramified splitting field. On the split variety the elementary divisors of $z$ give the ordinary $V$-Kummer space, and both local conditions reflect from that field by the norm on the dual abelian variety. Norm is onto at good places (Lang on reduction and trace on the formal group graded quotients); at $2,137$ the geometric component groups have order prime to $p$.

Apply this to $A=A_{L_q}$. Every $V$ class usual away from $q$ is orthogonal at $q$ to the two finite point localizations of $P_+,Z$, which span the entire finite plane. Hence it is already usual there. The transverse intersection with that plane is zero, so
$$
 \mathrm{Sel}_z(A/K)=\mathrm{Sel}_p(E/K)^{\mathrm{strict}\ q}.
 \tag{1}
$$
It is wholly positive, has dimension at least two, and contains the line $ky$. Indeed $A(K)\otimes\mathbf Z_p$ is free of $\mathcal O$-rank one by [the integral norm-kernel bound](R1082-the-complete-original-hall-orbit-bounds-the-full-usual-group-of-the-prime-degree-norm-kernel.md). Its primitive point $T$ obtained by dividing the original trace to its exact augmentation order $r$ has $z$-Kummer class $y$ up to a unit. For this last identification, $p/z=s^{1/2}D_1$ on norm-zero points, where $(s-1)D_1=p-N$. Restricting $\kappa_z(T)$ and projecting a diagonal entry is precisely the ordinary $p$-Kummer of $(p/z)T$. Restriction is injective on $H^1(K,V)$. The same identification applies to every mixed field below.

## A genuine negative lift on the fixed norm variety

Write $S=\Sha(A/K)[p^\infty]$. It is finite, killed by $p$, by the integral bound and $r<(p-1)/2$. Equation (1) gives $S[z]\ne0$, and the natural $c$-action here is positive. The map from the usual $z$-Selmer to Weil–Châtelet is literally induced by $A[z]\hookrightarrow A$, so the sign is the physical one. On the point Kummer map conjugation at $z$ incorporates $czc^{-1}=-z$.

Use the actual $K$-isomorphism $\phi:A^\vee\to A$ of the integral permutation lattices, multiplication by $z$ from the quotient by the diagonal to the augmentation ideal. It has $\phi^\vee=-\phi$ and $c\phi c^{-1}=-\phi$, directly by the transpose in that permutation lattice and by $s\mapsto s^{-1}$. Define the perfect pairing on the **finite usual** group $S$ by $[u,v]=\langle u,\phi^{-1}v\rangle_{\rm CT}$. Functoriality and antisymmetry of the Cassels–Tate pairing give
$$
 [u,v]=[v,u],\qquad [cu,cv]=-[u,v],\qquad [zu,v]=-[u,zv].
 \tag{2}
$$
For the last identity the Rosati transpose on this label sends $s$ to $s^{-1}$. Everywhere locally trivial classes stay so under all these maps. In particular $(S[z])^\perp=zS$. The whole $S[z]$ is positive, hence totally isotropic by the second identity of (2) and oddness of $p$. Therefore $S[z]\subset zS$. No assertion about an abstract self-dual module is needed.

Choose $0\ne d\in S[z]$ and $b_2\in S[z^2]^-$ with $z b_2=d$, using the negative projector on any preimage. Lift $b_2$ to an actual class $\alpha\in\mathrm{Sel}_{z^2}(A/K)^-$ using the usual Kummer exact sequence and the negative projector (the isogeny $z^2$ commutes with $c$). Write $\alpha_0=z\alpha\in\mathrm{Sel}_z(A/K)^+$. Its image in $S[z]$ is $d$, so $\alpha_0$ and $y$ are independent as classes in $H^1(K,V)$. The three residual classes $\alpha_0,y,Z$ are independent by their signs.

## Selecting the extra prime on the full length-two lattice

Let $F=K I L_q(E[p],\mu_{p^2})$, meaning the compositum of these fields. The residual restrictions of the three classes to $G_F$ have full joint translation image $V^3$. Indeed the central scalar $-1$ of the CM image is central on the compositum with the cyclotomic field and can act trivially on $L_q$ by total ramification at $q$. Sah's lemma gives injectivity. Absolute simplicity and $\operatorname{End}_{G_K}(V)=k$ then give the joint assertion from independence. Over $F$ the action on $A[z^2]$ is trivial as well: $A[z^2]$ lies in the split array of $E[p]$, since $p-1\ge4$.

Choose a rational Frobenius lift $\tau$ initially inducing complex conjugation on $I,K,E[p],L_q$, with exponent $-1+p$ on $\mu_{p^2}$; the first wild cyclotomic layer is independent of the residual prime-to-$p$ CM torsion and of the $q$-ramified field. By multiplying a lift of $\tau$ by the preceding full translations, arrange at $\tau^2$ that the evaluations of $y,Z$ are nonzero on $V^+,V^-$ respectively and $\alpha_0$ evaluates to zero. The multiplier for a sign-$\delta$ residual class is $1+\delta c_E$, which is $2$ on the desired line.

Write $A[z^2]=V\otimes k[\epsilon]/\epsilon^2$ over $K$, where the quotient to $V$ is multiplication by $z$, the submodule $\epsilon V$ is the actual diagonal, and $z$ acts as $\epsilon$. This follows directly from the cyclic augmentation array; choose a generator $e_0$ with $z e_0$ the diagonal label, and take its anti-invariant part under $c$. For $d_q:G_K\to k$ the quotient character with $d_q(s)=1$, the action is $\rho_E(g)(1+\epsilon d_q(g))$. On $\epsilon V$ the Galois extension across conjugation is the ordinary $c_E$. Since $\alpha$ is negative and its evaluation at $\tau^2$ is in $\epsilon V$, that evaluation is conjugation-anti-invariant. Indeed $\tau^2$ acts trivially on the coefficients, $\tau$ commutes with its square, and a coboundary there is zero.

There is an additional independent translation on this $\epsilon V^-$ coordinate. Take $g$ from inertia at $q$ with $d_q(g)=1$; it acts trivially on $V$ and on $\mu_{p^2}$. Choose $h\in G_F$ with $\alpha_0(h)$ any prescribed member of $V^-$ and $y(h)=Z(h)=0$. The commutator $[g,h]$ fixes $F$ and all residual readings, but
$$
 \alpha([g,h])=(\rho_{A[z^2]}(g)-1)\alpha(h)
 =\epsilon\alpha_0(h).
$$
This is the actual cocycle identity, using that $h$ acts trivially and that the two coefficient matrices commute. On squaring the modified rational Frobenius lift, this variation is doubled on the negative coordinate. Thus Chebotarev in the finite Galois closure of the actual cocycle fields gives infinitely many $t$ satisfying all earlier split, inert and exact-depth prescriptions, and
$$
 y(F_t^2)\ne0,\quad Z(F_t^2)\ne0,\quad
 \alpha(F_t^2)=\epsilon v_-,\qquad 0\ne v_-\in V^- .\tag{3}
$$
These evaluations take place on the original $q$-norm coefficient. Since $(t)$ splits in $L_q$, the $q$-label is trivial over $K_t$.

## A common negative line and the obstruction at the inactive endpoint

On $V$ impose the transverse conditions at $q,t$ and the original usual conditions elsewhere. Its negative part has dimension at most one. Indeed its map to the direct sum of the two negative singular lines is injective, as its kernel is usual and strict at $q,t$ and the negative usual space equals $kZ$. Its image satisfies the one reciprocity relation coming from $Z$, with both coefficients nonzero by the original choice at $q$ and (3). Consequently a nonzero member $b$ of this part has nonzero singular evaluation at both places. At $t$ its value on tame inertia is in $V^+$: conjugation acts on the $p$-tame generator by $t=-1$ in $k$, whereas the global class has sign minus.

For the *pure $q$* coefficient $A[z^2]$, such $b$ has no lift which is usual everywhere outside $t$, even allowing the relaxed local condition at $t$. Suppose it had a lift $B$. Use the actual perfect local Cartier-dual pairing from the norm-kernel bound, or its $k[\epsilon]/\epsilon^2$-valued version, with the true class $\alpha$. Global reciprocity makes the pairing at $t$ zero since at every other place the two classes are usual (and the condition at conjugate places is the same). But (3) is unramified with Frobenius value $\epsilon v_-$ and the singular value of $B$ reduces to a nonzero member of $V^+$. Their local pairing is a nonzero member of $\epsilon k$: finite and singular cup product here uses the Weil pairing of the two different Frobenius lines, up to a nonzero generator of the tame coordinate and the conjugate-place action. Explicitly the integral-duality calculation in the linked local lemma gives the additive character $w\mapsto-\operatorname{Tr}(w/(pz))$ modulo $\mathbf Z_p$ on $\mathcal O/z^2$. It kills the constant and takes $z$ to $-(p-1)/p$, which is nonzero. This contracts the nonzero socle cup to a nonzero ordinary local Tate invariant. The contribution is nonzero and gives the contradiction.

## Interpolation for the true finite local conditions

Define the genuine two-circle fields and full original points $B_c$ as in [the mixed Hall points](R1082-most-mixed-cyclic-fields-over-one-study-prime-have-a-nonzero-original-heegner-point.md). A full-conductor direction has character $d_q+c d_t$, $c\in k^\times$, for normalized generators. For the length-two coefficient on that norm variety, the same diagonal and anti-invariant basis as above gives action $\rho_E(g)(1+\epsilon(d_q(g)+c d_t(g)))$. For $B_c$ non-torsion let $r_c$ denote its exact $z$-valuation in the true norm kernel, and choose its primitive point $T_c$ after division. The signed and unsigned points have the same valuation by the Fricke relation; modulo $\pi$ on the point lattice, $c_{\rm conj}T_c=-(-1)^{r_c}T_c$. Hence its nonzero residual $z$-Kummer class has sign $(-1)^{r_c}$. It belongs to the just-described transverse Selmer group. If $r_c$ is odd, normalize it by a $k^\times$ scalar to be $b$. The actual point gives a lift of $b$ in its full usual $z^2$-Selmer.

Suppose there were two such odd directions $c_1\ne c_2$. Fix a single representative $b(g)$ for the common residual cohomology class. After adjusting by coboundaries, the two lifts have representatives $b(g)+\epsilon h_i(g)$. The equation on $h_i$ has inhomogeneous term linear in $d_q+c_i d_t$ acting on that same $b(g)$. Choose $a_1+a_2=1$, $a_1 c_1+a_2 c_2=0$. Then
$$
 b(g)+\epsilon(a_1h_1(g)+a_2h_2(g))
 \tag{4}
$$
is a cocycle for the pure $q$ coefficient lifting $b$.

At $q$, the two local coefficient actions are already identical to the pure one, $d_t|G_{K_q}=0$. Their local cyclic fields, permutation arrays, $z$ and diagonal bases coincide (the $q$-generator maps to the chosen generator in each). Thus (4) is usual at $q$. At every place away from $q,t$, pass to the common local unramified splitting extension $F'/F$ coming from $L_qL_t$. On that field the three coefficients have the same label space $k[\epsilon]/\epsilon^2$. At a study-prime place the equality of the actual filtered local groups is
$$
 \operatorname{res}H^1_{\rm Kum}(F,A_i[z^2])
 =\bigl(H^1_{\rm Kum}(F',V)\otimes_k\Lambda_i\bigr)^D,
 \qquad
 \Lambda_i=(p/z^2)I_i/pI_i ,
$$
with the specific descent action of that slope on the right. Here $I_i=z\mathbf Z_p[C_p]$, $D=\operatorname{Gal}(F'/F)$, and each $\Lambda_i$ is identified by its physical diagonal and odd label with $k[\epsilon]/\epsilon^2$. The complete proof is in [integral local descent and signed duality](R1082-integral-study-prime-local-descent-and-signed-duality-on-the-faithful-norm-label.md). Briefly, non-anomalous reduction and the formal logarithm give the true point lattice $pO_{F'}\otimes I_i$; the unramified integral normal basis makes this lattice and its $z^2$-multiple induced $D$-modules. Thus taking invariants commutes with its quotient by $z^2$. The actual cocycle identity $\kappa_{z^2}(P)=\kappa_p((p/z^2)P)$ identifies that quotient with the displayed finite subspace, and $V(F')=0$ makes restriction on ambient cohomology an isomorphism onto invariants. On restriction, (4) is the linear combination of the two usual cocycles in this one finite subspace. As a cocycle for the pure $q$ label it is invariant for that label's descent action, so the formula proves its usual condition at $p$.

At other unramified places the split label matrices likewise identify the finite conditions with two copies of the $V$-Kummer condition. Its Weil–Châtelet image restricts to zero. The kernel of local restriction on the *pure $q$ norm variety* is dual to the cokernel of the unramified norm on its dual point group. That norm is onto on the $p$-completion: Lang's theorem gives surjectivity on connected reduction, and trace does so on the formal group; at $2,137$ the geometric component group has order prime to $p$, since the unramified split variety is a product of copies of $E$. Hence the condition reflects there as well. No condition at $t$ is required by the obstruction. Thus (4) contradicts (3), and there is at most one odd direction.

## Independent positive original classes and the actual order bound

At least $p-1-r$ directions have non-torsion $B_c$ by the mixed Hall point count, which used exactly the nonzero $y(F_t^2)$ retained in (3). Hence at least $p-2-r$ have even order and yield nonzero positive classes. On the positive part, the two old usual testers $P_+,y$ span the two local positive finite coordinates at $q,t$, by $P_+(q)\ne0$, $y(q)=0$ and $y(t)\ne0$. Reciprocity makes each positive transverse class strict at both places, hence usual everywhere. Each is independent of $y$ since it vanishes at $t$ and $y$ does not.

Finally, were all nonzero $B_c$ divisible by $z^{r+1}$, the mixed Hall polynomial of actual reductions after $r+1$ divisions would have degree at most $r$ and nonzero constant. Changing $s-1$ to $z$ in that result has residue unit $1$. At least $p-1-r>1$ slopes would have nonzero reduction, so their points would have order exactly $r+1$: an extra $z$ factor forces zero reduction at the totally ramified $t$. But $r+1$ is odd. Therefore some nonzero $B_c$ has order at most $r$. If this exceptional-order conclusion is attained on an odd slope, its order is at most $r-1$. The positive classes obtained here need not be pairwise distinct, and this argument does not prove $r=0$ on the one-prime field.
