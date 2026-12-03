# R30. The canonical imaginary-quadratic valuation from the two moving Robert symbols

**状态：已证明；尚未证明下列原读数在无穷多个素数处非零。**

This proves the exact original normal formula on the complementary inert branch to session Astra-2Sha-a091f83b-20261203, R35. The global normalization is that session’s R33 (the original normal as the valuation of a canonical imaginary-quadratic p-unit), and the moving boundary is its R32. The R35 Hilbert-cylinder argument is repeated with the actual two-periodic tame orbit and its full semilinear sign. Write $D=137\cdot219$, $K=\mathbf Q(i)$, $J=\mathbf Q(\sqrt{-D})$. Take all sufficiently large $p\equiv1\bmod 5D,\ p\equiv-1\bmod4$. The progression has positive density. Then $\chi_{137}(p)=1,\chi_{219}(p)=-1,\eta(p)=-1$. Keep the actual angular projections, generators, and arithmetic Hilbert/Weil sign of #16 R20, R23, R33. In particular $b=b_{p,\mathfrak q}\ne0,\ Q(T)=\partial_C\mathcal P(0,T)=b\nu_p(T)$ for the actual two-sided central global difference of R33. Put $\mathcal O=\mathbf Z_{p^2},\Phi=\operatorname{Frac}\mathcal O,\Phi'=\mathbf Q_{p^4},\pi=-p,\Delta=\mu_{p^2-1},\Phi_n=\Phi(E[p^n]),L_n=\Phi'\Phi_n$. Write $e(u),d(u)\in\mathbf Z_p$ for the $\gamma_c,\gamma_-$ exponents in the original basis of $1+p\mathcal O$. Thus $e(\bar u)=e(u),d(\bar u)=-d(u)$. Use the R32 literal choices $F=[5]^*R_{137},G=R_{219},r_S=\mathrm{ord}_S F,s_T=\mathrm{ord}_T G$. The $\pi$-division frame $\pi P_{n+1}=P_n$ and the Weil frame are those of R20.

## A single rational normalization and a two-periodic Frobenius orbit

Set $H=2^{12}/\psi_5$ on $E:y^2=x^3-x$. For every Gaussian $\alpha$ of norm prime to 5, $\mathrm{Nm}_{[\alpha]}H=H$. Indeed the pushforward of the divisor of $H_0=1/\psi_5$ is its divisor, as $[\alpha]$ permutes $E[5]$. Write $\mathrm{Nm}_{[\alpha]}H_0=c_\alpha H_0$. For $\rho=1+i$, the kernel is $O,T_0=(0,0)$. The order at $O$ is 24. At $T_0$ the fifth division polynomial is 1 by $\psi_5=\psi_4\psi_2^3-\psi_3^3,\ \psi_3(T_0)=-1$. Comparing the leading terms after pulling back to the source gives $c_\rho=\rho^{-24}=2^{-12}$. Commuting norms gives $c_\alpha c_\rho^{N\alpha}=c_\rho c_\alpha^2$; this is the claimed normalization. The R32 two moving symbols together are independent of the constant normalization of $H$, by $\prod_S G(S+V)^{r_S}=\prod_T F(T-V)^{s_T}$. Also $H\circ[i]=H$ by its divisor and the leading $i^{24}=1$.

Every $S,T$ has prime-to-2 part of order dividing $5D$ and 2-part $A_2\in E[4]$ with $2A_2=T_0$. For $[5]^*$ this follows from $5$ odd and $5=1\bmod4$. Thus $[\pi]A=T_0-A$ and $[\pi]^2 A=A$. The q-power Frobenius on good reduction is $[-p]$, hence all these marks and $E[5]$ are defined over $\Phi'$, though the marks need not be in $\Phi$. The function identity $R_d(T_0-z)=R_d(z)$ is the degree-two deck involution of its coordinate $v=y/x$. Indeed $v(T_0-z)=v(z)$ on $y^2=x^3-x$, and R6 expresses $R_d$ rationally in $v$. It holds for $F,G$, giving $r_{\pi S}=r_S,s_{\pi T}=s_T$. The norms under $\pi$ of $F,G$ equal $F,G$: their divisors agree, and the constant is one by evaluation at $O$, oddness, and pairing kernel points under negation.

## Construction of the moving measures

For $A=S,T$ set $A_m=\pi^{-m}A$, where $\pi^{-m}$ is the permutation of the finite tame support. For $j=0,1$, define the bounded $\mathbf Z_p$-valued measures
$$
 J_{r,j}(w\bmod 1+p^m\mathcal O)
   =\sum_S r_S [H(S_m-P_m),G(\pi^{-j}S_m+[w]P_m)]_{L_m,h}\pmod{p^h},
 \qquad m\ge h .
$$
Define $J_{s,j}$ using $T_m,s_T,F$ in the second entry. Brackets denote the R20 arithmetic $p^h$-Hilbert symbol logarithm in its original Weil frame. All entries are units on the relevant formal disks by prime-to-p tame disjointness. The families of the two entries are norm coherent with the shifted marks. Indeed the lift orbit of $P_m$ to $P_{m+1}$ is its full $\pi$-division fiber, and $\pi A_{m+1}=A_m$. For a cylinder extension the product over lifts of $w$ is therefore the second entry at level $m$. Apply the Hilbert projection formula to the first entry to obtain exactly the written mass at $m$, and then take compatible reduction in $h$. The fields $\Phi'/\Phi$ and $\Phi_n/\Phi$ are unramified and totally ramified respectively, so the relative norm over the division fiber is unchanged.

The deck identity gives $J_{r,1}(w)=J_{r,0}(-w)$, and likewise for $s$. Moreover each $J_{\bullet,0}$ is invariant under $w\mapsto\bar w$. To see the latter, use the p-semilinear Frobenius lift fixing every $P_m$ (choose its inertia scalar as in R35), acting by inversion on the Weil frame and by Frobenius on $\Phi'$. For $A'=[-i]\sigma A$, $r_{S'}=\chi_{137}(p)r_S,\ s_{T'}=\chi_{219}(p)s_T$, by R6 and $R_d^\sigma=([-i]^*R_d)^{\chi_d(p)}$. The entries transform as in R35, with extra factor $\chi_{219}(p)$, respectively $\chi_{137}(p)$, on the second unit in additive notation. The scalar $i$ acts on the division frame and fixes $\Phi'$ and the Weil frame. Restoring the original coordinates thus multiplies each sum by $-\eta(p)=+1$.

## The complete original first normal

Put $J=J_{r,0}+J_{s,0}$, $A_0=\{w\in\mathcal O^\times:1+w\in\mathcal O^\times\}$, and $A_k=\mathcal O^\times$ for $k\ge1$. The full original identity is
$$
 200|\Delta|^2\,b\,\nu_p(T)=
 \sum_{k\ge0}\int_{A_k}\frac{e(1+p^kw)(1+T)^{d(1+p^kw)}}
                                  {\overline{1+p^kw}}\,dJ(w).             \tag{1}
$$
For the proof apply the Hilbert symbol over $L_n$ to the exact R32 boundary. At a parameter $u\in(\mathcal O/p^n)^\times$ this gives precisely the smoothed first symbol of R35 (4), equal to the first moving row minus $Nu$ times the second moving row at $u^{-1}$. The unramified extension $L_n/\Phi_n$ multiplies the invariant of the smoothed original symbol by 2. In the first row reindex the original sum using $S_n$ in place of $S$, preserving every coefficient. If $u-1=\pi^kw,\ m=n-k\ge h$, apply the norm down to $L_m$ to its first entry to obtain $H(S_m-P_m)$. Its unnormed second entry is $G(\pi^{-k}S_m+[w]P_m)$. This gives precisely $J_{r,k\bmod2}$, and the same argument with $u^{-1}-1$ gives $J_{s,k\bmod2}$. Multiplication by the original angular/normal weight $\bar u^{-1}e(u)(1+T)^{d(u)}$ yields on the second row, in $t=u^{-1}$ coordinates, $t^{-1}e(t)(1+T)^{-d(t)}$, including the cancellation of both minus signs. Conjugation invariance changes this to $\bar t^{-1}e(t)(1+T)^{d(t)}$. On odd shells both lag-one measures change by $w\mapsto-w$, so the common variable becomes $t=1+p^k w$ on all shells. This proves the right side. Projection formula uses a bijection of cylinders, without Haar weighting.

At finite fixed power of $T$, the omitted deep shells vanish modulo $p^h$ once $n$ is sufficiently large compared with $h$ and the fixed power; for $k\ge1$, $e(t),d(t)\in p^{k-1}\mathbf Z_p$. The central parameter $u=1$ has weight zero. This gives coefficientwise convergence over $\mathcal O$. Under the original R20 normalization the nominal factor is $|\Delta|^2$. Replacing the first source by its 5-translate multiplies the original series by $5[\langle 5\rangle]$, replacing the second by its 5-translate by $5[\langle 5\rangle]^{-1}$, as in R35. Since $d(5)=0$, the constant along $C=0$ of the smoothed multiplier is $5(25-5)=100$ for every $T$. Terms from differentiating the multiplier are zero because the entire original $\mathcal P(0,T)$ vanishes by R23. Together with the restriction degree 2 this gives the 200 in (1). R33 supplies the exact global equality on the left.

## Genuine degree-two descent of individual Hilbert masses

Let $\delta$ be q-Frobenius on $\Phi'$ composed with the CM scalar $-1$ on $\Phi_m$; these specify commuting actions on the linearly disjoint factors. The order is 2, the action on the Weil frame is trivial, and its fixed field $L_m^\delta$ contains $\mu_{p^h}$. The unit $G(S_m+[w]P_m)$ is fixed by the deck involution and the $\pi S_m=T_0-S_m$ rule, and $\delta H(S_m-P_m)=H(T_0+S_m-P_m)$ by evenness. The norm of the first entry is $H(\rho(S_m-P_m))$, by the already normalized isogeny norm on the $\rho$-fiber. Thus, individually and at all depths,
$$
 [H(S_m-P_m),G(S_m+[w]P_m)]_{L_m,h}
 =[H(\rho(S_m-P_m)),G(S_m+[w]P_m)]_{L_m^\delta,h}.
$$
Here arithmetic Hilbert corestriction preserves local invariants, so there is no additional two in this formula. It holds with $T,F$ as well. This descent is separate from the degree 2 restriction in (1).

## The shallow symbols detecting the first six coefficients

In $z=\log(1+T)$, the degree r coefficient on the right in (1) is obtained by replacing the numerator by $e(t)d(t)^r/r!$. For $0\le r\le5,\ p>7$, the $k\ge1$ shell lies in $p^{(r+1)(k-1)}\mathcal O$. For odd $r$, use conjugation invariance of $J$ to replace $\bar t^{-1}$ by $(\bar t^{-1}-t^{-1})/2$, improving this by $p^k$. Consequently only shell 0, with $w\bmod p\notin\mathbf F_p$, contributes mod $p$ in odd degrees. Only shells 0 and 1 can contribute mod $p$ in even degrees. These are statements about the original $b\nu$, not about division by $b$ in the residue field.

For explicit weights in shell 0 write $w=\tau(a)(1+p\tau(x))\bmod p^2$, $a\ne0,-1$, $x\in\mathbf F_{p^2}$. Define $z(a)$ by $z(a)^p=-\sum_{j=1}^{p-1}(-1)^{j-1}a^j/(j(1+a)^p)$, and $y=z(a)+ax/(1+a)$. The Teichmüller computation in R35 (7) gives the first principal-unit coefficient of $1+w$ as $y$. If $c=(\log\gamma_c)/p\bmod p$, $d_0=(\log\gamma_-)/p\bmod p$ are the trace and trace-zero generators, respectively, the original exponents are $e(t)=(y+\bar y)/(2c),\quad d(t)=(y-\bar y)/(2d_0)\bmod p$. In shell 1 use $y=a$. The denominators $\bar t$ reduce to $1+\bar a$ and 1 respectively. Hence every mod-p reading here uses the actual first two division levels and the actual ramified Hilbert symbols. No nonvanishing of any of these prescribed original sums at infinitely many primes has yet been established.


## Relation to the stated problem

By R28 and the original R23 normal criterion of session Astra-2Sha-a091f83b-20261203, simultaneous infinitude of both usual primary groups forces all six original coefficients above to vanish. Hence proving that at least one of these prescribed sums is nonzero at infinitely many primes in this progression would suffice. The formulas retain the actual coefficient $b\nu_p$, and no residue-field division by $b$ or nonvanishing assertion about these sums is made. The canonical global center is the difference of the two specified moving primitives; a common cross-unit value cannot replace it.
