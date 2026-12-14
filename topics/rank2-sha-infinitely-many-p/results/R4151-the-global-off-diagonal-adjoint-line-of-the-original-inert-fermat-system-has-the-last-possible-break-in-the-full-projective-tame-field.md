# R4151 — The global off-diagonal adjoint line of the original inert Fermat system has the last possible break in the full projective tame field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-global-off-diagonal-adjoint-line-of-the-original-inert-fermat-system-has-the-last-possible-break-in-the-full-projective-tame-field.md)。以下保留全部证明正文。

# The global off-diagonal adjoint line of the original inert Fermat system has the last possible break in the full projective tame field

Let $E$ be any one of the cubic Fermat curves $F_1,F_{19},F_{37}$ over $\mathbf Q$. Write $K=\mathbf Q(\sqrt{-3})$. All three statements below hold simultaneously at every sufficiently large inert prime $p$. Let $\rho=T_pE$ and let $T$ be the rank-two off-diagonal summand of $\operatorname{ad}^0\rho$ coming from the two CM eigenspaces. Write $T_b=T/p^bT$.

* The global Selmer group of $T_b$ with the Bloch--Kato conditions away from $p$ and no condition at $p$ maps isomorphically to $H^1(\mathbf Q_p,T_b)/H^1_f(\mathbf Q_p,T_b)\simeq\mathbf Z/p^b$. Its localization is an integral complement to the local crystalline line. The isomorphisms commute with reduction through all $b$.
* Over the local field $L$ of the residual projective CM character over $K_p$, of tame ramification degree $p+1$, the nonzero global class for $b=1$ has **exact largest upper break $p+2$**. The nonzero crystalline line has break $1$. Here and throughout we use Serre's upper numbering.
* Suppose a two-dimensional lift of $E[p]$ has fixed minimal inertia away from $p$ and is unramified outside $p$ and the old bad primes. There is a single element in the local reciprocity grade $p+2$, depending on the residual system and on $p$, whose one off-diagonal entry detects the exact depth up to which the lift is induced from $K$. We give the precise entry and integral meaning below.

These assertions use the entire projective character of $E[p]$, of inertia order $p+1$. The Galois module calculated here is the adjoint summand of the original curve.

## The two global Selmer groups and finite-level localization

The CM decomposition, after the unramified coefficient extension that splits the two eigenlines, is
$$
 \operatorname{ad}^0\rho=\chi_K\oplus T,\qquad
 T=\operatorname{Ind}_{K}^{\mathbf Q}(\psi/\psi^c)
$$
in the split coefficient convention. Over $\mathbf Z_p$ the off-diagonal summand is the integral descent of this induced representation. Equivalently it consists over $K$ of the conjugate-linear endomorphisms of the rank-one $\mathcal O_{K,p}$-module $T_pE$. The splitting and its trace pairing are integral and perfect for $p>3$. The Cartier dual summand is $T(1)$. Use the finite conditions propagated from the crystalline rational subspaces through the lattices and their divisible quotients.

For a fixed weight-two newform, the adjoint theorem of Diamond, Flach and Guo gives vanishing of the finite Selmer group of the divisible trace-zero adjoint for all but finitely many coefficient primes. Vanishing for the Tate-twisted adjoint follows from the corresponding rational vanishing and the duality of the finite quotients. One can use the precise two vanishings as spelled out in the proof of Proposition 2.2 and the proofs of Theorems 5.4--5.5 in [Weston's paper](https://arxiv.org/pdf/math/0212091). At an inert study prime $a_p(E)=0$ and the nebentype is trivial, so the weight-two local exception $a_p^2\equiv1\bmod p$ is absent. This application is to each **fixed** form of weight two. The published adjoint theorem is [Diamond, Flach and Guo, *Annales scientifiques de l'ENS* 37 (2004), 663--727](https://doi.org/10.1016/j.ansens.2004.09.001).

Here is the integral duality argument. First write $T_{\rm ad}=\operatorname{ad}^0T_pE$, $V_{\rm ad}=T_{\rm ad}\otimes\mathbf Q_p$ and $A_{\rm ad}=V_{\rm ad}/T_{\rm ad}$. The trace pairing is perfect on $T_{\rm ad}$ for $p>2$, so the dual lattice, with the required Tate twist, is exactly $T_{\rm ad}(1)$. Put
$$
 X(A_{\rm ad})=
 H^1_f(\mathbf Q,A_{\rm ad})/
  \operatorname{im}H^1_f(\mathbf Q,V_{\rm ad})
$$
and likewise for the twist. These are the finite quotients in Weston's (2.1). The finite local conditions on a divisible module are images of the rational finite spaces. The rational spaces on the two dual motives are exact annihilators under local Tate duality. [Flach's Cassels--Tate pairing, Theorem 1](https://doi.org/10.1515/crll.1990.412.113), in precisely the application in the proof of Weston's Proposition 2.2, identifies $X(A_{\rm ad}(1))$ with the Pontryagin dual of $X(A_{\rm ad})$. The latter is zero by $H^1_f(\mathbf Q,A_{\rm ad})=0$. Now $H^1_f(\mathbf Q,V_{\rm ad}(1))=0$ removes the divisible part on the other side. Consequently $H^1_f(\mathbf Q,A_{\rm ad}(1))=0$ as a group. Both full divisible vanishings pass to the off-diagonal direct summands by integral projection.

For $T$ and its Cartier dual lattice $T^*(1)=T(1)$ the residual local invariants at $p$ vanish. The two characters of $T$ on inertia have niveau-two exponents $\pm(p-1)$, and twisting adds $p+1$. None is zero modulo $p^2-1$. Thus the corresponding divisible modules have no local or global invariants: any nonzero invariant subgroup would contain an element killed by $p$. In particular finite global cohomology injects into the respective divisible cohomologies.

For clarity, write $V=T\otimes\mathbf Q_p$ and $A=V/T$. At the study prime local duality gives $H^2(\mathbf Q_p,T)=0$, while $H^0(\mathbf Q_p,A)=0$ makes $H^1(\mathbf Q_p,T)$ torsion-free. The local Euler characteristic gives rank two. The Hodge--Tate weights of $T$ are $-1,1$, so the Bloch--Kato dimension formula gives a one-dimensional finite rational subspace. Its integral inverse image $F_T$ is saturated. The long exact sequences give
$$
 H^1(\mathbf Q_p,A)=H^1(\mathbf Q_p,V)/H^1(\mathbf Q_p,T),\qquad
 H^1(\mathbf Q_p,T_b)=H^1(\mathbf Q_p,T)/p^b.
$$
In the first quotient the finite condition is the image of the rational finite line. Its $p^b$-torsion is $p^{-b}F_T/F_T$. Thus its inverse image in finite cohomology is exactly the reduction $F_T/p^b$ of the integral finite line. The same calculation holds for the dual. These two reduced lines annihilate each other by pairing integral lifts, and their free rank one makes each the full annihilator of the other.

At $v\ne p$ use the finite unramified local groups. Inertia on these fixed CM modules has finite order prime to $p$, including at the old bad primes for large $p$. Thus $A^{I_v}=V^{I_v}/T^{I_v}$. The unramified group $H^1_{\rm ur}(v,A)$ is covered by $H^1_{\rm ur}(v,V)$, using Frobenius coinvariants; it is the divisible finite condition. The image of $H^1_{\rm ur}(v,T_b)$ consequently lies in the finite condition of $A$. In fact the inverse image is exactly unramified: restriction to inertia of a class in the kernel of $H^1(I_v,T_b)\to H^1(I_v,A)$ is a boundary from $A^{I_v}/p^b$, which is zero. The same applies to the dual. Cup products of unramified classes vanish since the unramified quotient has $p$-cohomological dimension one. For a finite local module $M$, the size of $H^1_{\rm ur}(v,M)$ is $|H^0(v,M)|$ by Frobenius coinvariants on $M^{I_v}$. The local Euler characteristic therefore shows the two unramified subgroups are exact annihilators. There is no $p$-primary real-place condition. These cartesian finite conditions give zero global finite Selmer groups for both $T_b$ and its Cartier dual by the global injections just established.

Poitou--Tate for enlarging the finite local condition at $p$ now gives
$$
 \operatorname{Sel}_{\mathrm{rel},p}(\mathbf Q,T_b)
       \ \xrightarrow{\ \sim\ }\
 H^1(\mathbf Q_p,T_b)/H^1_f(\mathbf Q_p,T_b).
$$
The kernel is the finite Selmer group already shown to vanish. The last obstruction maps into the dual of the finite Selmer group of the Cartier dual, also zero. This proves the integral complement and reduction assertions.

## The two possible breaks and the finite-flat line

Over $K_p$ the projective character of $\rho\bmod p$ is the ratio of the two fundamental CM characters $\omega_2,\omega_2^p$. Its extension $L/K_p$ is totally tamely ramified of degree $e=p+1$. Indeed the CM formal group has the Lubin--Tate action up to an unramified scalar; Frobenius squared in the CM representation has equal unramified factors on the two eigenspaces. Equivalently the CM relative character is trivial on the rational uniformizer. Denote the faithful inertia character on a tame uniformizer of $L$ by $\delta$. The two characters of $T_1$ restricted to $K_p$ are $\delta,\delta^{-1}$ on tame inertia. Shapiro and the prime-to-$p$ degree identify the local cohomology after extending coefficients to $\mathbf F_{p^2}$ with the appropriate character component of $\operatorname{Hom}(L^\times/(L^\times)^p,\mathbf F_{p^2})$, retaining the two residue embeddings in the unit grades. A uniformizer contributes no nontrivial character.

Write $U^j=1+\mathfrak m_L^j$. The grade $U^j/U^{j+1}$ has characters $\delta^j,\delta^{pj}$ after extending coefficients. The tame character or its inverse can therefore occur only at $j\equiv\pm1\bmod e$. The field $L$ has residue field $\mathbf F_{p^2}$ and absolute ramification index $e$. The logarithm identifies $U^2$ with $\mathfrak m_L^2$ and $(U^2)^p=U^{p+3}$. On $U^1/U^2$ the $p$-power map has leading term $x\mapsto x^p$ at grade $p$ and is a bijection of the respective residue fields. Hence no survivor at grade $p$ remains, and a $p$-th power in $U^{p+1}$ already belongs to $U^{p+3}$. Among $1\le j\le p+2$ this leaves exactly $1,p+2$, each with multiplicity one for the chosen character. By local reciprocity the line of classes annihilating $U^{p+2}$ has break $1$. Every class outside this line has break $p+2$.

A generator of the integral finite line represents a crystalline extension of $V_pE$ by itself after embedding $T$ into $\operatorname{End}(T_pE)$. Its stable lattice self-extension can be obtained directly from the integral cocycle. The resulting rational representation has Hodge--Tate weights in $\{0,1\}$ in the Tate-module convention. The crystalline Barsotti--Tate equivalence gives a $p$-divisible group for this lattice; over the unramified base the integral Fontaine--Laffaille equivalence also suffices. Its reduction is a finite flat group killed by $p$. [Fontaine's ramification bound, Theorem A](https://www.imo.universite-paris-saclay.fr/~fontaine/varabZ.pdf) is $u\le1/(p-1)$ over $\mathbf Q_p$ in Serre numbering. After the tame extension to $L$ it gives $u\le(p+1)/(p-1)<2$. Thus the crystalline line is the shallow line just computed. The complementary global line has the other, maximal break. This is a statement about the actual local restriction of the global class, not only a list of the possible inertia characters.

## A test at one deep local element for global CM depth

Fix the unramified coefficient extension containing the two residual CM lines and orient one line over $K$. Choose an element $w_p$ of wild inertia in $G_L$ mapping, under its abelianization, to a class from $U^{p+2}$ on which the localized nonzero global class has nonzero oriented upper-right coefficient. Such an element exists by the break calculation and Shapiro; Frobenius conjugation exchanges the two orientations. The residual action on $w_p$ is scalar. Pick a tame element $t$ of $G_{K_p}$ with distinct residual eigenvalues and use its two Hensel eigenlines to choose the axes of any integral lift. Define the tested entry by the map from the second of these lines to the first in the matrix of $\rho_{\rm lift}(w_p)$. Its valuation is independent of scaling either integral basis vector by a unit.

Let the coefficients of a lift be a finite extension of $\mathbf Z_p$ with uniformizer $\varpi$. Require that its inertia representation at every fixed old prime is the minimal finite type of the residual CM system, up to an unramified twist, and that it is unramified elsewhere away from $p$. Then for each $b\ge1$
$$
  \rho_{\rm lift}\bmod\varpi^b\text{ is induced from }K
     \quad\Longleftrightarrow\quad
       (\rho_{\rm lift}(w_p))_{12}\equiv0\bmod\varpi^b .
$$
An induced lift is diagonal on $G_K$ in the stated axes. For the converse consider a first failure of induction at the next order. If the reduction modulo $\varpi^a$ is induced, restriction to $G_K$ is diagonal there. Its two diagonal entries are still characters modulo $\varpi^{a+1}$, since products of off-diagonal entries have order at least $2a$. An order-two complex conjugation exchanges the two residual lines. Modulo $\varpi^{a+1}$ its off-diagonal entries are units; its relations with $G_K$ show that the two lifted diagonal characters are conjugate, since the diagonal errors from the off-diagonal terms again have order at least $2a$. Thus one can compare with the induced lift of these actual characters at the next order, matching the two representations modulo $\varpi^a$ including the off-diagonal scaling of complex conjugation. The off-diagonal difference divided by $\varpi^a$ gives the usual class in $H^1(\mathbf Q,T_1)$ with residue-field scalars extended. Vanishing of that class permits strict conjugation to an induced representation at the next order (a diagonal cocycle by itself just changes the inducing character). At the old places the off-diagonal class is unramified, since the finite old inertia has order invertible in the residue field and the prescribed lift has no new inertia there. Consequently a first failure gives a nonzero multiple of the global relaxed generator. On $w_p$ a residual coboundary is zero since the residual action is scalar. Its oriented upper-right coefficient is therefore nonzero, giving exact order $a$ for the tested entry. Hensel axes can equally be used at each finite order since $t$ has distinct residual eigenvalues. This proves the equivalence.

The original first-orbit CM lift of the Fermat system is itself induced and passes this test at all orders. The test measures departure from global induction for lifts of that same residual representation. For comparison, after passage from the projective field to the full tame CM division field the two displayed relative breaks multiply by $p-1$. The elliptic Kummer module of $E$ has a different inertia character from this adjoint summand. No upper bound for $\Sha(E/\mathbf Q)[p^\infty]$ follows from the adjoint complement alone.
