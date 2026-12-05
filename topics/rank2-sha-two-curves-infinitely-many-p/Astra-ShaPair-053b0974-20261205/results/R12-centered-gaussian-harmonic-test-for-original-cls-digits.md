# R12. The original CLS test from a centered Gaussian harmonic sum

**Proved intermediate result.** On each of the two original curves the two potentially nonzero digits of [R11](R11-period-free-etale-formula-for-original-cls-digits.md) can be tested by a finite sum of logarithmic derivatives of genuine CM division functions. Its inner sum has exactly $(p-1)/4$ Gaussian indices. Each associated rational function has poles of total degree less than $p/2$. The first digit uses just the special fiber; the second uses the actual étale division points modulo $\pi^2$. R11's pointwise arithmetic Fermat quotient, which required one extra digit before division by $\pi$, is eliminated. The resulting complete trace has not been proved nonzero for infinitely many primes.

## Minimal tame coordinate and the actual dyadic derivative

Keep R11's definitions on $E_1:y^2=x^3-x$, with $D=d/dz$ dual to $dx/(2y)$, $\lambda=(1+i)^3$, $I=\mathbf Q(i)$, $d=137,219$ separately, $\Lambda=\beta\mathbf Z[i]$, marks $P_b=\beta(1+\bar\lambda b)/(d\bar\lambda)$ and the full $\gamma_b=(N(1+\bar\lambda b)/d)$. Use $\eta=d\bar\lambda$, $\delta=\bar\eta=d\lambda$. Each genuine mark has annihilator $(\eta)$: the numerator is a dyadic unit and its odd part is prime to $d$ precisely for the nonzero weights. The old integer $N=8d$ in R11 can be retained during the following change. For $W\in E[\bar\pi]$, let $V$ be the unique point of that same subgroup with $[\delta]V=W$. Then $V=[N/\delta]V_{\rm old}$ with $[N]V_{\rm old}=W$. The equality $\langle\eta P,V\rangle=\langle NP,V_{\rm old}\rangle$ follows by adjointness under R11's pairing. Thus the phased kernels in R11 are unchanged if written $\langle\eta P,V\rangle K_n(P,\delta V,n)$. In the minimal coordinate write
$$
 g_{0,P}(V)=e^{-\delta\bar P V/\mathcal A}\Theta(P,\delta V),\quad
 g_{r,P}(V)=g_{0,P}(V)(\partial_P+L(P,[\delta]V))^r1,\quad
 g_{r,d}=\sum_b\gamma_b g_{r,P_b}.
$$
In particular all $h_{r,d}(V_{\rm old})$ in R11 equal $g_{r,d}(V)$ with these identical marks. The equality can also be checked directly in the theta functions. The phase is unchanged if a representative of $P$ is changed by a period.

The slope is $L(P,w)=(y(P)-y(w))/(x(P)-x(w))$. Set $w=[\delta]V$, $\mathscr D=\delta^{-1}D_V$ and $B_P=\mathscr D-U(P)$, where $U(P)=\zeta_\Lambda(P)-\bar P/\mathcal A$ on the torsion lift. The three fixed kernels have the exact formulas
$$
 \begin{split}
 g_{1,P}&=B_Pg_{0,P},\\
 g_{2,P}&=(B_P^2+x(P)-x(w))g_{0,P},\\
 g_{3,P}&=\big(B_P^3+3(x(P)-x(w))B_P
                                 +2(y(P)-y(w))\big)g_{0,P}.
 \end{split}                                                       \tag{1}
$$
Indeed $\mathscr D\log g_{0,P}=U(P)+L(P,w)$, $\partial_P L-\partial_w L=x(P)-x(w)$ and $\partial_P^2L-\partial_w^2 L=2(y(P)-y(w))$ by zeta addition. Expanding the two differentiations through order three proves (1); the coefficient before $B_P$ multiplies after differentiation. Thus the terms involving $U(P_b),x(P_b),y(P_b)$ in the $\gamma_b$-sum are retained. Replacing them by constant weights would change the functions.

In complete traces one can use $g^{\rm eff}_{r,d}(V)=(g_{r,d}(V)+(-1)^r g_{r,d}(-V))/2$. This follows by $W\mapsto-W$ in R11 (9), since $Y(-W)=-Y(W)$ and $l(-W)=l(W)$; it also follows by parity in the harmonic formulas below. The leading fixed function has the sharper identity
$$
             g^{\rm eff}_{0,d}(V)=
             \frac{f_d([-i]V)-i f_d(V)}{2\lambda},                 \tag{2}
$$
where $f_d=D\log R_d$ is the full original minimal Robert logarithmic derivative. To see this, translation by $V_0\in E[\delta]$ multiplies $g_{0,P}$ by $\langle\eta P,V_0\rangle$. Write $V_0=D_0+\beta s/d$ with $D_0\in E[\lambda]$ and $s\bmod d$. The residue of $g_{0,d}\,dV$ there is
$$
     \frac1\delta\sum_b\gamma_b\langle\eta P_b,V_0\rangle
          =\frac d\delta\,\chi_d(Ns)\langle\beta,D_0\rangle .
$$
Here $\eta P_b=\beta(1+\bar\lambda b)$; the dyadic factor is common, and the odd factor is exactly the finite norm-character transform in [R17, finite Fourier transform](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md). Its frequency for the symplectic pairing differs from the real scalar product by a Gaussian unit of norm one. Taking the even part selects $i\operatorname{Im}\langle\beta,D_0\rangle$. For $\mathcal C=\beta(-1+i)/4$, its values are $+i$ at $-\mathcal C,i\mathcal C$, $-i$ at $\mathcal C,-i\mathcal C$, and zero at all remaining dyadic points. By R17, $\operatorname{res}(f_d\,dz)=2([\mathcal C]-[-\mathcal C])*V_d$, $V_d=\sum_s\chi_d(Ns)[\beta s/d]$. The residues therefore equal those of $i d/(2\delta)([-i]^*(f_d\,dz)-f_d\,dz)$. All poles are simple. Both functions have value zero at $O$ by R11's fixed central identity, so their difference is zero. This proves (2) and gives precisely $4\#(\mathbf Z[i]/d)^\times$ simple poles. Since $Y(iW)=-iY(W)$, the trace weighted by any function of $Y(W)^{p-1}$ times $g^{\rm eff}_{0,d}(V)$ is $(1-i)/(2\lambda)$ times the same trace with $f_d(V)$; the lower terms of (1) still remain.

## First digit without a pointwise Witt quotient

Write $p=\pi\bar\pi$ with $\pi$ connected in the chosen embedding, $H=E[\bar\pi]\setminus\{O\}$, $\chi=(p/d)$, $m=p-1$, $A=m^2/2$, $C=m^2(m-3)/6$. Use $Y(W)=\pi U(W)$, an integral unit on $H$, with the exact finite-part formula R11 (5). Put $l(W)=(Y(W)^m/\bar\pi-1)/\pi$, and write $H_r(W)=g_{r,d}(V)/Y(W)^r$. The trace $\operatorname{Tr}$ sums over the full set $H$. The actual first digit in R11 (9) is
$$
 \tfrac12\operatorname{Tr}(l^2H_0-2lH_1+H_2)\pmod\pi .           \tag{3}
$$
One has $\operatorname{Tr}H_0=0$ exactly. Also $\operatorname{Tr}(l H_0-H_1)=0\bmod\pi$: R11 (4) at $j=1$ and $M_1\in p^2$ give vanishing of the normalized $Q_1\bmod\pi$, and the root $X=(Y^m/\bar\pi)^{1/m}$ in R11 satisfies $(X-1)/\pi=l/m\bmod\pi$. A change from $Y_1$ to $\tau(W_1)$ alters the normalized $Q_1$ by an invertible scalar and a multiple of $Q_0=0$. Consequently $l$ may be shifted by a common constant in (3).

For $1\le j\le m$ let $k_j=U([j]W)-jU(W)=j^{-1}D\log\psi_j(W)$, using [R49 (2)](../../Astra-2Sha-a091f83b-20261203/results/R49-the-original-ordinary-weights-from-universal-extension-torsion.md). This is a fixed rational function on the curve, regular at all points of $H$ for $p>j$. The exact $Y([j]W)=jY(W)+\pi k_j(W)$ gives
$$
 l([j]W)-l(W)\equiv (j^m-1)/\pi + m k_j(W)/(j Y(W))\pmod\pi .
$$
In (3) reindexed by $[j]W$ the constant $(j^m-1)/\pi$ cancels by the two trace identities. In particular an ordinary base-two non-Wieferich prime alone supplies no test value through this constant. Summing the last congruence over all $j$, the terms $l([j]W)$ sum to a quantity independent of $W$. Thus (3) permits the actual substitution
$$
                 l(W)\rightsquigarrow
 Z(W)=-Y(W)^{-1}\sum_{j=1}^m j^{-2}D\log\psi_j(W)\pmod\pi.       \tag{4}
$$
Every input of (4) and (3) now uses only the special fiber, with no unknown Witt digit. This proof uses the entire nonzero étale group; no vanishing on separate Frobenius orbits was used.

## Compatible projection at both digits

For any nonzero Gaussian integer $u$ prime to $\bar\pi$, let
$$
 k_u(Z)=U([u]Z)-\bar u\,U(Z)=\zeta_\Lambda(uz)-\bar u\zeta_\Lambda(z).
$$
This is an elliptic rational function. Off $O$ its only poles are the nonzero points of $E[u]$, simple of residue $1/u$ for $k_u\,dz$; at $O$ it has residue $(1-Nu)/u$. It is odd. These data give algebraicity, or use $k_u=(2u)^{-1}D\log\Psi_{u,2}$ where $\Psi_{u,2}$ has divisor $2([u]^*[O]-Nu[O])$. This divisor is principal since the sum over a finite subgroup has order at most two. Its logarithmic derivative is odd since inversion fixes the divisor. Equality follows from the residues. For $p\nmid2Nu$ the function has good integral values at $H$ provided $(u,\bar\pi)=1$. Indeed the support of its division divisor stays étale, disjoint from $H$; one may normalize the rational function locally to remove any vertical divisor on the good model, without changing its logarithmic derivative. For $u$ a unit $k_u$ vanishes. For rational positive integers $u=j$ this is the preceding $j^{-1}D\log\psi_j$.

Choose any representatives $\mathcal B^*$ for $(\mathbf Z[i]/\bar\pi)^\times$ as Gaussian integers with $p\nmid Nu$. The representatives below satisfy this automatically. The étale group action of $u$ is labeled at our place by $a_u=\bar u\bmod\pi\in\mathbf F_p^\times$. Put
$$
 S=\sum_{u\in\mathcal B^*}\frac{\bar u}{\omega(a_u)},\qquad
 P(W)=S^{-1}\sum_{u\in\mathcal B^*}\frac{k_u(W)}{\omega(a_u)},\qquad
 T(W)=Y(W)+\pi P(W).
$$
Here $S\equiv m\bmod\pi$ is a unit and
$$
 T(W)=S^{-1}\sum_{u\in\mathcal B^*}\frac{Y([u]W)}{\omega(a_u)},
 \qquad T([a]W)=\omega(a)T(W),\quad T(W)\equiv Y(W)\bmod\pi .    \tag{5}
$$
The first formula is $Y([u]W)=\bar uY(W)+\pi k_u(W)$. For the second, relabel *only the residue indices of the $Y$-sum*, which form the full nonzero group once. The normalization $S$ is independent of $W$. With
$$
 G_s(W)=\sum_{r=0}^s{s\choose r}(-P(W))^{s-r}g_{r,d}(V)
$$
the exact comparison for the original fourth-divisibility test is
$$
 \boxed{\quad
 \frac{\bar\pi(\bar\lambda\sqrt d)^p m!}{\chi}
       \frac{c_p(d)}{\pi^2}
  \equiv A\,\operatorname{Tr}(T^{m-2}G_2)+
            \pi C\,\operatorname{Tr}(T^{m-3}G_3)\pmod{\pi^2}.\quad} \tag{6}
$$
Indeed use $1/T(W_1)$ as period substitute in R11 (7), since $T(W_1)\equiv Y(W_1)\equiv\Omega_1^{-1}\bmod\pi$. Identity (5) identifies the complete character scalars with $T(W)$. The new coordinate $(Y/T-1)/\pi$ equals $-P/T$ *exactly*. Hence the normalized $Q_s$ becomes $\operatorname{Tr}(T^{-s}G_s)$. Multiplying by $T(W_1)^m=T(W)^m$ in R11's same binomial expansion proves (6). No precision is lost to a pointwise division by $\pi$. In (6), $Y,k_u$ and $g_{r,d}$ modulo $\pi^2$ suffice. Since $\omega(a_u)\equiv\bar u^{\,p}\bmod\pi^2$, only rational operations at this precision are required.

For the zero/nonzero decision we can use $Y$ itself only modulo $\pi$: let $\tau(W)^m=\bar\pi$, $\tau(W)\equiv Y(W)\bmod\pi$, as in R11 (8). The root is unique locally, and (5) implies $T(W)/\tau(W)=\kappa\in1+\pi\mathcal O$ independent of $W$. In (6) extract $\kappa^{m-2}\bar\pi$ from both terms; the additional $\kappa^{-1}$ on the term multiplied by $\pi$ does not affect it modulo $\pi^2$ because $\kappa^{-1}\equiv1\bmod\pi$ (its effect is actually in $\pi^2$). Thus
$$
 v_\pi(c_p(d))\ge4\quad\Longleftrightarrow\quad
 A\,\operatorname{Tr}(\tau^{-2}G_2)+\pi C\,
       \operatorname{Tr}(\tau^{-3}G_3)=0\bmod\pi^2 .               \tag{7}
$$
For any lift $y\equiv Y(W)\bmod\pi$, one Newton step gives $\tau(W)\equiv y[1-(y^m/\bar\pi-1)/m]\bmod\pi^2$. This estimate is independent of the lift. The functions $k_u,g_{r,d}$ in the two-digit test must still be evaluated on the actual étale points modulo $\pi^2$. For example the first digit of (6), after division by the nonzero residue $\bar\pi$, is
$$
   \tfrac12\operatorname{Tr}\big((P^2g_{0,d}-2P g_{1,d}+g_{2,d})/
                      Y^2\big)\pmod\pi ,
$$
and it requires no divided lift of any point. For integer representatives, modulo $\pi$ we have $P=m^{-1}\sum_j j^{-2}D\log\psi_j$, consistent with (3)–(4).

## Centered Gaussian range, including all phases

Use the representatives $u\in\mathbf Z[i]$ in the open centered fundamental square
$$
 |\operatorname{Re}(u/\bar\pi)|<1/2,\qquad
 |\operatorname{Im}(u/\bar\pi)|<1/2.
$$
No point lies on a boundary because both coordinates are multiples of $1/p$ and $p$ is odd. There are exactly $p$ points including zero and $Nu<p/2$ throughout the square. The four units act freely on the nonzero points. The identities $k_{iu}=-i k_u$ and $\omega(a_{iu})=-i\omega(a_u)$ show that both summands defining $S$ and $P$ are constant on each four-element orbit. The square therefore supplies exactly $(p-1)/4$ distinct rows, by choosing one representative per orbit (for instance $0\le\arg(u/\bar\pi)<\pi/2$); the factor four cancels in $P$. In particular a strip of varying slope or a boundary contribution has not been discarded. Each row is a true division logarithmic derivative on the fixed curve with total pole degree at most $Nu<p/2$. Its weight modulo $\pi^2$ can be written $\bar u^{-p}$ and modulo $\pi$ simply $\bar u^{-1}$. In the latter case the logarithmic derivative of $\Psi_{u,2}$ carries the harmonic norm weight $1/(2Nu)$, prior to the common normalization by $S$. The transformation is an identity for the globally normalized sum (5); it does not replace a Teichmüller weight term by term in the original Robert logarithm.

A per-row pole bound does not bound the union by $p/2$. In fact the degree of $P$ as the displayed rational function of $W$ on the full curve is of order $p^2$, in characteristic zero for the chosen weights and also after reduction. An upper bound is $\sum_{u\bmod\mu_4}Nu=p^2/24+O(p^{3/2})$ by the lattice-point estimate in the square. For a lower bound restrict to $|u|>\sqrt p/2$ inside the square. No nonunit multiple of such a $u$ occurs inside it, since its length is then greater than $\sqrt{p/2}$. At every point of exact Gaussian annihilator $(u)$ only that one row up to units has a pole, with nonzero residue $4/(S u\omega(a_u))$. These primitive points remain distinct at our prime, since every $Nu<p$. If $\Phi_I((u))=Nu\prod_{\mathfrak q\mid (u)}(1-1/N\mathfrak q)$, their number in this region, after identification of associates, is
$$
 \frac{p^2}{4\zeta_I(2)}
     \left(\frac16-\frac{\pi_{\mathbf R}}{32}\right)+O(p^{3/2}).
$$
For clarity the integral of $|z|^2$ on the unit square minus its inscribed disk is $1/6-\pi_{\mathbf R}/32$. To count use Möbius inversion in $\Phi_I$. For a principal ideal of norm $n\le p/2$ the weighted lattice sum over its multiples in this rotated region is $p^2(1/6-\pi_{\mathbf R}/32)/n+O(p^{3/2}/\sqrt n+p)$. This follows by covering the region with lattice cells of side $\sqrt n$, including the boundary and the variation of $|z|^2$ on every cell. Multiplication by the outer $\mu(\mathfrak a)/n$ and summation give the error stated, since the number of Gaussian ideals of norm up to $x$ is $O(x)$, $\sum n^{-3/2}$ over ideals converges, and the omitted tail of $\sum n^{-2}$ is $O(1/p)$. This counts disjoint detected poles, without drawing any conclusion about alternate representatives restricted to the finite set $H$.

Equations (6)–(7) preserve the actual two original curves and their usual CLS test. The finite Gaussian range and the harmonic norm weights at the first digit do not yet supply a uniform determinant, a nonzero minor, or an infinite set of successful study primes.
