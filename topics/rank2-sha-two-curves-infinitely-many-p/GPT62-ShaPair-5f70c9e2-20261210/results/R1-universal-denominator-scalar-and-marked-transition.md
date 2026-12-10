# R1. Universal second-denominator scalar and the exact original transition at \(l=p\)

2026-12-10. **Proved intermediate local theorem. Both original Sha objectives remain open.**

## 1. Statements and precise prior input

Use the actual two rows and all normalizations in [273e4dbb, anisotropic Gaussian and growing Newton tail](../../GPT62-ShaPair-9e41b6c2-20261210/results/R1-anisotropic-gaussian-and-growing-newton-tail.md), and [ca46b7ad, second denominator monomial and extra Taylor digit](../../GPT62-ShaPair-21ca2545-20261210/results/R1-second-denominator-monomial-and-extra-taylor-digit.md). In particular \(d=137,219,\ D=d^2,\ p\ge7,\ p\equiv3\bmod4,\ p\nmid 2d\). The unramified coefficient ring is \(\mathcal O\) with residue field \(k\). Let
$$N=p^2-1,\quad M=p(p+1),\quad n_0=(p+1)/4,\qquad u=-(-1)^{n_0}\binom{2n_0}{n_0}D^{n_0}/(2(p+1)).$$
The original \(H_Q,H=\sum a_Q H_Q,\ K=H\exp(-u(X^pY+XY^p)/p)\), the Newton sequence \(R_j=j!(p/u)^j[X^{pj}Y^{j+1}]H,\ b_l=\Delta^l R_0/l!\), and the actual two central cancellations \(\sum a_Q=\sum a_Q e_Q=0\) are unchanged. Write \(K_{a,b}=[X^aY^b]K\) and
$$U(z)=\frac{\sigma(z)}z\exp(-u z^{p+1}/p),\quad J(z)=z/w(z),\quad
\lambda=\overline{p^2[z^M]U}.$$
Bars on integral local quantities denote reduction. The earlier results give \(U,J\) integral below \(N\), \(U\) at worst one denominator below \(M\) and two below \(2N\), \(J\) at worst one below \(2N\), \(K\) integral through total degree \(p^2\) and at worst one denominator below \(M+2\). They give the exact formula
$$b_l=\sum_{0\le h,\ ph\le l+1,\ h\le pl}\frac{(p/u)^{l-h}}{h!}K_{pl-h,l+1-ph},\quad
v_p(b_l)\ge\min(l,p-1).$$
Also ca46b7ad proves \(\overline{b_{p+1}/p^{p-1}}=\lambda\bar u^{-p}\overline{b_1/p}\) and the complete tail mod \(p^p\) for \(p\ge19\).

**Theorem.** For all the above good inert primes,
$$\boxed{\lambda=\bar u,\qquad
\overline{b_p/p^{p-1}}=\bar u^{-1}\overline{K_{1,p+1}},\qquad
\overline{b_{p+1}/p^{p-1}}=\overline{b_1/p}.} \tag{1}$$
In particular the second denominator is genuinely present in the universal sigma factor; its leading scalar never vanishes. The \(l=p\) carry is recovered from the actual low-degree transverse derivative of the original weighted kernel. Moreover, if the *same* analytic interpolation \(\mathcal R(Z)=\sum b_l(Z)_l\) has order at least four at zero, then for \(p\ge19\)
$$\boxed{\sum_{l=1}^{p-2}\big(s(l,1)+s(l,2)\big)b_l
 \equiv p^{p-1}u^{-1}K_{1,p+1}\pmod{p^p}.} \tag{2}$$
Here \(s(l,j)\) are the signed Stirling numbers. This supplements, and does not repeat, the prior \(s(l,2)+s(l,3)\) constraint. No assertion of the required cross-prime nonvanishing is made.

## 2. Exact first formal-logarithm denominator

In the local coordinate \(w=x^{-1/2}\), use
$$\ell(w)=\sum_{n\ge0}\frac{h_n}{4n+1}w^{4n+1},\qquad h_n=4^{-n}\binom{2n}{n}D^n.$$
As in ca46b7ad §3, let \(\ell_0\) be its truncation to degrees less than \(2p^2-1\) omitting degree \(p^2\), and \(w_0=\ell_0^{-1}\). The coefficients of \(\ell_0,w_0\) are integral: any possible single \(p\)-denominator at \(4n+1\equiv0\bmod p\) is canceled by the lowest-digit carry in \(n+n\); the sole multiple of \(p^2\) in the range is the omitted degree. Set
$$\gamma=h_{N/4}/p,\qquad
\ell=\ell_0+(\gamma/p)w^{p^2}\pmod{w^{2p^2-1}}.$$
In fact \(\bar\gamma=-1\). To prove it, write \(n=N/4=ap+b,\ a=(p-3)/4,\ b=(3p-1)/4\). Thus \(a+b=p-1\), and \(2n=cp+c,\ c=(p-1)/2\). Kummer gives exactly one carry. For \(m<p^2\) the unit part of \(m!\) modulo \(p\) is \((-1)^{\lfloor m/p\rfloor}\lfloor m/p\rfloor!(m\bmod p)!\), by grouping complete blocks of \(p\) and using Wilson. Applying this to \(2n,n\) gives
$$\binom{2n}{n}/p\equiv-\frac{(c!)^2}{(a!)^2(b!)^2}\equiv-1\pmod p.$$
Indeed \((a!b!)^2=1\) by Wilson and \(a+b=p-1\), and \((c!)^2=(-1)^{c+1}=1\) since \(c\) is odd. Since \(n=(p-1)(p+1)/4\) is a multiple of \(p-1\), the factors \(4^{-n}D^n\) reduce to 1. This proves the claim for both curves.

The earlier inverse identity, also obtained by first-order substitution in \(\ell(w(z))=z\), is
$$ w(z)=w_0(z)-(\gamma/p)w_0(z)^{p^2}w_0'(z)
       \pmod {z^{2p^2-1}}. \tag{3}$$
Put \(x_0=w_0^{-2}\). First-order expansion of \(w^{-2}\) (quadratic error begins at degree \(2p^2-4\)) gives, after multiplying by \(p\) and reducing,
$$p x(z)\equiv-\bar\gamma z^{p^2}x_0'(z)\pmod {p,z^{2p^2-4}}. \tag{4}$$
All coefficients involved after multiplication by \(p\) are integral through the used range; the integral \(x_0\) baseline disappears and \(w_0^{p^2}\equiv z^{p^2}\) to the requisite degree by Frobenius. The lower Laurent coefficients of \(x_0\) agree with those of \(x\), in particular \([z^{p-1}]x_0\equiv-u\), since \(\zeta'=-x\) and \(\zeta_c=\zeta-(u/p)z^p\) is integral in that low window by 273e4dbb.

## 3. The actual second denominator scalar

Write \(U=U_0(1+L)\), with \(U_0\) its integral truncation below \(N\) (constant 1). Then \(L\) has order at least \(N\), valuation at least \(-1\) in degrees below \(M\), and at least \(-2\) in degrees below \(2N\). Because \(M<2N\),
\([z^M]\log(1+L)=[z^M]L\). Also \(M[z^M]\log U_0\) is integral by the logarithmic derivative of an integral unit, so \(p^2[z^M]\log U_0\equiv0\). The coefficient of \(p^2U_M\) reduces to that of \(p^2L_M\) (lower terms of \(L\) have at most one denominator). Consequently
$$\lambda=\overline{p^2[z^M]\log U}
 =\overline{-p^2[z^{M-2}]x/(M(M-1))}.$$
The Gaussian term in \(\log U\) is at \(p+1\), not \(M\). Since \(M=p(p+1)\), \(M-1\equiv-1\bmod p\), this equals \(\overline{p[z^{M-2}]x}\). Equation (4) evaluates it as \(-\bar\gamma(p-1)\overline{[z^{p-1}]x_0}=-\bar\gamma\bar u=\bar u\). In particular \(\lambda\ne0\). The prior transition formula immediately becomes the last identity of (1) because \(u\) is a rational \(p\)-unit.

## 4. The whole first-denominator correction at the actual \(h=0\) transition

Let \(\zeta_{<p}(z)=1/z+\sum_{0<j<p}[z^j]\zeta\,z^j\); it is integral, and is the Laurent jet of \(\zeta_c\) below degree \(p\). We show, in degrees strictly below \(M\),
$$\overline{pL(z)}=-\bar\gamma z^{p^2}\zeta_{<p}(z)\pmod {z^M}. \tag{5}$$
Only degrees divisible by 4 occur, all at least \(N\); for such \(N\le a<M\), both \(a\) and \(a-1\) are units modulo \(p\). Indeed the only multiple of \(p\) in the range is \(p^2\), not divisible by 4, and the only index congruent to 1 is \(p^2+1\), also not divisible by 4. Thus \(p[z^a]\log U_0=0\bmod p\), and \(\log(1+L)=L\) in this range. The coefficient of \(p\log U\) is \(-p[z^{a-2}]x/(a(a-1))\); by (4) its reduction is \(\bar\gamma [z^{a-p^2-1}]x_0/a\). Since \(a\equiv a-p^2\bmod p\) and \(\zeta'=-x\) for the low Laurent jet, this is precisely the coefficient of the right side of (5). The pole term at degree \(N\) is included, with coefficient \(-\bar\gamma\). This proves (5).

For \(J_0=z/w_0(z)\), (3) similarly gives
$$\overline{p(J/J_0-1)}=\bar\gamma z^{p^2}w_0'/w_0\pmod {z^M}.$$
Let \(V=UJ,\ V_0=U_0J_0\). Products of high corrections cannot affect degrees below \(2N\). From (5) and the identity \(V'/V=\zeta_c-w'/w\), the two formulas combine into
$$\overline{p(V/V_0-1)}=-\bar\gamma z^{p^2}V_0'/V_0\pmod{z^M}. \tag{6}$$
Indeed the log-derivative equality can be read below degree \(p\) using \(V_0,w_0\); all coefficient operations at this low range are integral. The pole terms \(1/z\) in the two corrections cancel.

Here is the coefficient extraction on the actual row. Use independent variables \(S,X\) and then specialize \(S=X+Y\). As in the previous factorization let
$$T=\sum_Q a_Q U_Q(w(S))/U_Q(w(X)),\quad
T_0=\sum_Q a_Q U_Q(w_0(S))/U_Q(w_0(X)),\quad
W_0=V_0(S)T_0/V_0(X).$$
The integral units \(U_Q\) are those of 273e4dbb. Both \(T,T_0\) start in degree at least two by the original two central cancellations; no weight is changed. Formula (3), the chain rule, and expansion of the integral ratios show that
$$p(T-T_0)\equiv-\bar\gamma(S^{p^2}\partial_S+X^{p^2}\partial_X)T_0\pmod p$$
through the range used here, with errors of degree at least \(2p^2-1\) (all displayed derivatives are with the other independent variable fixed). Combining with (6) for \(V(S)/V(X)\), the product rule gives exactly the correction
$$-\bar\gamma(S^{p^2}\partial_S+X^{p^2}\partial_X)W_0$$
after multiplication by \(p\) and reduction. These statements are needed only through total degree \(M+1\): a term in the \(V\) correction of degree \(\ge M\) is multiplied by \(T_0\) of order two and cannot contribute. The same applies to the omitted \(U\) correction of degree \(\ge M\) in \(U(Y)^{-1}\). No two nonintegral high corrections can interact because \(M+1<2N\).

The remaining factors in \(K\) are \(U(Y)^{-1}\exp(E)\) where \(E=(u/p)((X+Y)^{p+1}-X^{p+1}-Y^{p+1}-X^pY-XY^p)\) is integral homogeneous of degree \(p+1\). Its exponential can first have a denominator at \(M\), too late after multiplication by \(T\). Its contribution to the integral baseline \(K_0=W_0(X+Y,X)U_0(Y)^{-1}\exp(E)\) may be read with the exponential truncated below \(M\). In particular \(K_0\) agrees with \(K\) through degree \(p+2\).

Extract \(X^{p^2}Y^{p+1}\) from the first-denominator correction to \(K\). The correction of \(U(Y)^{-1}\) has \(Y\)-degree at least \(N>p+1\), hence contributes zero. In the displayed derivative correction specialize \(S^{p^2}=X^{p^2}+Y^{p^2}\) in \(k[X,Y]\); the \(Y^{p^2}\) term has too high \(Y\)-degree. Thus this extraction reduces to \(-\bar\gamma[Y^{p+1}]\) of the ordinary \(X\)-derivative of the baseline, evaluated at \(X=0\). Differentiating the baseline factor \(\exp(E)\) itself cannot affect the answer: its derivative has order at least \(p\) and \(W_0\) has order two, exceeding degree \(p+1\). The integral baseline contributes zero to \(pK\) after reduction. We have proved
$$\boxed{\overline{p K_{p^2,p+1}}=-\bar\gamma\,\overline{K_{1,p+1}}
=\overline{K_{1,p+1}}.} \tag{7}$$
This is the full coefficient of the original weighted kernel; in particular it is not an estimate on an unweighted single summand.

## 5. The \(h=1\) transition vanishes by the actual Cartier-fixed differential

The other index at \(l=p\) is \(K_{p^2-1,1}\), integral by the prior theorem. We show that its reduction is zero. Write
$$B_1=\sum_Q a_Q L_Q,\quad L_Q=e_Q+(y-y(Q))/(x-x(Q)).$$
The \(Y\)-coefficient of \(K\) equals \(B_1(w(z))\), because the common \(\zeta_c\) contribution cancels by \(\sum a_Q=0\). At \(O\) the polar terms cancel, and \(B_1(O)=\sum a_Q e_Q=0\). These are the original two vanishings.

For the invariant differential \(\omega=dx/(2y)\), \(L_Q\omega=(1/m)d\log f_Q^m\), where
\(f_Q(z)=e^{-z\bar z_Q/A}\sigma(z+z_Q)/(\sigma(z)\sigma(z_Q))\) and \(m\) is a common prime-to-\(p\) multiple of the fixed old torsion orders. This rational logarithmic identity and integrality are also justified in 273e4dbb §2: \(f_Q^m\) is the normalized rational function with divisor \(m[-Q]-m[O]\). Hence Cartier fixes each reduced \(L_Q\omega\), as it fixes rational logarithmic differentials and \(1/m\in\mathbb F_p\). The actual weights lie in the Gaussian rationals (the finite character has values in the fourth roots of unity), so their reductions belong to \(\mathbb F_{p^2}\). Cartier is inverse-Frobenius-semilinear; it follows that \(C^2(B_1\omega)=B_1\omega\).

Use the formal parameter \(z_0=\ell_0(w)\) on the special fibre; it has integral linear coefficient 1. In this parameter \(\omega=dz_0\) to the precision required through coefficient degree \(p^2-1\), since the derivative of the omitted term \((\gamma/p)w^{p^2}\) is \(p\gamma w^{p^2-1}\) and disappears modulo \(p\), and the remaining omitted terms start too high. Also \(w(z)\) and \(w_0(z)\) agree below degree \(p^2\). Thus the coefficient \([z_0^{p^2-1}](B_1\omega/dz_0)\) is exactly the reduction of \(K_{p^2-1,1}\). On a perfect residue field the local Cartier formula twice gives
$$[z_0^{p^2-1}](B_1\omega/dz_0)
=\big((C^2(B_1\omega)/dz_0)(O)\big)^{p^2}=B_1(O)^{p^2}=0.$$
Consequently \(\overline{K_{p^2-1,1}}=0\). This uses the actual marked branch at the identity, not an unmarked field trace.

The complete carry formula at \(l=p\) is \(b_p=(p/u)^pK_{p^2,p+1}+(p/u)^{p-1}K_{p^2-1,1}\). Divide by \(p^{p-1}\), use (7) and the Cartier cancellation, and use \(\bar u^p=\bar u\) to obtain the middle equality of (1).

An explicit one-variable reading is also available. Set \(F(Y)=\sum a_Q f_Q(Y)\), \(G(Y)=\sum a_Q e_Q f_Q(Y)\). Both are regular by the two central cancellations. Direct differentiation of the original sigma quotient at \(X=0\), including the second Gaussian, gives
$$[X]K(X,Y)=Y\big(F'(Y)+\zeta_c(Y)F(Y)-G(Y)\big).$$
All necessary low coefficients are integral, and the contribution \([Y^p]F'= (p+1)[Y^{p+1}]F\) is to be interpreted with the correct outer factor: for \(K_{1,p+1}\) the derivative term is indeed \([Y^p]F'=(p+1)F_{p+1}\), not \(pF_p\). Therefore the safe exact formula is
$$K_{1,p+1}=[Y^p](F'+\zeta_c F-G).$$
No derivative term has been discarded; it does not in general vanish modulo \(p\).

## 6. Consequent Taylor constraint and limitations

For \(p\ge19\) use the full ca46b7ad truncation at \(l=p+1\) modulo \(p^p\), with both transition formulas (1). In \(k[Z]\),
\((Z)_{p-1}=(Z^p-Z)/(Z+1),\ (Z)_p=Z^p-Z,\ (Z)_{p+1}=Z(Z^p-Z)\).
The sum of the linear and quadratic coefficients is respectively \(0,-1,-1\). Thus if \(A_j=[Z^j]\mathcal R\),
$$ A_1+A_2\equiv \sum_{l=1}^{p-2}(s(l,1)+s(l,2))b_l-b_p-b_{p+1}\pmod{p^p}.$$
Under order at least four, \(A_1=A_2=A_3=0\). The original valuation bounds and the unitriangular change of basis through degree three give \(b_1,b_2,b_3\in p^4\mathcal O\), as in ca46b7ad §5. Hence the last identity of (1) kills \(b_{p+1}\) at this precision and the middle one gives (2). Together with the previous \(s(l,2)+s(l,3)\) congruence this specifies two combinations without the unknown \(b_{p-1},b_p\). We have not established the analytic order hypothesis anew or its converse.

The universal scalar and these marked carry formulas refine the previous full growing-tail results, not the other active session's pure-\(\psi^p\) row or its faithful tame trace. The method uses the formal inverse and sigma addition bands already credited in 273e4dbb to mother-topic R614/R616. No claim of repository-wide priority is made. The calculation of \(\bar\gamma=-1\) was also checked with exact binomial arithmetic at inert \(p<500\) for both \(d\); that check is not an input to any proof. No unreviewed external theorem or Lean assertion is used.

The outstanding mathematical step is still an upper valuation/nonvanishing result for the *specified original arithmetic readout* at infinitely many distinct primes. Knowing \(\lambda\ne0\) does not imply the relevant \(b_1/p\) or \(K_{1,p+1}\) nonzero, or prevent the true low Taylor combinations from vanishing. Neither a new successful research prime nor either Sha endpoint follows from this theorem.
