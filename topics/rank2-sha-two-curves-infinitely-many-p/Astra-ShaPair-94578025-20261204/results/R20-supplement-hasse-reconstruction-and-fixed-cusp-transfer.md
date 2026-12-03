# R20 supplement — Exact Hasse reconstruction and the fixed-cusp transfer of both original digits

**Status: proved intermediate result; no infinite-prime nonvanishing is inferred.**

The first-order first-node unit and the radial Fuss–Catalan formula are already registered in [Astra-TwoSha R27, radial Laurent moment and no-carry subsections](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md). They are reused here. The refinements below retain the original two numerator maps and prove the next Witt digit, reconstruct their two Cartier readings from the actual Hasse polynomial, and transfer the same marked readings to one fixed cusp.

Work in the unscaled conductor-800 chart of [the two-row calculation](R20-both-original-digits-in-one-explicit-genus-three-cartier-matrix.md), with $M=p+1$, $p$ good inert, $p$ sufficiently large, and $Z$ its integral angular parameter of tangent one. Both original maps are based at the given mark. Put $J_d=\log_A(P_d)$ for the actual maps after clearing fixed denominators as there. Equivalently divide each displacement below by the same fixed scalar as the map, a unit at all primes considered. All comparison identities are at the same mark over the Witt vectors $W=W(k)$ of a perfect residue field containing its coefficients.

Use the actual horizontal periods $B,T$, $X=T/B$, the companion matrix $P=\left(\begin{smallmatrix} B&T\\ B'&T'\end{smallmatrix}\right)$, and the normalized relative elliptic Frobenius matrix of [R64, (1)–(3)](../../Astra-TwoSha-421b40c0-20261203/results/R64-supplement-global-divided-frobenius-companion-and-central-wronskian.md). Write $u_F,w_F$ for its signed central units, $\lambda=u_F/w_F$, and
$$
 A=\begin{pmatrix}0&pw_F\\u_F&0\end{pmatrix},\qquad
 \mathcal M=P(t)A(P^\sigma(t^p))^{-1}A^{-1},\qquad y=\mathcal M_{12}/\mathcal M_{11}.
$$
Here $y$ is the integral uniformizer $y=t+O(t^2)$, with reduction $h/B_{\rm Fr}$, the normalized Hasse section divided by the actual divided Hodge column. A superscript $\sigma$ acts on coefficients; $\phi$ combines this with $t\mapsto t^p$. Set
$$
 g=t/y,\qquad \delta_\phi(g)=(g^p-\phi(g))/p,\qquad
 d_p=[X^{M+1}]t(X),\qquad e_p=d_p-\lambda/p.
$$
The series $g$ is integral, $g(0)=1$; $\delta_\phi(g)$ is integral, and $e_p\in W$. Then in the marked special-fiber parameter $y$ one has
$$
 \overline{Z/y}=1+y^M(\bar e_p-\bar\lambda\,\overline{\delta_\phi(g)})
                       \pmod{y^{2p-1}}.                                    \tag{1}
$$

For each $d$ put $\mathscr L_d=p^{-1}\log_A([p]P_d+P_d^{\phi^2})$, with the simultaneous reference marking. By [R67, divided norm (1)–(3)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fixed-normal-function-and-divided-elliptic-norm.md) this is an actual integral function on the completed smooth affine marked curve. Its Taylor series agrees with $J_d$ through degree $p^2-1$. In particular $d\overline{\mathscr L_d}=\overline{P_d^*\omega_A}$. Define, for $F=\overline{\mathscr L_d}$ or $\overline{\mathscr L_d}^{\,2}/2$, the following scalar at the mark:
$$
 \begin{split}
 D_p(F)={}&(2M)^{-1}\left([y^1]\frac{\operatorname{Car}(dF/y^2)}{dy}\right)^p\\
 &-\left([y^0]\frac{\operatorname{Car}\big((\bar e_p-\bar\lambda\,\overline{\delta_\phi(g)})\,dF/y\big)}{dy}\right)^p.
 \end{split}                                                               \tag{2}
$$
Then in exactly the coordinates of that two-row matrix,
$$
 \mathcal M_{1,d}=D_p(\overline{\mathscr L_d}),\qquad
 \mathcal M_{2,d}=20^{M/4}{(p-1)/2\choose M/4}D_p(\overline{\mathscr L_d}^{\,2}/2).  \tag{3}
$$
All coefficients of forms in (2) mean coefficients of their multiplier of $dy$. The local inputs to Cartier are regular at the mark. The scalar $\bar e_p$ contributes zero to the first row for these actual numerator maps: its contribution is $-\bar e_p M[y^M]F$, and the preceding R67 norm (3),(7) and original rank-two divisibility give $[y^M]J_d=j_{d,M}\in pW$. Keep this term in (2) for the square.

**Comparison of the coordinates.** Direct matrix multiplication, with $P^\sigma,P^{\prime\sigma}$ evaluated at $t^p$, gives the characteristic-zero identity
$$
 y=\frac{X T^{\prime\sigma}(t^p)-p\lambda^{-1}B^{\prime\sigma}(t^p)}
            {B^\sigma(t^p)-\lambda X T^\sigma(t^p)/p}.                  \tag{4}
$$
Since $T=t+O(t^3)$ is odd and $B=1+O(t^2)$ even, (4) implies $y=X+O(t^p)$. For the integral comparison also need $R=t/X=B/(T/t)$ integral through degree $p-1$. Indeed [R63](../../Astra-TwoSha-421b40c0-20261203/results/R63-original-gauss-manin-foliation-and-relative-hasse-curvature.md) identifies the normalized Hasse polynomial $h$ with $T$ through degree $p-2$; its degree is $\le(p-1)/6$. In particular $T_{p-2}\in pW$. In the recurrence
$$
 (n+2)(n+1)T_{n+2}=c(n+1/6)(n+5/6)T_n
$$
the single factor $p$ when $n=p-2$ is thereby paid, giving $T_p\in W$. The terms of $B$ through degree $p-1$ are integral by the same recurrence with unit denominators. This proves the needed integrality of $R$.

The angular average is $Z/X=1+d_pX^M+O(X^{2M})$. In (4) the factor $T^{\prime\sigma}(t^p)$ and $B^\sigma(t^p)$ are $1+O(t^{2p})$, and $T^\sigma(t^p)=t^p+O(t^{3p})$. The remaining inverse factor $1/(1-p\lambda^{-1} B^{\prime\sigma}(t^p)/X)$ differs from one, up to degree $2p-2$, by terms in $pW[[t]]$: use $t^p/X=t^{p-1}R$ and the previous paragraph, including degree $p-1$ of $R$. Multiplication by the positive terms of orders $M$ and higher can affect only degrees $\ge2p$, regardless of denominators. Thus the coordinate difference, through degree $2p-2$, is
$$
 Z/y\equiv1+d_pX^M-\lambda X t^p/p
       =1+X^M\{e_p-\lambda(R^p-1)/p\}\pmod p.                          \tag{5}
$$
Here the congruence initially means that the *difference* of these two rational jets is in $pW[[t]]$. At degree $M$, since $R(0)=1$ and $X^M$ has leading coefficient one, it proves $e_p\in W$. Through degree $p-3$, $R$ is an integral unit of constant one and $(R^p-1)/p\equiv\log R\pmod p$ there. This follows from the binomial expansion through degree $p-3$, where $p^{-1}{p\choose j}\equiv(-1)^{j-1}/j$. The terms of $X^M$ used on the right in (5) are integral since $X/t=1/R$ is integral through degree $p-1$. To this precision $X^M=y^M+O(t^{2p})$, and $R=g+O(t^{p-1})$ in characteristic zero. Since $\phi(g)=1+O(t^p)$, $\delta_\phi(g)\equiv\log g\bmod(p,t^{p-2})$ by the same finite binomial computation. This proves (1), including the two-Witt correction. Substitution $t=t(y)$ preserves integral congruences.

**Passage to the same coefficients.** Characteristic-zero residue change gives
$$
 [Z^{2M}]J=\frac1{2M}\operatorname{Res}_{y=0} Z^{-2M}\,dJ
$$
for $J=J_d$ or $J_d^2/2$. As these vanish to order at least four and $2M$ is a unit, only the jet of $Z/y$ through order $2M-4=2p-2$ contributes. The actual displacement can replace $J_d$ (and its square can replace the square), as $2M<p^2$ and the changes of parameter here are integral in $t$. Substituting (1), the square of $y^M(\bar e_p-\bar\lambda\,\overline{\delta_\phi(g)})$ has order $2M$, beyond the required jet. This gives
$$
 [Z^{2M}]J\equiv [y^{2M}]F
 -[y^{M-1}](\bar e_p-\bar\lambda\,\overline{\delta_\phi(g)})\,dF/dy.
$$
The Cartier rule $[y^j](\operatorname{Car}(a(y)dy)/dy)^{{\rm coeff},p}=[y^{pj+p-1}]a(y)$ here means the $p$th power **of the selected coefficient**. Taking $a=(dF/dy)/y^2$, $j=1$ gives the derivative coefficient in degree $2p+1$ for $[y^{2M}]F$; taking $a=(\bar e_p-\bar\lambda\overline{\delta_\phi(g)})(dF/dy)/y$, $j=0$, gives the correction in degree $p$. This proves (2) and (3).

The reduction of $g$ is $tB_{\rm Fr}/h$ on the base; using $\overline{\delta_\phi(g)}$ also requires its actual integral lift through two Witt digits. One can localize the smooth affine near the mark at the unit $\mathcal M_{12}/t$ in the completed ring, then take the reduction of its quotient after division by $p$. Formula (2) evaluates on the marked fine curve, with the actual divided relative Frobenius and actual point displacements both retained. It does not prove that their moving Cartier inputs are reductions of fixed algebraic de Rham classes, or that this marked determinant is nonzero at infinitely many inert primes.

## Reconstruction from the actual special-fiber Frobenius matrix and the two reduced maps

All quantities needed in (2), including $\bar e_p$ and the square input, can in fact be recovered on the special fiber. The prime-dependent global rational functions involved here are given explicitly. Keep the same fixed center and write
$$
 Y=h/B_{\rm Fr},\quad G=t/Y,\quad
 W_p(X)=\frac{(1+X)^p-1-X^p}{p}\in\mathbf Z[X],\quad
 E_p=\tfrac12\left(\frac{\operatorname{Car}(G^2dt/t^2)}{dt}(O)\right)^p.
$$
The local terms $G=1+O(t^2)$, $Y=t+O(t^3)$ follow from parity in (4): $B,T'$ are even, $T,B'$ odd, and $p$ is odd, so $y$ is odd. In particular the displayed Cartier output is regular at $O$: its input has double pole with vanishing residue. Then $\bar e_p=E_p$. In the Cartier value of (2) one may replace $\overline{\delta_\phi(g)}$ by $\overline{W_p}(G-1)$, globally rational on the marked base. The latter is the negative of the second coordinate of the sum of the length-two Teichmüller vectors $[1]+[G-1]$, in the usual $p$-typical convention.

For the scalar claim, in characteristic zero express the original algebraic coordinate $t$ as a series $t(Z)$ in the angular variable. Since $Z(\zeta X)=\zeta Z(X)$ and $Z$ is the angular projector applied to $t$, the projection of $t(Z)$ to exponents $1\bmod M$ is precisely $Z$. Hence $[Z^{M+1}]t(Z)=0$ exactly. This identity reduces integrally. Formula (1) gives $\bar Z=Y+\bar e_pY^{M+1}+O(Y^{M+2})$, using $\delta_\phi(g)(0)=0$. Comparing the degree $M+1$ term in $t(Z(Y))$ shows
$$
 \bar e_p=[Y^{M+1}]t(Y)=\frac{1}{p+2}[t^{p+1}]G^{p+2}
                    =\frac12[t^{p+1}]G^2=E_p.                            \tag{6}
$$
The second equality is Lagrange inversion in a degree prime to $p$. The third uses $G^p=1+O(t^{2p})$. For the Witt polynomial, $(g^p-\phi(g))/p$ and $W_p(g-1)$ agree through degree $p-1$ in $t$: their difference has order at least $p$ in characteristic zero, and both are integral. Since $dF/Y=O(Y^2)dY$, its multiple by that difference has order $>p-1$ and its Cartier value at the mark vanishes. Any other lift of $G$ in $W_p(g-1)$ gives the same reduction.

Finally on the actual target write $w=-x/y_A$, $V=2w^2x-1$, $V^2=1+20w^4$, $V(O_A)=1$. On its special fiber define the rational function
$$
 U_p(w,V)=V^{-p}\sum_{j=0}^{(p-1)/2}
    \frac{20^j{(p-1)/2\choose j}}{4j+1}\,w^{4j+1}.
$$
Indeed $1\le4j+1\le2p-1$ and $4j+1\ne p$ since $p\equiv3\bmod4$, so all denominators are units. One has
$$
                     dU_p=dw/V=\omega_A.
$$
Its primitive is zero at $O_A$. Through degree $p-1$ in $w$ its germ coincides with the reduction of the actual target logarithm $L_A(w)$: its differential is $\omega_A$ and the positive integration indices below $p$ are units. Composing with the actual $w(P_d)$ of order four shows that $U_p(\bar P_d)$ and $\overline{\mathscr L_d}$ agree through degree $\min(4p-1,p^2-1)$. More explicitly the terms of $L_A$ above $w^{p-1}$ do not enter any characteristic-zero coefficient of the composition below degree $4p$, so the integral truncation has this reduction without any assertion about reducing all of $L_A$ on the unit disk. Their squares also coincide to the required order $2M$. Thus put $U_d=U_p(\bar P_d)$ and $b_p=E_p-\bar\lambda\overline{W_p}(G-1)$. The original two rows (3) are obtained for $V_d=U_d,U_d^2/2$ from
$$
 \frac{1}{2M}\left([Y^1]\frac{\operatorname{Car}(dV_d/Y^2)}{dY}\right)^p
 -
 \left([Y^0]\frac{\operatorname{Car}(b_p dV_d/Y)}{dY}\right)^p.       \tag{7}
$$
Multiply the second row by the unit in (3). Here $\bar\lambda=-H_p'(0)^2$ is determined by the Hasse derivative in R64's last subsection. Thus (7) only uses the two marked reduced maps to $A$, the true projective relative Frobenius through $h,B_{\rm Fr}$, the Witt addition polynomial, and Cartier on the base. It contains no independently chosen lift of any of these data. The dependence on $B_{\rm Fr}$ itself is the dependence on the true *divided* Hodge column.

## Eliminating the divided-column ambiguity by the centered second coefficient

There is a more intrinsic formula in the fixed parameter $t$. Put $D(t)=1-ct^2$ and $q=B_{\rm Fr}/h=1/Y=t^{-1}+O(t)$. Write $V_d'=dV_d/dt$. Using residues in (7), $q^p=t^{-p}(1+O(t^{2p}))$ and $V_d'=O(t^3)$ gives
$$
 \begin{split}
 D_p(V_d)={}&\tfrac12\left([t^{2p-1}]q^2V_d'
               -([t^{p-1}]q^2)([t^{p-1}]qV_d')\right)\\
 &+\bar\lambda[t^{p-1}]\overline{W_p}(tq-1)qV_d'.                         \tag{8}
 \end{split}
$$
Indeed the two required residues involve $q^{2M}dV_d$ and $q^M b_p dV_d$. In their $p$th power factors the terms $O(t^{2p})$ have zero residue by the orders just given. The scalar (6) is $\tfrac12[t^{p-1}]q^2$, and $2M=2$ in $k$.

For any odd $\tilde q\in k(t)$ with $\tilde q=t^{-1}+O(t)$ and
$$
                    \tilde q'=-D^{p-1}/h^2-\bar\lambda t^{p-1}           \tag{9}
$$
one may replace $q$ by $\tilde q$ throughout (8). To verify this, R64 (3) implies that $\tilde q-q=f^p$ in the perfect-base function field $k(t)$. At the mark $f=a t+O(t^2)$, allowing $a=0$. The first coefficient in (8) changes by $2a^p[t^{p-1}]qV_d'$: $f^{2p}V_d'$ has order at least $2p+3$, and all terms of $2qf^p V_d'$ past $2a^p t^pqV_d'$ have order at least $2p+2$. The factor $[t^{p-1}]qV_d'$ stays unchanged, whereas $[t^{p-1}]q^2$ changes by exactly $2a^p$, from $q=t^{-1}+O(t)$. Thus the variation cancels. Finally $t\tilde q-tq$ has order at least $p+1$, and $\tilde q-q$ has order at least $p$. In the last term the variation is above degree $p-1$ since $V_d'=O(t^3)$. This includes the square input, without any zero first-mean assumption for that input.

For clarity, (9) has the following explicit odd rational solution not involving a divided Hodge column. Over a splitting field let $a$ run over the simple roots of $h$ and set $c_a=D(a)^{p-1}/h'(a)^2$. The partial fractions of
$$
       -D^{p-1}/h^2-\bar\lambda t^{p-1}
            =-\sum_{h(a)=0}c_a/(t-a)^2+\sum_{n=0}^{2p-2}r_nt^n
$$
have no simple poles. This follows either from (9) for the actual $q$ or directly from $D h''-2ct h'-(5c/36)h=0$ at a simple root and $D'=-2ct$. The polynomial part has degree at most $2p-2$. Its coefficient $r_{p-1}$ is zero since the displayed rational function is a derivative by R64 (3), and the displayed double-pole terms are themselves derivatives. Its other possible exponents $n$ have $n+1$ a unit. Consequently
$$
             q_0=\sum_{h(a)=0}\frac{c_a}{t-a}+
                       \sum_{n\ne p-1}\frac{r_n t^{n+1}}{n+1}             \tag{10}
$$
satisfies (9). All sums descend to the coefficient field. The rational function in (9) is even, $c_{-a}=c_a$, and the expression (10) is odd; since $c_0=1$, its principal part at zero is precisely $1/t$. Thus (8) with (10) reconstructs both original rows from the two reduced maps, the ordinary Hasse polynomial of the fixed elliptic family, and its normalized derivative at the fixed center. The reconstruction uses the true Frobenius to prove the comparison, but requires no entries of a *divided* Frobenius as independent numerical input. It continues to use the varying Hasse polynomial, rational primitive and marked coefficient, so the rank of a fixed absolute Frobenius block does not yet determine this determinant.

## The actual first-node radial unit through its second digit

The leading residue $\bar x_*=-1/c_a$ in the notation $c_a=-D_a^2$ is already [R27, “A radial Laurent moment”](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md). Here we identify the same first residue using R64, then retain one further Witt digit. Let $t_C$ be any of the original first cyclic nodes, $z_C=Z(t_C)$ and $x_*=z_C^M/p\in W^\times$ the actual original R67 radial node. With $\lambda$ the signed Witt unit of (4),
$$
                  x_*^{-1}\equiv-\lambda-p e_p\pmod{p^2 W},\qquad
                  d_p+1/(p x_*)\in pW.                                   \tag{11}
$$
In particular the unscaled R67 first divided digit is $\overline{K_d/p^2}=\bar\lambda^{-2}D_p(U_d)$; equally $\overline{j_{d,M}/p}=\bar\lambda^{-1}D_p(U_d)$ for the two original numerators, with their original normalization. Use the original torsion numerator equality in R67 (1) for these two conclusions.

Indeed (4) can be inverted, in the field of meromorphic functions on the disk containing the first nodes, as
$$
 X=\frac{y B^\sigma(t^p)+p\lambda^{-1}B^{\prime\sigma}(t^p)}
         {T^{\prime\sigma}(t^p)+y\lambda T^\sigma(t^p)/p}.
$$
The integral series $y$ converges on the open unit disk. The series $B^\sigma,T^\sigma$ and their derivatives converge at $t_C^p$ (and on a disk strictly containing this finite orbit): the same Picard–Fuchs recurrence gives $n!B_n,n!T_n\in W$, and $v_p(t_C^p)=p/M>1/(p-1)$. The right side extends (4) there by its formal identity at zero. At each actual node $X$ has a pole; the numerator has leading term of valuation $1/M$ because $y(t_C)/t_C$ and $B^\sigma(t_C^p)$ reduce to one and the other summand has larger valuation. Its denominator therefore vanishes. In the ramified field containing the node this gives the exact relation
$$
  -\lambda^{-1}
    =x_*\frac{y(t_C)}{z_C}\left(\frac{t_C}{z_C}\right)^p
         \frac{T^\sigma(t_C^p)/t_C^p}{T^{\prime\sigma}(t_C^p)}.          \tag{12}
$$
Write $o(p)$ for a quantity of valuation strictly larger than one. The last fraction is $1+o(p)$, by the indicated Picard–Fuchs estimates: for each nonconstant term its exponent on $t_C^p$ is at least two with at most $v_p((n+1)!)$ denominator at exponent $n$, which costs zero for $n<p-1$ and at most $(n+1)/(p-1)$ thereafter. The coordinate $t/Z$ is even with constant one, since $t(X)$ and the angular average $Z(X)$ are odd. Hence $t_C/z_C=1+O(z_C^2)$ integrally, and its $p$th power is $1+o(p)$: the mixed terms have a factor $p$ and the last one has valuation at least $2p/M>1$. By (1), evaluated in integral power series, $y(t_C)/z_C=1-e_p z_C^M+o(p)$. Indeed positive coefficients divisible by $p$ cost strictly more than one at the node and degrees $>M$ also do; all constant coefficients here agree exactly. Substitution in (12) gives $-\lambda^{-1}=x_*-p e_p x_*^2+o(p)$. Since the three coefficients here are in $W$, the error belongs to $p^2W$. Inverting the two units gives (11).

For the normalized regular logarithmic unit in R67's first divided digit, one recovers one additional full power of $p$:
$$
 U=\left(\frac{Z/X}{1-Z^M/(p x_*)}\right)^M,\qquad
                  l_1/p=M\left(d_p+1/(p x_*)\right)\equiv0\pmod p.       \tag{13}
$$
Here the original identity $\Phi=pX^{-M}$ and the divisor factor $Z^{-M}(Z^M-p x_*)^M$ determine $U$ by $U(0)=1$. The full function $U$ is invariant under the angular action. Its first radial logarithmic coefficient is $l_1=(p/M)[Z^M](ZU'/U)$; the $[Z^M]$ coefficient of $Z/X$ is $d_p$ in this integral angular coordinate as well. Thus (13) follows from (11).

In particular if $B(w)=\sum_{a\ge1}b_aw^a$ obeys $a!b_a\in W$ and $w(P)=O(Z^4)$ is integral, the original regularized secondary satisfies
$$
 \mathcal T_p(B(w(P)))/p^2\equiv
       -\bar\lambda^{-1}[Z^M]B(w(P))+\bar\lambda^{-2}[Z^{2M}]B(w(P))
                                \pmod p.                                  \tag{14}
$$
Here is the full regularization formula used to check this congruence. With the actual centered input $V=\sum_{r\ge1}v_rx^r$, $A=V(x_*)$, and the logarithmic unit coefficients $l_e$ of [the original R67 first-digit formula, (2)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-first-divided-digit-on-the-elliptic-miller-divisor.md), the definition of $\mathcal T_p$ in [R21](R21-the-same-original-kronecker-pivot-under-elliptic-translation.md) gives
$$
 \mathcal T_p(B)=\sum_{r\ge1}v_rx_*^r(MH_r-1/r)
 +\sum_{r,e\ge1}v_rl_ex_*^{r+e}(1/(r+e)-1/e),\qquad H_r=\sum_{h=1}^r1/h.
$$
Indeed the factor $(x^r-x_*^r)/(x-x_*)$ integrates to $x_*^rH_r$, while the regularizing $-V\,dx/x$ contributes $-x_*^r/r$. Integrating the regular unit part $(V-A)\sum l_ex^{e-1}dx$ gives the displayed double sum. The tail bounds in the next paragraph prove convergence and justify termwise integration.

To use this formula, set $v_r=p^r[Z^{Mr}]B(w(P))$. Then
$v_p(v_r)\ge r-v_p(\lfloor Mr/4\rfloor!)\ge r-\lfloor Mr/(4(p-1))\rfloor$. The single-sum terms with $r=1,2$ give $p^2x_*[Z^M]B$ and $p^2 x_*^2[Z^{2M}]B$ modulo $p^3$, since $MH_1-1=p$ and $MH_2-1/2\equiv1$. The potential double-sum term $r=e=1$ has valuation at least three by (13). All other terms contribute zero. Here are uniform tail bounds, say $p\ge19$: for $r=3,4$ the single terms have valuation at least three and denominator prime to $p$. For $r\ge5$ use $v_p(H_r),v_p(1/r)\ge-\lfloor\log_p r\rfloor\ge-r/p$ (the inequality $p^k\ge kp$ suffices); the net lower bound exceeds three since $M/(4(p-1))+1/p<2/5$. In the double sum the valuation is at least $r(1-M/(4(p-1)))+e(1-1/p)-(r+e)/p$. For $r+e\ge4$ this exceeds two when $p\ge19$, hence is at least three by integrality; for $r+e=3$ the indices are all $<p$ and $v_r\in p^rW$, $l_e\in p^eW$. These estimates also give convergence at the first orbit. This proves (14) without requiring a zero mean for $B$. The divided-power hypothesis holds uniformly for all the actual columns and moving-row determinants of R21. In a fixed regular chart of the same universal vectorial extension, its horizontal lift over the algebraic parameter $w$ has integral derivative $\partial_w+W'(w)\partial_W$. Applying this integral derivation $a$ times to the integral column function $G_l$, and evaluating at the identity, gives exactly $a!b_a$. R21 establishes the same integral open for every $l$; all fixed scale factors from R17 are units at the same good places. Each cofactor in a moving-row determinant is a determinant of the original integral raw entries, so multiplying and summing these columns preserves this conclusion uniformly in $a,l,N$. Thus (14) applies to those genuine columns and to the same original cofactors, with one fixed exceptional set of primes. 

On the actual common source $b=1$, the remaining elementary normalizers in the two rows obey a fixed quadratic-character identity. For $s=(p+1)/4$, the $t^1$ coefficient in R63's Hasse expansion is
$$
 H_p'(0)=(s-1)(-1)^{s-2}{2s-1\choose s},\qquad
 C_p=20^s{2s-1\choose s}.
$$
Therefore (11) and $\bar\lambda=-H'_p(0)^2$ give
$$
                    \bar x_* C_p^2=\frac{320}{9}\left(\frac5p\right).
$$
Here $2s=(p+1)/2$ and $s-1\equiv-3/4\bmod p$. This is an identity of normalization units; it imposes no nonvanishing on the values they multiply.

## One fixed-divisor Cartier target on the original fine curve

The same (8) can be realized as a central value in the fixed fine curve's own space of meromorphic differentials, with poles on a fixed divisor. Use (10) and put $a=h/t$, $b=hq_0$. These are polynomials, $a(0)=b(0)=1$, both even, and the degrees satisfy $\deg a=m-1$, $\deg b\le2p-1-m$ with $m=\deg h\le(p-1)/6$. Indeed the proper-fraction part of $q_0$ has denominator $h$, while its polynomial part has degree $\le2p-1-2m$ from (9) ($p-1\le2p-2-2m$ for the primes here). Writing $c_j={p\choose j}/p\bmod p$, form the following polynomials over the base field:
$$
 A_2=b^2a^{p-2},\qquad A_1=ba^{p-1},\qquad
 L=b\sum_{j=1}^{p-1} c_j(b-a)^ja^{p-1-j},\qquad e_0=\tfrac12[t^{p+1}]A_2,
$$
and set
$$
 \Theta_p(t)=\tfrac12 t^{p^2-2p-2} A_2+
                   t^{p^2-p-1}(\bar\lambda L-e_0 A_1).                  \tag{15}
$$
Then, including the second row,
$$
                 D_p(V_d)=\left(\frac{\operatorname{Car}^2(\Theta_p(t)dV_d)}{dt}(O)\right)^{p^2},
             \qquad V_d=U_d,\ U_d^2/2.                                  \tag{16}
$$
Indeed $a^p=1+O(t^{2p})$ and $V_d'=O(t^3)$. Thus after removing the indicated negative powers of $t$, all denominators $a^p$ arising from $q_0^2$, $q_0$, and $W_p(tq_0-1)q_0$ may be discarded for the required coefficients. Explicitly these are $[t^{2p+1}]A_2V_d'$, $[t^p]A_1V_d'$, $[t^p]LV_d'$, and $[t^{p+1}]A_2$. Shifting the first three to degree $p^2-1$ gives (15) and (16) by the coefficient rule on the smooth fine curve étale at the mark.

All bad support in (16) is fixed. The polynomial $\Theta_p$ has degree $<3p^2$ for sufficiently large $p$: the largest bound $p^2-p-1+p(2p-1-m)$ comes from $L$, while $\deg A_2,\deg A_1\le4p+pm$ with $m\le p/6$. Write $D_\infty=(t)_\infty$ on the fixed fine curve. Its pullback $dU_d=P_d^*\omega_A$ is regular everywhere. On the target $U_p$ has possible poles only above $V=0$, of order at most $p$ per simple zero. There are no further poles above $w=\infty$: the numerator has $w$-degree at most $2p-1$ and $V$ has pole order twice that of $w$. Thus the square-input differential $U_d\,dU_d$ has pole divisor bounded by $p( V\circ P_d)_0$ fixed up to that scalar. After applying Cartier twice, (16) belongs, for both rows and sufficiently large $p$, to the reduction of the fixed space of differentials with pole bound
$$
    3D_\infty+\operatorname{Supp}\big((V\circ P_{137})_0+(V\circ P_{219})_0\big).
$$
Here the support divisor has multiplicities one. Indeed for a local differential of order $v$ the twice-Cartier order is at least $\lceil(v+1)/p^2\rceil-1$. Any additional $p$-linear pole order therefore costs at most one extra simple pole above its fixed support. The degree of each fixed divisor and its multiplicities remain bounded at all good reductions. For the first row $3D_\infty$ alone suffices. One may take any fixed Galois closure of the fine cover of the $t$-line; the operation $\omega\mapsto\operatorname{Car}^2(\Theta_p\omega)$ commutes with deck pullbacks and the first-row pole bound is deck invariant. Point evaluation in (16) remains at the original marked Gaussian point, irrespective of this equivariance. Merely bounding the output space does not make that evaluation injective: even for the deck translates of an original fixed differential $\omega_d$, multiplication by $t$ gives a copy of their deck representation with its values at the points above $t=0$ all zero inside $H^0(\Omega(3D_\infty))$.

## Exact residue transfer of the same marked readings to one fixed cusp

Let $S$ be the common fixed smooth projective fine curve, enlarging the fixed coefficient field so that its actual mark $O$, a chosen cusp $Q$, and every point over $t=0$ are rational. Take any cusp $Q$ over a discriminant point $t=\pm1/\sqrt c$, so $t(Q)\ne0,\infty$. Set $N=p^2$ and
$$
  R_p(t)=\Theta_p(t)\bmod t^N\quad(\deg R_p<N),\qquad f_p(t)=t^{-N}R_p(t).
$$
This uses the unique Euclidean remainder in the actual fixed $t$-coordinate. In (16) it preserves the marked evaluation, since its difference from $\Theta_p$ is divisible by $t^N$ and $dV_d$ is regular at $O$. The global output $\operatorname{Car}^2(R_p(t)dV_d)$ has the smaller pole bound $D_\infty+\operatorname{Supp}((V\circ P_{137})_0+(V\circ P_{219})_0)$ by the same local order argument; this is a chosen representative for the marked value, not a claim of equality of the two global outputs. The rational function $f_p$ is regular away from the fiber $t=0$, including at $t=\infty$, and has order at least $-N$ in $t$.

Choose once and for all a rational function $s$ on $S$ with poles supported only at $Q$, with $s(O)=1$ and vanishing at all other points of $t=0$ to order at least their ramification index in $t$. Prescribe also positive vanishing orders at all points in the support of $(V\circ P_{137})_0+(V\circ P_{219})_0$ except $Q$; if such a point already lies over $t=0$ other than $O$, take order strictly greater than its ramification index there. These latter points do not include $O$, since the actual based maps send $O$ to the identity $V=1$. To see existence, prescribe these finite jets at the indicated fixed finite subscheme $B$ disjoint from $Q$. For $a$ with $a-\deg B>2g(S)-2$ we have $H^1(S,\mathcal O(aQ-B))=0$, so the restriction to $B$ from $H^0(S,\mathcal O(aQ))$ is surjective, over the chosen coefficient field. Spread out this one fixed choice of $s$, excluding a fixed finite set of primes. For the first row alone no conditions at the $V=0$ points are needed.

Then for every sufficiently large good inert prime, over the common residue field,
$$
 \begin{split}
 D_p(V_d)&=\operatorname{Res}_O\big(s^N f_p(t)dV_d\big)
       =-\operatorname{Res}_Q\big(s^N f_p(t)dV_d\big)\\
       &=-\left(\operatorname{Res}_Q s\operatorname{Car}^2(f_p(t)dV_d)\right)^{p^2}.
                                                                            \tag{17}
 \end{split}
$$
For the first equality $t$ is a uniformizer at $O$ and $s^N-1$ vanishes to order at least $N$, so this is precisely $[t^{N-1}]R_p(t)V_d'$ from (16). The other points above $t=0$ have all poles canceled by $s^N$. Away from $t=0$, $Q$, the only other possible poles for the square input have order $O(p)$ at the fixed $V=0$ points and are canceled by $s^N$ for all sufficiently large $p$; the same holds over $t=0$ by the extra prescribed order there. The residue theorem on the proper connected curve gives the middle equality. For the last use the coefficient definition of residues under twice-Cartier, together with $\operatorname{Car}^2(s^{p^2}\beta)=s\operatorname{Car}^2(\beta)$.

In particular write $q$ for the fixed Tate local parameter including the cusp width, $s(q)=\sum_{k\ge-a}s_kq^k$, and $\omega_d=\sum_{n\ge1}A_{d,n}q^n\,dq/q$ for exactly the original genuine weight-two differential at this cusp. Its positive expansion is cuspidal; $f_p(t(q))$ is regular at $q=0$. The original two first-row digits, with the unit of (11), now have the concrete expression
$$
 D_p(U_d)=-\sum_{j=1}^{a}s_{-j}^{p^2}
       [q^{jp^2}]\left(f_p(t(q))\sum_{n\ge1}\bar A_{d,n}q^n\right).     \tag{18}
$$
There is no term with $j=0$ since the second factor is a cusp form in this frame and $f_p$ is regular there. If $Q$ is away from the fixed poles of $U_d$, the analogous expression for the square uses $U_d(q)\sum A_{d,n}q^n$. Without that additional choice (17) still holds for the square. Formula (18) is the same original marked value transferred by a global residue; it requires the indicated cusp weights and is not the unweighted cuspidal Hodge–Tate functional.

### One Cartier and linearly many genuine Fourier coefficients

In (15) both terms start in degree at least $p^2-2p-2$. Consequently $f_p$ is a polynomial in $t^{-1}$ of degree at most $2p+2$ with no constant term. For this stronger bound choose the fixed separating function $s$ in the preceding proof to satisfy the following jets. At $O$ impose $s=1+O(t^3)$. At every other point $x$ over $t=0$ impose a zero of order at least $3e_x+k_x$, where $e_x=\operatorname{ord}_x(t)$ and $k_x$ is the larger of the orders there of the two fixed zero divisors $(V\circ P_d)_0$. At each point of their support off $t=0$ other than $Q$, impose a zero of order $\ge k_x$. All data are fixed, so the very same Riemann–Roch argument gives a choice of finite pole order $a$ at $Q$. Now $s^p-1=O(t^{3p})$ at $O$, and $3p>2p+2$. At the other points of $t=0$, the total input pole order including the possible square is at most $(2p+2)e_x+pk_x\le p(3e_x+k_x)$; off that fiber a pole from the square has order at most $p k_x$. The first two equalities of (17) thus hold with $p$ in place of $N$ on $s$, and one application of Cartier suffices:
$$
 D_p(V_d)=-\operatorname{Res}_Q\big(s^p f_p(t)dV_d\big)
          =-\left(\operatorname{Res}_Q s\operatorname{Car}(f_p(t)dV_d)\right)^p. \tag{19}
$$
In particular, using the same original cusp $Q$ and its local parameter $q$, one has
$$
       D_p(U_d)=-\sum_{j=1}^a \bar s_{-j}^{p}
                 [q^{jp}]\left(f_p(t(q))\sum_{n\ge1}\bar A_{d,n}q^n\right). \tag{20}
$$
If the cusp has width $w_Q$ and its analytic representative is $\tau=\gamma z$, choose $q=\exp(2\pi i z/w_Q)$ with a fixed simultaneous root-of-unity marking. For an original differential whose pullback in this frame is $2\pi i\, f_{d,\gamma}(z)dz$, the series $\sum A_{d,n}q^n$ is exactly $w_Q f_{d,\gamma}(z)$, since $dq/q=(2\pi i/w_Q)dz$. This includes the fixed map/differential normalization already present in $\omega_d$. Any algebraic Tate parameter with the same choices gives the invariant residue formula (19); changing its root of unity transports both the $s_{-j}$ and the $A_{d,n}$. Exclude the fixed primes dividing the cusp width and denominators of the tame data. In (20) the Frobenius powers are on the coefficients of $s$; if one instead uses the Cartier output one takes the $p$th power of the whole final residue as in (19).

In fact $f_p$ is even in $t^{-1}$, because $a,b$ are even and both pole-offsets $2p+2$ and $p+1$ are even. Put $z=t^{-2}$, a fixed level-one rational modular function: from $j=1728/(1-ct^2)$ one gets $z=cj/(j-1728)$. Then $f_p=P_p(z)$ has degree at most $p+1$ and leading coefficient $1/2$, from $a(0)=b(0)=1$. Write
$$
         P_p(z)=P_{<p}(z)+z^p(z/2+\gamma_p),\qquad \deg P_{<p}<p .
$$
On the original fine curve these are genuine meromorphic modular differentials and
$$
   \operatorname{Car}(f_p\omega_d)=
       \operatorname{Car}(P_{<p}(z)\omega_d)+\tfrac z2\operatorname{Car}(z\omega_d).
                                                                            \tag{21}
$$
Indeed $\operatorname{Car}(\omega_d)=0$ since it is the derivative of $U_p(\bar P_d)$. The second term is thus the Cartier image of a *fixed* meromorphic modular differential, multiplied by the fixed level-one function, and the first term still has its indicated prime-dependent polynomial weight. Its $q$-expansion cannot be dropped using the Hecke recurrence for the unweighted form. Equations (19)–(21) keep that residual term, at one fixed cusp and on the full original marked fine level.


## The original double-central coefficient alone detects this first digit

For each of the two original numerator maps write $j_{d,n}=[X^n]J_d$. The original R67 torsion-numerator identity gives $j_{d,M}\in pW$, and put $A_d=j_{d,M}/p$. Equations (11) and R67's exact first-digit congruences give
$$
 \overline{[Z^{2M}]J_d}=\bar\lambda\,\bar A_d.
$$
The characteristic-zero coordinate identity $Z=X+d_pX^{M+1}+O(X^{2M+1})$ gives exactly
$$
 [Z^{2M}]J_d=j_{d,2M}-M d_p j_{d,M}.
$$
Because $d_p=\lambda/p+e_p$ with $e_p\in W$, both terms on the right are integral. Reduction therefore gives
$$
 j_{d,2M}\in W,\qquad \bar j_{d,2M}=2\bar\lambda\,\bar A_d,
 \qquad
 \overline{\frac{K_d}{p^2x_*^2}}=\frac12\bar j_{d,2M},\qquad
 \overline{\frac{K_d}{p^2}}=\frac{1}{2\bar\lambda^2}\bar j_{d,2M}.       \tag{22}
$$
In particular the original divided secondary digit is nonzero exactly when this single coefficient of the same fixed germ is a unit at that place. Such a nonzero digit is sufficient for finiteness of the corresponding original usual primary group by the already registered comparison. No nonvanishing of $j_{137,2(p+1)}$ or $j_{219,2(p+1)}$ modulo $p$ for infinitely many primes has been assumed or proved here.

Finally the fixed-cusp linear form $\eta\mapsto\operatorname{Res}_Q(s\eta)$ in (19) vanishes on every global holomorphic differential: $s\eta$ has its only possible pole at $Q$, so its residue is zero by the global residue theorem. Thus the existence of a nonzero holomorphic Hecke component in the Cartier output alone cannot establish the original marked nonvanishing. Formula (20) retains the meromorphic multiplier and all its cusp coefficients.
