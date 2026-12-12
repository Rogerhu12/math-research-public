# R2611 — First wild vanishing forces every nontrivial angular character in a fixed exterior unramified class group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-first-wild-vanishing-forces-every-nontrivial-angular-character-in-a-fixed-exterior-unramified-class-group.md)。以下保留全部证明正文。

# First wild vanishing forces every nontrivial angular character in a fixed exterior unramified class group

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and let $p$ be a large split prime. Let $D/K$ be the first anticyclotomic layer of degree $p$ in the ring class field of conductor $p^2$, and $C=\operatorname{Gal}(D/K)$. Fix a split exterior prime $\ell\ge7$, one prime $\lambda\mid\ell$ of $K$, and write
$$
 M=K(A[\lambda]),\qquad H=\operatorname{Gal}(M/K),\qquad
 \theta:H\longrightarrow\mathbf F_\ell^\times
$$
for the actual residual CM character on the $\lambda$-torsion. Thus $[M:K]\le\ell-1$. We require $p>\ell$ and $p$ sufficiently large for the original analytic results. Write $B=MD$. These two fields are disjoint over $K$ since $M/K$ is unramified at $p$, and $D/K$ is totally ramified at its two places above $p$.

Take $S$ to consist of all places of $B$ above $2,3,5,\ell,p$. Let $\operatorname{Cl}_S(B)$ be the ordinary ideal class group modulo the classes of the primes in $S$. If the original central value $L_K(\psi\chi,1)$ vanishes at a primitive character of $C$, then
$$
 \big(\operatorname{Cl}_S(B)/\ell\big)\otimes_{\mathbf F_\ell}
                              \overline{\mathbf F}_\ell
       \ \supset\ \theta\otimes
           \bigoplus_{\substack{\eta\in\widehat C\\\eta\ne1}}\eta       \tag{1}
$$
as a representation of $H\times C$. The inclusion means that each displayed irreducible occurs; the semisimple category supplies a direct summand. The test works at **every** fixed split exterior prime, including $\ell=7$, where the fixed field has degree at most six over $K$. In particular for any such fixed $\ell$ and sufficiently large $p$ with first wild vanishing, $B$ has an infinite everywhere-unramified pro-$\ell$ tower in which all the primes in $S$ split completely.

Consequently finite $\ell$-tower length, or the absence of any one indicated class character, implies nonvanishing at the genuine tame-trivial first wild layer. Together with the [native correlation bound](../notes/2026-12-12-multiplicative-correlations-on-the-original-ordinary-ray-and-a-global-upper-bound-for-its-trivial-tame-weierstrass-degree.md) either hypothesis yields $\lambda_p\le(5/8+o(1))(p-1)$. The class groups in (1) use the fixed old field $M$ and a single degree-$p$ extension.

## Two classes on each initial character

Write $k=\overline{\mathbf F}_\ell$ and temporarily extend rational coefficients to $\overline{\mathbf Q}_\ell$. By the [first-layer corank gap](../notes/2026-12-12-integral-mordell-weil-stabilization-at-the-first-ordinary-anticyclotomic-layer-and-a-gap-for-every-exterior-selmer-corank.md), each primitive weight-two constituent attached to $\psi\chi$ has central Bloch–Kato dimension at least two whenever the first central value vanishes. This is the rank-zero converse of [Burungale and Tian, Theorem 3.1](https://arxiv.org/html/2506.03465v2#S3.SS1) and the parity theorem of [Nekovář, Theorem 1.4(a)](https://msp.org/ant/2013/7-5/ant-v7-n5-p.pdf#page=91). Galois conjugacy covers every $\chi$.

On $D$ take the single $\lambda$-line of the CM Tate module. Shapiro identifies its individual $\chi$-Selmer component with the central Bloch–Kato group of the induction to $\mathbf Q$ of this CM character twisted by $\chi$ or its inverse, depending on dual conventions. Both characters occur in the asserted vanishing orbit. It follows that in the residual $\operatorname{Sel}_\lambda(A/D)\otimes k$ every nontrivial character of $C$ still occurs at least twice. For this passage the integral Tate module of the maximal divisible subgroup of the $\lambda$-primary discrete Selmer group gives a $C$-stable full lattice in the rational Selmer space, up to contragredient convention. Its reduction is the $\lambda$-torsion of that divisible subgroup. The usual isogeny Selmer group surjects onto this torsion in the discrete Selmer group by the coefficient sequence and Kummer conditions. These statements can be applied over an unramified coefficient ring containing $\mu_p$. Since $p$ is a unit at $\ell$, all character idempotents remain integral and reduction preserves multiplicities. Taking inverses permutes the specified set.

## The only connected localization

At the place $\lambda$ of $K$, the local residual line $A[\lambda]$ is connected at good ordinary reduction. Its characteristic-zero inertia character is nontrivial modulo $\ell$: the connected height-one character is cyclotomic times an unramified character. Every $D_w/K_\lambda$ is unramified, so $A(D_w)[\lambda]=0$. Choose any generator $\alpha$ of the ideal $\lambda$, so $[\alpha]$ acts as a uniformizer on this connected Tate module and as a unit on the other one. Then
$$
      \bigoplus_{w\mid\lambda} A(D_w)/[\alpha]A(D_w)
                      \ \simeq\ \mathbf F_\ell[C]
                                                                    \tag{2}
$$
as a $C$-module. Indeed the $\lambda$-component of the local completed point lattice is free over $\mathbf Z_\ell$, since it has no $\lambda$-torsion. Its rationalization is $D_w$ with its usual additive decomposition-group action, by the formal logarithm and the tangent action of $\mathcal O_K$ at $\lambda$. The finite-level quotient by $\alpha$ is its reduction. The local normal basis theorem and induction over the places give the regular representation in characteristic zero. Reduction preserves this representation after extension of scalars and descent since $|C|=p$ is prime to $\ell$. In particular killing the entire localization (2) uses at most one copy of each nontrivial character.

At the opposite place $\bar\lambda$ the line is étale. Its Frobenius eigenvalue on $A[\lambda]$ is a unit of order $>1$ in $\mathbf F_\ell^\times$. Indeed $A$ has rational three-torsion, so $\ell\nmid\#A(\mathbf F_\ell)$: for $\ell\ge7$ Hasse's bound gives $\#A(\mathbf F_\ell)<3\ell$, and no nonzero multiple of $\ell$ below $3\ell$ is divisible by three. The local residue extension has degree one or $p$, coprime to $\ell-1$. Thus $A(D_w)[\lambda]=0$, while $[\alpha]$ has unit tangent derivative there. The local quotient by $[\alpha]$ is zero by the local isogeny index formula.

The places above $2,3,5$ split completely in $D/K$. The ideals of $2,5$ are rational principal and the square of the ideal above $3$ is rational principal. Their anticyclotomic Frobenius classes have order dividing two in the odd group $C$. At these places $A$ has additive potentially good reduction, also over $K$: at $2,5$ the extension is unramified, and at $3$ the valuation of the discriminant of the displayed model over $K$ is $14$, not divisible by $12$. At $2,5$ the corresponding valuations are $4,4$. Thus the identity component has additive reduction and the component group has order at most four. The formal group is pro-residue-characteristic. This excludes $\lambda$-torsion for $\ell\ge7$, so these localizations are zero as well.

Finally at either place of $D$ over $p$ the extension over $K$ is totally ramified, $A$ has good reduction and $[\alpha]$ has degree prime to $p$. Its local quotient identifies with the corresponding quotient of the group of points in the unchanged residue field. Inertia acts trivially on it. Hence every nontrivial $C$-character maps to zero at the study primes as well. At all other finite places the residual Kummer classes are unramified by good reduction and invertibility of the isogeny degree.

We have obtained at least one class of every nontrivial angular character which is unramified everywhere away from $S$ and zero **as a local cohomology class** everywhere above $S$. Restriction to $B$ is injective, since $[M:K]$ divides $\ell-1$. There the coefficient line is constant. Class field theory therefore maps these classes into
$$
       \operatorname{Hom}_{\mathbf F_\ell[H]}
         \big(\operatorname{Cl}_S(B)/\ell,\mathbf F_\ell(\theta)\big).
$$
The sign of the $C$-character on this Hom takes inverses, and every nontrivial character is present. The $H$-character on the class group itself is $\theta$, because target equivariance reads $f(hx)=\theta(h)f(x)$. This proves (1).

## Passage to the split class tower

Let $d$ be the $\ell$-rank of $\operatorname{Cl}_S(B)$. Then $d\ge p-1$, whereas the signature and $|S|$ are $O_\ell(p)$ because $[B:\mathbf Q]\le 2(\ell-1)p$. The Golod–Shafarevich criterion for the Hilbert $S$-class tower gives infinitude as soon as
$$
                 d\ge 2+2\sqrt{r_1(B)+r_2(B)+1+|S|}.
$$
For example see the criterion stated before Theorem 5.3 in [Kundu, Growth of fine Selmer groups in infinite towers, Section 5](https://doi.org/10.4153/S0008439520000168). It applies for all sufficiently large $p$ at this fixed $\ell$. This criterion by itself does not bound the class tower lengths as $p$ varies.
