# The ordinary study places in the complete split four-colour comparison

Fix the original curve $E=E_{219}$, the actual old split auxiliary ray, and the marked objects of R57.87--88 and R57.107. Write $K=\mathbf Q(i)$, $m=p^h$ for a sufficiently large ordinary study prime $p$, and $F/K$ for the order-$m$ ratio extension at the two Gaussian places over the auxiliary prime $q$. Thus $m\mid q-1$ and the marked primary generator is $\pi=a+bi$. Require the original generic condition $\pi\not\equiv\pm1\bmod p\mathbf Z[i]$. There is no requirement that either place above $p$ split in $F$.

The valuation and ideal identities of R57.87--88 hold for this $q$ without their additional ordinary study-place splitting condition. With the exact marked normalization of R57.107, one has
$$
 \left(j_q(\mathcal B_q)/12\right)^2
       =\gamma_p^{\mathrm{mark}}j_q(C_q)^2\quad\bmod m,               \tag{1}
$$
where the same element
$$
       \gamma_p^{\mathrm{mark}}=L^4c_p/144\in\mathbf Z_p
$$
is used at every generic $q$ and every depth. It is a square. Its valuation is the length of the usual full $p$-primary, with the convention that the value is zero when that length is infinite. The normalized two-inert-prime reading and the actual singleton formula of R57.107 continue to measure this same element. The assertion supplies no new nonzero study prime.

All point classes in this proof use the usual Kummer condition. The only canonical quotient is the actual one already present in the Robert regulator, and it is explicitly accounted for below.

## The true free row over the unramified study completions

Choose the Gaussian coefficient lattice $T$ which is étale at $\mathfrak p\mid p$ and connected at $\bar{\mathfrak p}$, as in R57.83. Let $\alpha$ denote the unit root. For sufficiently large $p$,
$$
                         \alpha\not\equiv1\bmod p.                 \tag{2}
$$
Indeed $E(\mathbf F_p)$ has its full rational two-torsion. The Hasse interval contains only $p$ among multiples of $p$ once $p$ is sufficiently large, while $4\nmid p$. The condition remains true over an unramified extension of $p$-power degree, since its residue Frobenius acts by $\alpha^{p^r}$.

Every completion $F_w/K_{\mathfrak p}$ is unramified of $p$-power degree. By the integral local calculation in R57.83, the quotient of canonical by usual local cohomology at this place is
$$
   H^1(F_w,T)/H^1_f(F_w,T)
        =H^1(F_w,T)\ \xrightarrow[\ \sim\ ]{\ \rho=p\exp^*\ }\ 
                        O_{F_w}.                                  \tag{3}
$$
The differential is dual to the usual connected logarithm $\log_E/p$. Both local $H^0$ and $H^2$ vanish at every finite precision. At $\bar{\mathfrak p}$ the canonical condition on $T$ is already the full usual condition and contributes no quotient. These statements include arbitrary decomposition of the study primes in $F$.

Put $G=\operatorname{Gal}(F/K)$ and $A=(\mathbf Z_p/m)[G]$. If $D_w\subseteq G$ is the decomposition group at $w$, then the sum of (3) over the completions is
$$
              \operatorname{Ind}_{D_w}^G(O_{F_w}/m).
$$
It is free of rank one over $A$. Here is an integral choice which also fixes the ground normalization. Choose an integral normal basis generator $b$ of the unramified extension $F_w/\mathbf Q_p$ with $\operatorname{Tr}b=1$. Such a choice exists: the trace of a normal basis generator of the residue field is nonzero, because the sum of its independent conjugates cannot vanish; a lift of that generator has unit trace and can be divided by its trace. Lift the generator by Nakayama to the integral normal basis. Use the tuple supported at $w$ with coordinate $b$ as generator of the induced module. Its augmentation map is local corestriction, which (3) identifies with the trace. In particular its ground coordinate is exactly the original $p\exp^*$, without division by the local degree.

After extending scalars to $O_{F_w}$, the complete regular tuple of R57.83 differs from this free coordinate by the normal-basis resolvent
$$
                r_b=\sum_{\sigma\in D_w}\sigma(b)\sigma^{-1}.
$$
Its augmentation is one. Thus it is a unit in $O_{F_w}[G]$, and changing $b$ changes the row by another unit with augmentation one. The complete regular Betti comparison therefore has the same leading coefficient in this free row as in the full tuple. For the original split one-angle element both its constant and its linear term vanish. Consequently multiplication by $r_b$, by the removed study Euler operator, or by a fixed old operator changes its quadratic coefficient only by the respective augmentation. The study operator is exactly
$$
                  (1-\alpha^{-1}X_p)(p-\alpha X_p^{-1}),
$$
where $X_p$ is the actual study Frobenius in $G$. Its augmentation is the same unit as in the split-place calculation of R57.107. No new scalar or independent normalization has been introduced.

The local freeness and the vanishing of $H^0,H^2$ just proved give the same control of the relaxed core module over $A$ and its finite Gorenstein quotients as in R57.87. The BSS coefficient-change argument used there now applies with this free study row. The added core primes can still be chosen to split in $F$. The primitive ground pair used to calibrate the cofactor is unchanged, by R57.83, which already treats arbitrary study decomposition. Hence the common core, its true source lifts, and its ordinary ground cofactor are available without the extra splitting condition.

## The local connected splitting of the actual Poincaré extension

Keep $X_i=LP_i$ and the fixed integral semiabelian point $y$ of R57.87. Over $K$ its extension $B$ has dual parameter $[i]X_1$, and $y$ lies over $2X_2$. At either study completion the torus is $\mathbf G_m$ and $B$ has good semiabelian reduction.

The connected part of the $p$-divisible group of $B$ is of multiplicative type, of height and dimension two. Its Cartier dual is an étale extension of the two unramified rank-one lattices with Frobenius eigenvalues $1$ and $\alpha$. This extension has a unique integral splitting, since $\alpha-1$ is a unit. Explicitly, choose any lift of one basis of the quotient; its Frobenius error is removed uniquely by solving the linear equation with coefficient $\alpha-1$. The same proof applies at every finite precision and over every unramified completion of $p$-power degree. Cartier duality gives a unique splitting
$$
              B[p^\infty]^0
                    \simeq\mu_{p^\infty}\oplus E[p^\infty]^0.        \tag{4}
$$
Equivalently, the ambiguity would be a Galois-equivariant homomorphism $E[p^h]^0\to\mu_{p^h}$, and that group is zero by (2).

Choose the local divisions of $X_1,X_2$ in the connected formal direction. More precisely, the prime-to-$p$ reduction of either point has its unique prime-to-$p$ torsion lift, whose $p$-divisions are rational; divide the remaining formal point in the connected group. The resulting actual Kummer cocycles have values in $E[p^h]^0$. The Poincaré splitting obtained from the local division $[i](X_1/m)$ restricts to a Galois-equivariant splitting on this connected line: its Galois discrepancy is the Weil pairing with the connected Kummer cocycle of $[i]X_1$, and the connected line is isotropic. Its projection to the étale quotient is zero by the distinct residual inertia characters. Uniqueness in (4) shows that it is exactly the integral connected splitting, not an arbitrary splitting of the generic-fibre torsion sequence.

The reduction group $B(\mathbf F_p)$ has order $(p-1)\#E(\mathbf F_p)$, prime to $p$. Multiplying $y$ by this order puts it in the connected formal group. Take its divisions there and use (4). The elliptic coordinate of the chosen division can be made exactly $2(X_2/m)$: their difference lies in $E[m]^0$, and the map $B[m]^0\to E[m]^0$ is surjective, so adjust by a connected torsion lift. Its toric Kummer coordinate is a flat integral class
$$
              H^1_{\mathrm{fppf}}(\mathbf Z_p,\mu_m)
                     =\mathbf Z_p^\times/
                                     (\mathbf Z_p^\times)^m.        \tag{5}
$$
Multiplication by the displayed prime-to-$p$ order is invertible modulo $m$, so the same assertion holds for the toric coordinate of the original $y$ after the specified local connected trivializations. The division by two in the definition of the actual cochain $\gamma^b_{12}$ of R57.87 does not change (5). This proves the required integrality for that actual cochain.

If $j$ is any unramified local character into $\mathbf Z/m$, its cup with (5) has zero invariant. This is the valuation formula for the local reciprocity pairing: an unramified character annihilates the image of the local units. In particular it applies to the original ratio character at both study places, irrespective of their decomposition in $F$.

## Changing the local divisions in the actual two-cocycle

We give the cochain check to distinguish this claim from a new choice of solution to a global cup equation. Use the full rational $V=E[m]$ before either Gaussian projection and the forms from R57.87,
$$
 b(x,y)=e_m(x,[i]y),\qquad h_0(x,y)=b(x,y)+i e_m(x,y).
$$
Let $\alpha_i$ be its chosen global point cocycles, $f_i$ the actual first-order source lifts, and $\gamma_{ij}$ the actual solutions determined there. With inhomogeneous cup notation they satisfy
$$
 df_i=-j\cup\alpha_i,\qquad
 d\gamma_{ij}=-h_0(\alpha_i\cup\alpha_j),\qquad
 C_{ij}=h_0(f_i\cup\alpha_j)+j\cup\gamma_{ij}.                         \tag{6}
$$
The full point data are used when discussing $b,e_m$; the source term is then projected to the designated Gaussian line.

At a local place choose zero-cochains $u_i$ so that
$$
 \alpha_i'=\alpha_i-du_i
$$
are the connected representatives just specified. Make the simultaneous changes
$$
 \begin{split}
 f_i'&=f_i-j\cup u_i,\\
 \gamma_{ij}'&=\gamma_{ij}
       +h_0(u_i\cup\alpha_j)-h_0(\alpha_i'\cup u_j).
 \end{split}                                                        \tag{7}
$$
The Leibniz rule gives
$$
 d f_i'=-j\cup\alpha_i',\qquad
 d\gamma_{ij}'=-h_0(\alpha_i'\cup\alpha_j').
$$
Furthermore, if $C_{ij}'$ is (6) with all primes added, then
$$
                 C_{ij}'-C_{ij}
                       =d\,h_0(f_i'\cup u_j).                       \tag{8}
$$
For example the convention in the first line means
$f_i'(g)=f_i(g)-j(g)g u_i$. Formula (8) follows by expanding (7) and using
$d(f_i'\cup u_j)=df_i'\cup u_j-f_i'\cup du_j$.
Thus these operations preserve the actual local Brauer invariant.

The $b$-component of (7) is exactly the change in the toric component of the Kummer cocycle of $y$ when its elliptic division and the Poincaré parameter division are changed. This can also be checked directly: changing the latter division changes the group splitting by the character $x\mapsto e_m(x,t)$; changing the former changes the elliptic lift by $u_j$. For the $12$-entry, first change the parameter division from $[i]D_1$ to $[i](D_1-u_1)$. The splitting changes to $s'(x)=s(x)-b(u_1,x)$, so the half toric cochain becomes $\gamma^b_{12}+b(u_1,\alpha_2)$. Next change the division of $y$ by $-2s'(u_2)$; its Galois discrepancy subtracts $b(\alpha_1',u_2)$. These are exactly the two terms in (7). Reversing the order changes only the coboundary of $b(u_1,u_2)$. Thus the corrected $12$-class in (7) is the unit class (5). We have not replaced it by an unrelated local solution.

For the $e_m$-component retain the conjugation-averaged global solution of R57.87 and choose conjugate local divisions at $\mathfrak p,\bar{\mathfrak p}$. After (7) both point cocycles lie on a single connected isotropic line at each place, so this component is closed. Its class is invariant under simultaneous conjugation of the inputs and of the $\mu_m$ output. Since $j^c=-j$, the local invariants of $j\cup\gamma_{ij}^{e\,\prime}$ at the two study places are opposite. Their sum is zero. For the other entries the original symmetric choices give
$
 \gamma_{ij}^{b\,\prime}+\gamma_{ji}^{b\,\prime}
       =\tau_{ij}'+d\,b(u_i,u_j),\qquad
 \tau_{ij}'(g)=b(\alpha_i'(g),\alpha_j'(g))=0.
$
The last equality uses the connected isotropic line. The diagonal is obtained by dividing this equality by two, and the $21$-class is the negative of the $12$-class modulo a coboundary. Thus the $b$-component has zero invariant separately at each place for every entry, by (5). We have therefore proved
$$
  \sum_{v\mid p}\operatorname{inv}_v(j\cup\gamma_{ij}')=0.            \tag{9}
$$

It remains to identify the other term of (6) with the derivative of the true row, since $j$ need not be locally zero. At the étale study place the projection of $\alpha_i'$ to $T/m$ is literally zero. In the first-order deformation $A_2=(\mathbf Z/m)[X]/(X^2)$ the local source after the deformed coboundary change is consequently $X f_i'$, with $f_i'$ a closed cocycle. The vanishing of local $H^2$ lifts a closed base cocycle to this first-order module; multiplying by $X$ is independent of that lift. The true local map (3) is $A_2$-linear, so
$$
                         \rho_{A_2}(Xf_i')=X\rho_0(f_i').            \tag{10}
$$
There is no extra derivative of $\rho$ applied to a nonzero ground class. The bottom coefficient $\rho_0$ is the original $p\exp^*$ by the trace-one normalization above. Tate duality pairs it with the dual usual connected point, exactly as the corresponding ground relation row in the common core. At the other study place the chosen dual point projects to zero on its étale line, and its canonical condition on the source is usual; there is no quotient contribution. This accounts for the actual first term in (6) at both places.

## The unchanged marked comparison

The core-prime contributions still have $j=0$ because the core primes were chosen to split in $F$. The fixed bad-place unit calculation, the unramified good places, and the two generic Gaussian places over $q$ are precisely those of R57.87. Equations (8)--(10) prove that the additional study-place terms contribute zero to their sum. Hence the actual upper-left derivative matrix is the same skew pairing matrix as there. In the common literal orientation its off-diagonal entry is
$$
                          \pm\, j_q([N_q]\bar y)/N_q,
$$
and its determinant is the square of this quantity. In particular no local degree or additional ordinary local unit occurs.

Use now the same two complementary ground minors and the common BF and old Euler normalizations of R57.88 and R57.107. Those comparisons are unaffected by the augmentation-one resolvent and use the same ground study operator. The second minor calibrates the common cofactor at an original pair of inert rational primes, whose study-place comparison was already proved without a splitting condition in R57.83. Thus the same marked element $c_p$ occurs in the first minor for the present arbitrary $q$.

Finally R57.107 supplies the exact full-residue identity
$[N_q]\bar y=Y_q^{L^2}$, with its fixed torus orientation, and the two exact original Miller relations. R57.105 supplies the absolute factor twelve in the complete one-angle square. Substitution is exactly the calculation of R57.107 and proves (1). Equivalently, the old completely-split study subfamily, on which the marked formula is already established and the toric coordinate can be a unit at every depth, fixes the same ground cofactor uniquely; the argument above computes that same cofactor on all the remaining generic auxiliary primes. This uniqueness uses a unit detector, never division by a possibly zero primary cofactor.

The extra ordinary splitting condition has therefore been removed from the complete original comparison, with the full usual primary and the original four-colour product retained. The unresolved requirement is still nonvanishing of $\gamma_p^{\mathrm{mark}}$ for infinitely many different study primes, or another proof meeting the original completion criterion.

## Registered inputs

The local integral comparison, ordinary nonanomaly, and control at all inert auxiliary pairs are R57.83, commit edf073560050bc7de14eefe0a937a2a71448129b. The actual global Poincaré point, cochains, and generic core are R57.87, commit a7cd3f45ea58a92b01346b2895da1f374313849b, immutable proof blob 3568fdfdc2467b8377c55e598383765ba11a650c. The common complementary minors are R57.88, proof blob c7232c327d375fa166262fd038209ca61b291b8e. The absolute calibration is R57.105, commit 8a424b8064313052f24452513c881380daab7a76. The marked semiabelian comparison and two-inert-prime normalization are R57.107, commit 3ee0620dfbd93763ce7998bbfc987e3091f4f448. Only their registered usual Kummer conditions and finite core coefficient changes are used.
