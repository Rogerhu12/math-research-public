# R1279 — The complete Gaussian second coefficient on one transferred Weil fibre

**Proved.** For the fixed rational curves $C_5$ and $C_{34}$ and every sufficiently large good inert study prime, the full second coefficient of the cup of the two signed global elliptic-unit systems is the transfer of one explicit Milnor symbol pairing on the Gaussian elliptic curve at each finite precision. Its two original conductors, both moving angles and their relative integral frames, the inverse cyclotomic coefficient and the whole Weil fibre occur in the formula. The rank-one input and [the inert mixed-height criterion](R1278-the-inert-mixed-height-and-exact-signed-order-two-for-two-cm-curves.md) identify the nonzero reading with finiteness of the entire usual primary group of $C_{34}$. The number of primes with this nonzero value remains open.

Put $K=\mathbf Q(i)$, $C:y^2=x^3-x$, $A=C_5$, $E=C_{34}$, $D=K(\sqrt{170})$, and use the [two original signed elliptic units](../notes/2026-12-07-the-two-original-signed-elliptic-units-and-a-fixed-quadratic-bockstein.md) in the [Gaussian rows](../notes/2026-12-07-a-nonzero-ordered-gaussian-elliptic-unit-boundary-on-the-same-tensor.md). We give a finite-field expression for the native second coefficient at **every** precision. In contrast with an evaluation at the origin, it uses two independently rotated torsion points, the full norm fibre, a transferred function-field symbol, and the complete cyclotomic transfer.

Choose the compatible Coates–Wiles bases, one primitive old torsion generator in each conductor, the arithmetic Artin convention, and the inverse-variable convention used in the signed cup. Use the actual elliptic units smoothed at $7$ for $A$ and $11$ for $E$, and write $\mathcal C^{7,11}$ for this version of the cup. These smoothings have fixed nonzero scalar: the identity for changing a smoothing, [Kato, (15.4.4) and §15.5](https://www.numdam.org/item/AST_2004__295__117_0.pdf), gives $r^2-\rho(\operatorname{Fr}_{(r)})^{-1}[\operatorname{Fr}_{(r)}|_\Gamma]=r^2+r$ for each of $r=7,11$. Indeed $(r)$ is inert, its arithmetic CM Frobenius is $-r$, hence either Coates–Wiles twist in this case takes $-1/r$. Its anticyclotomic action is trivial since the ideal is fixed by conjugation. This is the same smoothing calculation as [R1249, §One fixed smoothing](../results/R1249-the-entire-global-second-elliptic-unit-class-at-every-precision.md). The normalized Betti and CM bases and inverse theta convention may contribute other fixed invertible scalars; formulas below specify the actual raw smoothings and their tensor basis. Each inverse theta, if used on both legs, contributes two cancelling negative Kummer signs.

## The two different ray fields

Fix $h\ge1$, $n\ge h$ and $m\ge\max(h,n+1)$, with $p$ good and sufficiently large inert. Put $N=p^m$, $G_N=(\mathcal O_K/N)^\times$, $f_A=5\lambda^3$, $f_E=17\lambda^4$, $\lambda=1+i$. For a modulus $f_j$ define $H_j$ to be its units congruent to $1$ modulo $\lambda^3$; for $\bar f_A$ identify the associate modulus in this definition. Write $H=H_A\times H_E$. The ray fields $L_j=K(f_jp^m)$ have groups $H_j\times G_N$. Indeed every Gaussian unit ray class has a unique representative primary at $\lambda^3$, without changing its ideal; the remaining tame and $p$-coordinates are independent by CRT. The common intersection is $L_p=K(\lambda^3p^m)=K(C[p^m])$, and
$$
 M=L_A L_E=K(340p^m),\qquad \operatorname{Gal}(M/K)=H\times G_N.
$$
Here the conductor gcd is $\lambda^3$ and its ray group is trivial. The CM action on $C$ at a principal ideal with primary generator is precisely that generator, giving the asserted full torsion field and the identification of $G_N$ with multiplication on the points. All these assertions can also be read in the one ray group modulo $340p^m$ and its two explicit projection kernels. Write $\eta_j=\chi_j\circ N$ on $H_j$ ($j=5,34$ for $A,E$ respectively), $\eta=\eta_A\eta_E$, and $H'=\ker_H\eta$, so $D\subset K(340)$. We omit the finitely many $p$ dividing $2|H|$.

For the original $A$-leg use the complex-conjugate class in $T_A$; its twisting coefficient on $(a_A,a_E,\tau)$ is $\rho_A=\eta_A(a_A)\bar\tau^{-1}$. The original $E$-leg in $T_E^\vee(1)$ has $\rho_E=\eta_E(a_E)\tau^{-1}$. These follow from $T_A(-1)$ and $T_E^\vee$ respectively, with cyclotomic character $N\tau$. The product coefficient is $\mathcal O(-1)\eta$. Choose compatible generators in the two twist lines and denote their tensor by $v_h$ modulo $p^h$. Over $k=K(340)(\mu_N)$ it is a constant generator, so a Kummer cup of two untwisted units, with coefficients $\mu_{p^h}^{\otimes2}$, may be tensored by $v_h$ before corestriction. It includes the inverse cyclotomic twist. A change of the Weil generator changes this untwisting by its actual unit multiplier.

Let $a,b$ be the Kummer classes of the primitive-conductor smoothed Robert–Kato units in $L_A,L_E$, already tensored by their respective coefficient vectors. At this precision their transfers to $K_n$ are the two signed elliptic-unit classes, by twisting the norm-compatible systems where the coefficients are constant (R1249, (7); BKO, (3.1)–(3.3)). Incorporating the complex-conjugate isomorphism on the first leg conjugates its division point on $C$. Denote by $i_n(\tau)\in[0,p^n)$ the exponent of $\tau$ in $\operatorname{Gal}(K_n/K)$ with the chosen generator. Since $\binom{p^n}2$ and $p^n$ are zero modulo $p^h$, second coefficient extraction is well-defined on $\mathcal O/p^h[G_n]$. The exact two-field Mackey formula is
$$
 [t^2]\mathcal C^{7,11}\bmod p^h=
 \sum_{\tau\in G_N}\binom{i_n(\tau)}2
          \operatorname{Cor}_{M/K}
           \bigl(\operatorname{res} a\smile\operatorname{res}\widetilde\tau b\bigr).
                                                                    \tag{1}
$$
In fact for each fixed $\sigma\in G_n$, restrict one of the two corestrictions to the other field, using the Mackey double cosets. Since both fields are abelian, those cosets correspond to the lifts of $\sigma$ in $\operatorname{Gal}(L_p/K)$ and the intersection subgroup corresponds to the compositum $M$. The projection formula gives (1). An alternate lift of $\tau$ on the second field differs by a conjugation in $\operatorname{Gal}(M/L_A)$, and corestriction is unchanged. We may thus take $\widetilde\tau=(1,1,\tau)$. This step does not raise the initial conductor on either leg, avoiding additional Euler factors at the other leg's primes.

## The old conductor and the moving phases

Use the Gaussian period lattice $\mathbf Z[i]$ in scaled coordinates, complex conjugation acting as conjugation of the lattice. For the primitive generator $1/(f_jp^m)$, its actual CRT decomposition is the old point $p^{-m}T_j$, $T_j=1/f_j$, plus $[\nu_j]Y_m$, where $Y_m=1/p^m$ and $\nu_j=f_j^{-1}\in\mathcal O_{K,p}^\times$ acts modulo $N$. On the conjugated first leg replace $f_A$ by $\bar f_A$ in these two expressions. Thus $\nu_A=\bar f_A^{-1}$ and $\nu_E=f_E^{-1}$ in this normalization. We take the old point $T_A=1/\bar f_A$ on that leg. Replacing it by $1/f_A$ in the published formula for $U_A$ only contributes the fixed finite character scalar for the unit $f_A/\bar f_A$, which may instead be retained by keeping $1/\bar f_A$. Put $s=\nu_E/\nu_A$ and $Y=[\nu_A]Y_m$. Choosing different compatible primitive generators transports these constants and the fibre generator together.

To restrict (1) to $D$, first sum over the two extensions of $D/K$ and then use $\operatorname{Cor}_{M/D}$. Averaging representatives in $H$ makes this equal to $|H'|^{-1}\operatorname{Cor}_{M/D}\sum_{a\in H}a$ on each summand of (1), with the genuine coefficient action. Since $H_A,H_E$ act independently, this separates the two *primary* old orbit products:
$$
 V_{j,m}(Z)=\prod_{a\in H_j}\theta_{r_j}(Z+[ap^{-m}]T_j)^{\eta_j(a)} .
$$
The scalar on the second twisting vector under $\widetilde\tau$ is $\tau^{-1}$. At this stage the two points are $Y$ and $[s\tau]Y$.

There are two independent order-four unit averages. First replace $\tau$ by $v\tau$ in its complete sum, $v\in\mu_4$. The exponent $i_n$ does not change, and $\tau^{-1}$ supplies the character $v^{-1}$. This replaces the second primary product by $\sum_{v\in\mu_4}v^{-1} V_{E,m}([v]Z)$ in additive Kummer notation and contributes a divisor $4$. That completed product at $[w]Z$ equals $w$ times its value at $Z$, by reindexing. Now apply simultaneous conjugation $Y\mapsto[w]Y$ inside the transfer to $D$; $w$ has norm one and fixes $v_h$. This replaces the first row by $\sum_{w\in\mu_4}w V_{A,m}([w]Z)$ and contributes the second divisor $4$. The invariance $\theta_r([w]Z)=\theta_r(Z)$ turns these exactly into the full old rows: for old unit $u=w^{-1}a$, the primary generator multiplier is $w$, so the two characters are $\gamma_A(u)$ and $\gamma_E(u)^{-1}$ as in (1) of the Gaussian boundary note. Finally the change from $p^{-m}T_j$ to $T_j$ contributes $\gamma_A(p)^m$ and $\gamma_E(p)^{-m}$. Both finite characters at the positive rational inert $p$ are $-1$ since $-p$ is primary and the quadratic characters see $p^2$. The two multipliers cancel at all $m$. This also checks norm compatibility of the old markings; replacing $p^{-m}T_j$ by $T_j$ individually before projection would lose that phase.

Reindex by the actual relative rotation, writing $\tau$ for the new variable. The complete weight including the original division-point frames is
$$
                 w_\tau=s\,\tau^{-1}\binom{i_n(\tau/s)}2
                     \quad\text{in }\mathcal O/p^h.                    \tag{2}
$$
In particular $\sum_\tau w_\tau=0$ since multiplying by $i$ preserves the binomial factor and acts nontrivially on the remaining unit. Retaining the shift in the binomial coordinate removes the need to discard any lower coefficient.

## The full transfer

Set $\zeta=e_N(Y,iY)$. Then $M/k$ has group $\ker(N:G_N\to(\mathbf Z/N)^\times)$, and the points with $e_N(Y',iY')=\zeta$ form one closed point over $k$ with field $M$. In particular the transfer over that full fibre is exactly $\operatorname{Cor}_{M/k}$ with **no** division by its $p$-divisible degree. Define $f_\zeta$ by the monic opposite-pair polynomial of the [punctured-curve transfer](../notes/2026-12-07-the-secondary-cup-and-the-punctured-curve-transfer-for-the-moving-angles.md). Choose $\kappa_\tau\equiv\tau\bmod N$, $\kappa_\tau\equiv1\bmod 7\cdot11\cdot340$ and let $U_A,U_E$ denote the two full conductor products with the actual $T_A,T_E$ just specified. In $K_2^M(k(C))\otimes\mathcal O/p^h$, put
$$
          X_\zeta=\sum_{\tau\in G_N}
                    w_\tau[\kappa_\tau]_*\{f_\zeta(x),U_A\}.
$$
Transfer in Milnor $K$-theory commutes with the Kummer symbol. By (3) of the punctured-curve transfer note and (1)–(2) above, the exact global identity is
$$
 \boxed{\quad
 \operatorname{res}_{D/K}[t^2]\mathcal C^{7,11}\bmod p^h
  =-\frac{1}{16|H'|}\operatorname{Cor}_{k/D}
     \left(\operatorname{symb}_{p^h}\bigl(X_\zeta(\operatorname{div}U_E)\bigr)
                   \otimes v_h\right).\quad}                            \tag{3}
$$
Here the left and right are in $H^2(D,(\mathcal O/p^h)(1)\eta)$, with the trivialization of $\eta$ chosen on $D$. Each local invariant at a specified place of $D$ uses **every** place of $k$ above it. The constant $16|H'|$ is a $p$-unit. Formula (3) applies to each $n\ge h$ and admissible $m$ with the original coefficient lifts; it does not require a comparison of a local invariant through restriction up the $p$-power fibre. The residue description of $X_\zeta$ makes choice of the CRT lifts immaterial to this evaluation.

The remaining nonvanishing is the nonzero corestricted value of the single expression (3) for some $h$ at infinitely many inert $p$. The residue at one primitive point or the ordered value at the old origin does not determine this complete transfer.
