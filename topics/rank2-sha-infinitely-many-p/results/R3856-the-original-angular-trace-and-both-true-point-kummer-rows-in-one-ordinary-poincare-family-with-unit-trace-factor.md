# R3856 — The original angular trace and both true point Kummer rows in one ordinary Poincaré family with unit trace factor

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-angular-trace-and-both-true-point-kummer-rows-in-one-ordinary-poincare-family-with-unit-trace-factor.md)。以下保留全部证明正文。

# The original angular trace and both true point Kummer rows in one ordinary Poincaré family with unit trace factor

Keep the [true norm-angle table](../notes/2026-12-14-one-transverse-cm-unit-graph-of-the-two-rank-zero-functions-gives-the-entire-original-prime-conductor-modular-symbol.md) for $E:y^2=x^3+225$, with its pole convention, common invariant differential and old data $f=90$, $T_t=\Omega t/f$, $\chi=\bar\epsilon_{225}$. Take an ordinary split study prime $p=\pi\bar\pi$ away from the fixed data, a good $q\ne p$ prime to $f$, $n=p^a\mid q-1$, and the designated coefficient place $\pi$. Set
$$
     \beta=\bar\pi^a,\qquad\alpha=\pi^a,\qquad N=fq,\qquad
     \varphi=[N\beta],\quad\varphi^\vee=[N\alpha].
$$
Use $X_x=\Omega x/q$ for $x\in(\mathcal O/q)^\times$, and $d=X_x-T_t$. For any integral row $b$ of the norm angle give $d$ weight $w_d=b(N_{K/\mathbf Q}x)\chi(t)$. Thus $d\in E[N]$, distinct pairs give distinct $d$, and $\sum_d w_d=0$. The curve and both rational points below are on the same CM model. When a common old period model is used, transport the points and Poincaré bundle by the same old isomorphism.

## The genuine sections and their central fiber

Let $\mathcal P$ be the rigidified Poincaré bundle on $E\times E^\vee$ using the principal polarization, and let $s_{\rm can}$ be its Kronecker section, divided by the fixed invariant differential in the first variable. It is a meromorphic section of $\mathcal P$. On $E_z\times E_v$ put $\mathcal L=(1\times\varphi^\vee)^*\mathcal P$. For each $e\in E[\varphi]$ translate $(1\times\varphi^\vee)^*s_{\rm can}$ by $e$ in $z$ and identify its line with $\mathcal L$ using
$$
       (1\times\varphi^\vee)^*\mathcal P \simeq
                      (\varphi\times1)^*\mathcal P.
$$
In the bundle on the right one has $\varphi(z+e)=\varphi(z)$; transport back to the bundle on the left. Denote the resulting section by $k_e(z,v)$. These translations use actual rigidified biextension isomorphisms. At every $T\in E[\beta]$ form
$$
                         S_T(z,v)=\sum_d w_d\,k_{d+T}(z,v).             \tag{1}
$$
After a finite coefficient extension this is an algebraic meromorphic section, additive in the actual fibers of one line bundle. For the constructions and their complex uniformization see [Sprang, Forum Math. Sigma 7 (2019), §§3.2–3.3 and 4.1](https://doi.org/10.1017/fms.2019.29) and [Bannai, Furusho and Kobayashi, §3](https://arxiv.org/abs/0807.4007).

Here are the normalization details. Write $w=N\alpha v$ in complex coordinates. For a torsion logarithm $e$ the translated frame gives the classical reduced function
$$
                \exp(-w\bar e/A)\Theta(z+e,w),
$$
where $A$ is the lattice covolume divided by $\pi$. This factor can also be checked from the factors of automorphy: $\varphi e=N\beta e$ is a lattice point, and its conjugate is $N\alpha\bar e$. The coefficient of $1/w$ is one. The regular coefficient is $F_1(z+e)-\bar e/A=Z(z+e)+\bar z/A$, where $F_1$ is the holomorphic first Kronecker coefficient and $Z=E_1^*$. All common terms cancel in (1). Thus $S_T$ is regular along $v=0$ at generic $z$, and the rigidification gives $S_T(z,0)=\sum_d w_d Z(z+d+T)$. The identity holds meromorphically everywhere in $z$.

The trace over the **opposite** division line now gives
$$
                \sum_{T\in E[\beta]} S_T(z,0)
                      =\beta\sum_d w_d Z(\beta z+\beta d).             \tag{2}
$$
The distribution used here follows by comparing the poles, the completed linear terms, and the constant under $z\mapsto-z$ in the identity $\sum_{T\in E[\beta]} Z(z+T)=\beta Z(\beta z)$. At $z=0$ the support is disjoint from the poles. Multiplication by $\beta$ reindexes the old and $q$ unit labels, with the unit scalar $\chi(\beta)^{-1}$ and norm angle translated by $N_{K/\mathbf Q}\beta=p^a$ in $\mathbf F_q^\times$. The displayed trace factor $\beta$ is a unit at the coefficient place $\pi$. Consequently (2), on all angular rows together, recovers the entire original norm table there with no division by $p$. Apply the actual single Gauss factor and fixed calibrations of the transverse-graph formula to obtain the genuine quadratic symbol $H_q$. All assertions of integrality of the recovery refer to this **central trace**. No claim about integral bases for the ramified fibers in $v$ is used.

## The actual fibers of the two fixed semiabelian extensions

Choose $v_i$ with $[\alpha]v_i=P_i$ for the original two independent rational points. At these points (1) is a meromorphic section over $z$ of $\mathcal P_{[N]P_i}\simeq\mathcal P_{P_i}^{\otimes N}$. Thus the two actual line bundles are the two factors defining the [original semiabelian group](../notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md), raised to a degree prime to $p$. For each nonzero angular row all the $S_T(z,v_i)$ are nonzero as meromorphic sections. Indeed $[N]P_i\ne0$ is nontorsion, so each Kronecker section has a genuine simple pole at $z=-d-T$. The pole cannot coincide with its antidiagonal zero. The nonzero summands in a given $T$ have distinct poles, and distinct $T$ give disjoint collections by coprimality of $N,n$.

Use the Cartier duality pairing $\langle\, ,\,\rangle_\varphi$ of an isogeny kernel and its dual, with the sign given by the chosen order of translations on $\mathcal P$. Translation $v\mapsto v+U$ for $U\in E[\varphi^\vee]$ multiplies the $e$-translated section, relative to the unshifted one, by $\langle e,U\rangle_\varphi$. This is the biextension definition of the pairing: compare first translating $z$ by $e$ using the $\varphi$-frame and then translating $v$ by $U$ using the $\varphi^\vee$-frame with the reverse order. On complex covers the automorphy of $\Theta(z+e,w)$ for $w\mapsto w+\varphi^\vee U$ and the exponential above give the same root of unity. Inverting the pairing convention inverts all these roots together.

For $U\in E[\alpha]$ the factor at $d$ is one because $d$ is killed by $N$. At $T\in E[\beta]$ functoriality for $\varphi=[N]\circ[\beta]$ gives $\langle T,U\rangle_\varphi=\langle T,[N]U\rangle_\beta$. Fix a field $F$ containing the old and $q$ marks, the defining data of the isogenies and $E[n]$. For $s\in G_F$, write $\kappa_i(s)=s v_i-v_i$. At any algebraic $z_*$ over $F$ avoiding the finite set of zeros and poles under consideration one therefore has
$$
 u_{i,T}=\frac{S_T(z_*,v_i)}{S_0(z_*,v_i)},\qquad
        \frac{s u_{i,T}}{u_{i,T}}=\langle T,[N]\kappa_i(s)\rangle_\beta .
                                                                         \tag{3}
$$
The ratio is in the ordinary multiplicative group because both sections have the same fiber. For any finite set of rows and depths, $z_*$ can be taken to be a common rational multiple of a fixed rational nontorsion point, avoiding all the finite exceptions. Choosing $T=[N]^{-1}T_0$ for a generator $T_0$ gives the exact connected Kummer character of $P_i$ in a fixed Cartier pairing frame. In particular $F(u_{i,T})=F(v_i)$ by equality of their stabilizers, irrespective of whether this particular base field has already absorbed some division.

These identities concern actual sections over the number fields of their old and auxiliary marks. When the Frobenius of interest does not fix the auxiliary marks, (3) still recovers the native Kummer *character on their fixing subgroup*. One can recover the native translation for any $s$ fixing $E[n]$ and the CM data by also transporting the labeled angular section. More explicitly write $S_T^{\,s}(z,v)$ for conjugating all its coefficients and marks, leaving $v$ as a variable. For rational $z_*$ choose it to avoid the zeros and poles for all the finitely many conjugate sections as well. Then the algebraic expression
$$
 \frac{s\big(S_T(z_*,v_i)/S_0(z_*,v_i)\big)}
      {S_T^{\,s}(z_*,v_i)/S_0^{\,s}(z_*,v_i)}
           = \langle T,[N]\kappa_i(s)\rangle_\beta                    \tag{4}
$$
follows by evaluating the transported section at $s v_i=v_i+\kappa_i(s)$. The denominator is an evaluation of the conjugated *section* at the original $v_i$. This distinction matters at the conductor $q$ itself, where the $q$-torsion marking can be ramified. One may choose lifts in decomposition groups; if the native Kummer data are unramified, the value on the right is independent of such lifts.

On the identity-Frobenius branch use (4) at $s$ and at $csc^{-1}$ for complex conjugation $c$. The latter gives the conjugate CM coordinate of the same two rational point classes. Together these two connected readings give the two rows of their full $E[n]$ Weil determinant, with the fixed basis factors of the [two-point rotation calculation](../notes/2026-12-14-the-two-actual-kummer-symbols-in-the-matching-bianchi-satake-character-and-a-conjugate-commutator-for-the-squared-weil-regulator.md). Thus both rows can be read using the single unit trace factor $\beta$ at $\pi$. There is no need to divide a second trace by $\alpha$ in this coefficient ring.

The construction identifies the two ends of a geometric comparison. Equation (2) uses the sum of the sections at $v=0$. Equations (3)–(4) extract the two genuine point characters from individual sections at $v_i$. Their eigencharacters are identical for *every* nonzero angular row. In particular the constant row gives the same two characters, while its central value in (2) at $z=0$ is exactly zero by $L(E,1)=0$. Recovering a common nonzero scalar between the distinguished quadratic row and the squared Weil determinant therefore needs information about its relative section coefficients or a secondary boundary comparison. The true fibers and the unit trace alone leave that scalar undetermined.
