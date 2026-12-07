# One fixed semiabelian formula for all first Heegner conductors and depths

Let $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, and keep the actual cusp-normalized Heegner system $Y_S$, the fixed points $P_1,P_2,P_-$, the integral scalar $\mu_p$ and the signed finite–singular functionals $L_{r,j}$ of the [alternating scalar theorem](2026-12-07-one-integral-alternating-scalar-for-all-original-first-heegner-derivatives.md). Use the fixed extension $G/\mathbf Q$ by $D=\operatorname{Res}_{K/\mathbf Q}^1\mathbf G_m$ and its two integral rational points $Q_i\mapsto2P_i$ from the [semiabelian construction](2026-12-07-two-fixed-semiabelian-points-evaluate-every-unsquared-regular-heegner-height.md).

Fix a sufficiently large $p$, $q=p^j$, $j\ge1$. Let $d\nmid7\cdot389p$ be any good inert rational prime with $q\mid N=d+1$. Set $a=a_d(E)$ and $m=N-a=\#E(\mathbf F_d)$. There is **no condition on $v_p(a)$**. In particular $a=0$ and every intermediate depth $0<v_p(a)<j$ are allowed. Fix a generator $\sigma_d$ of $\operatorname{Gal}(K[d]/K)$ and let $\chi_d$ take its value $1$ in $\mathbf Z/q$. Define $t_i=[m]\overline{Q_i}\in D(\mathbf F_d)$, a single value independent of $p,j$. For $t\in D(\mathbf F_d)$ put
$$
 C(t)=\iota_q\operatorname{inv}_{K_d}
       \{\chi_d\cup\operatorname{ur}(t^{N/q})\},\qquad
         \iota_q(b/q)=b\bmod q ,
$$
where the unramified $\mu_q$-character has the indicated value on arithmetic $d^2$-Frobenius. Then the descent of the **original** $W_d=D_dY_d$ is
$$
               v_d=\mu_p\{C(t_1)P_2-C(t_2)P_1\}
                         \quad\text{in }H^1(K,E[q]).
\tag{1}
$$
The two reductions in (1) apply unchanged across all the permitted study primes of one conductor. The proof uses the actual local division branch of the mixed conductor $dr$; merely knowing a local cohomology class to be zero would lose the branch.

## The marked augmentation at the moving place

Choose a second inert prime $r\ne d$ with $q\mid a_r,r+1$. By the alternating scalar theorem there is an actual $V_r\in\mathbf ZP_1+\mathbf ZP_2$ lifting $v_r$ modulo $q$, and
$$
               W_r=V_r+qX_r,\qquad X_r\in E(K[r]).
\tag{2}
$$
The division in (2) is global. The splitting of the inert principal prime $d$ of $K$ in $K[r]$ will be used at its full residue field. Write $S=D_rY_{dr}$. Its $q$-Kummer descends to $K[d]$ by $q\mid a_r,r+1$. Apply positive Shapiro and the map $[\sigma_d]\mapsto1+\varepsilon$ to obtain the class $\alpha$ for $E[q]\otimes R[\varepsilon]/\varepsilon^2$ with action twisted by $1+\chi_d\varepsilon$, $R=\mathbf Z/q$. Its augmentation is the Kummer of $a V_r$, and away from $r$ it is induced finite. These facts follow from the actual norm relations and unramified descent as in the [regular-prime proof](2026-12-07-the-exact-unsquared-heegner-height-at-a-regular-inert-prime.md).

Here we need specific representatives. Write $S_i=\sigma_d^iS$ for $0\le i<N$, taking labels with trivial action on $K[r]$. Choose $qR_i=S_i$ independently. If $g|_{K[d]}=\sigma_d^k$, the $i$th Shapiro coordinate is
$$
            gR_{i-k}-R_i-(gS_{i-k}-S_i)/q .
\tag{2a}
$$
The quotient in (2a) is the unique global quotient in $E(K[dr])$: the difference is a conjugate of an $r$-difference of $D_rY_{dr}$, divisible by $q$ by the actual Euler identity. This is the induced descent cocycle by its restriction at the identity label; changing division choices adds a coboundary. Summing the quotient terms gives $a(gX_r-X_r)$ by (2) and $\sum S_i=a W_r$. Consequently the precise division used for the constant Kummer cocycle is
$$
                       R_*=\sum_{i=0}^{N-1}R_i-aX_r,\qquad qR_*=aV_r .
\tag{3}
$$

Fix a prime at $d$ once and write $F$ for arithmetic $d$-Frobenius on the elliptic curve over the residue field. The CM congruence at every $r$-label, followed by $D_r$, gives $\overline{S_i}=F\overline{W_r}$ for all $i$; all $d$-conjugates have the same reduction because of total ramification. Choose the $R_i$ with a common reduction above $F\overline{W_r}$, possible by good reduction and $q$ prime to $d$. On the decomposition group at $d$ the quotient term of (2a) vanishes since $K[r]$ splits. The differences in (2a) have the same reduction for every $i$ and hence are equal as $q$-torsion points. Their image under the dual-number projection is identically zero since the coefficients sum with weights $N$ and $\binom N2$, both zero in $R$. Thus both cocycle coordinates of $\alpha$ vanish at $d$ **for these very divisions**. Formula (3) now gives
$$
 \overline{R_*}
       =(N/q)F\overline{W_r}-a\overline{X_r}
       =(N/q)\overline{V_r}+(NF-a)\overline{X_r}
       =(N/q)\overline{V_r}.
\tag{4}
$$
Indeed $\overline{X_r}\in E(\mathbf F_{d^2})$, on which $F^2=1$ and $F^2-aF+d=0$ imply $NF=a$. This cancels the unknown local reduction of the global quotient in (2), including when $E(\mathbf F_{d^2})[q]$ is nonzero.

## Reciprocity with the two fixed semiabelian points

If $V_r=b_1P_1+b_2P_2$, put $Q(V_r)=b_1Q_1+b_2Q_2$, an integral rational point above $2V_r$, and $t=[m]\overline{Q(V_r)}$. Use the actual Kummer cocycle $(u,z)$ of $aQ(V_r)$ in $G[q]$, choosing a division whose projection is $2R_*$. Write $w$ for a global $q$-Kummer cocycle of $P_-$. In the signed splitting of the fixed extension,
$$
          g(s,x)=(gs+e(gx,w(g)),gx),\qquad
          b(g)=u(g)-e(z(g),w(g)),\qquad db=z\cup_e w .
$$
Let $(z,z')$ be the representative $2\alpha$ from (2a). Then $dz'=-\chi_d\cup z$ and $\chi_d\cup b-z'\cup_e w$ is a globally closed degree-two cochain. The sum of its invariants is zero.

At each finite $v\nmid rd$, the local class of $2\alpha$ is induced finite. The extension $K[d]/K$ is unramified there and the norm onto the connected integral model of $G$ is surjective even at $p$. Use a semiabelian norm-preimage of $aQ(V_r)$ to obtain an induced local lift in the full semiabelian dual-number module. For its projected linear coordinate $z'_0$, the semiabelian cocycle calculation (7) of the preceding note shows $\chi_d\cup b-z'_0\cup_e w$ is exact. The difference $z'-z'_0$ pairs to zero in the local invariant against $w$: both plus lifts are induced finite, the difference has zero reduction, and $P_-$ admits an induced finite minus lift there. This is the group-ring finite orthogonality before quotienting, so no division by an extension degree is involved. There is no archimedean contribution.

At $r$ the $d$-circle splits. The full positive tuple has zero augmentation there; its linear coordinate for $\alpha$ is exactly $\mathcal T_{r,j}(\operatorname{loc}_rv_d)$. Indeed evaluate each $r$-transverse localization on its prescribed tame generator and apply the finite–singular CM relation to every $d$-translate. Their sum uses $N_dY_d=aY_1=0$, and their first weighted sum uses $D_dY_d=W_d$. Consequently the term for $2\alpha$ in the global sum is $-2L_{r,j}(v_d)$, with the sign from the displayed closed cochain.

At $d$, $z=z'=0$ with the chosen marking. Over the residue closure a division of $a\overline{Q(V_r)}$ with the required projection is
$$
           [N/q]\overline{Q(V_r)}-t^{1/q},
\tag{5}
$$
where the last term is in the torus, written additively in (5). In fact $a=N-m$, and its projection is $2(N/q)\overline{V_r}$ as required by (4). Choose the geometric division in the Kummer of $aQ(V_r)$ with exactly this reduction and with projection $2R_*$: two divisions with the same projected reduction differ after projection by $q$-torsion of zero reduction, hence by zero. Prime-to-$d$ étale reduction permits the choice in (5). The central cocycle on $K_d$ is now the negative of the unramified Kummer of $t$ in $\mathbf F_{d^2}^\times$; the first term of (5) is rational there. In particular $b(\operatorname{Frob}_{d^2})=-t^{(d^2-1)/q}$ in additive root-of-unity notation. Thus the contribution is $-(d-1)C(t)=2C(t)$ in $R$. Summing yields the exact identity
$$
                      L_{r,j}(v_d)=C([m]\overline{Q(V_r)}).
\tag{6}
$$

The coefficients of $V_r$ modulo $q$ are $\mu_pL_{r,j}(P_2)$ and $-\mu_pL_{r,j}(P_1)$, respectively. The right side of (6) is independent of their integer lifts. Equation (6) therefore pairs $L_{r,j}$ with exactly the stated right side of (1). These functionals with $r\ne d$ span the dual of the full plus Selmer group at this depth. The class $v_d$ is plus and finite including at $d$ by $Y_1=0$ and the first local CM formula; this does not require $a$ a unit. Spanning proves (1).

As a sign check at $q\mid a$, put $m'=N+a$, and write $w(F^2)=-(m'/q)\overline{P_-}$. For $R_0=(m/q)\overline{Q_i}$, its projection $s=(2m/q)\overline{P_i}$ is in $E[q]$. Subtract a $G[q]$ lift of $s$ to obtain a toric division of $t_i$. Applying (4) of the semiabelian construction gives its $F^2-1$ value $-e(s,w(F^2))$, since $R_0$ is rational. As $d-1=-2$ in $R$, this says $C(t_i)=-L_{d,j}(P_i)$ for the specified transverse generator. It also explains why division by $a$ in an interpolated regular-prime formula would be illegitimate. Equation (6) used the native two-conductor point in its place.

The scalar $\mu_p$ remains in (1). Its nonvanishing at infinitely many study primes does not follow from the existence of this uniform integral model.