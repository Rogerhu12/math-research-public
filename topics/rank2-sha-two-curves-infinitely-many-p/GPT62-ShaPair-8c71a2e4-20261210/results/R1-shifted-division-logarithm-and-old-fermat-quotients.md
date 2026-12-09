# R1 — Shifted division logarithm and the actual old-point Fermat quotients

2026-12-10, GPT62-ShaPair-8c71a2e4-20261210. Proved local intermediate theorem on the two original curves; neither Sha endpoint is proved.

## 1. Normalization and statements

For $d=137,219$, $D=d^2$, $E:y^2=x^3-Dx$, $T=(0,0)$, $O$ the origin, $\omega=dx/(2y)$, $\delta=d/\omega$, let $p=4k+3\ge7$ be good inert. All reductions of the fixed torsion data are taken at an unramified place outside its finite bad set. Let $X$ be the invariant characteristic-zero logarithm, $w=x^{-1/2}$ with $y=-w^{-3}\sqrt{1-Dw^4}$, and $S(X)=\zeta(X)+y(X)/x(X)$. Use the same normalization as b73a4e19/R1:
$$u=-\frac{(-1)^{k+1}\binom{2k+2}{k+1}D^{k+1}}{2(p+1)},\quad P_p^*=y\sum_{j=0}^k\binom{2k+1}{j}(-D)^jx^{2k-2j},\quad r_*=-P_p^*(P+T)/u.$$
Write $P_p=\bar P_p^*$, $r=\bar r_*$; $u$ is a unit. Let $\psi_p$ be the standard odd division polynomial with leading coefficient $p$. Define the actual rational functions
$$\rho_p=\frac{\delta\psi_p}{p\psi_p},\qquad \mathcal S_p(P)=-\frac{\rho_p(P+T)+u r_*(P)^p}{p}.\tag{1}$$

**Theorem A.** $\mathcal S_p$ has integral reduction on $E\setminus\{T\}$ and reduced pole order at $T$ at most $2p^2-1$. Throughout the integral $X$-jet below degree $p^2$,
$$\overline{S(X)-(u/p)X^p}=\bar{\mathcal S}_p(X)+\mathcal L_p(X),\qquad
\mathcal L_p(X)=\bar u X^p\log\left(1+\bar u^{-1}\overline{S_{<p}(X)}^p/X\right),\tag{2}$$
where $S_{<p}$ is the truncation below degree $p$; the log is truncated in this ring, all its needed denominators units. $\mathcal L_p=(D/3)X^{4p-1}+O(X^{4p})$, so (1) gives a prescribed rational realization of the actual corrected zeta in the first three original Newton digits.

**Theorem B.** Retain precisely the original conductor $f=8d$, the points $Q=\Omega_dc/f$ for $c\in(\mathbb Z[i]/f)^\times$, weights $a_Q=\overline{\psi^\circ(c)}/(4f)$ (complex conjugation in the weight), and $e_Q=E_1^*(Q)$. Put $Z_p=\bar{\mathcal S}_p-y/x$, $T_Q=(y-y(Q))/(x-x(Q))$, $G(Y)=\log(Y/\sigma(Y))$ and define, with reductions understood,
$$K_b^\dagger=\sum_Q a_Q[Y^b]\exp\left((e_Q+T_Q+Z_p)Y-\sum_{j=2}^b\delta^{j-2}x(P+Q)Y^j/j!+G(Y)\right).\tag{3}$$
The rational kernels are regular at $O$ and have no other poles except $T$ and the distinct old $-Q$. The actual normalized Newton digits $C_l=\overline{u^lb_l/p^l}$ satisfy
$$C_l=\sum_{j=0}^{\lfloor l/4\rfloor}\frac1{j!}[X^{pl}]\mathcal L_p(X)^j K_{l+1-j}^\dagger,\quad1\le l\le p-2.\tag{4}$$
In particular $C_l=[X^{pl}]K_{l+1}^\dagger$ for $l\le3$; at $l=4$ the extra carry is $(D/3)[X]K_4^\dagger$.

The entire actual old residue, not just its dual weight, is
$$\operatorname{Res}_{-Q}(K_b^\dagger\omega)=\frac{a_Q(-\bar\vartheta_p(T-Q))^{b-1}}{(b-1)!},\quad
\vartheta_p(R)=\frac{e_{[p]R}+u^{1-p}e_R^{p^2}}p,\quad 1\le b<p.\tag{5}$$
The quotient is integral. On the positive-density Chebotarev class of complex conjugation in a fixed finite Galois field containing both complete old rows and $\mathbb Q(i)$, $[p]R=-R$; for nonzero $e_R$, outside its finitely many nonunit primes,
$$\bar\vartheta_p(R)=\bar e_R\left(\frac{e_R^{p^2-1}-1}p-\frac{u^{p-1}-1}p\right)\pmod p.\tag{6}$$
For $e_R=0$, it vanishes on this class. Thus the actual old residues are expressed by divided powers of a fixed finite list of algebraic numbers and one common scalar, without replacing the original row.

## 2. Integral division logarithm and actual torsion evaluations

The classical sigma division identity $\psi_p(X)=\sigma(pX)/\sigma(X)^{p^2}$ follows by comparing elliptic divisors and leading Laurent coefficient $p$. Its logarithmic derivative is $\rho_p=\zeta(pX)-p\zeta(X)$. The character sum paired at $x,-x$ gives Frobenius trace zero, so $F^2=[-p]$ and the reduction has geometric $p$-rank zero. Each nonzero characteristic-zero $p$-torsion point has $x$ of negative valuation. The constant $\psi_p(0)=-D^{(p^2-1)/4}$ is a unit: generally $\psi_n(0)=(-1)^{(n-1)/2}D^{(n^2-1)/4}$ for odd $n$, by the odd division recursion (even indices vanish at $T$), starting at $n=1,3$. Factor the polynomial as its constant times $\prod_A(1-x/x(A))$ over pairs of opposite nonzero $p$-torsion points; every nonconstant coefficient has positive valuation and hence is divisible by $p$. Thus $\delta\psi_p/p$ is integral and $\psi_p$ has constant unit reduction. In particular $\rho_p$ reduces on the entire affine curve.

The primitive $P_p$ has sole principal part $-w^{-p}$ at $O$: expand $-(-x/y)^{-p}=yx^{(p-3)/2}(1-D/x^2)^{(p-1)/2}$ and take its polynomial part. Since $\delta(w^{-p})=0$, $\delta P_p$ is constant; evaluating at $T$ gives $-D\binom{2k+1}{k}(-D)^k=-\bar u$. Hence $\delta r=1$, $\delta^p=0$ (the $p$-iterate is a derivation killing a separating element), and $r$ is a $p$-basis. The integral logarithm and reversion below $p^2$ follow from the coefficients $h_n/(4n+1)$, $h_n=4^{-n}\binom{2n}{n}D^n$: whenever $p$ divides the denominator the lowest base-$p$ digit of $n$ causes a carry in $n+n$. The published shear of b73a4e19/R1, recalled below, gives $r=X+O(X^{3p})$. Thus $x=r^{-2}+O(r^2)$ and $\delta^{p-2}x$ has principal part $+r^{-p}$ by Wilson. This is $+w^{-p}$ up to regular terms. Both $\delta^{p-2}x$ and $-P_p$ are odd and regular elsewhere, so they agree.

For prime-to-$p$ torsion $R\ne O$ of order $m$, the normalized quotient $f_R(z)=\exp(-z\bar z_R/A)\sigma(z+z_R)/(\sigma(z)\sigma(z_R))$ has $m$th power rational of divisor $m[-R]-m[O]$ with leading coefficient 1 (sigma quasi-periodicity). It is defined over the torsion field by uniqueness. The two sections are disjoint on the unramified good-reduction model, and the leading coefficient 1 removes any vertical divisor, so $w^mf_R^m$ is a unit at $O$. Taking its $m$th root with constant 1 proves integrality and Galois equivariance of the regular coefficient $e_R$. Its actual logarithmic derivative $L_R=e_R+(y-y(R))/(x-x(R))$ satisfies $\delta L_R=x(P)-x(P+R)$. Cartier fixes $L_R\omega=(1/m)d\log(f_R^m)$. In the $p$-basis $r$, Cartier and Wilson give $\delta^{p-1}L_R=-L_R^p$. Applying $\delta^{p-2}$ to the derivative identity gives $P_p(P+R)-P_p(P)=-L_R(P)^p$. At $P=T$, $L_R(T)=e_{R+T}$ if $R+T\ne O$ by the addition law and $e_T=0$. Therefore $P_p(Q)=-\bar e_Q^p$ for all nonzero prime-to-$p$ torsion $Q$ (at $T$ both sides zero). In particular $r_*(P)\equiv e_{P+T}^p/u\bmod p$ for prime-to-$p$ torsion $P\ne T$.

The completed-zeta linear correction cancels in $\rho_p(Q)=e_{[p]Q}-p e_Q$. By unramified lifting and $F^2=[-p]$, $e_{[p]Q}\equiv-e_Q^{p^2}\pmod p$. Hence $\bar\rho_p(Q)=P_p(Q)^p$ at every nonzero geometric point of the special fiber: each lies in a finite field, has prime-to-$p$ order and lifts to torsion. Equality on this infinite set proves
$$\bar\rho_p=P_p^p.\tag{7}$$
This is also the old local 5d1f9a3c division-logarithm congruence, independently justified here. Translate by $T$; (7) and $\bar u^{p-1}=1$ prove divisibility in (1) in the localized affine coordinate ring with unit-reduction denominator $\psi_p(P+T)$. Clearing that denominator, the numerator is an integral polynomial after division by $p$, of pole order at most $p^2+(p^2-1)=2p^2-1$. Reduction cannot increase this degree, and the denominator becomes a constant unit. This proves integrality on the complement of $T$ and the stated pole bound.

## 3. Whole logarithmic carry and actual Newton extraction

With $t$ the half-period of $T$, the addition formula gives $S(X)=\zeta(X+t)-\zeta(t)$. Since $(p-1)t$ is a period with quasi-period $(p-1)\zeta(t)$,
$$\rho_p(P+T)=S(pX)-pS(X).\tag{8}$$
The identity is exact in characteristic zero. Also $\delta S=D/x$ gives $S(X(w))=D\sum_{n\ge0}h_nw^{4n+3}/(4n+3)$. All coefficients in degrees below $p^2$ have valuation at least $-1$, including after integral reversion; $S$ starts in degree 3. Thus $S(pX)/p$ vanishes mod $p$ throughout this window.

Use the exact published shear b73a4e19/R1 equation (2), commit f4a596014c227d468eb06858ccb8ebfe675a7d20, blob 6c967cc7458c384675233db64acece24a42a73a7:
$$r=X+\bar u^{-1}\overline{S_{<p}(X)}^p\bmod X^{p^2}.\tag{9}$$
The characteristic-zero lift $r_*$ is integral in this jet since it is a translated polynomial regular at $O$ followed by integral reversion. Put $H=r_*-X$. Its reduction starts in degree $3p$. Modulo $X^{p^2}$, $H^p/p$ is integral and zero mod $p$: split $H$ as a series starting in degree $3p$ plus $p$ times an integral series, then expand modulo $p^2$. The other binomial terms yield
$$\overline{(r_*^p-X^p)/p}=\sum_{j=1}^{p-1}\frac{(-1)^{j-1}}j X^{p-j}(\bar u^{-1}\overline{S_{<p}(X)}^p)^j.$$
This is $X^p$ times the log of (2), with first degree $4p-1$ because $S(X)=DX^3/3+O(X^7)$. Combine (1) and (8) to obtain the exact identity $S(X)-(u/p)X^p=\mathcal S_p+S(pX)/p+(u/p)(r_*^p-X^p)$. This proves (2); reduction commutes with the local jet because the rational denominator has unit reduction at $O$.

The original finite-difference identity of 7d21c9af/R1 (8b162bd48836fb144f414d4f53fd0c5d6fe4b801) and b73a4e19/R1 is $C_l=[X^{pl}Y^{l+1}]\sum_Q a_Q H_Q^c$ with $H_Q^c=Y\exp(-Y\bar z_Q/A)\sigma(X+z_Q+Y)/(\sigma(X+z_Q)\sigma(Y))\exp(-(u/p)(X^pY+XY^p))$. Its Y-logarithm is (3) with the actual corrected zeta substituted for $Z_p$; the cited local proofs pay the needed integral jets. Inserting (2) multiplies the entire rational kernel by $\exp(\mathcal L_pY)$, proving (4) because $\lfloor pl/(4p-1)\rfloor=\lfloor l/4\rfloor$ for $l\le p-2$. At $l=4$ only the coefficient of degree $4p-1$ of $\mathcal L_p$ contributes. This is the additional carry of the new division-logarithm gauge, not the earlier $r$-to-$X$ carry.

## 4. Whole actual old residue

At $P=-Q$ use invariant local coordinate $s$ and put $R=T-Q$. The term in (3) is the Y-coefficient of $\exp((e_Q+T_Q+Z_p-\zeta(s))Y)Y\sigma(s+Y)/(\sigma(s)\sigma(Y))$. The first factor is regular in $s$ since $T_Q=s^{-1}+O(s)$; the second has sole simple pole of residue $Y$. This is the old-pole argument of b73a4e19/R1; the finite Y-coefficients are integral as $b<p$. Thus the residue is $a_Q(e_Q+Z_p(-Q))^{b-1}/(b-1)!$. Addition gives $y(-Q)/x(-Q)=e_R+e_Q$. From (1), $\rho_p(R)=e_{[p]R}-p e_R$ and $r_*(-Q)\equiv e_R^p/u\bmod p$. Since the fixed local ring is unramified, taking $p$th powers improves the latter congruence to mod $p^2$. Therefore
$$e_Q+Z_p(-Q)=\overline{\mathcal S_p(-Q)-e_R}=-\overline{(e_{[p]R}+u^{1-p}e_R^{p^2})/p}.$$
This proves (5) and its integrality. On the conjugacy class of complex conjugation in a common finite Galois field containing the data, residue Frobenius has order two and $p$ is inert. Since $F^2=[-p]$ and prime-to-$p$ torsion reduces injectively, $[p]R=-R$ on the original torsion points. Thus $e_{[p]R}=-e_R$ exactly; for nonzero $e_R$ outside finitely many primes both $e_R^{p^2-1}$ and $u^{p-1}$ are 1 mod $p$. Dividing their quotient minus 1 by $p$ proves (6). The zero case is immediate.

For the first three **original** digits, use exactly the fixed old dual factors and complete dual function of b73a4e19/R1 equation (7), denoted there $\mathcal D_{l,p},D_{l,Q},v_Q=L_{-Q}(T)=e_{T-Q}$. Since (2) agrees through $3p$, its entire residue identity becomes
$$C_l=-\sum_{Q:\bar v_Q\ne0}\frac{a_Q(-\bar\vartheta_p(T-Q))^l}{l!}(\bar v_Q^{p-1}\overline{D_{l,Q}})^p-\operatorname{Res}_T(\mathcal D_{l,p}K_{l+1}^\dagger\omega),\quad1\le l\le3.\tag{10}$$
This retains all old weights and both the T-residue and the prior $X$-to-$r$ carries. The common scalar in (6) cannot be dropped without additional identities. The T contribution can cancel all old terms. No cross-prime nonvanishing follows.

## 5. Checks and scope

Local exact modular division-polynomial recursions at modulus $p^3$, followed by evaluation in the translated integral $w$-jet, checked (7) as a polynomial identity and every coefficient of the full $N=(p-2)p$ window against the original $pS-uX^p$ numerator, including the vanishing of the new carry through $3p$. Passed 5,562 counted exact checks for $D=1,137^2,219^2$ and $p=7,11,19,23,31$. The accompanying local script check_division_gauge.py has SHA256 1bc654802b5c332d5670f06d6978e0d5f8d0a162eec7e79aaa5ba45f27b8bab4; upload status in HANDOFF/log. This is not a Sha-prime calculation.

Sources: published b73a4e19/R1 at the commit above, its full proof read; 7518d5b0/R1 a0a028b5264d7b676555399184348665b690f59f (full proof read), 7d21c9af/R1 (original local normalization); standard sigma, division polynomial and Cartier formulas; Bannai–Kobayashi, Duke Math. J. 153 (2010), Thm 1.17 for the registered Kronecker normalization. Literature increment: Jaswal's author manuscript https://manvirjaswal.github.io/papers/congruent-rank-two/ gives fixed-p criteria and a finite E34 range, not infinite-p finiteness; no unverified global interface is used. Chang–Xiao arXiv:2611.38422v1 is finite-range on another curve; Banwait arXiv:2609.08431v1 fixed ordinary p; OpenAI low-corank result excludes rank two. Prior Hexagon/Zenodo/published/author-GitHub audits retained, not claimed exhaustive new audits.

**Remaining:** prove infinite-prime nonvanishing of the complete original (10), or the genuine higher digits when necessary. Algebraic Fermat quotients themselves need not be nonzero, and the T-residue remains unknown. No new successful research prime or either original endpoint. Native clone/pull of both repos failed DNS; API reads of three rules agree with recorded blobs but are not actual pulls. Complete priority checking and separate prescribed subagents unavailable; issue #84 creation attempt returned 403 secondary rate limit. No change to topic statement/QUEUE/other sessions.