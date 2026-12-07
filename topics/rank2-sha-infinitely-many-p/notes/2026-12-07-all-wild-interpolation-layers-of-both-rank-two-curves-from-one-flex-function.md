# Both rank-two anticyclotomic leading coefficients from finite moments of one local flex function

Let $K=\mathbf Q(\sqrt{-3})$, $E_*:y^2=x^3+1$ and $E_j:y^2=x^3+37^j$ for $j=1,3,5$. Take a sufficiently large prime $p\equiv-1\bmod222$ and the inert anticyclotomic tower in [the full integral-depth criterion](2026-12-07-the-full-second-anticyclotomic-elliptic-unit-at-every-integral-depth.md). The first two curves have rank two. The last has a unit signed Rubin function for the stated sufficiently large primes. Use compatible period and local choices below for the three positive-sign functions $\mathscr L_j$. Let $R_j=\mathscr L_j/\mathscr L_5$. For $j=1,3$, $R_j\in t^2\mathcal O[[t]]$ and $[t^2]R_j\ne0$ implies finiteness of the full usual $\Sha(E_j/\mathbf Q)[p^\infty]$.

## Transporting the local factor at every wild conductor

Fix $r=37^{1/6}>0$ in the complex embedding. It has an embedding into $\mathbf Q_p$: cubing is bijective on the residue units, $(37/p)=(p/37)=(-1/37)=1$, and the roots are simple. Fix the corresponding prime. The maps $\iota_j(x,y)=(x/r^{2j},y/r^{3j})$ are integral isomorphisms $E_j\to E_*$ over $\mathbf Z_p$, with $\iota_j^*\eta_* = r^j\eta_j$. Use a common Betti generator transported by these maps over $\mathbf C$, giving $\Omega_j=r^{-j}\Omega_*$. At $p$ use $v_{+,j}=\iota_j^*v_{+,*}$ on the contravariant lattice $T_j^\vee(1)$. The integral local isomorphism respects the complete tower, dual exponential and the signed submodules defined by the vanishing of the opposite-parity functionals. The scalar of $\exp^*v_{+,j}$ in the basis $\eta_j$ is $r^j$ times its scalar in the base-curve frame. Thus $\delta_{\chi^{-1},j}(v_{+,j})=r^j\delta_{\chi^{-1},*}(v_{+,*})$ for every interpolating $\chi$. The product $\Omega_5\delta_5/(\Omega_j\delta_j)$ is one, after taking the specified embeddings of the algebraic period ratios. [Burungale–Kobayashi–Ota, (2.5), (2.8), (2.9), (3.3), Definition 3.13 and Lemma 3.14](https://doi.org/10.1017/S147474802300021X) now give
$$
 R_j(\chi)=
 \frac{L_{p\mathfrak f}(\overline{\varphi_j\chi},1)}
      {L_{p\mathfrak f}(\overline{\varphi_5\chi},1)}.                \tag{1}
$$
The denominator is nonzero for every positive-branch $\chi$ in (1). A different original integral signed basis changes $R_j$ by an Iwasawa unit and its first possible coefficient by the augmentation of that unit.

## Keeping the original tame markers and every wild phase

For $\chi$ primitive of conductor $p^m$ in (1), use the finite **ideal** character $\chi((a))$ on a principal ideal prime to $p$. Let $\theta$ be the resulting character of $(\mathcal O_K/p^m)^\times$ with $\theta(a)=\chi((a))$. This fixes the Artin-map convention once in both sums. Let $f=2\sqrt{-3}\,37$ and $\mathfrak f=(f)$. With [the original ideal-character convention and its conductor lattice](2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md), put $T_b=\Omega_* b/f$, $A_m=\Omega_*/p^m$ in $\mathbf C/\Omega_*\mathcal O_K$, transported by the fixed $p$-adic embedding, and $w_j(b)=\overline{\varphi_j((b))/b}$. The latter is the finite factor of the conjugated Hecke series; equivalently it is the weight giving the original residues $-w_j(b)$ at $T_b$. Fix $c_{j,X}$ as in [the order-$74$ source](2026-12-07-three-exact-kronecker-functions-on-the-original-order-seventy-four-marks.md), with $c_{j,X}=-w_j(X+R_3)^{-1}$ and $R_3=(0,1)$, using $w_j$ on torsion labels. Write $\bar c_{j,X}$ for complex conjugation, equal to the Teichmüller lift of $c_{j,X}^p$. Define
$$
 N_j(\theta)=\sum_{a\in(\mathcal O_K/p^m)^\times}\theta(a)^{-1}
              \sum_X\bar c_{j,X}\frac{1}{x(X+[a]A_m)}.
 \qquad R_j(\chi)=\frac{N_j(\theta)}{N_5(\theta)}.                 \tag{2}
$$

To verify (2), group the principal-ideal series for $L_{p\mathfrak f}(\overline{\varphi_j\chi},s)$ by residue modulo $fp^m$ for $\operatorname{Re}s$ large and continue to $s=1$. Each lattice class equals the completed weight-one Kronecker value at its torsion point with the common scalar $\Omega_* /(6fp^m)$. This follows by scaling the lattice sum $\sum \bar a/|a|^{2s}$; the factor six is the number of units. Equivalently use the [completed Eisenstein–Kronecker normalization](https://doi.org/10.24033/asens.2119) at weight one. Write the mixed residue uniquely as $p^m b+fa$ modulo $fp^m$. The remaining finite factors outside the double sum are $w_j(p)^m\theta(f)^{-1}$. Here $w_j(p)=-1$ for all three curves: Frobenius squared at a good supersingular inert rational prime is $[-p]$, so $\varphi_j((p))=-p$. These constants cancel between the two absolutely specified markings. The remaining tame sum is $\sum_b w_j(b)\mathcal E_1^*(P+T_b)$. Its poles have residues $-w_j(b)$ at $P=T_b$. Pair $T_b=X\pm R_3$; at the centre $a_{R_3}=0$ and the difference of the two zeta slopes is $-2/x(P+X)$. With $w_j(X+R_3)=-\bar c_{j,X}$ this gives exactly $2\sum_X\bar c_{j,X}/x(P+X)$. Any constant choice would also vanish in the primitive wild sum. In particular the rank-zero denominator uses its actual tame column.

## The degree-two shift in the finite Fourier transform

Keep the [same normalized Coleman function](2026-12-07-the-second-finite-flex-integral-from-one-fixed-coleman-function.md)
$$
 H(P)=\tfrac12(E^{\rm col}_{2,1}(P-R_3)-E^{\rm col}_{2,1}(P+R_3)),
 \qquad D^2H=1/x .
$$
Let $\mu_{H_X}$ be the Schneider–Teitelbaum locally $K_p$-analytic distribution whose transform is $Y\mapsto H(X+P(Y))$, and write $\mu_j=\sum_X\bar c_{j,X}\mu_{H_X}$. The ST period is $\varpi$ for the same strict parameter, and evaluation at $A_m$ gives a primitive additive character $\Psi_m(v)$ of $\mathcal O_K/p^m$. Twice applying $D$ multiplies by $\varpi^2v^2$ inside the transform. For the complete primitive multiplicative Gauss sum $\tau(\theta^{-1})=\sum_{a}\theta(a)^{-1}\Psi_m(a)$, finite additive orthogonality gives
$$
 N_j(\theta)=\varpi^2\tau(\theta^{-1})
                  \int_{\mathcal O_{K_p}^\times}\theta(v)v^2\,d\mu_j(v).
                                                                    \tag{3}
$$
Indeed the transform over $a$ is $\theta(v)\tau(\theta^{-1})$ on units and zero on nonunits, by primitivity. Thus the quotient of the two moments in (3) equals (1) with no surviving conductor-dependent comparison factor. The test includes the factor $v^2$ from the two derivatives. It does not identify a global elliptic-dilogarithm class with a class for the elliptic-curve Tate module.

In particular put $a_i=2i-1$, $b_i=\zeta_{p^{a_i}}-1$, $P_i(t)=\Phi_{p^{a_i}}(1+t)$ and choose the original positive-branch character $\chi_i(\gamma)=1+b_i$. Insert (2) into the integral interpolation formula of the full-depth criterion. For every $s\ge1$ it gives the actual leading coefficient modulo $p^s$:
$$
 [t^2]R_j\equiv
 \sum_{i=1}^{s}\operatorname{Tr}
 \left(\frac{-p^i N_j(\theta_i)}
 {b_i^3 P'_i(b_i)\prod_{l<i}P_l(b_i)\,N_5(\theta_i)}\right)
 \pmod {p^s}.                                                       \tag{4}
$$
The trace is from adjoining $b_i$ to the unramified coefficient field. A nonzero full sum for any $s$ is sufficient. The locally constant tests in (3) are legitimate for the ST transform. The function $\log(v/\bar v)$ depends on the other embedding of $K_p$, so direct integration of its square against a locally $K_p$-analytic distribution needs a separate extension argument. No simultaneous horizontal nonvanishing of (4) is established here.

## The absolute Gauss sum and the full radial traces

There is also an absolute normalization at every positive wild interpolation layer. Choose compatible primitive roots $\zeta_{p^m}$ and the points $[p]A_{m+1}=A_m$. Nondegeneracy of the additive trace pairing on the unramified quadratic field writes $\Psi_m(v)=\zeta_{p^m}^{\operatorname{Tr}(dv)}$ with a single $d\in\mathcal O_{K_p}^\times$ for every $m$. Then
$$
 \tau(\theta^{-1})=p^m\theta(d),\qquad
 \frac{L_{p\mathfrak f}(\overline{\varphi_j\chi},1)}{\Omega_*}
  =\frac{(-1)^m\varpi^2}{3f}\,\theta(d)
     \int_{\mathcal O_{K_p}^\times}\theta(v)v^2\,d\mu_j(v).        \tag{5}
$$
Indeed $\theta$ is trivial on $\mathbf Z_p^\times$ by anticyclotomicity and odd order. It is also trivial on $\delta=\sqrt{-3}$ since $\delta^2\in\mathbf Z_p^\times$. In the sum over the rational-unit multiples of a representative $a$ the additive factor is the Ramanujan sum of $\operatorname{Tr}(da)$. It vanishes unless that trace is zero modulo $p^{m-1}$. In the latter case the contributing unit rays consist of the $p$ lifts of the unique trace-zero ray generated by $\delta/d$ modulo $p^{m-1}$; here $m\ge2$. The multiplicative weights on those lifts have sum zero by primitivity. The one lift $\delta/d$ having trace zero modulo $p^m$ contributes an excess of exactly $p^m$ in the Ramanujan sum. This proves the first identity. Use $\theta(f)=1$, the scalar from the lattice sum and (3) for the second. The sign is positive on the interpolating layers $m=2i$. Changing the dual LT generator to make $d=1$ simultaneously changes $\varpi$ and the distribution in (5).

For a version with no characters, write $H_m=\mu_{q-1}(1+p\mathbf Z_p)\bmod p^m$, $\Gamma_m=(\mathcal O_K/p^m)^\times/H_m$ and
$$
 F_j(P)=2\sum_X\bar c_{j,X}/x(X+P),\qquad
 s_{j,m}=\sum_{h\in H_m}F_j([h]A_m).
$$
Let the class of $a$ act on this orbit by replacing $A_m$ with $[a]A_m$; match this action with global $\Gamma$ by $\chi((a))=\theta(a)$. The source, without a smoothing multiplier, satisfies the exact group-ring equality
$$
 s_{j,m}=R_j|_{\Gamma_m}\,s_{5,m}.                                 \tag{6}
$$
For positive primitive characters this is (2). For the opposite parity both Fourier values vanish by the root number $W(\varphi_j\chi)=W(\varphi_j)(-1)^{n-1}$ for characters of order $p^n>1$; see [Burungale–Kobayashi–Ota, Theorem 1.1 and its introductory sign formula](https://arxiv.org/abs/2507.08221). An imprimitive nontrivial character reduces to its conductor by summing in each $E[p]$ fibre. The true weight-one distribution gives $\sum_{A\in E[p]}F_j(P+A)=-pF_j([p]P)$ for all three $j$. For the trivial character the full unit sum is $(-p)^{m-1}(-p-1)F_j(O)$, and $F_j(O)=0$ for $j=1,3$ while $R_j(0)=0$. These are all the characters of $\Gamma_m$. Hence finite Fourier inversion proves (6). The element on the right comes from the integral Iwasawa algebra; the points in the sum on the left have good reduction away from its poles. Under infinite usual $\Sha[p^\infty]$, (6) therefore places the actual $s_{j,m}$ in $(\gamma-1)^3\mathcal O[\Gamma_m]s_{5,m}$ at every level. Also $\operatorname{Tr}_{\Gamma_m/\Gamma_{m-1}}s_{j,m}=-p s_{j,m-1}$ for $m\ge2$, directly by the same fibre sum.

Every rational unit, in particular $2$, is already the identity in $\Gamma_m$. A radial translate by $[2]$ of $F_j$ leaves each full orbit sum in (6) unchanged at every depth. This identifies precisely the loss of a radial base-two Fermat quotient for this anticyclotomic test.

## Real cyclotomic descent of the complete finite approximations

One can descend the quotients rather than the two individual character sums. With the real root $r$ used above put $V_j=r^{j-5}R_j$ and
$$
 V_j^+(t)=\tfrac12(V_j(t)+V_j((1+t)^{-1}-1)).
$$
For any primitive positive-branch $\chi$ of order $p^n$ one has
$$
 V_j(\chi)\in K(\mu_{p^n}),\qquad
 V_j^+(\chi)\in\mathbf Q(\zeta_{p^n}+\zeta_{p^n}^{-1}).           \tag{7}
$$
To see the tame descent, take $\sigma\in G_K$ fixing $\mu_{p^n}$, acting on the conductor marks by $[a]$ and on $A_m$ by $[v]$. CM makes both actions scalar. Reindexing the original weight-one conductor sum makes the numerator scale by $w_j(a)^{-1}$, the denominator by $w_5(a)^{-1}$ and the same wild factor $\theta(v)$ occurs in both. Thus $R_j(\chi)^\sigma=\kappa(a)^{j-5}R_j(\chi)$. The finite character obeys $\kappa(a)=(\sigma r/r)^{-1}$. Indeed $\sigma\iota_j=[\sigma r/r]^j\,\iota_j\sigma$; at good arithmetic Frobenius the base marking is acted on by the value of $\varphi_*$, whose finite part is a unit, and $\kappa$ is trivial on units. Chebotarev gives the identity of the two finite characters on $G_K$. This proves the first claim, and the same reindexing with arbitrary action on the roots of unity sends $V_j(\chi)$ to $V_j(\chi^b)$ if $\zeta\mapsto\zeta^b$. The involution $b=-1$ fixes the symmetrization. Finally each $L_{p\mathfrak f}(\overline{\varphi_j\chi},1)$ is real: complex conjugation of the coefficients reindexes the conjugate ideals, by the rational CM curve and anticyclotomicity of $\chi$. The intersection of $K(\zeta+\zeta^{-1})$ with $\mathbf R$ is its indicated real cyclotomic field. This proves (7).

Take $z=2-(1+t)-(1+t)^{-1}=-t^2/(1+t)$ and $z_i=2-\zeta_{p^{2i-1}}-\zeta_{p^{2i-1}}^{-1}$. Write $Q_i$ for the monic integral minimal polynomial of $z_i$. It is distinguished at $p$ with $Q_i(0)=(-1)^{\deg Q_i}p$. The even part has the form $V_j^+=z A_j(z)$ with $A_j\in\mathcal O_{K_p}[[z]]$ and $A_j(0)=-r^{j-5}[t^2]R_j$. Indeed for $p$ odd the integral parameter $((1+t)-(1+t)^{-1})/2$ changes sign under inversion, and its square is $-z+z^2/4$. Weierstrass division of $A_j$ by $Q=\prod_{i\le s}Q_i$ and interpolation of its remainder give
$$
 -r^{j-5}[t^2]R_j\equiv
 -Q(0)\sum_{i=1}^s\operatorname{Tr}_{\mathbf Q(z_i)/\mathbf Q}
 \frac{ V_j^+(\chi_i)}
      {z_i^2 Q_i'(z_i)\prod_{l\ne i}Q_l(z_i)}
 \pmod {p^s}.                                                       \tag{8}
$$
The remainder has the required constant modulo $Q(0)$, and the conjugates in Lagrange interpolation are the actual conjugate twisted values by (7). Thus the right side of (8) is a rational number at every depth. Possible denominator primes of the quotients away from $p$ have not been bounded. In particular reality or rationality of these approximations does not prove that their $p$-adic limit is nonzero.