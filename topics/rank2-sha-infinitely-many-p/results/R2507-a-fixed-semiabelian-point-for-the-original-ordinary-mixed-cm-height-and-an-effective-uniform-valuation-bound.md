# R2507 — A fixed semiabelian point for the original ordinary mixed CM height and an effective uniform valuation bound

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-fixed-semiabelian-point-for-the-original-ordinary-mixed-cm-height-and-an-effective-uniform-valuation-bound.md)。以下保留全部证明正文。

# A fixed semiabelian point for the original ordinary mixed CM height and an effective uniform valuation bound

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and fix $P=(-6,3)$, $Q=(6,21)$. At a sufficiently large good split prime $r$ mark $\mathfrak p$ and the associated embedding $K\hookrightarrow\mathbf Q_r$. Put $b_r=b_{\mathfrak p}([\delta]P,Q)$ for the bilinear CM height of $\log_r\kappa_{\mathfrak p}$ with the Néron differential $dx/(2y)$, $b(S,S)=h(S)$, and $\log_r r=0$, as in [the mixed-height normalization](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). There are one fixed four-dimensional semiabelian variety $J/K$, one everywhere locally compact point $\Gamma\in J(K)$, one fixed $K$-linear functional $L$ and one fixed positive integer $m_0$ such that
$$
                     L(\log_r\Gamma)=-8\delta m_0^2 b_r.              \tag{1}
$$
The point is constructed from two rational functions and one principal fractional ideal. The form $L$ gives the conjugate CM eigencoordinate on the Lie algebra of $J$. The pair $(J,\ker L)$ is geometrically semistable for linear forms in logarithms. In particular, with an effectively computable constant depending only on the fixed data,
$$
                       1\le v_r(b_r)\ll r^{12}(1+\log r)^7.           \tag{2}
$$

## Compact lifts from the genuine ideal correction

Put $A=E^2$, $x=m_0([\delta]P,Q)$. Choose $m_0$ so that both coordinates belong to sufficiently small compact open identity subgroups stable under $\mathcal O_K$ at the finitely many bad places, including fixed model denominators. Write $D_0=[(0,15)]+[(0,-15)]$, $D=s_+^*D_0-s_-^*D_0$ on $A$, with $s_\pm(S_1,S_2)=S_1\pm S_2$. In Néron logarithm coordinates let $\theta_0(v)=\wp(v)\sigma(v)^2$, $\Theta(v_1,v_2)=\theta_0(v_1+v_2)/\theta_0(v_1-v_2)$; these have value one at zero. Use the fixed functions
$$
 R_2(v)=\Theta(2v)/\Theta(v)^4,\qquad
 C(u,v,w)=\frac{\Theta(u+v+w)\Theta(u)\Theta(v)\Theta(w)}
                 {\Theta(u+v)\Theta(u+w)\Theta(v+w)} .                \tag{3}
$$
Their rationality with this normalization follows from duplication and the rigidified cube, as in [the logarithmic realization before fixing the group and point](../notes/2026-12-09-the-specified-mixed-cm-height-outside-all-algebraic-logarithm-spans.md). They are defined over $K$ by descent of the normalized functions with their specified rational divisors. In the two factors of $R_2$ the formula on $E$ is $x_E([2]S)(2y_E(S))^2/x_E(S)^4$.

For $X=mx$, $m\ge1$, put $S_\pm=s_\pm(X)$. Let $\mathfrak h(S)^2$ be the integral denominator ideal of $x_E(S)$ and choose a generator $\xi_m\in K^\times$ of
$$
       \frac{\mathfrak h(S_+)^2(x_E(S_+))}
            {\mathfrak h(S_-)^2(x_E(S_-))}.                           \tag{4}
$$
The class number is one and the choice is unique up to $\mu_6$. The points $S_\pm$ and all their nonzero CM multiples have infinite order. For a finite place $v$ put $\lambda_v(X)=v(\xi_m)$, and use the same expression for $\lambda_v(Y)$ whenever defined. At good places give a zero argument in a single elliptic factor the value zero for its section order.

Write $G_X=(T_X^*\mathcal O(D)\otimes\mathcal O(-D))^{\vee,\times}$ for the rigidified extension of $A$ by $\mathbf G_m$. Its extension class is $-\phi_D(X)$. In the algebraic rational coordinates with identity scalar one, group multiplication of points over $Y,Z$ introduces the fiber factor $C(X,Y,Z)$. Both points
$$
          A_m=(X,R_2(X)\xi_m^2),\qquad B_m=([\omega]X,\xi_m^{-1})      \tag{5}
$$
of $G_X(K)$ are locally compact at every finite place.

At good reduction the order of the rigidified section of $\mathcal O(D_0)$ at $S$ equals $v(\mathfrak h(S)^2(x_E(S)))$. Indeed $x_E$ has divisor $D_0-2[O]$ with vertical order zero and its pole term cancels twice the denominator valuation. Thus $\lambda_v(Y)$ is the section order for $D$. Relative to the above coordinates the component homomorphism of the extension at a good place is
$$
              v(t)-\big(\lambda_v(X+Y)-\lambda_v(X)-\lambda_v(Y)\big)
                \qquad\text{on }(Y,t).                                \tag{6}
$$
This is the order in the integral Poincaré fiber: the translated section divided by the two rigidifying sections gives the expression in parentheses, and $G_X$ uses the dual line. The sign also follows by multiplication. The order of $C(X,Y,Z)$ is the alternating sum of its section orders without a vertical correction by rigidification at the triple origin. Hence the parenthesized correction has precisely the additive defect $v(C(X,Y,Z))$ of the coordinate $v(t)$. The zero subgroup consists of integral points of the semiabelian scheme, since the base is proper and the toric component is its usual valuation. The coordinates needed in (5) are off the generic divisor, by CM independence.

Duplication gives $v(R_2(X))=\lambda_v(2X)-4\lambda_v(X)$. Invariance under the CM units gives $\lambda_v([\omega]X)=\lambda_v((1+\omega)X)=\lambda_v(X)$. Therefore (6) is zero for both points (5). At each of the fixed exceptional places all multiples and unit multiples of $x$ remain in the chosen small identity subgroup. The pole of $x_E$ gives $v(\mathfrak h(S_\pm)^2(x_E(S_\pm)))=0$ there. Both germs in (3) are units at the origins. Choose the subgroup small enough that $R_2$ and the cube on three small arguments remain units. The unit fiber coordinates over this subgroup form a compact subgroup under the cubical law, containing (5).

For the fixed $G_x$ let $\pi_G$ be its projection and put
$$
  J=\{(a,b)\in G_x^2:\pi_G(b)=[\omega]\pi_G(a)\},\qquad
                              \Gamma=(A_1,B_1).
$$
Thus $J$ is an extension of $A$ by $\mathbf G_m^2$. Pullback by $[m]$ on $\operatorname{Pic}^0(A)$ multiplies the dual point by $m$. The rigidified pullback $[m]^*G_x$ is therefore $G_{mx}$ and supplies a homomorphism $f_m:G_{mx}\to G_x$ over $[m]$, the identity on the torus. It preserves compactness locally. Both $(f_m(A_m),f_m(B_m))$ and $[m^2]\Gamma$ project to $(m^2x,[\omega]m^2x)$ and are everywhere locally compact. Their difference lies in the split torus with all finite valuations zero, hence in $\mu_6^2$. This applies the uniqueness of [everywhere integral Poincaré lifts](../notes/2026-12-11-the-everywhere-integral-marked-one-motive-that-reads-the-original-tame-pairing-and-its-whole-flat-selmer-group.md) to the actual ideal (4).

## A conjugate CM coordinate on a fixed group

On $\operatorname{Lie}J$ define $L(v,w)e_T=w-\omega v$ in $\operatorname{Lie}G_x$, where $e_T$ is the canonical torus tangent. The difference is toric since $[\omega]$ acts on $\operatorname{Lie}A$ by $\omega$. At a sufficiently large split $r$ take $m$ divisible by $\#E(\mathbf F_r)$, further multiplied as needed to put $X=mx$ in the small formal neighborhood used by the mixed-height calculation. For $z=\log_A X$, its height formula with all non-marked places included is
$$
          8m_0^2m^2 b_r=\log_r(\xi_m)-\log_r(\Theta(z)).               \tag{7}
$$
This is the fractional ideal correction and the CM sigma term in [Perrin-Riou, Chapter III, §2, proof of Theorem 7](https://www.numdam.org/issue/MSMF_1984_2_17__1_0.pdf), with the normalization checked in the mixed-height comparison. Changing the generator of (4) leaves (7) unchanged.

The local homomorphic lift in $G_{mx}$ has fiber $H_z(v)=\Theta(z+v)/(\Theta(z)\Theta(v))$. Its fibers at $z,\omega z$ are $R_2(X)\Theta(z)^2,\Theta(z)^{-1}$ by (3) and the unit symmetries of $\theta_0$. Its two logarithms are $v_0,\omega v_0$ for one tangent vector $v_0$. The algebraic lifts (5) differ from these lifts by torus factors whose logarithms are $2d_m,-d_m$ with $d_m=\log_r(\xi_m)-\log_r(\Theta(z))$. Hence their difference under the analog of $L$ is $-(1+2\omega)d_m=-\delta d_m$. Logarithms on compact groups mean the Lie logarithms obtained by division after taking a multiple in the formal subgroup. In the torus they agree with the ordinary logarithm on units. The differential $df_m$ commutes with scalars and preserves this torus coordinate. The equality up to torsion with $[m^2]\Gamma$, followed by (7), proves (1).

The endomorphism $\Omega(a,b)=(b,-a-b)$ of $J$ is defined over $K$, covers $[\omega]$ on the base and satisfies $\Omega^2+\Omega+1=0$. It defines an $\mathcal O_K$-action and $L\circ d\Omega=\bar\omega L$. The torus Lie algebra has the two distinct eigenvalues $\omega,\bar\omega$, whereas the base has only the eigenvalue $\omega$. Thus $L$ identifies the conjugate eigenspace with a toric line and vanishes on the entire other eigenspace. Outside the fixed primes dividing $2\delta$ the corresponding integral toric eigenspaces and the identification have unit index.

For $r$ sufficiently large the group of points of the good special fiber has order prime to $r$. Indeed the split torus contributes $(r-1)^2$, and $E(\mathbf F_r)$ contains rational three-torsion, whereas $r\equiv1\bmod3$. Its order therefore cannot equal $r$, the only positive multiple of $r$ in the Hasse interval for large $r$. The compact $r$-adic completion of $J(\mathbf Q_r)$ is thus its formal subgroup. Its projection onto the formal group of $A$ is surjective by smoothness. On this formal subgroup the logarithm is an isomorphism onto $r$ times the Lie lattice for sufficiently large $r$. Taking the two integral CM idempotents, the conjugate component is precisely the one-dimensional torus component, one copy of $1+r\mathbf Z_r$. Its image under $L$ is $r\mathbf Z_r$. In particular the exact $r$-division depth of the conjugate projection of the **fixed** $\Gamma$ in the compact completion is $v_r(b_r)-1$. This proves the lower bound in (2).

## An effective uniform bound

Over $\overline{\mathbf Q}$ no positive-dimensional connected algebraic subgroup of $J$ has tangent inside $\ker L$. Its connected toric part would have tangent inside $(t,\omega t)$ in the split two-dimensional torus, which contains no rational cocharacter since $\omega\notin\mathbf Q$. A positive-dimensional subgroup without a torus is an abelian variety and would lift an isogeny onto its image $A'\subset A$. The first $G_x$ extension over $A'$ would have to be torsion: after pulling back by that isogeny it splits. Its parameter is the restriction of $-\phi_D(x)$, with $\phi_D$ the isogeny with off-diagonal entries $4$ up to the polarization sign. The cyclic subgroup generated by $\phi_D(x)$ is Zariski dense in $A^\vee$, because $P,Q$ are independent over $\operatorname{End}(E)\otimes\mathbf Q=K$. Indeed a CM relation of the rational points splits into two rational relations on conjugating. Restriction to $A'^\vee$ is surjective, so the parameter has nontorsion image there. This excludes the candidate subgroup. Under any quotient with positive-dimensional kernel the hyperplane therefore projects onto the entire quotient Lie algebra, and isogenies preserve the dimension ratio. Hence the pair is geometrically semistable as defined in [Fuchs and Pham, §3.3](https://arxiv.org/pdf/1404.4209). Their disjointness requirement with $\mathbf G_a$ holds for semiabelian groups by their Lemma 3.5.

Let $\pi_r\in\mathcal O_K$ be the good split Frobenius of $E/\mathbf F_r$ in its CM action. The reduction of $[\pi_r-1]\Gamma$ lies in the torus since its base is killed by Frobenius minus one. Consequently for $\eta_r=(r-1)(\pi_r-1)$ the point $[\eta_r]\Gamma$ is in the kernel of reduction. These endomorphisms act through $\Omega$. One has $N\eta_r\ll r^3$ since $|\pi_r|=\sqrt r$, and $L\circ d[\eta_r]=\bar\eta_r L$. The logarithmic projective height of $[\eta_r]\Gamma$ in a fixed embedding is $O(r^3)$. In detail, writing $\eta_r=u+v\omega$ gives $u^2+v^2\ll N\eta_r$. Apply the semiabelian height bound $h([k]g)\ll_g1+k^2$ to the two fixed points $\Gamma,\Omega\Gamma$, followed by the height estimate for the fixed addition morphism on its domain. The quadratic multiplication bound is the estimate used in [Fuchs and Pham, §4.1](https://arxiv.org/pdf/1404.4209), from their reference [19], Proposition 5. Fixed changes of quasi-projective embedding change the stated upper bound by a bounded factor and an additive constant.

In fixed integral Lie coordinates outside the finitely many denominator primes the logarithm $u_r=\log_r([\eta_r]\Gamma)$ has norm at most $r^{-1}$, by the formal logarithm on the kernel of reduction. This lies inside the exponential ball for the first assertion of [Fuchs and Pham, Theorem 2.1](https://arxiv.org/pdf/1404.4209), whose fixed Lie denominator is a unit here. Their parameter $\omega_L$ is bounded independently of these primes by its definition in §3. The form is fixed and $L(u_r)\ne0$ by (1) and the qualitative mixed-height theorem. With group dimension four their bound gives
$$
 v_r(L(u_r))\ll (1+h([\eta_r]\Gamma))^4
                       (1+\log(2+h([\eta_r]\Gamma)))^7 .
$$
As $L(u_r)=\bar\eta_r L(\log_r\Gamma)$ with $\bar\eta_r$ nonzero and integral at the marked place, this proves (2). All groups, fields, Lie coefficients and projective embeddings used in this theorem are fixed.

On the strong ordinary ray the anticyclotomic character in the integral Hamilton height has primitive principal-unit coordinate. The ratio of the two CM Tate characters has cyclotomic inertia and trivial opposite inertia at the marked place; the roles are reversed at the other place. Passage from its logarithm to the primitive $\mathbf Z_r$-coordinate divides by the logarithm of a generator of $1+r\mathbf Z_r$, of valuation one. The class number one and the finite global units introduce no principal-unit index here. Changing between the primitive parameter and $Z=\delta T/(2+T)$, taking the compact trace and using the CM multiplier $\delta$ introduce units. The unnormalized anticyclotomic mixed height is $2 b_r$ on $[\delta]P,Q$ by conjugation. Thus the integral mixed height $H$ in [the exact ordinary first coefficient, equation (7)](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) has $v_r(H)=v_r(b_r)-1$ outside fixed exceptions. In the finite-primary case, writing $t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|$ and $D_r=I_C'(0)/I_V(0)$ with unit reference, this gives
$$
           v_r(D_r)=t_r/2+v_r(b_r)-1,\qquad
           0\le v_r(D_r)-t_r/2\ll r^{12}(1+\log r)^7 .
$$
For infinite primary the same ordinary comparison gives $D_r=0$. The estimate controls the mixed-height contribution when reading the true derivative on [optimal inert Brandt pairs](../notes/2026-12-12-optimal-inert-brandt-pairs-read-the-genuine-ordinary-central-derivative-at-every-finite-precision.md). The number of distinct study primes with finite primary remains undetermined.