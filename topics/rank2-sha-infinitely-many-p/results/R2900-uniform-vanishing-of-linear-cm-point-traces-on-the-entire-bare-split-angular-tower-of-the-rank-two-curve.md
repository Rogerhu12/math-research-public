# R2900 — Uniform vanishing of linear CM point traces on the entire bare split angular tower of the rank-two curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-uniform-vanishing-of-linear-cm-point-traces-on-the-entire-bare-split-angular-tower-of-the-rank-two-curve.md)。以下保留全部证明正文。

# Uniform vanishing of linear CM point traces on the entire bare split angular tower of the rank-two curve

Let $K=\mathbf Q(\sqrt{-3})$ and $A:y^2=x^3+225$. Its sign is $+1$ and its rational rank is two. Use a rational quaternionic parametrization $f:J(Y)\to A_d$ of a rational sextic twist as in R2892, with $A_d:y^2=x^3+225d$. Let $u:A_d\to A$ be a diagonal sextic isomorphism defined over an abelian extension of $K$. Write $D=f([y]-[z])$ for an integral difference of $K$-CM points on one component. One can take all old and new Hecke translates or sums of the normalized CM divisors, clearing a fixed Hodge denominator when needed.

Let $\mathcal F/K$ be the compositum of the odd-order subextensions of ring class fields of conductors supported on **good rational primes split in $K$**, with no bound on the conductors, their prime powers, or the number of different split primes. Let $F/K$ be any finite subextension of $\mathcal F/K$. Choose a finite abelian extension $H/K$ containing $F$, the CM points in question and the defining field of $u$. The norm under study is the point
$$
                      Z=\operatorname{Tr}_{H/F}(uD)\in A(F).
$$

**Theorem.** There is an integer $C_A>0$ depending only on $A$ such that $C_A Z=0$. This also holds on the whole integral span with coefficients in the CM order and integral Artin group rings. In particular, for every $\ell\nmid C_A$, the old trace of the genuine CM-point constructions on $A$ is zero in $A(F)\otimes\mathbf Z_\ell$ while **keeping the entire bare angular group** $\operatorname{Gal}(F/K)$. This includes all the pure study-prime products of R2884, at every depth. There is no rank or nonvanishing assumption on any twisted angular branch and no coprimality condition between the orders of old and new groups.

## The root number of an individual native branch

Let $\chi$ be any character of $\Delta=\operatorname{Gal}(F/K)$. Its ring class character is anticyclotomic and trivial on rational ideles. For either embedding $\iota$ of $K$, write $\psi_{A,\iota}$ for the associated algebraic Hecke character. The theta induction of $\psi_{A,\iota}\chi$ is a weight-two cuspidal representation over $\mathbf Q$ with trivial central character in unitary normalization. Indeed the original CM form has trivial central character and $\chi$ is trivial on rational ideles. The two infinity types of the inducing character and its conjugate are different, so the induction remains cuspidal.

This theta series has root number $+1$. At the archimedean place nothing changes. At the bad inert places $2,5$ the unramified ring class character takes value one on the rational principal prime ideal. At the ramified place above $3$ its value squares to one, hence is one because $\chi$ has odd order. At all other good places unramified by $\chi$ the local sign is unchanged. At a split prime where $\chi$ ramifies, the two local characters of the normalized principal series over $\mathbf Q_q$ are inverses and have the same conductor. The local root number for this pair is the value of either character at $-1$, which is one since the original unitary character is unramified there and $\chi$ has odd order. The original good factor had sign one. This argument also works at higher prime-power conductor. Thus
$$
             L_K(1,\psi_{A,\iota}\chi)=0
             \quad\Longrightarrow\quad
        \operatorname{ord}_{s=1}L_K(s,\psi_{A,\iota}\chi)\geq 2 .          \tag{1}
$$
The normalized theta series is self-dual, as is also seen by automorphic induction and the trivial central character. For the conjugate CM type one may equivalently replace $\chi$ by $\chi^{-1}$ in the first type.

## Analysis of one character and one CM embedding

Fix $\iota,\chi$, and set $\gamma(u)=[\alpha(\gamma)]u$ with $\alpha(\gamma)\in\mu_6$. Use the external weights for which summing with $\chi(g)$ projects to the $\chi^{-1}$-eigenspace. On the $\iota$-CM summand the unnormalized projection of $Z$ is
$$
  \sum_{h\in\Delta}\chi(h)\,hZ
   = u \sum_{g\in\operatorname{Gal}(H/K)}
             \chi(g)\,\iota(\alpha(g))\,gD .                             \tag{2}
$$
On the right one uses external scalar coefficients after passing to the $\iota$ summand. Here and below $\chi$ on the larger field is inflated. We show that (2) vanishes rationally for each pair.

First, if $L_K(1,\psi_{A,\iota}\chi)\ne0$, the $\iota$ part of the whole $\chi^{-1}$-eigenspace of $A(F)$ vanishes rationally. To see this with the field of application explicit, choose an auxiliary coefficient prime away from all the conductors and an embedding of the algebraic coefficients into its algebraic closure matching the displayed CM type. The Kummer map on $A(F)$, followed by projection to the indicated CM type, injects its rational local coefficient point space into the Bloch–Kato Selmer space with vector coefficients. Descent of the $\chi^{-1}$-eigenspace, with twist by $\chi$, and Shapiro identify the receiving local-condition space with
$$
 H^1_f(K,V_{\psi_{A,\iota}}\otimes\chi)
 \simeq
 H^1_f\!\left(\mathbf Q,
          \operatorname{Ind}_{G_K}^{G_{\mathbf Q}}
                          (V_{\psi_{A,\iota}}\otimes\chi)\right).           \tag{3}
$$
All equalities here are with characteristic-zero coefficients. Finite local conditions are compatible with induction, by the local Shapiro identity at places away from the coefficient prime and the de Rham period identity at that prime. Alternatively finite restriction and corestriction identify the summand after extending to a splitting field; their degree is invertible in the coefficient field. The induced representation in (3) is that of the individual weight-two CM theta series in the Tate-module convention. In the dual convention the usual self-duality up to cyclotomic twist gives the same weight-two Selmer space. Apply Kato's Theorem 14.2 at the rational base field, with trivial Dirichlet character, $k=2$, $r=1$, to this theta form. Nonzero central value gives zero rational finite Selmer space. The extension $F/\mathbf Q$ need not be abelian: Kato is applied only over $\mathbf Q$ after induction. This proves the desired rational character vanishing in the nonzero-value case.

Now suppose that the same native central value vanishes. The external toric character on $A_d$ in (2) is $\eta=\chi\,\iota(\alpha)$. The CM character for $A$ in this type is $\psi_{A,\iota}=\psi_{d,\iota}\iota(\alpha)$, as follows by applying Galois to $u$ on Tate modules. Thus one factor of the Rankin function $L(s,\pi_{d,K}\otimes\eta)$ is *precisely* $L_K(s,\psi_{A,\iota}\chi)$. The other is the Hecke function of the conjugate CM type of $A_d$ with the same external twist, holomorphic at the center. By (1) the derivative of their product vanishes. Both $\iota(\alpha)$ and $\chi$ are trivial on rational ideles; for the sextic character this follows from dihedral transfer as in R2892. If any finite local toric Hom space vanishes, the toric period is zero by equivariance. Otherwise the Yuan–Zhang–Zhang Gross–Zagier identity on this Shimura tower gives zero Hermitian Néron–Tate norm for the period in (2). Its image on the $\iota$ summand is therefore zero. This is valid for any Hecke translate and each choice of conductor, by the toric averaging and Hodge normalization in R2892.

The two alternatives concern the same native factor and cover all possibilities. Summing the character and CM projectors in characteristic zero gives $Z=0$ in $A(F)\otimes\mathbf Q$. In particular this proof has used no denominators depending on $\Delta$ in the integral conclusion below.

## Uniform integral conclusion

Choose two different rational primes $v,w$ inert in $K$, outside $2,3,5$. Every allowed ring class conductor is prime to $vw$. Their prime ideals in $K$ have rational principal generators, hence are represented by the identity in every such ring class group. Consequently they split completely over $K$ in $\mathcal F$. The curve $A$ has good reduction there. Prime-to-$v$ torsion of $A(F)$ injects under reduction into $A(\mathbf F_{v^2})$, and $v$-primary torsion injects under reduction at $w$ into $A(\mathbf F_{w^2})$. Therefore
$$
                            C_A=\#A(\mathbf F_{v^2})\#A(\mathbf F_{w^2})
$$
annihilates the entire torsion group over every $F$. For example $v=11,w=17$ work; the inert CM trace is zero, so these two orders are $(11+1)^2$ and $(17+1)^2$. In fact the torsion group throughout the tower is exactly $\langle(0,15)\rangle$ of order three. The Frobenius endomorphism at each inert rational prime $v$ has square $[-v]$ on the reduction. Hence the prime-to-$11$ torsion is killed by $12$ and the prime-to-$17$ torsion by $18$. In particular neither exceptional residue characteristic can occur in the torsion, and its exponent divides $\gcd(12,18)=6$. Every field $F$ is unramified at the prime of $K$ over $5$. A nonzero $2$-torsion point would require $x^3=-225$, impossible because the valuation is $2$. The $3$-division polynomial is $3x(x^3+900)$, and the same valuation excludes $x^3=-900$. Its remaining points are $(0,\pm15)$ and the origin, all defined over $\mathbf Q$. Thus one can take **$C_A=3$**, and the integral completed old trace vanishes at every $\ell\ne3$. Linearity, Galois equivariance and the definition over $K$ of the CM endomorphisms give the same conclusion on all of the stated group-ring spans.

For a fixed old extension $H_0$ as in R2884, one can apply the result with $H=H_0F$ (or its common finite field with the packet) and retain all angular labels in $F$. On a bare fixed field projection this completely removes the linear genuine-CM contribution, including the variation in all new angular characters. In contrast, simultaneous old translates of two nontrivial old characters can still pair to an invariant; R2896 supplies the original Poincaré biextension on the fixed diagonal quotient. The theorem leaves open the arithmetic comparison of that nonlinear invariant with the angular Brandt residue, and the original infinitude question.
 
## Sources

- K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), Theorem 14.2. https://www.numdam.org/item/AST_2004__295__117_0/
- X. Yuan, S.-W. Zhang and W. Zhang, *The Gross–Zagier Formula on Shimura Curves*, Annals of Mathematics Studies 184, Theorem 1.2. https://doi.org/10.1515/9781400845644
- Y. Tian, X. Yuan and S.-W. Zhang, *Genus periods, genus points and congruent number problem*, Appendix A, Theorems A.1 and A.8. https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9144-cn.pdf
