# R2892 — A uniform integral annihilator for the native traces of all CM point packets on every rank-two rational sextic twist

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-uniform-integral-annihilator-for-the-native-traces-of-all-cm-point-packets-on-every-rank-two-rational-sextic-twist.md)。以下保留全部证明正文。

# A uniform integral annihilator for the native traces of all CM point packets on every rank-two rational sextic twist

Let $K=\mathbf Q(\sqrt{-3})$, let $A:y^2=x^3+225$, and write $A_d:y^2=x^3+225d$ for $d\in\mathbf Q^\times/\mathbf Q^{\times6}$. This sextic parameter is the square of the cubic parameter in R2876 when the twist is cubic. Suppose a Shimura curve $Y$ attached to an indefinite quaternion algebra admits a rational Jacquet–Langlands parametrization $f:J(Y)\to A_d$. The connected or Shimura-adelic level and the vector giving $f$ can vary. Work with the usual $K$-CM points of the tower. Greatest generality in the level is convenient for Hecke translates.

For rational parameters $e,d$ put $e'=d^2/e$ modulo rational sixth powers. Choose a diagonal-twist isomorphism $u:A_d\to A_e$ preserving the origin. Its field over $K$ is contained in $K(\sqrt[6]{e/d})$. For two $K$-CM points $y,z$ on the parametrizing curve take a finite abelian extension $H/K$ containing their fields of definition and this isomorphism. In the adelic tower use the degree-zero normalized Abel coordinates on their components. On a common connected component the ordinary difference is integral. Given $D=f([y]-[z])$, consider the genuine point
$$
                           T_e(D;H)=\sum_{\gamma\in\operatorname{Gal}(H/K)}
                                            \gamma(uD)\quad\text{in }A_e(K).
$$
The statement applies as well to integral combinations of point differences and all of their old or new Artin translates.

**Theorem.** If
$$
           \operatorname{ord}_{s=1}L(A_e,s)+
           \operatorname{ord}_{s=1}L(A_{e'},s)\ \geq\ 2,                 \tag{1}
$$
there is an integer $M>0$, depending only on $A,K$, such that $M T_e(D;H)=0$. The same $M$ works for all parameters, levels, fields, orders, Hecke vectors and integral differences. Sufficient algebraic hypotheses are that either rational twist has Mordell–Weil rank at least two, or that both twists have positive rational rank. For $\ell\nmid M$ all these integral traces have zero image in the $\ell$-adic completion. The conclusion also holds for the $\mathcal O_K$-group ring span of the differences. With the customary rational normalization of a divisor on different components the assertion on actual points is applied after clearing its geometric denominators.

## Both external characters

For a diagonal isomorphism given using a sixth root, write $\gamma(u)=[\theta(\gamma)]u$. This finite order character takes values in $\mu_6\subset K^\times$. Complex conjugation carries it to its inverse because the parameter is rational. With positive rational parameter one may see this by choosing a real root. For arbitrary rational parameter, writing $c(\alpha)=\zeta\alpha$ for a sixth root $\alpha$ gives the same inversion since $G_K$ fixes $\zeta$. The character is trivial on the rational ideles as well. On the finite dihedral closure, class field transfer sends a rotation $a$ to $aa^{-1}=1$ and an element outside the rotation group to its square, also $1$. The choice of inverse convention for automorphisms interchanges $\theta$ and $\theta^{-1}$ below.

After transport by $u^{-1}$ the trace is $\sum_\gamma [\theta(\gamma)]\gamma D$. The brackets act by CM *endomorphisms* on actual points. In the complexification of the rational point space, the two embeddings of $\mathcal O_K$ give weights $\theta$ and $\theta^{-1}$ respectively. It suffices to kill both externally weighted periods $\sum_\gamma\theta(\gamma)^{\pm1}\gamma D$. This observation avoids treating a CM endomorphism as a complex scalar on the whole rational vector space.

Write $\psi_d$ for one Hecke character of the CM elliptic curve $A_d$; its conjugate summand is $\psi_d^c$. The Rankin function in the Gross–Zagier formula for either external weight $\chi=\theta^{\pm1}$ factors, in classical normalization, as
$$
 \begin{aligned}
 L(s,\pi_{d,K}\otimes\chi)
 &=L_K(s,\psi_d\chi)L_K(s,\psi_d^c\chi)\\
 &=L_K(s,\psi_d\chi)L_K(s,\psi_d\chi^{-1})\\
 &=L(s,A_e)L(s,A_{e'}).                                               \tag{2}
 \end{aligned}
$$
The middle identity is conjugation of ideals, including the local factors. For the last one, twisting $A_d$ by the two opposite sixth-root characters gives the rational parameters $d(e/d)=e$ and $d(e/d)^{-1}=e'$. Each automorphic induction from $K$ has the $L$-series of its displayed rational CM curve. This argument uses ordinary Hecke $L$-series with their bad Euler factors. Passing to completed functions multiplies by factors regular and nonzero at the center. Under (1) the central derivative in (2) vanishes for both weights.

## All CM translates and the height

Use the rational Hodge-normalized map from the CM orbit to $A_d\otimes\mathbf Q$. Quaternionic CM points for a fixed embedding of $K$ are translates of a fixed CM base point on the Shimura tower; changing the adelic translate changes the vector in the Jacquet–Langlands representation. The orbit integral defining the toric period is a nonzero scalar times the finite Artin average whenever the weight factors through the orbit field. If the character is nontrivial on the stabilizer the finite sum over a common larger field is zero. The rational central ideles act trivially on the eigen representation, whose central character is trivial. These statements allow level changes and pairs of CM points of different conductors, taking a common finite field. Hodge terms cancel on a common component in the degree-zero difference.

If a finite local toric Hom space vanishes, the period on every vector is zero by equivariance. Indeed, applying arbitrary linear functionals on the finite span of the orbit sum, or algebraic functionals on the target of the full period map, gives scalar toric functionals. Otherwise the finite local characters are distinguished on this quaternion algebra. With the weight-two archimedean place this is the indefinite Gross–Zagier case. The Yuan–Zhang–Zhang formula pairs any two toric periods in the dual characters by the central derivative times local factors. Apply the identity to the vector and its complex conjugate in the dual representation under the rational principal polarization; equivalently, extend the formula for pure tensors by bilinearity and identify the real rational vectors on the two sides. The left side is the Hermitian extension of the positive definite Néron–Tate form on the rational point space modulo torsion. Equation (2) makes it zero, so each external period is zero in the complexified point space. The result includes the trivial character, by using the Hodge-normalized map. This proves that the actual trace point is torsion. Toric Hom vanishing and the derivative case together cover arbitrary transferred levels and local test vectors.

The standard Gross–Zagier–Kolyvagin rank theorem for modular elliptic curves says that analytic rank zero or one equals Mordell–Weil rank. Hence rank at least two forces analytic rank at least two, while positive rank forces vanishing of the central value. These implications give the stated algebraic tests for (1).

## A single annihilator and the old fixed part

Every $K$-rational torsion point on every rational sextic twist of $A$ transports to a torsion point of the one fixed curve $A$ over an extension of $K$ of degree at most six. Thus its degree over $\mathbf Q$ is at most twelve. Northcott finiteness on $A$ and canonical height zero give a finite set of such transported points. Take $M$ to be the least common multiple of their orders. This proves integral uniformity even when the curves, $\ell$, and the packet conductors vary together. Artin translates merely change the vectors or multiply periods by roots of unity. CM coefficients commute with $G_K$ and preserve torsion annihilated by $M$, giving the group ring assertion.

In R2884 the free regular modules of actual points have nonzero old ends $D_i$ over the fixed field $H$. On the original curve $e=1$ of rational rank two, the full further trace of every such end or angular class to $K$ is killed by this same $M$. This holds at once for all finite regular products and the indicated old-field sums, and after $\ell$-adic completion for their completed group-ring spans when $\ell\nmid M$. Any single external sextic character in a fixed finite packet that corresponds to a rational rank-two target obeys the same exclusion. The argument concerns complete traces. An invariant pairing of *two* nontrivial old characters can survive, as can the angular modules before the old trace. A bound on the original ordinary Tate–Shafarevich group would require a further comparison for such joint data or a different upper bound.

## Sources

- X. Yuan, S.-W. Zhang and W. Zhang, *The Gross–Zagier Formula on Shimura Curves*, Annals of Mathematics Studies 184, Theorem 1.2. https://doi.org/10.1515/9781400845644
- Y. Tian, X. Yuan and S. Zhang, *Genus periods, genus points and congruent number problem*, Appendix A, Theorems A.1 and A.8, for the finite toric Hom criterion and the period normalization of the Yuan–Zhang–Zhang identity. https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9144-cn.pdf
- B. Gross, *Kolyvagin's work on modular elliptic curves*, in *L-functions and arithmetic*. https://wstein.org/papers/bib/gross-kolyvagins_work_on_modular_elliptic_curves.pdf
