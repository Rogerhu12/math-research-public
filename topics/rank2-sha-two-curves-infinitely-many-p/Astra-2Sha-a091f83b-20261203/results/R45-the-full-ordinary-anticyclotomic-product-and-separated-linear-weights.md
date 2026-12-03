# R45. The original two-prime quadratic product detects the ordinary group at all precisions

**已证明（中间进展）。**

Take $d=137,219$, $K=\mathbf Q(i)$, and any sufficiently large split ordinary prime $p=\pi\bar\pi$, with primary generators. Use the actual Robert unit $R_d$ on $E_1$, the full integral cohomology class $Z_d^R$ of [the original Robert theorem](R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md), and its localization at $\bar\pi$. Put $T=T_\pi E_d$. The formal group here is the $\bar\pi$-line and $T$ is unramified. Denote $H^1(\mathbf Q_p,T)$ by $L_0$, and fix the two principal generators $1+p$ at $\pi,\bar\pi$, in that order. Let $X,Y$ be the corresponding augmentation parameters. Give the anticyclotomic quotient the orientation
$$
                X=(1+t)^{-1}-1,\qquad Y=t .
$$
The orientation has no effect on leading terms of order two.

### Three integral coefficients of the original class

Write $L$ for its full two-variable semilocal Iwasawa cohomology at $\bar\pi$. The residual invariant vanishings for $T,T^*(1)$ give a free local Iwasawa line and $L/IL=L_0$, $I=(X,Y)$; see [R40](R40-the-ordinary-whole-curve-robert-character-and-its-etale-isogeny-eigencondition.md). In particular
$$
 \operatorname{loc}_{\bar\pi} Z_d^R\equiv
                aX^2+bXY+cY^2\pmod {I^3L},\qquad a,b,c\in L_0 .       \tag{1}
$$
This definition uses $I^2L/I^3L=L_0\otimes I^2/I^3$, so it requires no choice of a lift of a local generator. The absence of lower terms, even integrally, is proved in R40 using the signed minors of [R34](R34-the-original-two-variable-cofactor-and-one-prime-quadratic-product.md). In fact if $\delta=\mathrm{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$, then $\operatorname{loc} Z_d^R\in I^{2+\delta}L$. Put $\nu^-=a-b+c$; it is the coefficient of $t^2$ in the actual anticyclotomic localization.

There is an exact equality of vectors $a=c$. More precisely, let $M$ be the single-prime Mordell–Weil height matrix for two independent rational points and the two identified conjugate $K$-CM lines, with the one-prime characters in common normalizations. With $J=M-M^t$ there holds
$$
        \det(J)\,c=\det(M)\,\nu^- ,\qquad
        \nu^-\ne0\quad\Longleftrightarrow\quad\delta=0.               \tag{2}
$$
The matrix for the opposite prime is $M^t$. Scalars or a sign common to both one-prime characters multiply both determinants by the same square.

Here is the comparison fixing the *same* direction-independent scalar in (2). Localize the integral relaxed complex from R34 and form the usual complex by adding the $\bar\pi$-localization row to its differential. The other $p$-prime is relaxed in this ordinary CM line and the non-$p$ local conditions are those of R34. The determinant of this square presentation equals $\operatorname{loc} Z_d^R$ times an invertible change of local basis, by R34's signed-minor identity. Thus in a basis of $L$ it generates the two-variable characteristic ideal of the ordinary dual: the complex has precisely this torsion module in degree two by Poitou--Tate and no generic kernel, since its nonzero anticyclotomic characteristic specializes nontrivially. Equivalently this is the two-variable AH comparison for the same local Robert class. The dual line and the inverse tautological action may invert both generators and conjugation may exchange them; neither operation changes the equality of pure coefficients or the anticyclotomic determinant below.

Perrin–Riou, *Arithmétique des courbes elliptiques et théorie d'Iwasawa*, V.17 and the complete height pencil on printed pp. 118–119, gives a single nonzero scalar times $\det(s\mathcal M+s^*\mathcal M^t)$ as the homogeneous term of degree $2+\delta$ for the full two-variable ordinary characteristic. This allows that homogeneous term to vanish identically in higher rank. The two local Leopoldt hypotheses on p. 96 hold in these abelian CM towers. The [complete Selmer comparison and transfer to both actual curves, §4](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md) verifies the two usual local conditions and that the rank of each full CM line is $2+\delta$. The corresponding full-rank formula, the equal normalizations, and its change of variables are written out in [the original calculation, §3–4](../../../rank2-sha-infinitely-many-p/results/R40-anticyclotomic-second-coefficient-and-full-selmer.md). For the principal generators chosen above $X=(1+p)^s-1,Y=(1+p)^{s^*}-1$; change of variables in degree two contributes one common $\log(1+p)^{-2}$. A unit comparison of two full two-variable functions changes their first nonzero homogeneous term only by its constant. When $\delta=0$ the full $\mathcal M=M$ on the Mordell–Weil basis; comparing both pure terms and $(s,s^*)=(-1,1)$, in homogeneous coordinates, gives $a=c$ and (2). The alternating determinant is nonzero by the two-curve transfer in the cited §4, from the generalized-Jacobian proof on the independent rational points. When $\delta>0$ the three coefficients in (1) are zero, proving both equalities also in this case. The integral equality $a=c$ follows from the rational one since $L_0$ is free of rank one over $\mathbf Z_p$.

Keep the unnormalized Teichmüller sums, the primitive generating frames and the coefficient descent of the all-depth one-prime calculation, [R44](R44-the-all-depth-ordinary-product-and-exact-canonical-lift-ramification.md), commit `14bfe8b980a751b5a0bbde06458a95dec4b8e146`. With its pure formal coefficient $\nu_d$ one has
$$
        c=(1-\chi_d(p)/c_\pi)\nu_d,\quad
        \boxed{\ \nu^-=2(1-\chi_d(p)/c_\pi)\nu_d-b\ },\qquad
          c_\pi=\pi\in\mathbf Z_p^\times.                             \tag{3}
$$
Indeed $X=0$ takes the full norm over the opposite primitive coordinates, and R44 computes the entire Euler factor $1-\chi_d(p)c_\pi^{-1}[\langle c_\pi\rangle]^{-1}$ before augmentation. It is a unit. Formula (2) describes the precise role of the one-prime height determinant in replacing $\nu^-$ by this pure class.

### A product involving only one linear weight in each of the two variables

Put $h\ge1,m=h+1,N=p^h$. Decompose the actual diagonal ray generator of R28, namely the $p$-part of $\beta/(\bar\lambda d p^m)$, as $P+Q$ into its primitive formal and étale coordinates. This includes the inverse cross multipliers $[\pi^{-m}]$ and $[\bar\pi^{-m}]$ of the rectangle in R44. For $u\in(\mathbf Z/p^m)^\times$ write $i(u)=\log_p\langle u\rangle/\log_p(1+p)\bmod N$. Put $B(j)=(j+2)(j+1)/2$. In the local splitting field of the markings, both coordinates and the mod-$N$ Tate twist, form
$$
 \begin{split}
  D_h^-&=\prod_{u,v\in(\mathbf Z/p^m)^\times}
       R_d([u]P+[v]Q)^{\,u^{-1}B(i(u)-i(v))},\\
  D_h^{11}&=\prod_{u,v\in(\mathbf Z/p^m)^\times}
       R_d([u]P+[v]Q)^{\,u^{-1}i(u)i(v)} .                            \tag{4}
 \end{split}
$$
Both are well defined modulo $N$-th powers. Any larger field obtained by adjoining extra *unramified* markings is allowed. More precisely, choose $K_h/\mathbf Q_p$ unramified containing the tame markings, the entire étale $E_1[\pi^m]$, and trivializing $T/p^h$. Put $L_h=K_h(E_1[\bar\pi^m])$, which contains $\mu_{p^h}$. Use compatible $\zeta_{p^h}$, the chosen inverse $\bar\pi$-Tate frame $t_h^*$, and $t_h=\zeta_{p^h}\otimes t_h^*$ for $T/p^h$. In these frames,
$$
   \operatorname{Kum}(D_h^-)\otimes t_h^*=
        \mathrm{res}_{L_h}(\nu^-\bmod p^h),\qquad
   \operatorname{Kum}(D_h^{11})\otimes t_h^*=
        \mathrm{res}_{L_h}(b\bmod p^h).                               \tag{5}
$$
No pure Euler multiplier occurs in (5) because the original full rectangle is used. Its norm normalization on the diagonal is $\chi_d(p)^{2m}=1$.

To verify this, use the presentation of $Z^R$ at the full principal rectangle of degree $N^2$ in R28. Its restriction to the ray splitting field is the Kummer product over the two tame unit factors. The normalized corestriction $|G_d|^{-1}\operatorname{cor}$ of R28, followed by restriction, cancels the tame $d$ factor: it acts on $R_d$ and on the inverse Tate basis by the same quadratic sign. Thereafter an element with formal multiplier $u$ and étale multiplier $v$ acts on the twisted input with the single exponent $u^{-1}$. This gives the indicated raw sums with no $(p-1)^{-1}$. Restricting global corestrictions to the chosen completion accounts for all global translates, including those permuting primes above $\bar\pi$.

For a weight $w(j,k)$ on the principal rectangle, act by $\sum w(j,k)\gamma_Y^j\gamma_X^k$, following by restriction to the splitting field. Multiplication by $Y$ on this sum is the backward difference $w(j-1,k)-w(j,k)$; the corresponding statement holds for $X$. Since all polynomial weights in (4) are periodic modulo $N$, one may take their differences across the endpoints. For $B(j-k)$ the $Y^2,XY,X^2$ differences are respectively $1,-1,1$. For $jk$ these differences are $0,1,0$. All differences of total degree three vanish. Apply (1) before taking these differences. The constant coefficient array $1$ is the norm operator on the full rectangle. On specialization of any lift of a coefficient of (1), this norm is restriction after corestriction to the augmentation, and so gives the restriction of that specific coefficient in $L_0/p^h$. This proves (5), also for the local module induced from several primes; it is just the semilocal restriction–corestriction identity. The central Frobenius fixing the formal tower acts on $T/p^h$ by $\eta$, where $\eta\not\equiv1\bmod p$; the proof of R44 gives injectivity of restriction to $L_h$ at *every* precision. Therefore
$$
 \begin{split}
 \Sha(E_d/\mathbf Q)[p^\infty]\text{ is finite}
 &\Longleftrightarrow D_h^-\notin(L_h^\times)^{p^h}
                    \text{ for some finite }h,\\
 &\Longleftrightarrow \nu_d\ne0\text{ or }
                   D_h^{11}\notin(L_h^\times)^{p^h}
                    \text{ for some finite }h .                        \tag{6}
 \end{split}
$$
For the second equivalence, if $\delta>0$, all three coefficients (1) vanish. If $\delta=0$, then (2) and (3) show that at least one of $\nu_d,b$ is nonzero. In particular even when the pure-axis height determinant vanishes, the *separated* linear weights in $D_h^{11}$ detect the full usual finiteness at some precision.

For $D_h^-$ the construction of the whole-curve Lang character of R44 applies to $G=R_{d'}$ verbatim with $\nu^-$ in place of $\nu_d$ and with the raw pure factor $\chi_d(p)^{h+1}$ removed, precisely by (5). Specifically the closed-point value at $z\in U(k_{h,s})$, in its canonical CM torsion lift, is
$$
 \eta^h(\eta-1)\operatorname{Tr}_{K_{h,s}/\mathbf Q_p}
          \left(\beta_h^-\log_p G(\widetilde z)/p\right)\pmod{p^h},
 \qquad \sigma\beta_h^-=\eta^{-1}\beta_h^- .
$$
Here $\beta_h^-$ is the integral trace-pairing representative of $\nu^-\bmod p^h$ over $K_h$. The test function, connected Lubin–Tate uniformizer, compatible étale lifts and all their norm laws are exactly those of R44; they are independent of which base-field cohomology class supplies the Hilbert character. With $v=\mathrm{ord}_p(\nu^-)$, all marked inertia groups are trivial for $h\le v$ and have largest break $p^{h-v}-1$ for $h>v$. Thus the all-depth family on the single fixed marked curve detects usual finiteness in both directions, even when the pure source at every depth is zero.

Finally the signed square identity of [R49](../../Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md), with the unit reference and the exact order assertion of #17 R9 cited above, gives $\nu^-\ne0$ if and only if $K_\theta'(0)\ne0$. [R52](../../Astra-TwoSha-421b40c0-20261203/results/R52-original-ordinary-logarithmic-slope-as-one-holomorphic-cm-tangent.md) identifies that signed derivative in its Igusa frame. This comparison is of zero loci and makes no equality of independently normalized periods. No argument here proves that either original mixed-linear or pure coefficient is nonzero for infinitely many study primes.

[Perrin–Riou, Mém. SMF 17 (1984), Chapter V](https://www.numdam.org/article/MSMF_1984_2_17__1_0.pdf) · [Agboola–Howard, Ann. Inst. Fourier 56 (2006), §§2.2–2.4](https://doi.org/10.5802/aif.2206).

