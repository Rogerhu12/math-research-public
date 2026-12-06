# R1 — Exact polar residue tensor of the original second Miller root

**Proved intermediate result, not a Sha finiteness theorem.** We retain the actual complete cell of 3072144672162100a28b5f0302b30fff3c04b962 R3, its actual old rational function from cb5b67631b2b0c7ecba44f602abd1829778dbae7 R2, the second parameter Frobenius root in 5305c25a0d8aeb8bbca0335edf2febc02806bfb6, and the moving-pole cancellation in be14d45c088c4082748d83d9ce59347c6f6738b3. We now compute the residues of the latter root, not a further Frobenius contraction. All the hypotheses of those results are retained.

## 1. Statement

Use the ordinary reduction of $E:y^2=x^3-x$, $k=\overline{\mathbf F}_p$, $p>3$, $M=4\cdot137\cdot219$, $(p,M)=1$, $n=p^2$, $t=-x/y$, and invariant differential $\omega=dx/(2y)$ with $dt/\omega=1$ at $O$. The geometric group $E[n](k)$ is cyclic of order $p^2$. Every point of the reduced support $H=E[Mn](k)$ has a unique decomposition $P_0=T+S$, $T\in E[M]$, $S\in E[n](k)$. Put
$$
\mathcal L_p(h)=(\bar U_p D^{p-2}h)(O).
$$
This is the actual operator from R3, with $\bar U_p=\Delta_p+c'D$ in R2; in particular it annihilates constants, and $\bar U_p(t^ph)(O)=h(O)$ for a regular germ $h$.

For the same old division functions $F_{M,A}$ as R2, put
$$\chi_A(T)=F_{M,A}(V+T)/F_{M,A}(V),\qquad
G_{d,p}(V)=\sum_A r_{d,A}^{1/n}F_{M,A}(V).$$
The ratio is constant in $V$, because the divisor is translation invariant; it is a character of $E[M]$. Here and below the power $1/n$ is the unique inverse Frobenius-square on the perfect field $k$. Define
$$a_d(T)=\sum_A r_{d,A}^{1/n}\chi_A(T).$$
For each nonzero $Y\in E[n](k)$ let $f_Y$ be the unique rational function with
$$\operatorname{div} f_Y=n[O]-n[Y],\qquad f_Y/t^n\longrightarrow1\quad (Z\to O).$$
Existence uses $nY=O$ and the elliptic principal-divisor criterion. Write $b_n$ for the nonzero coefficient of $t^n$ in $t([n]Z)$ on the ordinary formal disk. Define a universal row, independent of $d$,
$$
B(S)=\frac1M\left(-b_n^{-1}\mathcal L_p(t^{-n} f_{[M]S})\right)^{1/n}\quad(S\ne O),\qquad B(O)=0.
$$
All germs in this formula are regular at $O$.

Then the actual root has the exact residue tensor
$$
\boxed{\operatorname{res}_{T+S}(J^{(2)}_{d,p}\omega)=a_d(T)B(S).}
$$
Moreover $B$ vanishes on all of $E[p](k)$; on every nonzero coset of $E[p](k)$ in $E[n](k)$ its restriction is affine with injective additive difference, hence has at most one zero. In particular
$$
(p-1)^2\le |\operatorname{supp} B|\le p(p-1).
$$
For both original curves the old vector $a_d$ is nonzero (the old nonzero residues survive the fixed exclusions). Consequently the number of actual simple poles is exactly $|\operatorname{supp}a_d|\,|\operatorname{supp} B|$; none of the poles are on the old $E[Mp](k)$ layer. The universal coefficient row and the old row are completely specified, not freely chosen.

## 2. Exact leading old factor

Use the local notation from be14d45c, §§2–3:
$$V=[n]P,\quad Y=[M]P,\quad U=[M]V=[n]Y,\quad
u=t(U),\quad v=t(Y-Y_0),\quad V_0=[n]T,\quad Y_0=[M]S.$$
Since $[M]$ is etale, $u$ is a parameter at $V_0$ and $v$ is a parameter at $P_0$; $u=b_n v^n+O(v^{n+1})$. The old function satisfies $R_d(V,Z)/t=h_d(t,u)/(t-u)$ with $h_d$ regular. In this identity the leading old factor is actually constant in $t$:
$$h_d(t,0)=-\alpha_d(V_0),\qquad
\alpha_d(V_0)=\sum_A r_{d,A}\lim_{V\to V_0}uF_{M,A}(V).$$
Indeed for generic fixed $Z$ the denominator of $R_d$ has leading term $-u^{-2}$, the slope $s(U,-A)$ has leading term $-u^{-1}$, and each $F_{M,A}(V)$ has at most a simple $u$-pole. The other slope $s(-A,-Z)$ is independent of $u$. Thus $R_d(V,Z)$ specializes to $-\alpha_d(V_0)$. Since $h_d=(t-u)R_d/t$, its restriction to $u=0$ has this value in $k((t))$ and hence also in $k[[t]]$. This holds even if the signed sum is zero.

By normalized leading coefficient at $O$ and translation character, $\lim uF_{M,A}(V)=M\chi_A(V_0)$. Therefore
$$
(\alpha_d([n]T)/M)^{1/n}
=\sum_A r_{d,A}^{1/n}\chi_A(T)=a_d(T).
$$
We used $\chi_A([n]T)=\chi_A(T)^n$. The same $a_d(T)$ is the residue of $G_{d,p}\omega$ at $T$. The old characters for distinct $A$ are distinct by the Weil-pairing description of the same division functions in R2 §1, so their independence on the prime-to-$p$ group proves $a_d\not\equiv0$ when the old coefficients are not all zero.

## 3. Exact leading Miller factor, including the zero point

Use the complete expression of R3:
$$J_{d,p}=-M^{-1}\mathcal L_p\big(L_{n,Y}(t) R_d(V,Z)/t\big).$$
When $Y_0\ne O$, the local factorization already proved in be14d45c is
$$L_{n,Y}(t)=v^{-n}(t-u)e(t,v),$$
where $e$ is a unit. Substitution at $t=0$ and $L_{n,Y}(0)=1$ give $e(0,0)=-b_n^{-1}$. We claim
$$e(t,0)=-b_n^{-1}t^{-n} f_{Y_0}(Z).$$
To see this as a rational identity, restrict the renormalized inverse Miller function $v^n m_{n,Y}^{-1}(Z)$ to the fiber $Y=Y_0$. Its vertical order is zero by the displayed local factorization, and the horizontal divisor
$$[[n]Y]-n[Y]+(n-1)[O]$$
restricts to $n[O]-n[Y_0]$. This restriction of Cartier divisors is legitimate after the vertical component is removed: none of the three horizontal graphs contains the fiber, and the graph of the map $Y\mapsto[n]Y$ meets the fiber in the point $O$ with multiplicity one as a divisor in the $Z$ coordinate. This is independent of inseparability in the $Y$ coordinate. The leading coefficient at $O$ of the restricted rational function is $e(0,0)$, since $m^{-1}=t^{n-1}L$. Divisor and normalization thus identify the restriction with $-b_n^{-1}f_{Y_0}$.

The moving pole cancels in the complete product. The coefficient of $v^{-n}$ in $J_{d,p}$ is therefore
$$
\lim_{P\to P_0}v^nJ_{d,p}(P)
=-\frac{\alpha_d(V_0)}{M b_n}\mathcal L_p(t^{-n}f_{Y_0}).
$$
Limits here mean coefficients of the finite regularized jet, which commute with the fixed linear operator; the product after cancellation is $v^{-n}h_d(t,u)e(t,v)$. Since $J_{d,p}=(J^{(2)}_{d,p})^n$ and $v=M t(P-P_0)+O(t(P-P_0)^2)$, taking the unique $n$th root of this coefficient and dividing by $M$ gives exactly $a_d(T)B(S)$.

For $Y_0=O$, be14d45c gives
$$L_{n,Y}(t)=\frac{t-u}{(t-v)^n}e_0(t,v).$$
In this case the vertical exponent of $m_{n,Y}^{-1}$ is zero. Its restriction to $Y=O$ has divisor $[O]-n[O]+(n-1)[O]=0$, hence is a constant; in the formula for $m^{-1}$ it is $e_0(t,0)$. Thus $e_0(t,0)$ is constant. After old cancellation the complete product is $h_d(t,u)e_0(t,v)/(t^n-v^n)$. For the required jet of degree at most $2p-2<n$, multiplication by $v^n$ and specialization at $v=0$ gives the constant $-h_d(t,0)e_0(t,0)$. The operator $\mathcal L_p$ kills it. Hence the root has zero residue on $S=O$. Since all poles are at most simple, zero residue means regularity. This proves the residue identity on every point of $H$, including the identity component of the old $Y$ coordinate.

## 4. The universal row is supported on primitive order $p^2$, with affine differences

If $Y$ has order $p$, let $g_Y$ have divisor $p[O]-p[Y]$ and leading coefficient 1 against $t^p$. Then $f_Y=g_Y^p$ by normalization. Hence $t^{-n}f_Y=(t^{-p}g_Y)^p$, annihilated by $D^{p-2}$. This proves $B(S)=0$ on the full $E[p](k)$.

For a primitive $Y$ of order $p^2$, put $H_Y=t^{-n}f_Y$ and $\kappa_Y=D\log f_Y$. This logarithmic derivative is constant: the logarithmic differential has zero residues and no poles (all multiplicities in the divisor of $f_Y$ are multiples of $p$); division by the nowhere-zero $\omega$ gives a regular function on a complete curve. It is nonzero: otherwise $f_Y$ is a $p$th power in $k(E)$, whose root would have divisor $p[O]-p[Y]$, contradicting $pY\ne O$. Also $D H_Y=\kappa_Y H_Y$ because $n=0$ in $k$, so $(D^{p-2}H_Y)(O)=\kappa_Y^{p-2}$.

For nonzero $X\in E[p](k)$ let $g_X$ be as above and put $\rho_X=D\log g_X$. It is again a nonzero constant (a $p$th root would have divisor $[O]-[X]$). Set $\rho_O=0$. This is an injective additive character on $E[p](k)$: when $X_1,X_2,X_1+X_2$ are nonzero use the normalized chord function $\ell_{X_1,X_2}$ of R2 §1, with divisor $[X_1]+[X_2]-[X_1+X_2]-[O]$ and leading $t^{-1}$. Divisor comparison gives $g_{X_1+X_2}=g_{X_1}g_{X_2}\ell_{X_1,X_2}^p$; logarithmic differentiation gives additivity. If the sum is $O$, the vertical-line function with divisor $[X_1]+[-X_1]-2[O]$ gives the same zero-log relation, and cases with a zero input are immediate. Nonzero on each nonzero point implies injectivity.

For primitive $Y$ and nonzero $X\in E[p](k)$, the chord identity similarly gives $f_{Y+X}=f_Y g_X^p\ell_{Y,X}^n$. All involved nonzero points and their sums are defined (the order-$p^2$ point cannot be canceled by $X$). Consequently
$$
H_{Y+X}=H_Y (t^{-p}g_X)^p (t\ell_{Y,X})^n
\equiv H_Y(1+\rho_X^p t^p)\pmod {t^{2p-1}}.
$$
Here $t\ell$ has constant 1, so its $n$th power is 1 modulo $t^n$, and the first coefficient of $t^{-p}g_X$ is $\rho_X$, as $Dt(O)=1$ and $D(t^{-p})=0$. This equality uses the true normalized functions rather than choosing a resonant coefficient. The operator $\mathcal L_p$ reads only the indicated jet; $D(t^p)=0$ and $\bar U_p(t^ph)(O)=h(O)$. Therefore
$$
\mathcal L_p(H_{Y+X})-\mathcal L_p(H_Y)=\rho_X^p\kappa_Y^{p-2}.
$$
Taking inverse Frobenius-square and substituting $Y=[M]S$, $X=[M]S'$ gives
$$
B(S+S')-B(S)=M^{-1}
\big(-b_n^{-1}\rho_{[M]S'}^p\kappa_{[M]S}^{p-2}\big)^{1/n}
\qquad(S'\in E[p](k)).
$$
The right side is an injective additive function of $S'$ on each primitive coset, since $[M]$ is invertible there and all the fixed prefactors are nonzero. Thus at least $p-1$ of its $p$ values are nonzero. There are exactly $p-1$ nonzero cosets, proving the asserted bounds for the support and the exact old-by-new count of simple poles.

## 5. Original pairing, not an arbitrary residue functional

There are no poles outside $H$ by be14d45c. The residue identity shows that
$$J^{(2)}_{d,p}(P)=C_{d,p}+
\sum_{\operatorname{ord}(S)=p^2} B(S)G_{d,p}(P-S)$$
as rational functions on the original reduction, for a constant $C_{d,p}$. Indeed the residue vectors of the two sides agree at every point and all poles are simple, so their difference is regular and constant. Translations preserve $\omega$. No new function is substituted for the original kernel without this exact equality.

For every allowed original $q$ of R3, all evaluations below are away from poles, and $\sum_{P\in E[q]-\{O\}}w(P)=0$ (the norm label is a surjective homomorphism onto the additive $\mathbf F_p$, with equal fibers and odd $p$). Thus the actual $W_d/c$ equals
$$
\boxed{
\sum_{\operatorname{ord}(S)=p^2}B(S)
\sum_{P\in E[q]-\{O\}}w(P)G_{d,p}(P-S).
}
$$
This is a residue tensor and translation-convolution identity for the complete, fixed-$p$ original weight; it excludes all imprimitive $p$-torsion shifts. It does not change the local Kummer conditions or imply nonvanishing of the specified inner and outer weighted sums. In particular even the quantitative support estimate for $B$ is not a lower bound for this pairing. No new study prime, no infinite prime set, and neither of the two original completion criteria are proved here. The genuinely horizontal arithmetic nonvanishing remains the gap.
