# A fixed correspondence from the original angular product to four regular three-division marks

Let $E=E_{219}$, $K=\mathbf Q(i)$, $F=K(E[3])$, and use $C,J,W=(1,0),R_*=(13/5,396/125),D=jR_*$, $v=(1,1+i)^t$, the four $l_h\in L$, $\lambda,S,R_h,H$ of R57.96–106 and the complete three-division sphere calculation in R57.112. Put $H_\lambda=\prod_{\ell\in L}H(\cdot+\ell)^{\lambda(\ell)}$. Take original $q=13\bmod24,\ (73/q)=-1$ on the avoidance ray of R57.106 with $\pi=-1\bmod3$. These torsion points then reduce rationally. Put
$$
 Z_U=\psi(vU),\quad Y=\psi(P,Q)=2D,\quad
 u_{[U]}={H_\lambda(Y+SZ_U)H_\lambda(Y-SZ_U)\over
             H_\lambda(Y+Z_U)H_\lambda(Y-Z_U)}\qquad(0\ne U\in E[3]).
$$
The index $[U]$ means the unordered pair $\{U,-U\}$. The equality $Y=2D$ uses $(\phi_1W,\phi_2W)=(T_0,T_+)\in\ker\psi$. Write $n=(2a-a_q(E_*))/2$, $\pi=a+bi$, and $V=R_\lambda(\operatorname{ann}v)$ for the original degree-zero $R_\lambda=\prod_hR_h^{\lambda(l_h)}$. The following equality retains the complete original $\mathcal B_q$, including its inseparable row. All auxiliary curves have equations independent of $q$.

## A fixed correspondence

Fix $U$, and put $b_U=x(U)$, $g=x(T)-b_U$ on $E_T$. Take the normalization $X_{b_U}$ of the closure of the generic fibre product
$$
 {r(R)-13/5\over r(R)-1}=g^3,\qquad
 x(T')=g^2+g^{-2}+1,\qquad  R\in C,\quad T,T'\in E .
$$
Use every component of the normalization. Over the generic point of $E_T$, $r$ is uniquely determined and the two equations leave the hyperelliptic and elliptic square roots, respectively. These separable quadratic algebras have tensor product of total degree four whether or not the cover is geometrically connected. The following local descriptions apply outside a fixed finite set of primes.

Above each of $T=U,-U$, $g$ is a uniformizer. There are four geometric branches, with $R=R_*$ or its hyperelliptic conjugate and with two choices of local branch at $T'=O$. Indeed $x(T')$ has a double pole, and the elliptic parameter at $T'=O$ has order one. Above $T=O$ there are also four branches. Here $g$ has order $-2$, $r-1$ has order six, and the parameter of the hyperelliptic curve at $W$ has order three. The elliptic parameter at $T'=O$ has order two because its abscissa has pole order four. All these branches are unramified over the base; their leading square roots can be chosen over an algebraic closure. Thus there are exactly eight simple zeros and four double poles of $g$, counting geometric points.

Write $v^\perp=(-\overline{1+i},1)^t$. On $X_{b_U}$ put
$$
  Y_R=2jR,\qquad X=\psi(vT+v^\perp T'),\qquad
  F_{q,b_U}={\prod_\beta H_\lambda(Y_R+\beta X)^{\lambda(l_{h(\beta)})}
                   \over H_\lambda(Y_R+X)^{2a}} .
$$
Every $\beta$ in this product is an original norm-$q$ row. Its action on $X$ is equivalently evaluated on the square before $\psi$. At the eight zeros of $g$, all evaluations are regular units. The regularity follows from the finite certificates below, applied first to one $U$, hence for its four conjugate unordered pairs. Here the signed sphere has support at every mark to be evaluated, including marks with zero net weight: the $\mathrm{SU}_2(\mathbf F_3)$ orbit modulo sign consists of four null lines, and all eight arguments for that orbit can also be checked directly by the same finite formula. Exclude the finitely many reductions of their divisors. At these eight branches $X=\pm Z_U$, $Y_R=\pm Y$, independently of the local sign at $T'$. Consequently evenness of $H_\lambda$ and the complete three-division matrix give
$$
                \prod_{g=0} F_{q,b_U}=u_{[U]}^{4n}.
$$

At each pole use a local parameter above $O$. For any row regular on $v$, $\beta vT$ has order one, with annihilator $x_\beta$. For the exceptional row $\beta_*v=\pi w,\ \beta_*v^\perp=\bar\pi w^\perp$ by R57.106. Multiplication by $\pi$ is minus $q$-power Frobenius, while $\bar\pi$ has nonzero differential. The three terms $\beta_*vT,\beta_*v^\perp T',Y_R$ therefore have orders $q,2,\ge3$, respectively. Their sum has tangent $w^\perp$ in its first nonzero homogeneous term. Its annihilator is exactly $x_{\beta_*}$, independently of the branch and its leading coefficient. This accounts for all $q+1$ physical rows directly. The denominator has tangent $v$.

The degree-zero leading term of $H_\lambda$ on any allowed tangent $t$ is a common constant times $R_\lambda(\operatorname{ann}t)^2$ by the four translations in R57.97. This remains true at higher contact order since the initial homogeneous numerator and denominator have equal degree and are both nonzero in the given direction. R57.106 ensures that all the rational old angles in use are allowed. The common constant cancels since $\sum_\beta\lambda(l_h)=2a$. For $B_h=\prod_\beta R_{h+h(\beta)}(x_\beta)$, R57.102 gives $B_0=\mathcal B_q,\ B_i=B_j=B_k=B_1,\ B_0 B_1^3=1$. Each of the four poles thus has the same regular unit value
$$
             L_q=(B_0/B_1)^2 V^{-4a},\qquad
             L_q^3=\mathcal B_q^8 V^{-12a}.
$$
These evaluations show that $F_{q,b_U}$ is a nonzero rational function on each component. Weil reciprocity on the complete normalization gives, in the residue field,
$$
  \boxed{\quad g(\operatorname{div} F_{q,b_U})^3
      =u_{[U]}^{12n}\,\mathcal B_q^{-64}\,V^{96a}.\quad}              \tag{1}
$$
Before cubing the left-hand evaluation is $F_{q,b_U}(\operatorname{div}g)=u_{[U]}^{4n}L_q^{-8}$. There are no overlapping evaluations. The divisor evaluation includes all closed points with their field norms.

## A split valuation matrix for the four fixed numbers

The Gaussian extension $F/K$ is cyclic of order eight, with image $\mathbf F_9^\times$ on $E[3]$. For $E_1$ this follows locally at the inert prime 3 from good formal CM reduction: the three-division representation is the nontrivial level-one Lubin–Tate character over the unramified quadratic field, surjective on its residue units. Equivalently its eight nonzero formal three-division points have inertia orbit of size eight, from the irreducible tame uniformizer equation of degree $3^2-1$. Twisting by $219$ multiplies by a quadratic character, so any inertia element with image a generator still has generator image. All endomorphisms are defined over $K$. Write $F^+=K(x(E[3]))$ for the quotient by the scalar $-1$; its degree is four. All $u_{[U]}$ belong to $F^+$. The four are conjugate under the simply transitive action on the four nonzero pairs.

At $r=2473\equiv1\bmod4$ fix the Gaussian place given by $i=567\bmod r$. All eight nonzero three-division points are rational in this reduction. Their coordinates, with both ordinates for each abscissa, are
$$
 \begin{array}{c|rrrr}
 x&192&678&1795&2281\\ \hline
 y&1941,\ 532&2443,\ 30&2172,\ 301&2411,\ 62 .
 \end{array}
$$
The field $F$ splits completely over this Gaussian place by good reduction. Fix any lift of its residue embedding. Use the original 48 quadratic resultants in the three-division sphere calculation, including all four shifts and all eight points for each of the two slopes. There is exactly one vanishing individual resultant in this table:
$$
    \text{slope }1+i,\quad T=(1795,2172),\quad
    \ell=T_+,\quad M=(13,-7,1),\quad c(M)=i .
$$
Its exponent in the unsquared resultant product before taking the fourth power is $+1$. All ordinate, addition and slope denominators are units. For reproducibility the modular test is as follows. For every nonzero $T$ in the table compute
$(x,y)=P+T,\ (x',y')=Q+(\pm1+i)T+\ell$. Put
$$
 z=y/(x-d),\quad w=y'/(x'+d),\quad
 Z'=(x^2-2dx-d^2)/(x-d),\quad W'=(x'^2+2dx'-d^2)/(x'+d),
\quad m=(z^2+w^2)/2,\quad n'=(Z'W'-z^2w^2-d^2)/(6d).
$$
For $M=(A,B,C)$ put $(a_M,b_M,c_M)=(-B+Ci,-2Ai,-B-Ci)$ and $(g_0,h_0,k_0)=(m+n',2zw,m-n')$. Test $(a_M k_0-c_M g_0)^2-(a_M h_0-b_M g_0)(b_M k_0-c_M h_0)$. This recipe uses ordinary integer arithmetic modulo $2473$.

The exceptional value has valuation exactly one. Modulo $r^2$ its inputs are
$$
 i=5522776,\quad x(T)=4327072,\quad y(T)=1300497,\quad
 (x,y)=(3759252,3186624),\quad (x',y')=(2348450,3351012),
 \quad(m,n')=(4440407,4570997).
$$
These are the simple Hensel lifts from $i^2=-1,\ 3x^4-6d^2x^2-d^4=0,\ y^2=x^3-d^2x$. The same resultant is $6026701=2473\cdot2437\bmod r^2$. Since $S(vU)$ has first coordinate $-i(1+i)U$ and slope $-1+i$ on three-division, the eight entries of the second slope are exactly the numerator factors, with a permutation of $T$. The single zero lies in the denominator, and raising to the fourth power gives
$$
     (v_{\mathfrak r_i}u_{[U_j]})_{i,j}=-4 I_4                      \tag{2}
$$
after a simultaneous indexing of the four places of $F^+$ above the chosen Gaussian place and the four pairs. The opposite point enters the *same* $u_{[U]}$ once and has no additional vanishing factor. Conjugation produces the other rows of the matrix. For the original Gaussian constant $V=U_0^4$, the numerator norm and the denominator of the R57.106 fraction $U_0$ reduce respectively to $449,2336\bmod2473$; hence $V,\overline V$ are units throughout this matrix. In particular the product $u^{\rm inv}=\prod_{[U]}u_{[U]}$ is in $K^\times$ and has valuation $-4$ at the selected Gaussian place.

For clarity, the finite regularity test at 2293 used in (1) can be made before cancelling any unweighted three-division orbit. Use $i=600$ and abscissas $142,303,1990,2151$ with ordinates as in R57.112. With the same formula on each actual torsion point and shifts $\ell$, each of the original resultants is nonzero for each of the four slopes. The eight resultant products before fourth powers for the two further slopes $1-i,-1-i$, in the order $T=(142,1569),(142,724),(303,1483),(303,810),(1990,2177),(1990,116),(2151,1270),(2151,1023)$, are respectively
$$
 (2104,927,348,551,85,1816,1528,807),\qquad
 (1454,1646,1872,1043,1815,1912,1834,1001).
$$
Thus each of the four $b_U$ gives (1) after the same finite set of exclusions.

## Independent readings on the original ray

Fix a sufficiently large split study prime $p$, and $m=p^e$. The four numbers in (2) generate a free rank-four Kummer submodule modulo $m$, independently of $V,\bar V$. In fact at the four displayed places, a product of powers of the $u_{[U]}$ times powers of $V,\bar V$ can be an $m$-th power only if every exponent of $u_{[U]}$ is divisible by $m$. This argument survives adjoining roots of unity and CM division data as follows; at full depth one must account for their $p$-parts.

Start with the fixed field $F$ and adjoin $\mu_m$ and the full Gaussian division field for the CM curve modulo $m$, together with the fixed old ray fields. At $2473$ the two varying fields are unramified for $p\ne2473$ by good reduction, and the fixed old fields have bounded ramification indices. Thus at every place above each displayed place their valuations are multiplied by integers prime to $p$ for all sufficiently large $p$. The Kummer submodule generated by the four numbers is still $(\mathbf Z/m)^4$, disjoint from the submodule generated by $V,\bar V$. In particular the four Kummer translations can be set arbitrarily over this base. The conjugate data used to take normal closures can be included when needed. Equivalently one may work over $F$ at a chosen prime ideal and apply Chebotarev there; positive-density degree-one primes there give positive-density rational primes with some compatible embedding. No independence between opposite complex embeddings is required.

At the Gaussian study places take $\pi=(i,-i)\bmod m$, where $i^2=-1$ in $\mathbf Z/m$; take $\pi=-1\bmod3$ with the fixed allowable older congruences. The Chinese remainder theorem in $K$ realizes these same choices on the Gaussian old ray, as in R57.112. The Gaussian trace $2a$ vanishes modulo $m$, the rational norm is $1\bmod m$, and the original $\pi\ne\pm1\bmod p$ and nonanomalous auxiliary conditions are preserved. Over the fixed field impose a Frobenius lifting these data. It fixes $\mu_m$ and the four numbers, so the Kummer translations just constructed realize any four prescribed angular readings, using the same choice of primitive root throughout. The non-CM $E_*$ factor can be imposed afterwards: the Kummer extensions and their normal closures over the fixed old data are solvable, whereas the full special-linear subgroup on $E_*[m]$ is perfect for large $p$, by the open-image and group arguments of the two-graph calculation. With determinant already fixed to one, every desired trace is realized by a determinant-one matrix, for example a companion matrix. Chebotarev now gives positive density for every such prescription at fixed $p,e$.

Write $j:\mathbf F_q^\times\to\mathbf Z/m$ for a compatible angular coordinate. On this ray (1) gives
$$
 3\,j\bigl(g(\operatorname{div}F_{q,b_U})\bigr)
        =-6a_q(E_*)\,j(u_{[U]})-64j(\mathcal B_q).                   \tag{3}
$$
Thus if the non-CM trace is zero modulo $m$, each of the four actual moving intersection norms reads $-64j(\mathcal B_q)/3$. If it is a unit, subtracting any one row from the other three gives three independently prescribable readings of ratios of actual moving intersection norms, with the same original $\mathcal B_q$ throughout. The Galois-invariant product retains the separately non-torsion fixed norm in (2). Formula (3) alone leaves the common scalar $j(\mathcal B_q)$ open.

## The single rational curve for the invariant reading

The invariant can be read on one fixed correspondence defined over $\mathbf Q$, using the genuine division polynomial
$$
 h(T)=\psi_3(T)/3=x(T)^4-2d^2 x(T)^2-d^4/3,\qquad
         \operatorname{div}(h)=[3]^*[O]-9[O].
$$
Use the same two equations over $E_T$, replacing $g$ everywhere by $h$, and denote the resulting complete normalization by $X_3$. Its defining equations are rational, including the constant $1$ at the second elliptic coordinate. The maps $\psi,v,v^\perp$ and the original angular functions use their specified Gaussian model. Their evaluations are all over the original split residue field. Write $F_{q,3}$ for the same genuine product on $X_3$.

At all eight nonzero three-division points, $h$ is a uniformizer. There are four geometric branches over each, with the same specialization $X=\psi(vT)$ and $Y_R=\pm Y$. For each unordered pair $\{U,-U\}$ the combined contribution is $u_{[U]}^{4n}$. At the pole $O$, $h$ has order $-8$, $r-1$ has order 24, the parameter of $W$ has order 12, and the parameter of $T'=O$ has order eight. There are exactly four unramified branches. As $q>12$, the exceptional row has first nonzero direction $\beta_*v^\perp$ at order eight, before the $Y_R$ and inseparable terms of orders at least 12 and $q$. Consequently each pole has value precisely $L_q$ as above. This proves directly on $X_3$ that
$$
 \boxed{\quad h(\operatorname{div}F_{q,3})^3=
       (u^{\rm inv})^{12n}\,\mathcal B_q^{-256}\,V^{384a} .\quad}       \tag{4}
$$
The weighted pole product before cubing is $L_q^{-32}$. The invariant factor $u^{\rm inv}$ in (4) is over $K$, and (2) gives its exact valuation $-4$ at the stated Gaussian prime. In particular it survives the invariant projection.

There is an integral first cancellation on the genuine moving divisor. Let $D_q$ be its pushforward under $X_3\to E_T$, equivalently $\operatorname{div}\operatorname{Nm}_{X_3/E}F_{q,3}$. It has degree zero and no point of $E[3]$ in its support, because $F_{q,3}$ is a unit at all the branches just examined. The normalized $[3]$-norm $\operatorname{Nm}_{[3]} h$ is constant as a rational function: its divisor is $[3]_*([3]^*[O]-9[O])=0$. It follows by the genuine projection formula that $h([3]^*\Delta)=1$ for every degree-zero divisor $\Delta$ supported away from $O$. Write $t_S$ for translation by $S$ on $E$. Then
$$
 D_q^{\,0}=9D_q-[3]^*[3]_*D_q=
                \sum_{S\in E[3]}(D_q-t_S^*D_q),\qquad
 h(D_q^{\,0})=h(D_q)^9,\qquad [3]_*D_q^{\,0}=0 .                    \tag{5}
$$
Here $[3]_*D_q$ avoids $O$, so every equality is an ordinary disjoint-support evaluation. No division by nine or choice of lift has been used. Thus the entire remaining intersection can be taken in the explicit kernel of the three-isogeny pushforward at every sufficiently large study prime. Its augmentation-free part may still have nonzero evaluation in (5).

There is also a direct elliptic norm and degree bound for this same divisor. Write $N_q(T)=\operatorname{Nm}_{X_3/E}F_{q,3}$. The formula on the four sheets uses independently $(R,T')\mapsto(\iota R,T')$ and $(R,T')\mapsto(R,-T')$. Under $T\mapsto -T$, simultaneously replace $R,T'$ by $\iota R,-T'$. The maps $Y_R,X$ both change sign, so $N_q$ is even and is an actual rational function of the abscissa. The four evaluations above each base point, *before* taking the norm over $E[3]$, give
$$
                N_q(U)=u_{[U]}^{2n}\quad(0\ne U\in E[3]),\qquad
                N_q(O)=L_q^4 .                                         \tag{6}
$$
In particular if $\mathcal U$ denotes the fixed residue class in $K[x]/(h)$ whose value at $x(U)$ is $u_{[U]}$, the unscaled numerator/denominator for $N_q(x)$ has exact residue $\mathcal U^{2n}\bmod h$. This residue exists over $K$ by the Galois equivariance and can be computed at degree less than four by interpolation. All evaluations are units and permit negative exponents.

One can remove square-root extensions from the actual moving intersection over $E$. For each original row $\beta$ and old effective translate $\Theta_R+l_s$ involved in its divisor, take the four-sheet norm of its pullback by $\kappa_\beta=Y_R+\beta X$, keeping multiplicities. The effective divisor on $X_3$ has degree $384+408q$, independently of the translate. Indeed the projection to the $T$-factor has degree four. The maps $X_3\to C$ and $X_3\to E_{T'}$ have degrees $48$ and $64$: compute the degree of $h^3$ and $h^2+h^{-2}+1$ on $E$, multiply by four, and divide by the degree two of $r$ or $x(T')$. The lift of $\kappa_\beta$ to the square has terms $(\phi_1R,\phi_2R),\ \beta vT,\ \beta v^\perp T'$. The two independent sheet involutions cancel all mixed terms in the degree for the product polarization; this remains true summing over all components if the normalization splits. The first two individual projection degrees for $(\phi_1R,\phi_2R)$ are $96,96$. For each of $\beta v,\beta v^\perp$ the sum of the Gaussian entry norms is $3q$. Finally $\psi^*\Theta$ has twice the product polarization. The total is $2(192+3q(4+64))$, with inseparable degrees included. Properness follows already at the points above $O$. A nonzero $l_s$ cannot put $O$ on $\Theta_R+l_s$: the unique effective representative of the corresponding noncanonical degree-two class associated to nonzero two-torsion is a pair of Weierstrass points, while the old $R$ is not Weierstrass. For $l_s=0$ the forbidden tangent is the old quadratic root and differs from the rational initial direction in every numerator and the denominator. Thus no component maps into the effective translate.

The field norm can be computed by multiplying the R57.99 expressions on the four sheets with the displayed $r=(h^3-13/5)/(h^3-1)$ and $x(T')=h^2+h^{-2}+1$, using exact elliptic addition on both legs. At collisions one takes the complete rational product before specializing. In particular the degree of the resulting rational function on the $x$-line is $O(q^2)$, with a constant depending only on the fixed 48 marked rows. The reduction (5) can equally be tested against the eight fixed flex lines. For $S\ne O$ in $E[3]$, let $f_{3,S}$ be the affine tangent-line function $y-y(S)-m_S(x-x(S))$. It has divisor $3[S]-3[O]$. Reciprocity with $D_q=\operatorname{div}N_q$ and the units in (6) gives
$$
        f_{3,S}(D_q)=
         \frac{u_{[S]}^{6n}}{L_q^{12}}
         =u_{[S]}^{6n}\,\mathcal B_q^{-32} V^{48a}.                  \tag{7}
$$
Here each test is a single fixed tangent line and the divisor tested is the full pushed-forward original divisor. Multiplying these tests recovers (4) after the indicated integer powers. The common factor in the four distinct readings still involves the original angular product.


## Independent exact checks and scope

The finite certificate was independently recomputed from the original forty-eight marks, with all eight three-division points, all four two-torsion shifts and both specified slopes at $2473$. Its $3072$ resultants have precisely the one zero listed above. A separate exact-integer calculation modulo $2473^2=6115729$ reproduces the Hensel inputs, the two elliptic sums, $(m,n')=(4440407,4570997)$, and the resultant $6026701=2473\cdot2437$. The four-slope regularity table at $2293$ was independently checked on all $6144$ factors. These finite certificates prove the local valuations and absence of the displayed poles, which are the only numerical inputs to the fixed-field Kummer argument.

Equations (1), (4), (5), and (7) concern the entire original marked product and the true moving divisor. In particular they do not show that the moving intersection evaluation is an $m$-th power. At trace zero, that evaluation reads exactly the same original unknown angular coordinate; away from trace zero, the independently prescribed differences concern ratios of the four evaluations. Neither statement proves the required nonzero coordinate for infinitely many distinct study primes.
