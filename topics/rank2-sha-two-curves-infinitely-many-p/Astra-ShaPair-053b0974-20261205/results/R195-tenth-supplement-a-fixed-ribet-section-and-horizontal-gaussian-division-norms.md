# A fixed Ribet section and a characteristic-zero torsion norm for the quartic Flach coordinate

Retain the full auxiliary ray and the fixed curve of the [fifth R195 supplement](R195-fifth-supplement-the-supersingular-square-sum-for-the-quartic-flach-class.md). Thus $E:y^2=x^3-137x$, $K=\mathbf Q(i)$, $X=X_0(M)$, $M=32\cdot137^2$, and $\varphi:X\to E$ is normalized at $\infty$. Let $\ell\equiv-1\bmod M$ be a sufficiently large good prime, $n=\ell+1,\ k=\mathbf F_{\ell^2}$, and $F$ the $\ell$-power Frobenius on $E$. Write $P_s=\varphi(s)$ for each geometric supersingular point of $X_k$, $Z_s=(1+F)P_s$. Then $Fi=-iF,\ F^\dagger=-F,\ F^2=-\ell,\ E(k)=E[n]$, and $FZ_s=Z_s$.

Use the actual branch-value zero-cycle of $H=\varphi\pi_1+\varphi\pi_2$ on $X_0(M\ell)$. With the differential, multiplicities and cusp conventions of the [ninth supplement](R195-ninth-supplement-the-horizontal-branch-divisor-and-its-miller-reading.md), write $B_\ell=H_*\operatorname{div}(H^*\omega)$, $D_0=\varphi_*\operatorname{div}(\varphi^*\omega)$. In particular
$$
 D_\ell=\operatorname{sp}B_\ell-2(1+F)_*\operatorname{sp}D_0=2\sum_s[Z_s].
$$
Let $C$ be the ratio of the two finite norms in (4) of the fifth supplement, for the balanced unit $\ell^6\Delta(\ell z)/\Delta(z)$, with $e_m$ its Weil pairing. In the full norm-one torus the equality proved below is
$$
 \boxed{ C^{\ell-1}=\mathcal R_\ell^{-3},\qquad
 \mathcal R_\ell=\prod_{Z}[n]_1r_i(Z)^{\operatorname{mult}_Z D_\ell}. }       \tag{1}
$$
The power in this product is taken after $[n]_1r_i(Z)$ has reached the multiplicative kernel. The same algebraic section $r_i$ over $K$ works for every $\ell$ and every study prime. We also construct a single fixed torsion mark $R$, a fixed number field, and a characteristic-zero ratio $A_\ell$ of separately invertible evaluations there, whose reduction equals $\mathcal R_\ell$. Both its moving functions and its actual input cycles are specified below.

## The toric evaluations

Identify $E^\vee$ with $E$ by the standard principal polarization, using the alternating Weil pairing of the fifth supplement. For the rigidified Poincaré torsor $\mathcal P$, write $G_x=\mathcal P(\bullet,x)$ for the extension of $E$ by $\mathbf G_m$. If $f:E^\vee\to E$, functoriality of duality identifies $\mathcal P(fx,x)$ with $\mathcal P(f^\vee x,x)$. Taking their tensor quotient gives the canonical section $r_f(x)$ of $\mathcal P((f-f^\vee)x,x)$, normalized to $1$ at the origin. Uniqueness follows from properness of $E$. For $x\in E[m]$ one has
$$
 [m]_1r_f(x)=e_m(fx,x)\quad\text{in }\mathcal P(0,x)=\mathbf G_m.
$$
Indeed the two ways of identifying $\mathcal P(fx,x)^{\otimes m}$ with the rigidified torsor at a zero coordinate differ by precisely this Weil pairing. This is the construction over an arbitrary base and the sign convention of Bertrand and Edixhoven, *Pink's conjecture on unlikely intersections and families of semi-abelian varieties*, J. Éc. polytech. Math. 7 (2020), Propositions 3.1 and 3.3, [published text](https://doi.org/10.5802/jep.126). For $f=i$ the graph is $(2ix,x)$; the section extends over the fixed good integral model. Coefficient conjugation carries $r_i$ to $r_{-i}=[-1]_1 r_i$ by the same normalization. Composing the Galois descent involution with $[-1]_1$ thus defines a family over the rational base $E$, with torus $\operatorname{Res}^1_{K/\mathbf Q}\mathbf G_m$ and first elliptic quotient twisted by $K/\mathbf Q$. All computations may equally be made over $K$.

Put $Q_n(P)=e_n(iP,P)$ on $E[n]$ and $W=\prod_s Q_n(P_s)$. Compatibility with $F^\dagger=-F$ gives
$$
 Q_n(FP)=Q_n(P)^{-\ell}=Q_n(P),\qquad
 Q_n(P+FP)=Q_n(P)^2 e_n(iFP,P)^2.
$$
The automorphism induced by $z\mapsto z+1/4$ permutes all supersingular points and carries $P_s$ to $iP_s$, by the fifth supplement. Under $P\mapsto iP$ the factor $e_n(iFP,P)$ goes to its inverse. Thus the product of its **squares** is 1, including at any fixed points, and
$$
 \prod_s Q_n(Z_s)=W^2,\qquad\mathcal R_\ell=W^4.                       \tag{2}
$$
This argument uses the whole $n$-torsion and requires no division by 2.

For the balanced Flach function $f=\operatorname{Nm}_\varphi(\Delta^{\ell-1}/\mathrm{Ha}^{12})$, put $D=\operatorname{div}f=(\ell-1)\sum_c w_c[\varphi(c)]-12\sum_s[P_s]$, where $w_c$ are the actual cusp widths. Recall the calculation of the fifth supplement, equations (4)–(7): after translating $f,D$ together by a point of $E[n]$ to obtain $f',D'$ avoiding $E[2]$, its Stange function evaluates to $C^{-1}$ on $D'$. Apart from a constant, lost on this degree-zero divisor, that function is $x(P)^{n/2}$ times an unreduced Tate pairing $\tau_n(iP,P)$ modulo $n$th powers. Since $D'$ is principal, Weil reciprocity gives
$$
 x(D')=\left(f'((0,0))/f'(O)\right)^2.
$$
Consequently the factor $x(D')^{n/2}$ contributes exactly 1 after the $(\ell-1)$st power. The same power removes every $n$th-power ambiguity in $k^\times$ and sends $\tau_n(iP,P)$ to $e_n(iP,-P)$, since $\mathrm{Fr}_k-1=[-n]$. Translating a principal divisor has no effect on the product of the $Q_n$ values: the cross terms pair against its Abel sum zero and the constant term has exponent its degree zero. We have proved the whole-torus relation
$$
 C^{\ell-1}\mathcal R_\ell^3=
              \prod_c e_n(i\varphi(c),\varphi(c))^{(\ell-1)w_c}.       \tag{3}
$$

The right side is 1 on the stated ray, including its 2-primary part. A cusp of denominator $d\mid M$ is defined over $\mathbf Q(\zeta_{\gcd(d,M/d)})$; see the cusp description in [Curcó-Iranzo, §2](https://doi.org/10.1007/s40687-024-00493-4). All the images are therefore fixed torsion points over $\mathbf Q(\zeta_{548})$. Let $t$ be their common exponent. The good prime $547\equiv-1\bmod548$ gives residue fields of degree at most two, with $E(\mathbf F_{547^2})=E[548]$. Injectivity of reduction on 2-primary torsion shows $v_2(t)\le2$. At our large $\ell$ with $\ell\nmid t$, torsion specialization gives $t\mid n$. The root of unity $\prod_c e_t(i\varphi(c),\varphi(c))^{w_c}$ is fixed by $G_K$, which fixes $i$ and permutes the marked cusps preserving their widths. It belongs to $\mu_4$. The product in (3) is its reduction raised to $(\ell-1)n/t$ by compatibility of Weil pairings under torsion inclusions. Since $32\mid n$, it equals 1. This proves (1).

For $p>3,\ p\parallel n,\ h=n/p$, and the generators of the fifth supplement with $\zeta=e_p(e_+,e_-)$, one has $[h]Z_s=2u_s e_+$. Thus $\mathcal R_\ell^h=\zeta^{-8\sum_s u_s^2}$ and (1) gives exactly the published exponent $24\sum_su_s^2$ for $C^{(\ell^2-1)/p}$. Higher primary components of (1) are equalities of finite-field elements.

## One fixed torsion mark in characteristic zero

For an integer $n\ge2$ let $F_{n,P}(T)$ be the Miller function with divisor $n[P]-[nP]-(n-1)[O]$ in its variable $T$. Define
$$
 L_{n,R}(Z)=
 \frac{F_{n,iZ}(Z+R)}{F_{n,iZ}(R)}
 \frac{F_{n,Z}(-R)}{F_{n,Z}(iZ-R)}.                                    \tag{4}
$$
Each quotient removes the scalar chosen for the corresponding Miller function. One construction over the function field of $E_Z$ uses the principal divisor just specified. On $E_Z\times E_T$ the discrepancy from its horizontal closure is pulled back from $E_Z$; the two evaluations in each quotient remove it. Equivalently, the line of the displayed relative divisor is pulled back from the base by the see-saw principle, because its restriction to every elliptic fibre is trivial. This construction commutes with good specialization wherever the evaluation sections avoid the horizontal divisors. In particular $L_{n,R}(O)=1$ for $R\ne O$. For $Z\in E[n]$ it is exactly $e_n(iZ,Z)$ whenever the four evaluations are disjoint: use the two divisors $[iZ]-[O]$ and $[Z+R]-[R]$. The Miller function for the latter is $T\mapsto F_{n,Z}(T-R)$. This is the disjoint-divisors formula for the same Weil pairing, without a leading sign.

Direct pullback of the four relative divisors gives
$$
 \operatorname{div}L_{n,R}=[-R]-[-iR]+[ni]^*[R]-[n]^*[-R]
                           +[i-n]^*[R]-[ni-1]^*[R].                    \tag{5}
$$
For example the two contributions $n[i-1]^*[R]$ cancel. The degree of the function is at most $2n^2+2$, and every point in (5) is torsion when $R$ is torsion. At $\ell$ all four displayed isogenies are étale, since $n\equiv1\bmod\ell$ and $n^2+1\equiv2\bmod\ell$. The divisors avoid $O$, so normalization at $O$ excludes any vertical factor on the good model; formula (4) also gives the actual values at disjoint specializations.

Here is a uniform choice making the two horizontal evaluations individually regular and invertible. Choose a fixed normal field containing $K$ and the support of $D_0$. For each of its Galois elements $\sigma$ and each such point $P$, put
$$
       X_P=P+\sigma P,\qquad Y_P=(1-\sigma^2)X_P.
$$
If $\sigma$ is the selected Frobenius at an unramified $\ell$, then $\bar Y_P=[n]\bar X_P$, because $F^2=[-\ell]$ on the whole elliptic curve. For a point $X$ with $Y=[n]X$ the forbidden values of $R$ for (4) lie in
$$
 \{\,0,(i-1)X,iY-X,-X,iX,iY,-Y,iX-Y\,\}.                               \tag{6}
$$
Select a fixed sufficiently large split prime $r=\mathfrak r\bar{\mathfrak r}$ and a nonzero $R\in E[\mathfrak r]$ outside the finite union of these sets for the characteristic-zero pairs $(X_P,Y_P)$. The fields of definition of these data are fixed. Outside a fixed finite set of $\ell$, all the noncoincidences persist on reduction, for every $\sigma$.

For $X=Z_s$ one has $Y=0$ and $FX=X$. The three nonzero possibilities in (6) are $-X,iX,(i-1)X$. None can equal the reduction of $R$ at any good inert $\ell\ne r$. Indeed on the $r$-primary part each of $-1,i,i-1$ is invertible and preserves the two CM factors. If its image of the $r$-primary part of $X$ belonged to $E[\mathfrak r]\setminus\{0\}$, that part would itself be a nonzero element of $E[\mathfrak r]$. But it is fixed by $F$, whereas $F$ interchanges the two $r$-division CM factors. This also treats $X=O$.

Write $D_{0,\sigma}=\sum_{P}\operatorname{mult}_P(D_0)[X_P]$. The special support of $B_\ell$ is contained in the union of the old $\bar X_P$ and the $Z_s$, by the actual branch-cycle equality. It follows from (6) that the scalar
$$
 A_\ell=\frac{L_{n,R}(B_\ell)}{L_{n,R}(D_{0,\sigma})^2}
$$
is defined in one fixed number field (adjoin $R$ to the normal old field) and is a unit at the selected place above $\ell$. This holds separately in its numerator and denominator. Proper specialization of the actual finite cycles, or factorization into points over a splitting trait with their multiplicities, yields
$$
            \overline{A_\ell}=\mathcal R_\ell,\qquad
            \overline{A_\ell}^{\,3}=C^{\,1-\ell}.                        \tag{7}
$$
No torsion assertion on infinitesimal points of the nonreduced branch scheme is used.

## Reciprocal Gaussian division norms

Put $A=B_\ell-2D_{0,\sigma}$, $a=\deg A$, $k_0=6t$. Both modular curves $X_0(M)$ and $X_0(M\ell)$ have no effective elliptic stabilizers. On either curve $\Delta(z)(dz)^6$, up to a nonzero scalar, is a meromorphic 6-differential, with divisor supported on the cusps and coefficient $w_c-6$ there. The two degeneracy maps send cusps to old cusps. Therefore $6$ times the Abel sum of $B_\ell$, or of $D_0$, is a sum of old cusp images killed by $t$. The Abel sum of $D_{0,\sigma}$ is twice that of $D_0$, since the latter is rational. Hence $k_0(A-a[O])$ is principal over the same fixed number field. Choose $G_{\ell,\sigma}$ with this divisor, up to a constant. Weil reciprocity, (5), and $L_{n,R}(O)=1$ give the characteristic-zero equality
$$
 A_\ell^{\,k_0}=
 \frac{G_{\ell,\sigma}(-R)}{G_{\ell,\sigma}(-iR)}
 \frac{\operatorname{Nm}_{[ni]}G_{\ell,\sigma}(R)}
      {\operatorname{Nm}_{[n]}G_{\ell,\sigma}(-R)}
 \frac{\operatorname{Nm}_{[i-n]}G_{\ell,\sigma}(R)}
      {\operatorname{Nm}_{[ni-1]}G_{\ell,\sigma}(R)} .                  \tag{8}
$$
All factors are evaluated away from their divisors by (6), including before reduction. Each norm means the product over the entire isogeny fibre with its multiplicities. The scalar choice of $G_{\ell,\sigma}$ cancels. Its pole divisor has degree $O_M(\ell)$: the negative old terms have fixed total degree, and $a=2|\Sigma_\ell|=O_M(\ell)$. The functions in (8) therefore come from the specified original horizontal branch divisor and the four displayed Gaussian division fibres.

The regular, prime-independent section $r_i$ provides a relative point over the generic branch marks. It acquires the scalar rigidification at zero after multiplication by $n$ on their torsion reductions. Formula (4) provides instead an explicit rational comparison on the horizontal curve; its degree and the branch divisor both vary with $\ell$. The R63 arithmetic Poincaré ideals pair a fixed complementary point with a different moving point on a rank-one companion and then take a genus-class projection. No equality with those two prescribed ideal classes, no nonvanishing of the supersingular square sum as $\ell,p$ vary, and no assertion about the original usual $p$-primary part follows from (1)–(8).
