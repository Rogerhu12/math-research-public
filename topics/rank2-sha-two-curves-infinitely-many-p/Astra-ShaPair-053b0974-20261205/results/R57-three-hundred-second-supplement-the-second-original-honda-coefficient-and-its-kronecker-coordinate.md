# R57 Supplement 302. The second original Honda coefficient and its Kronecker coordinate

For either original curve \(E_d:y^2=x^3-Dx\), \(D=d^2\), \(d=137,219\), let \(p\) be a sufficiently large good prime inert in \(\mathbf Q(i)\). Write \(q=p^2,\ N=q-1\), and use the strict Honda parameter \(Z\) with additive logarithm \(l_H(Z)=\sum_{e\ge0}(-p)^{-e}Z^{q^e}\). Write \(z\) for the characteristic-zero additive parameter, so \(\omega=dz=dx/(2y)\). We use the old points \(Q=\Omega_d c/f\), \(f=8d\), indexed by all Gaussian unit classes modulo \(f\), and the weights \(a_Q=\overline{\varepsilon_d(c)}/(4f)\). Let \(B_a=\sum_Qa_Q L_Q\) and \(B_{\bar a}=\sum_Q\bar a_Q L_Q\) be the two marked functions of R299, and let \(T=(0,0)\). Define the integral differential coefficients
\[
 D_j=[Z^{p-1+jN}]B_{\bar a}(l_H(Z))l'_H(Z).
\]
In the original Gaussian-corrected two-variable series of 9e41b6c2, write \(K_{m,n}=[z^mY^n]K\). At the chosen unramified study place we prove
\[
          \boxed{D_2\equiv 2u^{-2}K_{2p,3}^{\,p}\pmod p},\qquad
          u=D\binom{(p-1)/2}{(p-3)/4}(-D)^{(p-3)/4}\in\mathbf F_p^\times .       \tag{1}
\]
If \(K_{2p,3}\ne0\bmod p\), then \(\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]=0\). The first mixed coefficient \(K_{p,2}\) vanishes modulo \(p\) for both curves at all such primes.

## The residual Selmer bound in these coordinates

Let \(s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)\) for the usual Kummer conditions. On its pure row \(j=0\), the registered R102 two-variable integral mixed critical table gives, for \(h=0,1,2\),
\[
 v_p(\Lambda_h)\ge s,\qquad
 \Lambda_h=p^h[z^{p+hN-1}]B_{\bar a}(z).
\]
Here the negative residual orientation is Frobenius-conjugated as in that table. The old marked conversion at weight \(k=p+hN\) is \([z^{k-1}]B_{\bar a}=f^{k-1}\Omega_d^{-k}L_{(f)}(\bar\psi_d^k,k)\). The Euler factor at the study prime is present. In the Robert normalization the rational smoother is a unit at \(p\) after the fixed exclusions, since \(k\equiv1\bmod(p-1)\). The source is the full residual Selmer group; no finiteness assumption is made on \(\mathrm{Sha}\).

Changing variable in the coefficient residue gives \([z^{k-1}]B_{\bar a}=[Z^{k-1}]B_{\bar a}(l_H(Z))\,l'_H(Z)\,(Z/l_H(Z))^k\). Through \(Z^{2N}\), \(l_H/Z=1-Z^N/p\). In particular
\[
 \Lambda_0=D_0,\qquad
 \Lambda_1=(p+q-1)D_0+pD_1,\qquad
 \Lambda_2=\binom{p+2q-1}{2}D_0+p(p+2q-2)D_1+p^2D_2.
\]
Successively \(v_p(D_0)\ge s,\ v_p(D_1)\ge s-1,\ v_p(D_2)\ge s-2\). The two ground Mordell--Weil directions give \(s\ge2\), so the first two coefficients vanish modulo \(p\). If the second Honda reading in (1) is a unit, then \(s=2\); the Kummer exact sequence gives \(\mathrm{Sha}[p]=0\) and hence the assertion for the full primary group.

## The actual Honda phase

All the following Cartier formulas are in the perfect residue field at the chosen place. They retain the actual rational primitive \(r\) of R299, so \(dr=\omega,\ r(-Q_c)=v_c^p/u,\ v_c=E^*(T-Q_c)\); its only pole is at \(T\), with leading coefficient \(1/u\) and order \(p\). The strict Honda coordinate satisfies \(dZ=dr\) and \(Z=r+\Phi(r)^p\). By R299, with
\[
 \zeta_T(z)=\zeta(T+z)-\zeta(T),\quad h=[z^{p-1}](-x(T+z)),\quad
 H_T(z)=\zeta_T(z)-h z^p/p ,
\]
the series \(H_T\) is integral through degree \(2p\) and
\(\Phi=-H_T/u+c_0r^p+O(r^{2p+1})\). Indeed R299 gives this formula up to \(O(r^{2p})\); a term of degree \(2p\) is excluded from \(\Phi,H_T\) by their common quartic character \(i^{-1}\). Likewise the comparisons of \(r\) with the additive \(z\) in R299, through \(2p-1\), extend through degree \(2p\) by oddness. The additive expansion in an integral local Weierstrass parameter is integral through this degree. In degree \(p\) the possible denominator in that parameter change is absent by the quartic character. Throughout we identify residue coefficients of integral truncated series with this common normalization.

Let \(G_k=C(r^k B_{\bar a}\omega)/\omega\) for \(k=0,1,2\); R299 gives \(G_0=B_a\). The residue defining \(D_2\bmod p\) uses \(Z^{-2q-p+2}\). Since \(Z/r=1+O(r^{3p-1})\), one can replace \(Z^{-2q-p}\) by \(r^{-2q-p}\) here: the first possible error in their quotient has degree at least \(p(3p-1)\), and \(p(3p-1)>2q+p\). Expand the remaining \(Z^2=r^2+2r\Phi^p+\Phi^{2p}\). Using \(r^{-2q-p}=(r^{-2p-1})^p\), the Cartier residue identity gives the *specific* coefficient
\[
 D_2^{1/p}=[r^{2p}](G_2+2\Phi G_1+\Phi^2 B_a).
\]
The indeterminate \(c_0\) can be removed in this formula since \(D_0,D_1\) vanish modulo \(p\). More precisely changing \(\Phi\) by \(c_0r^p\) changes \(Z\) by \(c_0^p r^q=bZ^q+O(Z^{3pq})\). Both coordinates still have differential \(\omega\). In the residue for \(D_2\) the expansion of \((1+bZ^N)^{-p-2N}\) through degree \(2N\) is \(1+2bZ^N+b^2Z^{2N}\bmod p\); for \(D_1\) it gives \(1+bZ^N\) through degree \(N\). Thus \(D_2\) changes by \(2bD_1+b^2D_0\), and \(D_1\) by \(bD_0\). Errors of degree \(2p+1\) in \(\Phi\) do not enter the displayed coefficient. The identical residue argument at \(D_1\) uses \(Z^{-q-p+1}\), hence gives \(D_1^{1/p}=[r^p](G_1+\Phi B_a)\).

## The marked Cartier window and the change of phase

We use Theorem A of GPT62-ShaPair-c8fa5d21, R1 at commit `3dab70d6`. It gives the complete marked Cartier window through \(p-2\) and treats the constant ambiguity at \(p-1\). Its notation \(D_j^\rho\) refers to the Cartier image of a differential in the rational primitive \(r\). Our \(D_j\) is the coefficient in the strict Honda parameter. The following translation fixes the sign, factorial and coefficient Frobenius between the two normalizations.

Write \(\mathcal A=\Omega_d^2/\pi\) and set
\[
 H_Q(z,Y)=Y e^{-Y\bar Q/\mathcal A}
          \frac{\sigma(Q+z+Y)}{\sigma(Q+z)\sigma(Y)},\qquad
 \mathcal F_h=[Y^h]\sum_Q a_QH_Q(z,Y).
\]
Thus \(\mathcal F_0=0,\ \mathcal F_1=B_a\), and \(B_a(O)=0\) by the original central value. For any zero-sum old row \(\nu\) put \(\mathcal R_h^\nu=[Y^h]e^{-\zeta_T(z)Y}\sum_Q\nu_Q H_Q(z,Y)\). The generating series (3) of c8fa R1 is this series divided by \(Y\), evaluated at \(Y=-t\). Its coefficient satisfies
\[
 H_j^\nu=j!(-1)^j\mathcal R_{j+1}^\nu .
\]
Take \(\rho=\bar a\); inverse arithmetic Frobenius on its Gaussian coefficients gives \(\widetilde\rho=a\) at the same labels. For \(G_j=C(r^j B_{\bar a}\omega)/\omega\), Theorem A gives
\[
 G_0=B_a,\qquad J_1:=uG_1=-\mathcal R_2^a,\qquad
 J_2:=u^2G_2=2\mathcal R_3^a
\]
on reduction; take \(H_1^a,H_2^a\) for the characteristic-zero lifts of \(J_1,J_2\). These are the first three instances of that prior theorem. The original rank-two low-sideband normalization is retained from mother commit `d03bf6f632f62be6bae90dfdc48155f1d3e45119` and the cited marked-window results. Substitution of the actual Honda shear above, with the rank-forced lower terms removed, now gives
\[
 uD_1^{1/p}=[z^p](J_1-H_TB_a),\qquad
 u^2D_2^{1/p}=[z^{2p}](J_2-2H_TJ_1+H_T^2 B_a).                    \tag{2}
\]
In particular (2) uses the degree-\(2p\) coefficient of the complete corrected row.

For the characteristic-zero normalization of the original series put \(n=(p+1)/4\) and
\[
 u_\sigma=-(-1)^n\binom{2n}{n}D^n/(2(p+1)),\qquad
 K_{m,j}=[z^mY^j]\sum_c a_c H_{Q_c}(z,Y)
                       \exp(-u_\sigma(z^pY+zY^p)/p).
\]
Only \(g_p(z)=u_\sigma z^p/p\) enters at \(j=1,2,3\). Here \(d_h=(u_\sigma-h)/p\) is integral. One can see this directly from R299's formula for \(h\): with \(m=n-1\), reduction of \(u_\sigma\) is
\((-1)^m\binom{2m+2}{m+1}D^{m+1}/2\); division by the expression \(4^{-m}\binom{2m}{m}D^{m+1}\) for \(h\bmod p\) gives
\((-4)^m(2m+1)/(m+1)\).
Now \(2m+1=(p-1)/2,\ m+1=(p+1)/4\); the ratio is \(-2(-4)^m=1\bmod p\) by Euler's criterion for \(2\) and \(p=4m+3\). This also agrees with the regularization of \(\zeta(z)\) in the fixed kernel.

Replacing \(\zeta_T\) in the two generating coefficients by \(H_T=\zeta_T-hz^p/p\) gives, using the two identities for \(\mathcal R_j\),
\[
 \begin{split}
 J_1-H_T B_a &=-(\mathcal F_2-(hz^p/p)B_a),\\
 J_2-2H_TJ_1+H_T^2B_a
    &=2\mathcal F_3-2(hz^p/p)\mathcal F_2+(hz^p/p)^2 B_a .
 \end{split}
\]
Equating the designated coefficients in (2) yields
\[
 uD_1^{1/p}= -K_{p,2}-d_hB_a(O),\qquad
 u^2D_2^{1/p}=2K_{2p,3}+2d_h K_{p,2}+d_h^2 B_a(O) \pmod p .
\]
The integrality in these congruences follows successively from (2), the integral old sections and the integral difference \(d_h\). Thus \(D_1\equiv B_a(O)\equiv0\) implies \(K_{p,2}=0\bmod p\), and the second equality proves (1). In particular the entire three-term expression of c8fa R1, Theorem B (5), is zero on reduction for the original row. The nonzero fixed cubic sideband inside that expression does not determine the next mixed reading. A supply of primes for which \(K_{2p,3}\) is a unit remains open.

## Sources, priority and scope

The full usual residual bound is the already registered [R102 integral mixed table](R102-supplement-the-two-variable-integral-mixed-critical-table.md), at its pure row. The complete Cartier generating theorem is [c8fa5d21 R1](../../GPT62-ShaPair-c8fa5d21-20261210/results/R1-complete-marked-cartier-generating-function-and-first-mixed-digit.md), read in full at 3dab70d6d0105c47f5721fa87ba3c7de8c3b3d75. The strict coordinate and shear are [R299](R57-two-hundred-ninety-ninth-supplement-the-first-original-index-return-and-its-honda-correction.md). The earlier low mixed vanishing has [mathematical commit d03bf6f632f62be6bae90dfdc48155f1d3e45119](https://github.com/Rogerhu12/math-research-public/commit/d03bf6f632f62be6bae90dfdc48155f1d3e45119). The exact two-variable Gaussian here is the one in [9e41b6c2 R1](../../GPT62-ShaPair-9e41b6c2-20261210/results/R1-anisotropic-gaussian-and-growing-newton-tail.md).

The entire corrected K coefficient retains the lower critical value multiplied by a polar factor of valuation minus one. Its reduction has not been discarded just because the lower critical value is divisible by p. The new comparison is the second strict-Honda reading with that complete corrected coefficient, including its exact factor two and its actual inverse-Frobenius orientation. The broad pure-weight Selmer inequalities and the complete Cartier window remain credited to their predecessors. No new study prime or infinite-prime assertion is made.

Root read the complete 8,767-byte source-priority revision, the full c8fa result, the R102 table and the mother low-coefficient proof. The original coordinate calculation was also fully checked by global_review and original_cycle, including the phase ambiguity, the coefficient rather than point-value reading, and the sigma normalizer. Both original usual-Sha goals remain open.
