# R1404 — 原普通导数首数位、单个étale核与两个固定旧留数点

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-physical-first-derivative-on-one-etale-kernel-and-the-two-old-residue-points.md)。以下保留全部证明正文。

# The physical first derivative on one étale kernel and the two old residue points

Let \(K=\mathbf Q(\sqrt{-3})\), \(E:y^2=x^3+1\), \(Z=(-1,0)\), \(\omega=dx/(2y)\), and let \(D\) denote differentiation with respect to its invariant logarithm. We retain both actual degree-\(d=288\) sections \(s_i(z)=S(z)^dP_i(Z+z)\) of [the opposite-division identity](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). We normalize \(s_0(0)=1\) and give \(s_1\) its rational nonzero sixth jet. Write \(\sigma(z)\) for Weierstrass sigma with \(\sigma'(0)=1\). In particular
\[
 F_i=s_i/\sigma^d=(x-x(Z))^{d/2}P_i(Z+z)\in K(E).
\]
Here \(S^2=(x-x(Z))\sigma^2\) with the normalization at zero. The rational \(P_i(Z+z)\) can have poles only at \(Z=-Z\). The [complete kernel divisors](../notes/2026-12-08-the-six-cm-kernels-of-the-complete-rank-two-section-and-the-norm-of-the-physical-cell-ratios.md), pulled back by \([2]\), show that all zeros of these two sections have fixed prime-to-\(p\) order at sufficiently large study primes. In particular at every nonzero étale \(p\)-division point they reduce to nonzero sections. We discard fixed bad primes of the rational frames. Take \(p=\pi\bar\pi\) on the split ray of the cited opposite-division result, \(\pi,\bar\pi\equiv1\bmod 2d\), and work at \((\pi)\). Write \(H_1(T)\) for the pushforward of the physical rank-two measure on units to the principal unit quotient with coordinate \([1+p]-1\). Its augmentation is zero exactly and \(H_1'(0)\ne0\) implies finiteness of the entire usual \(\Sha(E_{-648})[p^\infty]\).

We will give the original first digit using only one étale \(p\)-kernel on this fixed curve, two fixed old sections, and CM division functions. The reference first derivatives in the individual unit classes all cancel. An additive Fourier transform on a half-conductor coset first gives a separate exact formula in characteristic zero.

## The transform on each unit class at even conductor

Let \(N=p^m,\ a=\bar\pi^m,\ \bar a=\pi^m,\ d'=dN^2\). The exact additive cell formula gives, for a generator \(v\in E[a^2]\),
\[
 b_{i,2m,c}=a^{-2}\big(T_{cv}^{d'}[\bar a^2]^*s_i\big)(0).
\]
Choose \(v\) by \(\bar a^2v=Q_{2m,1}\) in the preceding degree-\(d\) cell formula. The equality includes the rigidification there; a period can be added to the lift of \(v\) because \(d\) is even. Fix a primitive \(\zeta=\zeta_N\) at the physical place. For each \(u\in(\mathbf Z/N)^\times\) choose an integer \(A\) above it modulo \(N^2\), and put
\[
 B_{i,A}(T)=\sum_{j=0}^{N-1} b_{i,2m,A(1+Nj)}(1+T)^j,\qquad X=Nv\in E[a].
\]
Both values and their coefficients belong to unramified integers at \((\pi)\). The full primitive multiplicative character value is the sum of the coset transforms with their factors \(\chi(A)\); we retain those factors whenever making such a sum. Fix \(t\in E[\bar a]\) such that \(e_{dN}(t,\bar a Nv)=\zeta\), using exactly the commutator orientation in the cited opposite-division identity. Put \(Y=at\in E[\bar a]\). The two points \(X,Y\) generate the opposite and connected kernels, respectively. With the same Weyl operators as in that identity, define
\[
 \mathcal V_{v,t}(s)=\big(T_v^{d'}[N]^*(T_{at}^d s)\big)(0).
\]
For \(l\bmod N\), pick \(t_l\in E[\bar a]\) with \(e_{dN}(t_l,\bar a Nv)=\zeta^{l A^{-2}}\). Then
\[
 B_{i,A}(\zeta^l-1)=a^{-1}\mathcal V_{Av,A t_l}(s_i),\qquad
 B_{i,1}(\zeta^{l A^{-2}}-1)=a^{-1}\mathcal V_{v,t_l}(s_i). \tag{1}
\]
To prove the first assertion, work on the isotropic subgroup \(E[a^2]\) at degree \(d'\). Its whole product cocycle is trivial, so first translate by \(Av\), then sum over \(jANv\). Pullback by \(\bar a\) sends these latter operators to the translations by \(jA\bar a Nv\) at degree \(dN\). The pairing of \(At_l\) with this generator is exactly \(\zeta^l\). The smaller isogeny identity (4) gives the scalar \(a\), with argument multiplied by \(a\). The first pullback supplies the further \(\bar a\), hence the argument \(Nz\). This proves (1) including its scalar. The same proof takes \(A=1\) and the indicated index for the other formula. All representative choices in the intermediate groups are harmless: an added period in \(t_l\) changes the endpoint lift by \(a\Lambda\), whose degree-\(d\) alternating factor at \(at_l\) is one since \(Nt_l\in\Lambda\) and \(d\) is even.

The ordered Weyl factor in \(\mathcal V_{Av,A t_l}\) is exactly the \(A^2\)-th power of the one in \(\mathcal V_{v,t_l}\). Indeed its exponent is the sum of \(-d'\bar v v/(2A_\Lambda)\) and \(-d\,\overline{at_l}(Nv+at_l/2)/A_\Lambda\), with \(A_\Lambda=\operatorname{area}(\Lambda)/\pi_{\mathbf R}\); scaling both lifts by the same rational integer scales the whole exponent by its square. Thus for the rational function
\[
 R_A(P)=s_1(Az)/s_0(z)^{A^2}\in K(E)
\]
one has the exact identity
\[
 \frac{B_{1,A}(\zeta^l-1)}
 {B_{0,1}(\zeta^{l A^{-2}}-1)^{A^2}}
 =a^{A^2-1}R_A(X+[l A^{-2}]Y). \tag{2}
\]
The multipliers, including the trivial semicharacter, cancel in \(R_A\); alternatively use \(\sigma(Az)/\sigma(z)^{A^2}\) and the two fixed rational \(F_i\). The ratio exists since its denominator evaluates \(s_0\) at a point with nonzero étale component. Within a single coset the two row transforms have ratio \((s_1/s_0)([u]X+[l/u]Y)\). In the degree-72 polynomial coordinate this is the fixed normalized rational function \(r\) evaluated at twice that point. These statements about the individual cosets give no quotient-of-sums simplification.

## The first digit and the missing reference term

Now \(m=1\). For \(1\le u<p\), take \(A\) congruent to the Teichmüller lift of \(u\) modulo \(p^2\). Write \(b_{i,u}=B_{i,A}(0)\). These are precisely the additive level-one cells, by distribution. They are units at the physical place for all such \(u\). Set \(\lambda=\overline{s_E(Y)/(\zeta_p-1)}\ne0\), with \(s_E=-x/y\) at the origin. Indeed \(Y\) is primitive in the connected order-\(p\) kernel, hence both numerator and denominator have valuation \(1/(p-1)\). An integral rational function regular at \(X\) has slope \(D\) there to first order in \(s_E\), since \(ds_E=\omega\) at \(O\). The rational \(R_A\) and its inverse are integral near \(X\): use the two integral sections and their good fibers with \(p\nmid A\). The possible constant in their symmetric-line multiplication frame is a unit; at \(O\) the first coefficient of \(s_1(Az)/s_0(z)^{A^2}\) is the fixed unit sixth jet times \(A^6\), and no old nonzero zero collides with \(O\) since \(p\nmid A\).

Use (2) at \(l=0,1\), divide the latter identity by the former, subtract 1 and divide by \(\zeta_p-1\). All expansions here are only to first order, of regular functions of the indicated connected point or integral polynomials at zero. Since \((\zeta^{A^{-2}}-1)/(\zeta-1)\) has reduction \(u^{-2}\), the \(A^2\) multiplying the logarithmic derivative of the reference cancels. We obtain
\[
 \overline{\frac{B'_{1,A}(0)}{b_{1,u}}-\frac{B'_{0,1}(0)}{b_{0,1}}}
        =\lambda\,u^{-2}\overline{D\log R_A(X)}.  \tag{3}
\]
There is no chosen logarithm of a torsion point in this calculation. In our coordinate the multiplicative exponent of \(A(1+pj)\) is \(j\bmod p\). Consequently \(H'_1(0)\equiv\sum_u B'_{1,A}(0)\bmod p\). Also \(\sum_u b_{1,u}=0\) in characteristic zero. Multiplication of (3) by \(b_{1,u}\) followed by summation therefore removes the common unknown reference term, giving
\[
            \overline{H'_1(0)}
           =\lambda\sum_u\bar b_{1,u}\,u^{-2}\overline{D\log R_A(X)}.
                                                               \tag{4}
\]
Changing the lift of \(A\) by \(p^2\) does not change this identity. Replacing it by the least positive representative \(u\) before taking the derivative would in general change it.

To see the latter effect explicitly, let \(a(P)=\zeta^*(z)=\zeta(z)-\bar z/A_\Lambda\), the reduced quasi-periodic zeta, at each nonzero torsion point \(P\). Its values are algebraic at torsion on this CM curve. For the points needed here this follows directly from the addition law below, without requiring their integrality. The equality \(A^{-2}D\log R_A=A^{-1}(D\log F_1(AX)+d\,a(AX))-(D\log F_0(X)+d\,a(X))\) follows by differentiating the rational quotient; the two linear correction terms in \(a\) cancel. Write \(g(P,Q)=(y(P)-y(Q))/(x(P)-x(Q))\), using the tangent slope at \(P=Q\), and put \(h_u^0=\sum_{j=1}^{u-1}g([j]X,X)\). The ζ addition formula gives \(a(uX)=u\,a(X)+h_u^0\). The terms have good integral reductions: a denominator could vanish only for \(j=1,p-1\); the former uses the smooth tangent and the latter does not occur. At \(u=p-1\), oddness gives \(p\,a(X)=-h_{p-1}^0\) exactly. In particular \(v_\pi(a(X))\ge-1\). Writing \(q_u=(u^p-u)/p\bmod p\), so that \(A\equiv u+pq_u\bmod p^2\), (4) becomes
\[
 \frac{\overline{H'_1(0)}}{\lambda}
  =\sum_u\frac{\bar b_{1,u}}u\,
       \overline{D\log F_1(uX)+d h_u^0-d q_u\,p a(X)}.          \tag{5}
\]
The logarithmic derivative of the rational reference \(F_0\) drops by zero mass. In (5) the term with \(q_u\) is a genuine carry from the original Teichmüller representatives.

## A basis-free residue at two old points

Set \(V=\bar\pi\). Over the physical valuation ring the CM isogeny \([V]\) is étale of degree \(p\). Let
\[
 f_V(z)=\sigma(Vz)/\sigma(z)^p,\qquad g_V=D\log f_V .
\]
The multiplier condition and the simple zero of sigma give an elliptic rational division function with divisor \(E[V]-p[O]\); its leading normalization does not affect \(g_V\). There is good reduction of \(g_V\) away from this étale kernel, since one can clear the vertical divisor of \(f_V\) by a scalar, and then use the relative logarithmic derivative. At \(O\) the residue of \(g_V\omega\) is \(1-p\), and at each other kernel point it is 1. These remain genuine simple poles after reduction because the kernel sections are disjoint étale locally. For \(S\in E[V]-\{O\}\) put \(h_S=-p\,a(S)\). The same identity at \((p-1)S=-S\) as in (5) shows that \(h_S\) is integral. With \(S\) nonzero, the exact addition law gives
\[
 g_V(P+S)-g_V(P)=h_S-p\,g(P,S),\qquad
 h_S=\operatorname{reg}_S(g_V).
 \tag{6}
\]
Here the regular part uses the translated Néron parameter \(s_E\), whose reciprocal has zero constant correction to \(1/z\). For the identity differentiate the sigma quotient, obtaining \(V a(VP)-p a(P)\); the antiholomorphic contributions on this expression cancel since \(V\bar V=p\). The finite part at \(P=S\) uses the zero constant in the Laurent expansion of zeta at \(O\). The reduction of (6) says that translation changes \(\bar g_V\) by the constant \(\bar h_S\); it follows also from the addition of \(a\) that \(\bar h_{uX}=u\bar h_X\). This is a **nonzero** additive character of the geometric kernel: if \(\bar h_X=0\), the function \(\bar g_V\) would descend through the separable quotient \(E\to E/E[V]\) to a function with a single simple pole. Riemann–Roch excludes such a nonconstant function on an elliptic curve. This proves \(h_S\in\mathcal O^\times\) without classifying any Artin–Schreier extension.

Use a canonical rational representative for these local constants. Since \(VZ=Z\), \(g_V\) is odd and regular at \(Z\) with \(g_V(Z)=0\). Set
\[
 g_Z(P)=g(P,Z)=y(P)/(x(P)-x(Z)),\qquad G(P)=g_V(P+Z),\qquad
 h(P)=G(P)+p g_Z(P).
\]
Then \(h(S)=h_S\) for every nonzero \(V\)-division point by (6). The physical Frobenius acts on the étale \(p\)-power Tate module as \([\pi]\). This is the usual good CM Frobenius of \(E_1\): the unit in its chosen generator is fixed by the old conductor dividing the imposed ray. Equivalently, on the ordinary special fiber the absolute \(p\)-Frobenius is the degree-\(p\) purely inseparable CM endomorphism with this action on the good old torsion; \(p\) splits completely on the old marks and the specified \(\pi\) is 1 there. The action lifts uniquely on the étale \(p\)-power subgroup. Thus
\(\bar h_X^p=\bar h_{[\pi]X}=\bar\alpha\bar h_X\), where \(\bar\alpha=\pi\bmod\bar\pi=\bar\pi\bmod\pi\) lies in \(\mathbf F_p^\times\). In particular for every \(S\ne O\) in this kernel,
\[
       \bar h_S^{p-1}=\bar\alpha,\qquad
       \bar h_S^{e+1}=1,\qquad e=p(p-2),\quad e+1=(p-1)^2 .     \tag{7}
\]
If \(S=uX\), \(h_S/h_X\) reduces to \(u\in\mathbf F_p^\times\), so \((h_S/h_X)^e\equiv A^{-1}\bmod p^2\). Indeed the \(p\)-th power of a lift of \(u\) in an unramified ring is its Teichmüller lift modulo \(p^2\), and the power \(p-2\) inverts that lift. This positive-power replacement creates no poles at additional zeros of \(h\).

Define the rational function
\[
 \begin{split}
 K_*(P)={}&pG(P)^e\,D\log F_1(P)\\
 &{}-d\bigl(G(P)^{e+1}+(e+1)pG(P)^e g_Z(P)-1\bigr).
 \end{split}                                                     \tag{8}
\]
At each nonzero \(S\) in the kernel, \(K_*(S)\in p\mathcal O\) and it agrees modulo \(p^2\) with
\(p h_S^eD\log F_1(S)-d(h_S^{e+1}-1)\).
This uses \(p\mid e\) as well as (7). In contrast to the rational expression with \(h^e\), (8) is also regular at \(O\): \(G(O)=0\), \(g_Z\) has at most a simple pole, and \(D\log F_1\) has only a simple pole there.

For clarity sums in the next congruence use the unramified integers and reduction **after** the indicated division by \(p\). Multiplying (3) by the level-one cells and cancelling the common constant from \(F_0,a(X)\) gives
\[
 h_X^e\,\overline{H'_1(0)}/\lambda
  = \overline{\,p^{-1}\sum_{S=uX\ne O} b_{1,u} K_*(S)\,}.         \tag{9}
\]
Here and below an integral prefactor outside the reduction is read by its reduction. To check (9) with the nonintegral individual \(a(S)\), first use zero mass before reducing:
\(\sum b_{1,u} A^{-2}D\log R_A(X)=
\sum b_{1,u} A^{-1}(D\log F_1(S)+d a(S))\).
This is integral by the left hand side. After multiplying by \(p h_X^e\), substitute \(h_S^e\) for \(h_X^e/A\) modulo \(p^2\); all remaining factors are now integral. Finally \(\sum b_{1,u}=0\) allows addition of \(d\sum b_{1,u}\) before dividing by \(p\). Equation (8) gives exactly (9). This order of operations retains the carry that was explicit in (5).

There is no need to construct a theta value even at each level-one point in order to use (9). Set
\[
 G_V(P)=S(Vz)^d/S(z)^{dp},\qquad
 B(T)=V^{-1}\,\frac{P_1(Z+[\pi]T)}{G_V(T)} .
\]
This \(G_V\), distinct from \(g_V\), is rational over the fixed CM field, since the multiplier cancels. Its divisor is \(d[V]^*[Z]-dp[Z]\), and it has value 1 at \(O\). Its zero and pole fibers are disjoint from nonzero \(E[V]\) after reduction, and its vertical order is zero by the normalization at \(O\). Write \(b(T)\) for the opposite rigidifier \(S_{\bar{\mathfrak p}}(T)^d\). The multiplication law on the actual kernel gives \(b(T)^p=1/G_V(T)\) in characteristic zero. The same rigidifier is Galois-equivariant and unramified at the physical place, so \(b([\pi]T)\equiv b(T)^p\bmod p\). These two facts put the correct original cell at \(S=[\pi]T\):
\[
               b_{1,u}\equiv B(T)\pmod p \qquad ([\pi]T=uX).
\]
This replaces \(b_{1,u}\) only after the bracket (8) is known pointwise in \(p\mathcal O\). In particular the right hand side of (9) equals
\[
 \overline{p^{-1}\sum_{T\in E[V]-\{O\}} B(T)K_*([\pi]T)} .       \tag{10}
\]
There are no unstated \(p^2\)-torsion markings in (8) or (10). The two CM rational maps, the single division functions and the rational fixed sections specify the test; (7) has even removed the choice of a lift of \(h_X^{e+1}\) from its input. The scalar \(\lambda/h_X^e\) converting (10) to the original digit is a unit.

Finally this full expression has a global residue at a single fixed old point. In characteristic zero take the dualizing trace of rational differentials by \([p]\) on the fixed \(E\):
\[
      \nu_p=[p]_*\big[B(T)K_*([\pi]T)g_V(T)\omega\big].
\]
All possible poles of the input lie in \(E[V]\) and \(Z+E[p]\). Indeed \(1/G_V\) can have poles only at \(Z+E[V]\). The poles of \(P_1(Z+[\pi]T)\) lie over \(Z\). Those of \(G([\pi]T)\) lie at the preimages of \(Z+E[V]\), all in \(Z+E[p]\). At any further zero of \(F_1([\pi]T)\) that is neither \(O\) nor \(Z\) on the argument curve, the numerator \(P_1(Z+[\pi]T)\) cancels the simple pole of its logarithmic derivative. This follows from the rational relation \(F_1=(x-x(Z))^{d/2}P_1(Z+z)\). At \(O\) on the argument curve, (8) is regular, covering all the preimages of \(O\), including connected division points. At the domain origin \(B(O)=0\), so the residue of the simple pole of \(g_V\omega\) there contributes zero. At each other \(T\in E[V]\) this residue is 1 and the remaining factors are regular. Therefore \(\nu_p\) has only \(O,Z\) as possible poles, is at most simply polar at \(O\), and by the residue–trace formula and the residue theorem
\[
 \boxed{\qquad
  \overline{H'_1(0)}=
   -\,\frac{\lambda}{\bar h_X^e}\,
       \overline{\frac{\operatorname{Res}_{Z}\nu_p}{p}} .
 \qquad}                                                         \tag{11}
\]
Equation (10) proves divisibility of the characteristic-zero residue by \(p\) before reduction. The isogeny trace in (11) is on differentials; no division by the degree of \([p]\) is made. The fixed point and the underlying old section are independent of \(p\), while \(V,[\pi],e\) and the rational differential do vary with \(p\). Formula (11) pays the reference contribution, the Fermat carry, and all poles on both kernels. It gives a sufficient test for usual primary finiteness whenever its residue has valuation one. It does not prove that this valuation occurs for infinitely many primes.

## Lowering the entire exponent and the derivative of Frobenius

On the kernel, the exponent \(e\) in (8) need not be used. Put \(\widetilde P(T)=P_1(Z+T)\), and retain \(G=g_V(\,\cdot+Z)\), \(G_V=S(Vz)^d/S(z)^{dp}\). Define
\[
 L_*(P)=d\bigl(G(P)^{p-1}-V\bigr)\widetilde P(P)
                   +pG(P)^{p-2}D\widetilde P(P).                 \tag{12}
\]
Then
\[
 \frac{\bar\alpha\bar h_X^e}{\lambda}\overline{H'_1(0)}
   =\overline{\frac1p\sum_{T\ne O\ \in E[V]}
                    \frac{L_*([\pi]T)}{V G_V(T)}} .             \tag{13}
\]
Indeed write \([\bar\alpha]\) for the Teichmüller representative of its nonzero residue. By (7) and binomial expansion at that representative,
\[
 h_S^{e+1}-1
  =(h_S^{p-1})^{p-1}-1
  \equiv-[\bar\alpha]^{-1}
              (h_S^{p-1}-[\bar\alpha])\pmod {p^2},\qquad
 \bar\alpha\bar h_S^e=\bar h_S^{p-2}.
\]
Substitute \(h_S=G(S)+p g_Z(S)\) in the degree-\((p-1)\) power. Its first-order correction is \(-pG^{p-2}g_Z\bmod p^2\). It combines with
\(D\log F_1=d g_Z+D\log\widetilde P\), since
\(D\log(x-x(Z))=2g_Z\).
The two terms involving the choice of \(Z\) in this connection therefore cancel exactly to this precision. Replacing \([\bar\alpha]\) by \(V\) in the resulting constant term costs a multiple of \(p\sum B(T)\), zero modulo \(p^2\). This proves (13). The rational differential obtained by replacing \(B(T)K_*([\pi]T)\) in (11) by \(L_*([\pi]T)/(V G_V(T))\) has the same two possible old points after trace: the possible poles of \(\widetilde P,D\widetilde P\) are only at \(Z\), and \(\widetilde P(O)=0\), \(G(O)=0\) remove the domain-origin residue. Thus the fixed-point version also works with the lowered exponent. With these exact normalizations \(D\log G_V=dG\). For instance apply the reduced zeta derivative to the two \(S\)-factors: \(a(V(P+Z))\) equals \(a(VP+Z)\) since \(VZ=Z\), and \(a(Z)=0\).

There is a reduced kernel expression involving just one divided Frobenius of this rational connection. At the good points in question put
\[
  \delta_\pi G(T)=\frac{G([\pi]T)-G(T)^p}{p}.
\]
The quotient is integral there. Indeed the inputs are integral and unramified, and the CM \([\pi]\) on the reduction is the original \(p\)-Frobenius, with the old rational functions defined over \(\mathbf F_p\) after reduction. For \(T\ne O\) in \(E[V]\) the value of \(G(T)\) has the same nonzero reduction as \(h_T\). Thus \(G(T)^{p(p-1)}\equiv[\bar\alpha]\bmod p^2\), and
\[
  G([\pi]T)^{p-1}-V
   \equiv [\bar\alpha]-V
             -p G([\pi]T)^{p-2}\delta_\pi G(T)\pmod{p^2}.
\]
The constant again disappears in the whole sum to this precision. Further,
\(G([\pi]T)^{p-2}\equiv G(T)^{-1}\bmod p\):
indeed \(G([\pi]T)\equiv \bar\alpha G(T)\) and
\(G([\pi]T)^{p-1}\equiv\bar\alpha\). The rational functions
\(\widetilde P,D\widetilde P\) are regular on these points and their reductions commute with the coefficient Frobenius. Formula (13) consequently gives
\[
 \boxed{\quad
 \frac{\bar\alpha\bar h_X^e}{\lambda}\overline{H'_1(0)}
 =\sum_{T\ne O\ \in E[V]}
 \overline{
   \frac{(D\widetilde P(T))^p
           -d\,\widetilde P(T)^p\,\delta_\pi G(T)}
          {V\,G_V(T)\,G(T)}
          } .
 \quad}                                                         \tag{14}
\]
Here inversion of \(G\) is only at the indicated kernel points. Global application of the residue theorem uses (12), in which no additional zeros of \(G\) become poles. One can verify the orientation of the divided Frobenius directly. If \(g_\pi=D\log(\sigma(\pi z)/\sigma(z)^p)\), composition of \([V]\) and \([\pi]\) gives
\(\pi g_V(\pi z)-p g_V(z)= Vg_\pi(Vz)-p g_\pi(z)\).
At \(z=T+Z,\ T\in E[V]\), \(g_\pi(Z)=0\), so that
\(G([\pi]T)=V G(T)-V g_\pi(T+Z)\).
Both the original old function and its divided Frobenius term in (14) are prescribed. Their weighted sum still has to be bounded away from zero at infinitely many physical places to settle the usual primary finiteness question.
