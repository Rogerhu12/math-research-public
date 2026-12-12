# A finite Kummer test at the shallow prime and a specified wild Hecke packet

Use $Y,X,\pi,s,D,N,\Omega$ and $V_c$ of [the wild torsion vanishing theorem](R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md) and [the division test](R2119-a-full-level-division-test-with-the-actual-shallow-euler-factors.md), $h_K>1$, $n=1,k=2$. Write $J=J(X)$, where $X$ is the projective frame component quotient by $w$, and put
$$
 q\mid C,\qquad c=C/q,\qquad \delta=\chi_K(q),\qquad
 \ell=(q-\delta)/p,\qquad V=V_c\in J(M_0),\qquad
                         A_q=T_q-1-\delta.
$$
Take arithmetic Frobenius $F$ at the chosen place above $q$. In the split case $F$ fixes $M_0$ by the actual pole condition, and in the inert case $F^2$ fixes $M_0$ by dihedrality. In particular $F$ fixes $V$ in the first case, and $F^2$ fixes it in the second. Choose $P$ with $pP=V$ and put
$$
          \kappa(g)=gP-P\in J[p]\qquad(g\in G_{M_0}).
$$
All these data as used below are unramified locally at $q$, by good reduction, $q\ne p$, and unramifiedness of $M_0$ at $q$.

Let $\rho$ be any nonzero residual good-Hecke quotient of $J[p]$, allowing a coefficient-field extension. Write $W$ for its Galois module, with the $T_a$ away from $p$ acting by prescribed scalars in a finite field $k$ of characteristic $p$. Use $\kappa_W$ for the projected cocycle. Suppose $W^{G_{M_0}}=0$. In particular this holds for a two-dimensional representation absolutely irreducible on $G_{M_0}$. All operator formulas using $F$ mean its action on the designated module.

**Theorem (proved).** If no characteristic-zero good-Hecke system in the support of the full wild CM projections is congruent to the designated system at all good primes at some coefficient place over $p$, then for every $g\in G_{M_0}$ one has
$$
               A_q\kappa_W(g)=(g-1)S_q,                             \tag{1}
$$
where the vectors on the right are explicitly
$$
 S_q=\begin{cases}
 (1-F^{-1})\kappa_W(F)&\delta=1,\\
 F^{-1}\kappa_W(F^2)&\delta=-1.
 \end{cases}                                                       \tag{2}
$$
Consequently, in the following cases a single nonzero vector forces the specified residual congruence on a **nonzero** full wild CM projection:
$$
 \begin{array}{c|c|c}
      & \text{hypothesis on }W&\text{nonzero test}\\ \hline
 \delta=1 &(F-1)^2=0 &(F-1)\kappa_W(F)\ne0\\
 \delta=-1&F^2=1 &\kappa_W(F^2)\ne0.
 \end{array}                                                       \tag{3}
$$
Indeed the middle column says exactly that $A_q$ vanishes on $W$, by Eichler–Shimura and $q\equiv\delta\bmod p$. Thus (1) implies $S_q=0$. These zero or nonzero tests are independent of the chosen division $P$ because the coboundary change is killed by the middle column.

If all full wild CM projections vanish, (1) and (2) hold on $J[p]$ itself, without any irreducibility condition. The conclusion also applies in the presence of other nonzero wild projections, and makes no hypothesis on the $q$-adic depth of their logarithms.

## 1. The residue of the division point

We first give the argument with no Hecke multiplier. Put $B=[N D-t\Omega_Y]$ with $t=\deg D$. When $Q=[(s-1)D]$ is zero the previous division argument gives
$$
               B=\pi^*R,\qquad pR=A_qV,\qquad R\in J(M_0).
$$
The additional information is the **exact reduction** of this division:
$$
           \bar R=\begin{cases}
             \ell\bar V&\delta=1,\\
             \ell F\bar V&\delta=-1 .
           \end{cases}                                             \tag{4}
$$
For this use the $q$-free parent divisor on $Y$ from [the first tame layer](R2119-all-tame-principal-parts-of-the-wild-difference-at-a-shallow-pole.md). Its trace from $H_{cp^2}$ to $M_0$ is precisely $\pi^*D_c$, since the last-step relative group is the whole group of order $p$ on each fibre. The selected descendants have multiplicity $\ell$ above each parent after reduction. In the ordinary split case their common target is the inverse Frobenius of the parent, up to central scalar on the marking, and in the supersingular inert case it is the Frobenius target. For the first assertion the quotient by the common étale subgroup is Verschiebung to the inverse Frobenius twist. For the second the common subgroup is the relative Frobenius kernel. Both assertions respect the projective frame. Frobenius preserves the entire sum of cusps. Since $t=p\ell\deg D_c$ and $\pi^*\Omega_X=p\Omega_Y$, this gives the reduction of $B$ as $\ell\pi^*F^{-1}\bar V$ or $\ell\pi^*F\bar V$, respectively. Pullback is injective on geometric Picard groups also in characteristic $q$: it is the same tame cyclic cover with total cusp ramification, as seen by the order-$p$ cusp translation on the smooth models or the Tate chart, and the eigenfunction argument of the wild torsion theorem applies. This proves (4).

The reduction of $A_qP-R$ is now computable by the good Frobenius identity $T_q=F+qF^{-1}$ on the special Jacobian. In the split case subtract $(q-1)P$, obtaining
$$
        (F+qF^{-1}-1-q)P=(1-qF^{-1})(F-1)P.
$$
In the inert case subtract $(q+1)FP$, obtaining
$$
         (F+qF^{-1}-(q+1)F)P=-qF^{-1}(F^2-1)P.
$$
In both calculations arithmetic Frobenius on reduction agrees with the chosen lift on torsion. The final differences are $p$-torsion. Reduction is injective on it, and $q\equiv\delta\bmod p$, so $A_qP-R$ is given by (2) already over characteristic zero. Applying $g-1$ proves (1) on the whole module.

## 2. Localization at the designated system

Let $\mathbb T$ be the integral good-Hecke image acting on the product of the two Jacobians. It is finite free over $\mathbf Z$ and rationally semisimple. Its designated residual kernel is a maximal ideal $\mathfrak m$. If the designated congruence is absent, there is an integral $H\in\mathbb T$ annihilating $Q$ modulo torsion and nonzero modulo $\mathfrak m$. Here full wild support means exactly the support of $Q$ in the rational Mordell–Weil space, since $\sigma-1$ cuts out the nontrivial last-step characters. To see the assertion on $H$, the image order in the rational factors supporting this vector embeds into a product of rings of integers with finite index. If its kernel lay inside $\mathfrak m$, some prime of that product would lie over the induced maximal ideal by integrality. This would be a congruent system. The zero support case admits $H=1$.

We can and do take $H$ represented by a sum of monomials of **square total determinant** modulo $p$. Here care is necessary since an individual nonsquare Hecke correspondence need not commute with the geometric generator $s$. In a polynomial representing $H$ write $H^+$ and $H^-$ for its square and nonsquare parts, by the product of the Hecke indices with multiplicities. On the two-component projective frame curve modulo $U$, prime-to-$p$ isogenies commute with frame translations. A monomial exchanges components exactly when its total determinant is nonsquare by the Weil pairing. In identifying the component with $Y$, returning by $w$ inverts $s$. Consequently $sH^+=H^+s$ and $sH^-=H^-s^{-1}$ on the upper Jacobian. Since $sQ=\sigma Q$ and the correspondences are rational, the vectors $H^\pm Q$ satisfy $sH^\pm Q=\sigma^{\pm1}H^\pm Q$. They are killed by the $\sigma$-norm. They cannot cancel nontrivially in the rationalized point group: a common vector would be fixed by $\sigma^2$, hence by $\sigma$, while the norm acts there by $p$. Thus both are torsion. At least one of these polynomials has nonzero scalar on the designated quotient. Use it if it is $H^+$ and use $(H^-)^2$ otherwise.

Write $H_Y,H_X$ for the two actions of this new polynomial. The vanishing proof applies to $H_YQ$. Indeed each of the chosen monomials commutes with the deck translation and the compensating inertia action, since it preserves the chosen component and both frame translation and Galois action commute with the isogeny correspondences there. Pullback and pushforward along $\pi$ commute with the good Hecke action by transport of the frame level along isogenies of degree prime to $p$ (here the frame level is a power of $p$). The prime-to-$p$ torsion argument and the telescoping identity give $p H_YQ=0$ and trivial action of $\sigma$ there. Hence this class is deck-invariant. It is fixed by the compensating action, so it comes uniquely by pullback from $J[p]$. All of $J(M')[p]$ is zero: the inertia-reflection argument makes its action factor through signs, and both possible characters are excluded at levels $p$ and $p^2$ as in the wild torsion theorem. Thus $H_Y Q=0$. The same compensating-action argument on $H_Y B$ gives
$$
       H_Y B=\pi^*R_H,\qquad pR_H=H_X A_qV,\qquad R_H\in J(M_0).
$$
Reducing at $q$ gives (4) with $R_H,H_X V$ in place of $R,V$. Hecke endomorphisms commute with reduction at good primes, also at $q$ by extension to the Néron model. Interpreting the preceding calculation for $H_X A_qP-R_H$ gives (2) multiplied by $H_X$. After projection to $W$ the scalar $H_X$ is nonzero, so cancellation gives (1). This proves the theorem.

## 3. Both signs can trigger the stronger test

Fix $c$ and $V=V_c$ while varying a fresh prime $q$. We show that the finite Frobenius conditions can be nonempty under assumptions on a **single** residual packet. This statement concerns compatible field and Frobenius conditions, without asserting existence of an exceptional source at these primes.

Suppose

1. $W$ is absolutely irreducible over $k$ on $G_{M_0}$, and a complex conjugation $\iota$ acts nonscalarly on $W$.
2. The cocycle class of $\kappa_W$ on $G_{M_0}$ is nonzero and the residual image of $G_{M_0}$ contains a central scalar different from one.
3. For the split assertion the image of $G_{M_0(\mu_p)}$ on $W$ contains $1+N'$ with $N'\ne0$, $(N')^2=0$.

For example the nonzero Kummer condition holds on an elliptic quotient with $V$ not in $p$ times its $M_0$-points, and the image hypotheses hold for a surjective mod-$p$ elliptic representation since the derived series has perfect $\mathrm{SL}_2(\mathbf F_p)$ and the field $M_0$ is dihedral. Under these hypotheses both tests in (3) hold on positive-density Frobenius conditions, separately for the two signs. The same conclusion for the inert sign needs only the first two assumptions.

Indeed let $U'=G_{M_0(W)}$, where the notation means adjoining the field of the representation, and $U=G_{M_0(W,\mu_p)}$. The restriction $\varphi=\kappa_W|_U$ is a homomorphism with nonzero $k$-span equal to $W$. On $U'$ this follows by inflation-restriction and the central scalar lemma for degree-one cohomology. Explicitly evaluating a cocycle at the two orders of a product with the central scalar makes it a coboundary. Passing to $U$ has prime-to-$p$ index since adjoining the roots of unity has that degree bound. The image span is stable under $G_{M_0}$ and nonzero, proving the assertion.

For split $q$ start with a lift $g\in G_{M_0(\mu_p)}$ of $1+N'$ and replace it by $g h$ with $h\in U$. The Kummer value changes by $(1+N')\varphi(h)$. The nonzero span allows $N'\kappa_W(gh)\ne0$. This gives a split Frobenius with $q\equiv1\bmod p$, trivial on $M_0$, as required.

For inert $q$ consider $F=\iota h$ for $h\in U$. If $\varphi((\iota h)^2)=0$ for every $h$, then
$$
                      \varphi(\iota h\iota^{-1})=-\varphi(h).
$$
For $g\in G_{M_0}$, evaluate this identity on $ghg^{-1}$ and use equivariance of $\varphi$ under $G_{M_0}$. It follows that $g$ and $\iota g\iota^{-1}$ have the same action on all of $W$. By absolute irreducibility this would make $\iota$ scalar on $W$, a contradiction. Thus some $F$ has $\varphi(F^2)\ne0$. Its cyclotomic sign is $-1$ and it acts by a reflection on $M_0$.

In both cases apply Chebotarev after taking the finite normal closure of the Kummer extension for $V$ and the designated module and cyclotomic fields. For a prescribed representative one chooses a place giving that Frobenius. The necessary identities above must hold at every place. Thus the selected rational primes give actual obstructions without any choice of place by the source.

## 4. Even an arbitrarily deep Euler factor can be insufficient

For example take a Hecke-equivariant elliptic quotient $A$ with surjective residual representation, and the image $V_A\notin p A(M_0)$. In the preceding construction one may demand $q\equiv\delta\bmod p^a$ and $A_q$ divisible by $p^a$ as an endomorphism of $A$, for any prescribed $a$. For the inert construction take $U_a=G_{M_0(A[p^a],\mu_{p^a})}$ instead of $U$. The preceding span argument still works. The element $-I$ over $M_0$ lifts to $-I$ modulo $p^a$ by taking a sufficiently high odd $p$-power of a matrix congruent to $-I$. Its action is central on the joint finite field and it acts nontrivially on $A[p]$. Thus the restricted Kummer homomorphism is nonzero. Taking $F=\iota h$ exactly as above gives the claimed conductor congruence and $F^2=1$ on $A[p^a]$, so $T_q$ vanishes on $A[p^a]$ by Eichler–Shimura.

For the split conclusion here assume the image over $M_0$ contains $\mathrm{SL}_2(\mathbf Z/p^a)$ on $A[p^a]$. Choose the lift of the elementary upper unipotent with off-diagonal entry one. Its determinant is one and $F+F^{-1}=2$ on $A[p^a]$, so $T_q-2$ vanishes there, while its reduction is a nonidentity unipotent. Translate by $U_a$ as before. An endomorphism killing $A[p^a]$ is divisible by $p^a$ by the quotient property of multiplication. These assertions also work with an additional prescription of splitting in $H_p$ on the split side, and of complex conjugation on $H_p$ on the inert side, when $p\nmid h_K$, since $H_p/M_0$ has prime-to-$p$ degree and the unipotent lift can be raised to that degree without losing the mod-$p$ condition.

More generally, to keep trivial Euler divisibility on the **whole** $J$ to depth $a$ in the inert case, it suffices that $\kappa_W$ restrict nontrivially to $G_{H_p(J[p^a],\mu_{p^a})}$. The preceding conjugation proof works verbatim with this normal subgroup. The assertion then uses exactly the same auxiliary Frobenius data as [the deep division construction](R2119-arbitrary-division-at-one-shallow-prime-with-the-required-wild-field.md), but with an additional Kummer lift which precludes vanishing.

## 5. What this says when the negative logarithm is deep

The test uses prime-to-$q$ torsion in the special fibre. [The logarithmic transport theorem](R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets.md) at a true pole controls a different component of the local point. In fact $B$ has the same reduction as the normalized multiple of the full parent pullback used in (4), even when $Q\ne0$. A formal lift of its difference from that pullback is in the formal kernel at $q$, where multiplication by $p$ is an automorphism. In particular no amount of $q$-adic divisibility of a single logarithmic direction forces the residue identity (4) on a proposed global $p$-division. When (3) succeeds, at least one nonzero wild projection congruent to the designated system must still occur. Its paired logarithm remains subject to the negative-direction constraint and to the exact transport formula. This argument gives no lower bound on either nonzero logarithm.
