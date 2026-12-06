# A four-dimensional Frobenius trace with the exact central response of the marked quartic

Let $E=E_{137}$, $P,T,c,C,F$ be the fixed data of R112–R113, with $C=-c^4(d_+/d_-)^2$. Write $f(x)=F(x/c)$. Fix an odd study prime $p$, put $K_0=\mathbf Q(i,\mu_p)$, choose $\zeta\in\mu_p$ primitive, and put $R=\mathbf Z_p[\zeta]$, $d=\zeta-1$. Then $R/d^2=\mathbf F_p[d]/d^2$; the inclusion $\mu_p\to(R/d^2)^\times$ sends $\zeta^j$ to $1+jd$. All Galois elements below act arithmetically on geometric points and Tate modules.

Let $U=\mathbf P^1-\{0,\infty,\text{four roots of }f\}$. The four roots are distinct elements of $K=\mathbf Q(i)$ different from the two other punctures. On $U$ take the quadratic Kummer local system $\mathcal F$ of $y^2=f(x)$. Let $\mathcal K$ be the rank-one $R$-local system of $z^p=x$, choosing its character so that at an $\mathbf F_q$-point the trace of *geometric* Frobenius is $x^{(q-1)/p}$, read in $\mu_p(K_0)$ by the specified reduction. Thus $\mathcal K$ uses the inverse of the tautological character on the action of arithmetic Frobenius on roots. Put

$$

 V=H_c^1(U_{\overline K},\mathcal F\otimes\mathcal K)^\vee,\qquad
 V_0=H_c^1(U_{\overline K},\mathcal F)^\vee .

$$

Use $R$-coefficients in both. The duals turn arithmetic Frobenius traces into the geometric cohomological traces without a Tate twist. Each module is free of rank four over $R$, and the two modules modulo $d$ are canonically identified. For this integral assertion, $U(\mathbf C)$ is homotopy equivalent to a bouquet of five circles. In ordinary cohomology the single coboundary from $R$ to $R^5$ for the dual local system has a unit entry, since local monodromy at any of the four branch roots is $-1$. Hence $H^0=0$ and $H^1$ is free of rank four, compatibly with coefficient change, also for the trivial $p$-character. Poincaré duality with compact support and comparison give the stated assertions and the vanishing of $H_c^0,H_c^2$. Equivalently the nontrivial-character rational space is the quadratic-odd character summand from the compact hyperelliptic curve $y^2=f(z^p)$ of genus $2p-1$. No integral projector dividing by $p$ is used.

For $g\in G_{K_0}$ let $\kappa_C(g)=g(C^{1/p})/C^{1/p}\in\mu_p$, and let $D(g):M[p]/\mu_p\to J_T[p]$ be the oriented cofactor map $g-1$ for the *original* one-motive $M=[\mathbf Z\to J_T]$ with generator mapping to $u=\iota(c)+[P]-[O]$. It is defined for every such $g$ since the two end quotients are trivial. Take the same determinant orientation as in R116. The identity of class functions in $R/d^2$ is

$$

 \boxed{\ \det D(g)=\kappa_C(g)+\operatorname{Tr}(g\mid V_0)-\operatorname{Tr}(g\mid V)\ .\ }                 \tag{1}

$$

The first two roots of unity are read by the multiplicative inclusion above. Equivalently the log of the cofactor minus the log of $\kappa_C$ is $(\operatorname{Tr}V_0-\operatorname{Tr}V)/d\bmod d$. Equality (1) includes both the torus correction in $u$ and the scalar $C$ in the quartic formula.

Indeed at each sufficiently good place $v\nmid p$ of residue cardinality $q$, write $\chi_2$ for the quadratic character and $\chi_v(x)$ for the indicated order-$p$ power residue symbol. The trace formula gives

$$

 -\operatorname{Tr}(\mathrm{Frob}_v\mid V)
       =\sum_{x\in\mathbf F_q^\times}\chi_2(f(x))\chi_v(x).

$$

The four missing branch roots contribute zero; the endpoints have been removed. Replacing $\chi_v$ by 1 gives $-\operatorname{Tr}V_0=\# E(\mathbf F_q)-q-3$, so $\operatorname{Tr}V_0=a_q(E)+2$. In particular, the two unramified pairs of endpoint points on the quartic cannot be silently dropped in the trivial character. Subtract the two trace formulas and expand $\chi_v(x)$ modulo $d^2$. The result is $\chi_v(\prod_x x^{\chi_2(f(x))})-1$. By R113 this is $\chi_v(Z_q/C)-1$, and by R116 $\chi_v(Z_q)=\det D(\mathrm{Frob}_v)$. Both finite-field arguments apply unchanged over extensions of residue fields: they are the exact full-group Miller product and Frobenius–Verschiebung characteristic equation on the same reduction. Also $\kappa_C(\mathrm{Frob}_v)=\chi_v(C)$. Since roots of unity on the right are $1\bmod d$, this proves (1) at every good Frobenius. All terms modulo $d^2$ factor through a common finite Galois extension; Chebotarev proves (1) for all $g$.

**The two actual Kummer columns.** The residual module is the relative homology of the fixed elliptic curve with explicit marks. On the double cover the involution is $W\mapsto -P-W$, since the other two points on a line through $P$ sum to $-P$. Over the two deleted endpoints $x=0,\infty$ the pairs of preimages are

$$

          (T,-P-T),\qquad(-T,-P+T).

$$

The four branch points are fixed by the involution. If $D$ denotes all deleted points on the cover, taking the odd part in the relative homology sequence of $(E,D)$ gives

$$

 0\longrightarrow T_pE\longrightarrow V_{0,\mathbf Z_p}
     \longrightarrow\mathbf Z_p^2\longrightarrow0.                       \tag{2}

$$

Here $V_{0,\mathbf Z_p}$ is the original integral model whose extension to $R$ is $V_0$. The left-hand action of the involution is $-1$; the odd boundary basis consists of the differences of the two points of each pair. Compact-support duality agrees with relative homology in this notation, or one may take the dual of the exact sequence for $j_!$ on the proper double cover. In the latter description the connecting extension is the usual relative Abel–Jacobi extension. Concretely the mod-$p^a$ lift of a boundary difference chooses a $p^a$-division of its Abel–Jacobi point; conjugation changes this lift by the ordinary Kummer cocycle. The two Abel–Jacobi images are $P+2T,P-2T$, so (2) is the Tate realization of $[\mathbf Z^2\to E]$ with these two images. Since $p$ is odd they span the same two-integral-column module as $P,2T$. In particular one must retain the extension as well as its graded traces.

In particular take an actual commutator $z$ mapping to a central translation $z_0\in\mathbf F_p$ of $M[p]$ furnished by R112. It has zero $\kappa_C$-log. In the R116 block basis let $a_g$ be the middle action on $E[p]$. Passing from $g$ to $gz$ adds $z_0$ to the upper-right entry, with the others unchanged. By (1) and the cofactor formula, the change of $(\operatorname{Tr}V_0-\operatorname{Tr}V)/d$ is exactly $\det(1-a_g) z_0$. This is $4z_0$ on $a_g=-1$. It is a trace *difference* over a first-order ramified coefficient ring. The ordinary reduction to $\mathbf F_p$ erases this contribution.

There is a specific obstruction to using an ordinary two-dimensional modular deformation in its place. Let $\rho$ be any genuine two-dimensional representation over $\mathbf F_p[d]/d^2$ lifting the residual action on $E[p]$. At every group element with $a_g=-I$, write $\rho(g)=-I+dA_g$. Then

$$

  \operatorname{Tr}\rho(g)=-2+d\operatorname{tr}A_g,\qquad
  \det\rho(g)=1-d\operatorname{tr}A_g .

$$

Because the determinant is an abelian character, $\operatorname{Tr}\rho(gz)=\operatorname{Tr}\rho(g)$ for the commutators above. This also applies to differences of two such lifts, to old finite twists trivial on the test cosets, and to pseudorepresentations presented over a larger group with split absolutely irreducible residual representation, where henselian lifting gives an actual representation (Chenevier, Theorem 2.22(i)). It makes no claim for arbitrary pseudorepresentations over a group on which the residual representation is reducible. [Chenevier](https://arxiv.org/abs/0809.0415)

There is a stronger restriction on the residual module of a proposed first-order representation. On the subgroup fixing $E[p]$ and $\mu_p$, a representation whose residual action is trivial takes values in the abelian kernel $1+d\,\mathrm M_n(\mathbf F_p)$. Hence it kills all commutators of that subgroup. A residually globally split direct sum $E[p]\oplus\mathbf1^2$ has this defect in any first-order lift, regardless of its rank-four trace normalization. Sequence (2) retains the two Kummer classes that avoid it.

**All odd prime powers.** For $m=p^a$, work over $K(\mu_m)$ and take the coefficient algebra $A_m=\mathbf Z_p[\mu_m]$ as the abstract group ring, writing $[u]$ for a basis group element and $I$ for its augmentation ideal. This notation distinguishes the group ring from the ring of integers generated by a primitive root of unity. The regular Kummer local system has rank one over $A_m$ with geometric trace $[\chi_{v,m}(x)]$, where $\chi_{v,m}(x)=x^{(q-1)/m}$. The same unit-pivot calculation gives a free rank-four compactly supported module. Denote its dual by $V_m^{\mathrm{quart}}$; its augmentation is the $\mathbf Z_p$-model of $V_0$. Then

$$

 [\det D_{g,m}]=[\kappa_{C,m}(g)]
       +\operatorname{Tr}(g\mid V_0)-\operatorname{Tr}(g\mid V_m^{\mathrm{quart}})
          \quad\bmod I^2 .                                               \tag{3}

$$

In (3) the first trace is embedded by constant coefficients, $D_{g,m}$ acts on the original $M[m]$, and $\kappa_{C,m}$ uses an $m$-division of the fixed scalar. Indeed $[u]-1$ is additive in the exponent modulo $I^2$; the preceding finite-field proof goes through with every power residue interpreted as a basis element. The canonical map $\mu_m\to I/I^2,\ u\mapsto[u]-1$, is an isomorphism of additive groups, as follows from $(1+X)^m-1\equiv mX\bmod X^2$. Thus (3) retains the full $p^a$-order. The trace difference, which lies in $I$, is read in a finite quotient even though the two individual $\mathbf Z_p$-valued augmentations are unrestricted. For Chebotarev one may reduce both modules modulo $p^a$ as well as $I^2$; this does not change the difference in $I/I^2$. The $a=1$ cyclotomic reduction above is the specialization of this identity. For $a>1$, reducing a cyclotomic integer modulo $(\zeta_{p^a}-1)^2$ would retain only one $p$-digit.

For $Q$ in the completely old-split progression, set $\widehat H_Q(\chi)=\sum_{c\in\mathbf F_Q^\times/\mu_4} \operatorname{Im}H_Q(c)\chi(c)$ for the true 142-state Hamilton vector. The power residue character factors through this quotient for odd $p\mid Q-1$ and $Q\equiv1\bmod8$. The exact zero augmentation gives $4\widehat H_Q(\chi)\equiv \chi(B_{\mathrm{Im},Q}^4)-1\bmod d^2$. Hence a first-order comparison with (1), with the factor 4 and $C$ retained, would have precisely the required coefficient. The quartic supplies $V$ geometrically, whereas no such comparison or trace realization has been proved for the Hamilton toric character sums. For all $m=p^a\mid Q-1$, replace that character sum by
$\sum_c \operatorname{Im}H_Q(c)[\chi_{v,m}(c)]\in I$. Its quadruple modulo $I^2$ is $[\chi_{v,m}(B_{\mathrm{Im},Q}^4)]-1$; the same normalization therefore applies to (3).