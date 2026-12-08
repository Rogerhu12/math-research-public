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


## Supplement: the entire characteristic-zero logarithmic moment

# The entire physical logarithmic moment on the first étale kernel

We retain \(K,E,Z,d,s_1,S,\widetilde P,H_1\), the split prime \(p=\pi V\), \(V=\bar\pi\), and the physical place \((\pi)\) from [the finite residue calculation](../notes/2026-12-08-the-physical-first-derivative-on-one-etale-kernel-and-the-two-old-residue-points.md). In particular the full additive theta measure is \(\mu\), \(H_1\) is its unit restriction in the coordinate \([1+p]-1\), \(b_Q\) is its level-one cell at the nonzero point \(Q=uX\in E[V]\), and \(\sum_{Q\ne O}b_Q=0\) exactly. As in the finite calculation the rational old function \(f(P)=\widetilde P(P)=P_1(Z+P)\) is integral and invertible at these points. The division function \(G(P)=g_V(P+Z)\) has
\[
                  G(Q)=-p\,a(Q+Z)\in\mathcal O^\times,\qquad
                  a(P)=\zeta(P)-\bar P/A_\Lambda ,                \tag{1}
\]
where the reduced zeta is evaluated with an elliptic logarithm. Indeed \(VQ=O,\ VZ=Z,\ a(Z)=0\). Its integrality and nonzero reduction follow also from \(G(Q)=h_Q-pg(Q,Z)\), where the nonzero additive character \(Q\mapsto\bar h_Q\) was proved in (6)–(7) of the finite calculation.

The formula below recovers the **characteristic-zero** original derivative from these same \(p-1\) étale points, at every precision, without any higher torsion as input. It contains a finite linear form in logarithms of algebraic numbers and an explicitly convergent remainder defined by a fixed differential operator.

## All centered moments on each original additive coset

Write \(D\) for the Néron derivative. Define fixed rational functions by
\[
 C_0=f,\quad C_1=Df,\qquad
 C_{j+1}=D C_j-jd\,x(P+Z)\,C_{j-1}\quad(j\ge1).
                                                               \tag{2}
\]
Put \(J_j(Q)=C_j(Q)/f(Q)\), in particular \(J_0=1\). For every good study prime as above and every \(j\), these values are integral at the physical place. Indeed work in the smooth integral model near \(Q\). The vector field \(D\) preserves regular functions there, \(x(Q+Z)\) is regular since the reductions of \(Q,Z\) have coprime orders, and \(f\) is invertible. The recurrence has integer coefficients and thus gives the assertion simultaneously for all \(j\).

For a chosen complex lift \(q\) of \(Q\) consider the centered analytic function
\[
 L_Q(z)= \frac{\sigma(q+Z+z)}{\sigma(q+Z)}
                         \exp[-\zeta(q+Z)z] .
\]
This is independent of any period added to the lift of \(q+Z\). It has value 1, first derivative zero, and \(D^2\log L_Q(z)=-x(Q+Z+z)\). The Taylor coefficient in divided-power notation of \(L_Q(z)^d f(Q+z)\) at index \(j\) equals \(C_j(Q)\). To verify this, introduce an auxiliary variable \(y\) and use the derivative
\(\mathscr D=D-x(P+Z)\partial_y+dy\), where the last \(dy\) means multiplication by \(d\cdot y\). Its horizontal trajectory sends \(P\) to \(P+z\) and \(y\) to \(y+\zeta(P+Z+z)-\zeta(P+Z)\). The integrating factor is \(\exp(dyz)L_P(z)^d\). It follows that
\(\mathscr D^j f=\sum_{k=0}^j\binom jk(dy)^{j-k} C_k(P)\):
evaluate at \(y=0\) after each differentiation to obtain exactly (2). This argument identifies algebraic Taylor coefficients and does not require evaluating any complex or \(p\)-adic exponential at a torsion parameter.

Let \(\epsilon=\Omega_*\pi/V\), using the ordinary frame \(P^*\omega=\Omega_*\,dT/(1+T)\) from [the complete additive cell identity (7)](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). The ordinary height-one frame is chosen over the valuation ring of the completed maximal unramified extension; its derivative \(\Omega_*\) is a unit. In particular \(v(\epsilon)=1\). Set
\[
                 t_Q=\epsilon d\,a(Q+Z)=-d\Omega_*G(Q)/V^2 .
\]
The genuine Fourier cell identity, differentiated at the origin of its variable \(T\), says that for \(n\ge0\)
\[
       \int_{u+p\mathbf Z_p}(x-t_Q)^n\,d\mu(x)
                            =b_Q\,\epsilon^n J_n(Q).             \tag{3}
\]
For its precise phase, in the reduced Weyl translate \(T_q^d s_1(z)\), divide by its value at zero. Its factor from \(S^d\) and the Weyl translate is
\(\exp[d\,a(Q+Z)z]L_Q(z)^d\). The exponential includes
\(-d(\bar q+\bar Z)z/A_\Lambda\) and the linear term of \(\log\sigma\) at \(q+Z\). The other factor is \(f(Q+z)/f(Q)\). The normalization at zero therefore removes even a possible period phase of the lift without changing the result. Substitute \(z=\epsilon\log(1+T)\) in the germ identity and differentiate in \(\log(1+T)\), after removing its factor \(\exp[t_Q\log(1+T)]\). The left side is the bounded Amice transform on this additive coset, giving precisely (3). All uses of these Taylor germs can be made formally to each finite order.

Since \(G(Q)\) is a unit, so is \(t_Q\). More precisely \(t_Q\equiv u\bmod p\) in the completed unramified ring. For (3) with \(n=1\), the coset support gives \(\int x\,d\mu\equiv u b_Q\bmod p\), while the right side in (3) lies in \(p\mathcal O\). The mass \(b_Q\) is a unit, proving the congruence. This also specifies the original Weil unit of the residue formula. Its small-transform generator \(Y\) satisfies \(e_{dp}(X,Y)=\zeta_p^{-1}\); the level-one definition of \(X\) gives \(e_{dp}(\pi^{-1}X,V^{-1}P_1)=\zeta_p^{-1}\) on the two complementary cyclic groups, where \(P_1=P(\zeta_p-1)\) denotes the connected generator, not the rational old function. By adjunction for \(\pi^{-1}\), \(Y=[V^{-2}]P_1\). Thus
\(\lambda=\bar\Omega_*/\bar V^2=-1/(d\bar h_X)\), the last equality coming from \(t_X\equiv1\) and \(\bar G(X)=\bar h_X\).

## The exact logarithm and its uniform precision

Use the \(p\)-adic logarithm on units, zero on roots of unity and equal to the logarithm power series on \(1+p\mathcal O\). All logarithms of \(G(Q)\) or \(t_Q\) take unit arguments. For each \(x\in u+p\mathbf Z_p\) one has \((x-t_Q)/t_Q\in p\mathcal O\). The expansion around \(t_Q\) of \(\log_p x\) therefore converges uniformly on that original coset and may be integrated against the bounded measure. The mass relation cancels the common \(\log_p(-d\Omega_*/V^2)\) from the terms \(b_Q\log_p t_Q\). From (3) and \(\epsilon/t_Q=-p/(dG(Q))\) we obtain
\[
 \boxed{\displaystyle
 \log_p(1+p)\,H'_1(0)=
  \sum_{Q\in E[V]-\{O\}} b_Q
    \left(\log_p G(Q)
       -\sum_{j=1}^{\infty}
             \frac{p^j J_j(Q)}{j\,d^j G(Q)^j}\right).}             \tag{4}
\]
This uses \(\log_p x=\log_p\langle x\rangle\) on the original unit group. Conditional signs in the logarithm series and the negative in \(\epsilon/t_Q\) yield a minus for every positive \(j\). Every summand of its inner series has valuation at least \(j-v_p(j)\). This estimate is simultaneous in \(Q\) and \(j\) and independent of the depth of the requested precision. For example truncation after \(j=M\) has valuation at least \(\min_{j>M}(j-v_p(j))\), which tends to infinity, before dividing by \(\log_p(1+p)\). The finite sum does not lose any digits.

The coefficient of \(\log_p G(Q)\) is the original level-one algebraic cell, with the genuine finite tower normalization. For each \(j\), the sum over the complete kernel of \(b_Q J_j(Q)/G(Q)^j\) lies in \(K\), by Galois equivariance of the algebraic cell and by (1)–(2). The full right side lies in the physical completion of \(K\). In its first digit (4) gives
\[
 \overline{H'_1(0)}
   =\sum_Q\bar b_Q\,
       \overline{\left(\frac{\log_p G(Q)}p-
                      \frac{D\log f(Q)}{dG(Q)}\right)}.           \tag{5}
\]
This also follows from the earlier divided Frobenius formula. Indeed \(G([\pi]Q)=\mathrm{Frob}(G(Q))\), so the reduction of
\((G([\pi]Q)-G(Q)^p)/(pG(Q)^p)\) equals the Frobenius of
\(\log_p(G(Q))/p\), since \(G(Q)\) is an unramified unit. Reindex the complete sum by \([\pi]\) and use the unit \(\lambda\) identified above. Higher digits of (4) retain all the terms required by their valuations.

## The fixed resolvent and the algebraic obstruction

The inner series of (4) is a specialization of a fixed formal expression. With \(y\) now an independent affine coordinate, let
\[
 \mathcal L_f(P,y)=f(P)\log y
       -\sum_{j\ge1}\frac{C_j(P)}j\left(-\frac1{dy}\right)^j,\qquad
 R_f(P,y)=\partial_y\mathcal L_f=
       \frac1y\sum_{j\ge0} C_j(P)\left(-\frac1{dy}\right)^j ,
                                                               \tag{6}
\]
where \(dy\) in these denominators means \(d\cdot y\). The formal series after the logarithm and its derivative are Laurent series at \(y=\infty\) with coefficients in \(K(E)\), independent of the study prime. At \(P=Q,\ y=a(Q+Z)=-G(Q)/p\), their actual \(p\)-adic evaluations converge by (2). Extend the unit logarithm with \(\log_p p=0\); its value on \(y\) then equals \(\log_p G(Q)\). Any other uniformizer branch changes all these values by the same constant, killed by \(\sum b_Q=0\). Thus the full right hand side of (4) is also
\(\sum_Q b_Q\,\mathcal L_f(Q,a(Q+Z))/f(Q)\).
No assumption of joint convergence over an entire affine \(y\)-line is necessary.

There is a first-order algebraic differential equation
\[
        \big(D-x(P+Z)\partial_y+d\cdot y\big)R_f=d\cdot f(P).
                                                               \tag{7}
\]
Substitution of (6) proves this by (2), including the constant term \(d f\). This differential equation admits no solution algebraic over \(\overline K(E)(y)\) when \(f\ne0\). First, a solution in a finite algebraic extension would give a rational solution by the normalized field trace. In characteristic zero the derivation extends uniquely and commutes with that trace. Suppose a rational solution had a finite pole in \(y\) over the algebraic closure of \(\overline K(E)\), at \(y=\eta\). The term of one higher pole order in \((D-x(P+Z)\partial_y)R_f\) cannot be cancelled by multiplication by \(d y\) or by the right hand side. Its coefficient forces \(D\eta=-x(P+Z)\). Taking the trace in the finite function-field extension containing \(\eta\) would give a rational primitive on \(E\) of \(-x(P+Z)\omega\). This second-kind differential has one double pole, and any rational primitive would have just one simple pole, impossible on \(E\). Hence a rational solution has no finite \(y\)-pole and is a polynomial in \(y\) over \(\overline K(E)\). Its nonzero highest coefficient produces an uncancelled term of one higher degree from \(d\,yR_f\), contradicting the right hand side. The zero polynomial also fails since \(f\ne0\). This proves the claim and therefore the transcendence of the specified formal resolvent.

It follows in particular that \(\mathcal L_f\) is not globally an algebraic function plus a finite *constant-coefficient* linear combination of logarithms of algebraic functions: its \(y\)-derivative under such a representation would be algebraic. This assertion concerns the fixed unsummed formal function; it does not decide cancellations among its specialized values in (4). The traces of the individual algebraic coefficients, the finite logarithmic term and the uniform tail have all been kept. An arithmetic bound for the entire trace at infinitely many physical places remains to be proved.


## Supplement: the original curvature cover and a nonzero finite logarithmic form

# The ordinary curvature cover and its actual first-layer residues

We use the [full logarithmic moment](../notes/2026-12-08-the-entire-physical-logarithmic-moment-on-the-first-etale-kernel.md) and the fixed normalization of [the first-layer division function](../notes/2026-12-08-the-physical-first-derivative-on-one-etale-kernel-and-the-two-old-residue-points.md). Thus \(E:y^2=x^3+1,\ Z=(-1,0),\ d=288,\ f(P)=P_1(Z+P),\ s_1=S^d f\). The positive-density old ray is \(p=\pi V,\ V=\bar\pi,\ \pi,V\equiv1\bmod576\). Reduction is always at the physical prime \((\pi)\), where \([\pi]\) is Frobenius and \([V]\) is étale. A finite number of primes in the denominators of the old frame is omitted. Write \(H\) for the Hasse invariant in the fixed Néron frame, and \(\alpha=V\bmod\pi\in\mathbf F_p^\times\). Then \(D^p=H D,\ H=\alpha\). Indeed the ordinary Cartier–Manin trace on the good elliptic curve over \(\mathbf F_p\) gives \(H\equiv a_p\bmod p\), and its Frobenius is \(\pi\), with \(a_p=\pi+V\). Alternatively the ordinary multiplicative coordinate \(P(T)\) of the two original measures has \(H=\bar\Omega_*^{\,1-p}\). The distinction between the variable \(y\) below and the Weierstrass \(y\)-coordinate is important: we write \(Y\) for the extra affine variable.

Let \(B(P)=D^{p-2}x(P+Z)\) in the special fiber. One has \(DB=Hx(P+Z)\). Indeed \(D(D^{p-1}x-Hx)=0\), and the pole order of \(D^{p-1}x-Hx\) at the origin is at most \(p+1<2p\). This function is a \(p\)-th power over the perfect constant field. A nonconstant rational function on an elliptic curve with just one pole has order at least two there, so this \(p\)-th power must be constant. The nontrivial \(\mu_6\)-weight of \(x\) when \(p\equiv1\bmod6\) kills the constant. Translation gives the stated identity. The principal term of \(D^{p-2}x\) has order \(p\) and nonzero coefficient, since its factorial is \((p-1)!\).

## The curvature divisor is the original étale isogeny

Set \(\partial=D-x(P+Z)\partial_Y,\ \nabla=\partial+dY\). Then
\[
 \partial^p=H\partial,\qquad
 \nabla^p-H\nabla=d\,K(P,Y),\qquad K=Y^p-HY-B(P).
 \tag{1}
\]
The first equality follows on base functions from \(D^p=HD\), and on \(Y\) from the identity for \(DB\). The characteristic-\(p\) rank-one connection formula
\((\partial+a)^p=\partial^p+a^p+\partial^{p-1}a\) with \(a=dY\) proves the second equality. In particular \(\partial K=0\). Reducing the fixed Euler resolvent of the preceding note coefficient by coefficient at \(Y=\infty\) now gives
\[
        \overline{R_f}(P,Y)=\frac{N(P,Y)}{K(P,Y)},\qquad
        N=(\nabla^{p-1}-H)f .
 \tag{2}
\]
Indeed \(\nabla R_f=df\) is solved by the displayed expression since \(K\) is horizontal, and this equation determines the formal inverse uniquely among series starting at order \(Y^{-1}\). Its integral coefficients follow independently from the fixed recurrence of the preceding note. No division by the characteristic in the logarithmic primitive is used in (2).

The normalization of the curve \(K=0\) maps to \(E\) by exactly the original Verschiebung. More precisely, let \(G(Q)=g_V(Q+Z)\), \(g_V=D\log(\sigma(Vz)/\sigma(z)^p)\). In the following function-field description \(G\) denotes its good reduction. The parametrization is
\[
              Q\longmapsto \big([V]Q,\ G(Q)/\alpha\big).
 \tag{3}
\]
To check it, \(DG=-\alpha^2 x([V]Q+Z)\), by differentiating the division identity before reduction. Translation by any \(T\in\ker[V]\) sends \(G\) to \(G+\bar h_T\), where \(h_T=-p\,a(T)\) at \(T\ne O\), \(h_O=0\). As proved in the [finite residue formula](../notes/2026-12-08-the-physical-first-derivative-on-one-etale-kernel-and-the-two-old-residue-points.md), \(T\mapsto\bar h_T\) is a nonzero additive character and \(\bar h_T^p=H\bar h_T\). These last identities also follow from the étale degree \(p\), the addition formula for reduced zeta, and Frobenius acting as \([\pi]\) on \(T\), where the scalar on the opposite étale component is \(\pi\bmod V\); its rational residue is \(\alpha\) by conjugation.

Pull \(K\) back by (3). It is invariant under all translations by \(\ker[V]\) and has derivative zero. On the quotient \(E\) it has no possible pole except at \(Z\), of order at most \(p\), because the simple poles of \(G\) are at \(Z+\ker[V]\) and \(B\) has a single pole of order \(p\). Since \([V]\) is étale, the descended function also has derivative zero. Its \(p\)-th root would have at most one simple pole, so it is constant. Both \(G\) and \(B\) are odd in their point variable (translation by the two-torsion \(Z\) preserves oddness); thus this constant is zero. Finally \(\bar h_T/\alpha\) runs over all \(p\) distinct translations of the root \(G/\alpha\), proving that it generates the entire degree-\(p\) function-field extension of \([V]\). This proves (3), including connectedness and the behavior at infinity after normalization. In particular the total curvature divisor here is an everywhere étale elliptic cover even though its displayed affine equation has a pole over \(Z\).

## The numerator and the residues, with the old section retained

For \(a=\pi,V\), put \(G_a(Q)=S(aq)^d/S(q)^{dp}\) as in the division formula. Its divisor is \(d[a]^*[Z]-dp[Z]\), its value at \(O\) is 1, and \(D\log G_V=dG\). At either horizontal or vertical point these are statements about the original algebraic rational function with its given rigidification. The vertical order on the unique component of the good model is zero, since near \(O\) there are no horizontal zeros or poles and its value there is 1. Consequently \(\bar G_\pi=1\): the special-fiber divisor is zero since \([\pi]\) is Frobenius and \(Z\) is fixed, and \(O\) sets the constant. The special-fiber \(G_V\) is generally nonconstant.

On (3) the derivation \(\partial\) becomes \(\alpha^{-1}D\), and \(\nabla\) becomes \(\alpha^{-1}\bar G_V^{-1}D\bar G_V\) acting by conjugation. Hence
\[
 N\big([V]Q,G(Q)/\alpha\big)
       =\bar G_V(Q)^{-1}(D^{p-1}-H)
                        \big(\bar G_V(Q) f([V]Q)\big)
       =-\frac{f(Q)^p}{\bar G_V(Q)} .
 \tag{4}
\]
Here is the proof of the last equality, including its scalar. Multiply in the origin formal disk by the unit \(S(q)^{dp}\). Its reduction is a \(p\)-th power and has derivative zero, and it converts the function in the middle into the complete old theta section \(s_1(Vq)\). In the physical multiplicative coordinate \(D=\bar\Omega_*^{-1}(1+T)\,d/dT\). On a bounded Amice transform, \(H^{-1}D^{p-1}\) is reduction of the projection to \(\mathbf Z_p^\times\): this follows by integrating \(x^{p-1}\), and \(V\) is a unit so scaling by \(V\) preserves this partition. The nonunit part of \(s_1(Vq)\) is **exactly** \(V^{-1}s_1(\pi q)\) in characteristic zero by the unshifted full-germ Euler identity (8) of the [Fourier duality theorem](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). Thus \(D^{p-1}-H\) gives \(-H\alpha^{-1}\bar s_1(\pi q)\). Divide back by \(S(q)^{dp}\) and use \(H=\alpha,\bar G_\pi=1,\ f([\pi]Q)=f(Q)^p\); the last identity uses the original rational real row with the rational old \(Z\) and Frobenius. These formal equalities at the nonsingular origin imply (4) in the rational function field.

It follows that the vertical residue of the **fixed** differential \(\bar R_f(P,Y)\,dY\), along the irreducible divisor \(K=0\) with \(P\) held fixed, is the nonzero rational function
\[
             {\rm Res}_{K=0}(\bar R_f\,dY)
                   ={f(Q)^p\over H\,\bar G_V(Q)} .
 \tag{5}
\]
Indeed \(K_Y=-H\). At \(P=O\) the sheets are \(Q\in E[V]\), with \(Y_Q=G(Q)/\alpha\). For \(Q\ne O\), (5) equals \(\bar b_Q^p\) exactly. To see the rigidification, write \(b_Q=V^{-1}s_{\rm rig}(Q)f(Q)\). The torsion multiplication formula gives \(s_{\rm rig}(Q)^p=1/G_V(Q)\) in characteristic zero. At \(O\), (5) gives zero, as does \(b_O\). Thus as a rational differential on this actual \(Y\)-line one has the full partial fraction identity
\[
       \bar R_f(O,Y)\,dY =
         \sum_{Q\in E[V]-\{O\}}\bar b_Q^p\,
                         {dY\over Y-G(Q)/\alpha}.
 \tag{6}
\]
There is no polynomial part: the numerator of (2) has degree at most \(p-1\), and the denominator has degree \(p\). The section is regular at \(O\), the fiber is reduced, and its \(p-1\) indicated residues are individually nonzero. Their sum is zero by the original exact mass relation. In the function field, (5) has a zero of order \(6p\) at \(Q=O\) since \(f\) has order six and \(G_V(O)=1\).

## The trace as a difference of one fixed Laurent germ

In characteristic zero set \(F(Y)=\mathcal L_f(O,Y)\), using (6) of the [full logarithmic moment](../notes/2026-12-08-the-entire-physical-logarithmic-moment-on-the-first-etale-kernel.md). Since \(f(O)=0\) it has no logarithmic term, and belongs to \(Y^{-1}K[[Y^{-1}]]\). For every \(Q\in E[V]\) let \(e_Q=s_{\rm rig}(Q)/V\), in particular \(e_O=V^{-1}\). The division formula \(G(Q)=V a([V]Q+Z)-p a(Q+Z)\) gives the induced change of enhanced coordinate at the entire fiber:
\[
       Y_Q^{\rm lift}=\big(Y-G(Q)/V\big)/\pi .
\]
At \(Y=0\) this is the original value \(a(Q+Z)\). Since \(G(O)=0\), the origin maps to \(Y/\pi\).

The complete nonzero-cell trace is the following Frobenius difference as a germ at infinity:
\[
 \mathcal A(Y)=\sum_{Q\ne O}e_Q\,\mathcal L_f(Q,Y_Q^{\rm lift})
          = F(Y/V)-V^{-1}F(Y/\pi).
 \tag{7}
\]
For a proof put \(c=d\Omega_*Y/V\). Integrate \(\log_p(c+x)\) against the original bounded measure for \(|Y|_p>1\). Its expansion at each coset about the mean-frame point \(c+t_Q=(d\pi\Omega_*/V)Y_Q^{\rm lift}\) is uniform. The centered moments (3) of the logarithmic-moment note apply there, in their undivided form \(e_Q C_j(Q)\epsilon^j\), also when \(Q=O\) and \(f(O)=0\). The integral over the full measure is \(F(Y/V)\), since its original moments are \(\Omega_*^j C_j(O)\) and its mass is zero. Its contribution over the zero coset is \(V^{-1}F(Y/\pi)\) by the complete Euler identity, or by its centered moments just given. The constants from \(\log_p(d\pi\Omega_*/V)\) sum to zero on the nonzero cosets. These expansions prove (7) at infinity, including the intact zero-coset germ although its mass was zero.

For \(|Y|_p<1\), every \(Q\ne O\) has \(v_p(Y_Q^{\rm lift})=-1\); the left side of (7) is well defined there with the unit logarithm extended by \(\log_p p=0\). It is the integral of \(\log_p(c+x)\) against the unit restriction, by the same expansion uniformly on each coset. A different branch only adds a constant times its zero mass. Its value is
\[
               \mathcal A(0)=\log_p(1+p)\,H_1'(0).
 \tag{8}
\]
Equations (7)–(8) specify both disks by one integral. They do not assert convergence of the two Laurent series on the right of (7) at \(Y=0\). Even the fixed specialized characteristic-zero series \(F(Y)\) is nonalgebraic over \(\mathbf C(Y)\). Otherwise its Laurent expansion at infinity would converge complex analytically on some exterior disk, so \(|C_j(O)|\le A^{j+1}\) for some fixed \(A\) after absorbing \(j d^j\). Its exponential generating series is \(s_1(z)\) since the old centered \(a(Z)\) vanishes. This would make \(s_1\) of exponential type. The nonzero degree-\(288\) theta section instead has positively many zeros per lattice cell, giving a quadratic lower bound for the number of zeros in complex disks. Jensen's formula for an entire function of exponential type gives a linear upper bound (factor off the fixed origin zero first), a contradiction.

At first-digit precision it is also possible to combine both terms of (5) of the logarithmic-moment note into logarithms of algebraic units alone. Define
\[
 B_Q=G(Q)-\frac p d D\log f(Q),\qquad
 \overline{H'_1(0)}=\sum_{Q\ne O}\bar b_Q\,
                           \overline{\log_p B_Q/p}.
 \tag{9}
\]
Here \(B_Q/G(Q)\in1+p\mathcal O\), so the logarithm expansion proves (9) without changing any coefficient. There is a direct origin for this unit. The true six-kernel factorization of the degree-\(72\) row in the [division-function supplement](../notes/2026-12-08-the-six-cm-kernels-of-the-complete-rank-two-section-and-the-norm-of-the-physical-cell-ratios.md) pulls back by \([2]\) to the common row \(s_1\) on degree \(288\). Thus its six factors have arguments \(\gamma z\) with \(\gamma\) twice each of \(\delta,2\delta,4,\delta^3,2+\delta,2-\delta\), and \(\sum_\gamma N\gamma=d\). Taking the reduced logarithmic derivative of the original product gives the exact identity
\[
 B_Q=\frac1d\sum_\gamma \gamma\,h_{[\gamma]Q},
                \qquad  h_T=-p\,a(T).
 \tag{10}
\]
Indeed \(D\log f(Q)+d a(Q+Z)\) is \(\sum_\gamma\gamma a(\gamma Q)\): the linear terms in \(\bar Q/A_\Lambda\) cancel because the norms add to \(d\), and the shift by \(Z\) in \(S\) was rigidified. All \(\gamma\) are units on the selected \(p\)-kernels, so these are the six honest division constants from the main note; \(B_{uQ}=u^{-1}B_Q\) for \(u\in\mu_6\). In particular the rational numerator in (5) yields the original weight vector in (9), now paired with a fixed-six-multiplier construction on that same étale kernel. Equation (9) determines a reduction, not the valuation of its possible cancellation. Formula (8) keeps the full higher characteristic-zero correction. The one specified arithmetic pairing has not been shown nonzero at infinitely many physical places.

## A genuine nonzero algebraic logarithmic form for the first physical digit

There is a characteristic-zero nonvanishing statement for the finite linear form in (9). For every sufficiently large study prime,
\[
                 \mathcal B_p=\sum_{Q\in E[V]-\{O\}} b_Q\log_\pi B_Q
                         \ \ne 0,\qquad
                 \log_p(1+p)H_1'(0)\equiv\mathcal B_p\pmod {p^2}.
 \tag{11}
\]
All the logarithms in the nonvanishing assertion use the *physical* place. The opposite place enters only to prove that a global tensor is nonzero. In particular (11) by itself does not exclude \(\mathcal B_p\in p^2\).

Here are the integral opposite-place computations. Put \(e=p-1\), let \(q\) be a generator of \(E[V]\), and for this paragraph take the completion at \(V\). At this place the entire subgroup is connected. Its primitive division parameter has valuation \(1/e\). The extension it generates has tame inertia of order \(e\), by the height-one Lubin–Tate description, or the Eisenstein equation of degree \(e\) for any unit multiple of the Lubin–Tate uniformizer. Consequently \({\rm Gal}(K(E[V])/K)=\mathbf F_p^\times\), since the full possible scalar group already occurs on this inertia. Write \(s\) for any integral parameter with \(ds(O)=\omega(O)\), and choose
\[
        w(s)=e^{-1}\sum_{\lambda\in\mu_e}\lambda^{-1}[\lambda](s).
\]
The \(\mathbf Z_p\)-action on the height-one formal group defines the terms, including Teichmüller scalars \(\lambda\); the displayed sum means the ordinary sum of their parameter power series. The resulting series is integral, has derivative 1 and satisfies \(w([\lambda]P)=\lambda w(P)\). The elliptic logarithm in this coordinate is \(z=w+O(w^p)\) as a characteristic-zero series, since its \(\mu_e\)-weight is one. As usual, this truncated comparison is not an assertion that the elliptic logarithm of \(q\) is a nonzero number. Setting \(w_q=w(q)\), one has \(w([u]q)=\omega(u)w_q\) for every \(u\in\mathbf F_p^\times\), because \([u]\) and its \(\mathbf Z_p\)-Teichmüller lift act identically on \(E[V]\).

Use the **opposite** integral theta germ \(S_{V}^d f\), whose logarithmic-coordinate Taylor coefficients are the given characteristic-zero coefficients of \(s_1\). Its first two nonzero homogeneous terms are
\[
            s_1(z)=c_6 z^6(1+c z^6+O(z^{12})),\qquad c_6 c\ne0 .
\]
Here the six-kernel factorization gives the exact order six, and the nonzero twelfth coefficient follows from the [calibrated value at twelve](../results/R1376-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md) together with the fixed unary square formula of R1397. Equivalently the source and normalization are the same low absolute nonzero rows used in R1398 and R1401. These are fixed algebraic constants; their nonunit primes may be omitted. For \(p>13\) sufficiently large, switching between \(z\) and \(w\) does not change these two displayed terms. The integral series itself, not an evaluation of its logarithmic-coordinate series, is evaluated at \(q\).

At this place the opposite rigidifier is the actual value of this integral theta series on the connected kernel: \(b_{[u]q}=V^{-1}s_{1,V}([u]q)\). The full Weyl-germ comparison giving (3) of the preceding note, now on this connected side, also identifies the *logarithmic derivative*:
\[
           B_{[u]q}=-\frac p d D\log s_{1,V}([u]q).
 \tag{12}
\]
Indeed the linear term of the reduced Weyl translate equals \(D\log f+d a(Q+Z)\), and the two terms are \(-d B_Q/p\) by (1),(9). This deals with both the actual reduced linear phase and the ordinary sigma normalization. The invariant derivative in the \(w\)-parameter has unit multiplier \(1+O(w^{p-1})\) with integral coefficients. Using \(s_{1,V}(w)=c_6w^6\) times an integral unit therefore gives
\[
     \frac{B_{[u]q}w([u]q)}{-6p/d}
          =1+c\,\omega(u)^6w_q^6+O(w_q^7)
\]
where the power-series remainder is integral before evaluation. For the \(V\)-adic logarithm this same leading term survives: for \(j\ge2\) one has \(6j/e-v_p(j)>6/e\), since \(v_p(j)\le(j-1)/(p-1)\). In the sum against \(\omega(u)^{-6}\), the logarithms of the common scalar \(-6p/d\) and of \(w([u]q)=\omega(u)w_q\) cancel independently of the uniformizer branch. Orthogonality and \(e\) being a unit give
\[
 \sum_{u}\omega(u)^{-6}b_{[u]q}\ne0,\qquad
 \sum_{u}\omega(u)^{-6}\log_V B_{[u]q}\ne0 .                         \tag{13}
\]
Their leading terms are \(e c_6w_q^6/V\) and \(e c w_q^6\), respectively. The identity (10) sends a rotation \(u_0\in\mu_6\) to \(B_{[u_0]Q}=u_0^{-1}B_Q\); in the multiplicative group tensored with \(\mathbf Q\) this is the same class. The cell \(b_{[u_0]Q}=b_Q\) since the whole old section is \(\mu_6\)-invariant and the opposite connected evaluation is equivariant. Thus (13) detects a faithful character of the cyclic quotient \(C=\mathbf F_p^\times/\mu_6\), of order \(e/6>1\).

To relate the two Fourier orientations, consider the finite-dimensional **abstract rational** \(C\)-module \(M\) spanned by the classes \([B_{[u]q}]\) in \(K(E[V])^\times\otimes_\mathbf Z\mathbf Q\). The second inequality of (13) implies the faithful rational character summand of \([B_q]\) is nonzero: otherwise every evaluation of its faithful Fourier vectors, in particular its independent \(V\)-adic logarithm, would vanish. A cyclic rational module for a cyclic group of order \(m\) has only one rational irreducible representation on which the characters have order \(m\), namely \(\mathbf Q(\mu_m)\). In that summand the cyclic vector has nonzero projection to **every** primitive complex character, by extending scalars from \(\mathbf Q\). This argument does not assert that a chosen place of \(K\) is fixed under a cyclotomic automorphism. The first inequality of (13) gives a nonzero algebraic Fourier scalar of the original cell at one such character. Taking the inverse character component on \(M\) therefore shows that
\[
              \sum_{Q\ne O} b_Q\otimes[B_Q]
                    \ \ne0\quad\hbox{in }\overline{\mathbf Q}
                               \otimes_\mathbf Q M .
\]
Finally each \(B_Q\) is a unit at the *physical* place \(\pi\), by (9). On \(M\) the physical logarithm is injective over \(\mathbf Q\): any multiplicative relation with zero logarithm can be cleared of rational exponents, and the kernel of the logarithm on the units of a finite extension of \(\mathbf Q_p\) is its torsion. Baker–Brumer applied to a multiplicative basis then gives linear independence of its physical logarithms over the embedded algebraic numbers. It does not require that the \(B_Q\) be units at every other place. The tensor inequality proves the first assertion of (11); its congruence is exactly (9) and the integral tail bound. A uniform upper bound of one on \(v_\pi(\mathcal B_p)\) for infinitely many \(p\), or control of cancellation with the full second and higher terms when that valuation is larger, remains an arithmetic question.

## Supplement: independent logarithmic forms on the full original ordinary tower

### Independent algebraic logarithmic forms at successive ordinary division levels

Continue with the physical split CM prime, both local places, the normalized original section \(s_1\) and its measure from [the curvature cover and its first-layer residues](../notes/2026-12-08-the-ordinary-curvature-cover-and-its-actual-first-layer-residues.md). For every sufficiently large such \(p=\pi V\) and every \(k\ge1\), let \(Q=Q_{k,c}\) run over the **primitive** points of \(E[V^k]\), corresponding to \(c\in(\mathbf Z/p^k)^\times\) as in the [complete additive Fourier identity](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md). The masses of these actual unit cosets are \(b_{k,Q}=V^{-k}s_{\rm rig}(Q)f(Q)\). They are units at the physical place: here the support of the section divisor consists of the fixed old kernels, and the primitive étale point and origin or any old nonzero pole have disjoint reductions. These masses sum to zero for each \(k\).

Define the algebraic number
\[
       B_{k,Q}=-\frac{p^k}{d}\sum_\gamma \gamma\,a([\gamma]Q),
       \qquad {\cal B}_{p,k}=\sum_{Q\ {\rm primitive}} b_{k,Q}\log_\pi B_{k,Q}.
 \tag{1}
\]
The six \(\gamma\)'s are precisely twice the six CM arguments in the old section's sigma product; they do not vary with the level or prime. Reduced zeta at each of these torsion points is algebraic. Equivalently the logarithmic derivative in (1) is that of the genuine reduced Weyl translate of \(s_1\). In particular \(B_{1,Q}\) is exactly \(B_Q\) of the preceding note.

For all \(k\), there is a double-precision estimate
\[
       v_\pi\big(\log_p(1+p)H'_1(0)-{\cal B}_{p,k}\big)\ \ge\ 2k.
 \tag{2}
\]
Moreover for the fixed physical embedding the entire family
\[
                    {\cal B}_{p,1},{\cal B}_{p,2},\ldots
 \tag{3}
\]
is linearly independent over the embedded algebraic numbers. Hence if the original derivative vanishes, it is approximated at all those precisions by nonzero, linearly independent logarithmic forms evaluated at the very same physical prime. In particular no exact identity under taking norms or summing children can make these finite forms stabilize in a finite-dimensional algebraic-linear space. This statement does not forbid their convergence to zero.

## Exact first moments and the accuracy

The full Amice transform at \(c+p^k\mathbf Z_p\), divided by its nonzero mass, is the normalized Weyl translate at \(Q\), with invariant variable \(\epsilon_k\log(1+T)\), \(\epsilon_k=\Omega_*(\pi/V)^k\). Its logarithmic derivative at zero therefore gives the exact conditional first moment
\[
 t_{k,Q}:=\frac{\int_{c+p^k\mathbf Z_p}x\,d\mu(x)}{b_{k,Q}}
           =\epsilon_k\sum_\gamma\gamma a([\gamma]Q)
           =-d\Omega_* B_{k,Q}/V^{2k}.
 \tag{4}
\]
To verify that the factor in the middle is the appropriate reduced derivative, each sigma factor contributes \(\gamma\zeta(\gamma q)\) at a complex lift \(q\), and the Weyl translation contributes \(-d\bar q/A_\Lambda\). Their sum is the displayed reduced expression because \(\sum N\gamma=d\). This computation is of the finite Taylor germ in the Fourier identity. On the opposite, connected side it equals \(D\log s_{1,V}(Q)\), where \(s_{1,V}\) is the actual integral translated theta series in that formal disk. The latter equality also follows by differentiating the torsion rigidification identity of that theorem; a scalar choice in its value cannot change this derivative.

Since the measure is bounded and \(b_{k,Q}\) a unit, \(t_{k,Q}\in c+p^k\mathcal O\). In particular \(B_{k,Q}\) is a physical unit. On the original coset expand \(\log_p x\) about \(t_{k,Q}\). The linear term has integral exactly zero by the definition of the mean, and each term of degree \(j\ge2\) has valuation at least \(jk-v_p(j)\ge2k\) for \(p>3\). The sum converges uniformly. The common factor \(-d\Omega_*/V^{2k}\) in the logarithm of the mean contributes zero after summing the masses. This proves (2). The refinement identity for the means themselves is exact:
\(
    b_{k,Q}t_{k,Q}=\sum_{Q'\rightarrow Q}b_{k+1,Q'}t_{k+1,Q'}.
\)
The parents are obtained by the actual physical labels (on the opposite curve \([V]Q'=[\pi]Q\)). Applying a logarithm to the means before summing is the source of the nonconstant forms in (3).

## A nonzero component of exact conductor at every layer

Let \(e=p-1,\ e_k=ep^{k-1}\). The one-sided division field \(F_k=K(E[V^k])\) has Galois group \((\mathbf Z/p^k)^\times\) and is totally ramified of degree \(e_k\) at \(V\): the local height-one Lubin–Tate action already gives the whole possible scalar group. Fix a primitive \(q\) at level \(k\), take the integral \(\mu_e\)-eigenparameter \(w\) at \(V\) constructed in the preceding note, and write \(w_q=w(q)\), of valuation \(1/e_k\). Let \(\tau\) generate the last wild subgroup for \(k\ge2\), acting by \(1+p^{k-1}\). Then
\[
  D_q:=w(\tau q)-w(q),\qquad v_V(D_q)=1/e.
 \tag{5}
\]
Indeed \(\tau q=q+R\) with \(R\) primitive first-layer connected torsion. In an integral formal group parameter \(F(X,Y)-X=Y\) times a unit at such \(X,Y\). Both \(w_q\) and \(D_q\) are multiplied by the same \(\lambda\) under \(q\mapsto[\lambda]q\), \(\lambda\in\mu_e\). In this assertion one uses the actual \(\mathbf Z_p^\times\)-Teichmüller lifts at level \(p^k\), not arbitrary integer representatives of their reductions modulo \(p\).

The two opposite-place series which govern the first-layer proof are integral near the origin:
\[
 s_{1,V}(w)=c_6 w^6(1+c w^6+\cdots),\qquad
 T(w)=wD\log s_{1,V}(w)/6=1+c w^6+O(w^7).
 \tag{6}
\]
The coefficients of the remainders are integral, and \(c_6,c\) are units for all sufficiently large study primes, from the actual order six and nonzero twelfth coefficient in the preceding note. At \(q\) one has \(b_{k,q}=s_{1,V}(q)/V^k\) and \(B_{k,q}w_q/(-6p^k/d)=T(w_q)\). The logs of \(w([\lambda]q)\) in the second expression are constant as \(\lambda\) varies, and thus vanish under the nontrivial character \(\lambda^{-6}\).

If \(k=1\), the faithful tame projection is nonzero for both rows by (13) of the preceding note. For \(k\ge2\), first apply \(\tau-1\), then sum against \(\lambda^{-6}\). The first row has leading term \(6e c_6 w_q^5D_q/V^k\). Indeed \(v_V(D_q)>v_V(w_q)\), so the linear Taylor term from \(w^6\) has strictly lower valuation than every nonlinear term and every term from the higher integral coefficients. For the logarithmic row do **not** approximate \(\log T(w_q)\) itself by its linear term on deep torsion. Instead
\[
       \log T\big(w(\tau q)\big)-\log T(w_q)
           =\log\!\left(T(w_q+D_q)/T(w_q)\right).
\]
The argument minus 1 is \(6c w_q^5D_q\) to strictly higher valuation. This has valuation \(5/e_k+1/e>1/e\), so the logarithm preserves that leading term, uniformly for each \(k\). Afterwards the \(\lambda^{-6}\)-sum multiplies the leading term by \(e\) and gives a nonzero number. This argument uses only the one opposite-place logarithm to certify a nonzero Fourier component in the abstract multiplicative group. The value in (1) is always the physical logarithm.

For clarity, pass to the cyclic group \(C_k=(\mathbf Z/p^k)^\times/\mu_6\). The classes \([B_{k,Q}]\) modulo torsion and the actual \(b_{k,Q}\) both factor through this quotient as functions of their label. The indicated tame character is faithful on the tame quotient of order \(e/6\); applying \(\tau-1\) requires the wild part to have full order \(p^{k-1}\). Hence the opposite-place tests prove that some algebraic Fourier scalar of the \(b\)-row at a character of exact order \(e_k/6\) is nonzero, and that the abstract cyclic rational module generated by \([B_{k,q}]\) has a faithful rational cyclotomic component. After extending scalars this latter cyclic vector has nonzero projection to each character of that order, including the inverse character needed for the \(b\)-scalar. It follows that the tensor \(\sum_Q b_{k,Q}\otimes[B_{k,Q}]\) has nonzero projection to exact conductor \(p^k\) on its multiplicative factor.

For any finite set of layers, work in \(F_m\) at the largest layer in a putative dependence, acting only on the multiplicative factor of each tensor. The exact-conductor component of the top tensor just proved is nonzero; the lower tensors are all killed by that projector. This proves their linear independence over \(\overline{\mathbf Q}\). All of the arguments of the logarithms are physical units. The physical logarithm is \(\mathbf Q\)-linearly injective on their abstract multiplicative span modulo torsion, by the finite-local-field unit kernel. Baker–Brumer therefore preserves that independence after extension of scalars to algebraic numbers. This proves (3).

The precision in (2) is a lower bound on a **difference**, valid at the original \(p\). When \(H'_1(0)=0\) it implies \(v_\pi({\cal B}_{p,k})\ge2k\) on this whole sequence. The nonzero exact-conductor components prove neither a physical upper bound for any of these valuations nor a lower bound on the limit.

## Supplement: pure wild logarithms and the exact original isogeny norm

### The pure wild logarithms and their exact ordinary isogeny norm

Use the old split prime \(p=\pi V,\ V=\bar\pi\), the six-kernel theta section \(s=s_1\) of degree \(d=288\), and the labels, masses and conditional means of [the successive-level formulas](../notes/2026-12-08-independent-logarithmic-forms-at-successive-ordinary-division-levels.md). In particular \(F_k=K(E[V^k])\), \(e=p-1\), \(M_k=F_k^{\mu_e}\); at the place \(V\) this last field is totally ramified of degree \(p^{k-1}\), while it is unramified at the physical \(\pi\). The elements of \(\mu_e\subset\mathbf Z_p^\times\) act by their integral residues at each finite level. This use of labels is not an assertion that they are algebraic endomorphisms of the characteristic-zero elliptic curve.

For \(Q=Q_{k,v}\) primitive, aggregate its whole tame orbit using
\[
    \Delta_{k,v}=\prod_{\lambda\in\mu_e}B_{k,[\lambda]Q}\in M_k,\qquad
    h_{k,v}=\sum_{\lambda\in\mu_e}b_{k,[\lambda]Q}\in M_k,\qquad
    {\cal D}_{p,k}=\frac1e\sum_{v\in\Gamma_k}h_{k,v}\log_\pi\Delta_{k,v},
 \tag{1}
\]
where \(\Gamma_k=(\mathbf Z/p^k)^\times/\mu_e\). The \(h_{k,v}\)'s are exactly the finite coefficients of the original trivial-tame Mellin measure, of augmentation zero. For fixed \(p\) all sufficiently high \(\mathcal D_{p,k}\) are linearly independent over the algebraic numbers, and
\[
       v_\pi\big(\log_p(1+p)H'_1(0)-\mathcal D_{p,k}\big)\ge k .
 \tag{2}
\]
To see the accuracy, the conditional means on each tame orbit satisfy \(t_{k,\lambda v}\equiv\lambda v\bmod p^k\), and \(\log_p\lambda=0\). Thus replacing each of their logarithms by the unweighted orbit mean affects every summand by a multiple of \(p^k\). The common scalar in (4) of the successive-level formulas cancels by zero mass. This proves (2) without assuming that its aggregate mass on a particular orbit is a unit.

At the opposite place, the uniformizer parameter and actual derivative give \(v_V(B_{k,Q})=k-1/(ep^{k-1})\). Hence \(p^{ke}/\Delta_{k,v}\) is an actual uniformizer of the local pure wild extension \(M_k\). In particular if \(k\ge2\) and \(\tau\) generates its last order-\(p\) subgroup, \(\tau\Delta/\Delta\) cannot be a root of unity. The global field \(F_k\) is unramified at \(\pi\) and thus does not contain a primitive \(p\)-th root of unity. All its roots of unity consequently have prime-to-\(p\) order and are fixed by the inertia \(\tau\) at \(V\). If \(\tau\Delta/\Delta\) were such a root, iteration would make its \(p\)-th power one, hence it would be one, contradicting the uniformizer valuation in the last layer. Thus the rational multiplicative module generated by \([\Delta]\) has a nonzero faithful pure wild summand. The finite Fourier values of \(h_{k,v}\) are the actual evaluations of \(H_{1,1}\); the [residual independence theorem](../notes/2026-12-08-residual-independence-and-the-centered-primitives-of-the-two-physical-theta-measures.md) proves this bounded series nonzero. The coefficient ring embeds in the discrete valuation ring of the completed maximal unramified extension of \(\mathbf Q_p\). After dividing out its power of \(p\), its first unit coefficient is at a finite index, so Weierstrass preparation gives only finitely many zeros in the open unit disk. In particular for every sufficiently high conductor its values at all primitive characters are nonzero. The faithful rational component of \([\Delta]\) contains every primitive character after scalar extension. This proves that the tensor of (1) has a nonzero exact-conductor component at each sufficiently high level. Projecting a putative finite dependence on its largest level and using Baker–Brumer for the physical units, as in the preceding note, proves the asserted independence. This argument only uses the original trivial tame component.

One can retain \(2k\) accuracy in (2) by an explicit algebraic correction. The accuracies of the means imply \(-B_{k,\lambda Q}^{\,e}/\Delta_{k,v}\in1+p^k\mathcal O_\pi\), because the product of all \(e\) Teichmüller units is \(-1\). Put
\[
        C_{p,k}=\frac1e\sum_{v,\lambda}
             b_{k,[\lambda]Q}\left(-B_{k,[\lambda]Q}^{\,e}/\Delta_{k,v}-1\right)
             \in K .
\]
Galois descent holds by reindexing the full sums, with rational coefficients. The logarithm of the unit in parentheses before subtracting 1 is congruent to its difference from 1 modulo \(p^{2k}\). Summing proves
\[
       \log_p(1+p)H'_1(0)\equiv\mathcal D_{p,k}+C_{p,k}\pmod {p^{2k}}.
 \tag{3}
\]
No height bound on \(C_{p,k}\) sufficient for an infinitude result is asserted here.

## A complete characteristic-zero norm defect

On the elliptic vector extension use the reduced coordinate of the specific old section,
\[
       A(P)=\frac1d\sum_\gamma\gamma a([\gamma]P),\qquad
       B_{k,P}=-p^k A(P).
\]
This notation for \(A(P)\) denotes the reduced lift at torsion when the point is algebraic. In the complex uniformization \(A(P)=d^{-1}(\log s)'(z)-\bar z/A_\Lambda\). The rational logarithmic derivative of the quotient of two equal-degree sections is
\[
       r_p(L)=s(\pi l)/s(Vl),\qquad W(L)=D\log r_p(L).
\]
Their automorphy factors agree because \(\pi,V\) have equal norm and preserve the given old level; equivalently \(r_p\) is the ratio \(G_\pi f([\pi]L)/(G_V f([V]L))\) of the previous curvature note. In particular \(r_p\in K(E)^\times\). Its divisor \([\pi]^*D_s-[V]^*D_s\), \(D_s=\operatorname{div}(s)\), is nonzero: the fiber over the old zero \(O\) contains the nonzero \(\pi\)-kernel, whereas the other divisor does not meet that kernel away from \(O\). Thus \(W\ne0\).

The actual father \(P\) and its \(p\) primitive children have the form \(P=[V]L,\ Q'=[\pi]L\) as \(L\) ranges over the whole fiber. This is the original relation \([V]Q'=[\pi]P\); multiplication by \(\pi\) permutes the \(V\)-power torsion. Subtraction of the two logarithmic derivatives cancels the nonholomorphic linear term and gives
\[
         \pi A([\pi]L)-V A([V]L)=W(L)/d.
\]
It follows that the ordinary monic norm polynomial, with the base variable \(P\) and an independent variable \(Y\),
\[
     \Xi_p(P,Y)=\prod_{[V]L=P}\left(1+\frac{W(L)}{d V Y}\right)
                     \in K(E)(Y)
\]
is the exact defect on every layer:
\[
 \frac{\prod_{Q'\mapsto P} B_{k+1,Q'}}{(V^2B_{k,P})^p}
             =\Xi_p(P,A(P)),\qquad
 \frac{\operatorname{Norm}_{M_{k+1}/M_k}\Delta_{k+1,v'}}
      {(V^{2e}\Delta_{k,v})^p}
             =\prod_{\lambda\in\mu_e}
                        \Xi_p([\lambda]P,A([\lambda]P)).
 \tag{4}
\]
Here \(v'\) lifts \(v\) in the original principal-unit labels. The coefficient of \(Y^{-p}\) is the nonzero rational function \({\rm Nm}_{[V]}W/(dV)^p\). In particular the norm cannot be obtained by taking a norm of each of the six reduced zeta values separately.

The coefficient of \(Y^{-1}\) is exactly \(D\log g_{\pi,s}(P)/d\) with \(g_{\pi,s}(P)=s(\pi P)/s(P)^p\). Indeed \([V]_*D_s=D_s\) on the fixed old divisor, since \(V\) acts as a permutation of each old kernel. Commuting the coprime \(\pi\) and \(V\) pullbacks and pushforwards gives \(\operatorname{div}{\rm Nm}_{[V]}r_p=[\pi]^*D_s-pD_s=\operatorname{div}g_{\pi,s}\). The two functions differ by a scalar, and \({\rm Tr}_{[V]}D\log r_p=V D\log g_{\pi,s}\); this proves the asserted coefficient including its frame.

There is also an exact special-fiber determinant formula. Put \(u_f=d^{-1}D\log f,\ K(P,Y)=Y^p-HY-D^{p-2}x(P+Z)\) as in the curvature note. In characteristic \(p\) the same rational expression for \(r_p\) gives
\(\bar W/(d\alpha)=-G(L)/\alpha-u_f(P)\), where \(\alpha=H=\bar V,\ P=[V]L\); the Frobenius numerator \(f([\pi]L)=f(L)^p\) has derivative zero. The \(p\) values of \(G(L)/\alpha\) on this fiber are all the roots of \(K(P,Y)\). Hence
\[
                 Y^p\bar\Xi_p(P,Y)=K(P,Y-u_f(P)).
 \tag{5}
\]
The identity is first in the rational function field. At every physical primitive point \(P\) and every preimage \(L\) the old functions in question are units: the zeros in \(D_s\) have old order, and reduction preserves the full order of the \(V\)-primary points. Good integral logarithmic derivatives and the étale trace then give pointwise-integral coefficients of \(\Xi_p\). In particular every coefficient of \(Y^{-j}\) for \(1\le j\le p-2\) is a multiple of \(p\) there, with \(\pi\)-valuation normalized to one.

## The Frobenius in the physical norm congruence

Let \(\phi\) be physical unramified Frobenius, acting on the primitive points by \([\pi]\). In the opposite Tate module the image of \(\pi\) is the rational \(p\)-adic scalar given by \(V\) in the physical embedding (the complex conjugation identifies the embeddings). From (4) of the successive-level formulas \(B_{k,[\pi]P}/(V B_{k,P})\in1+p^k\mathcal O_\pi\), since the two conditional means agree with their original labels modulo \(p^k\). Exact algebraicity gives \(\phi B_{k,P}=B_{k,[\pi]P}\). The coefficient of \(Y^{-1}\) in (4) at \(Y=A(P)\) equals
\[
       \frac{D\log g_{\pi,s}}{d A(P)}
                  =\pi\left(\frac{\phi B_{k,P}}{B_{k,P}}-V\right)
                  =p\left(\frac{\phi B_{k,P}}{V B_{k,P}}-1\right).
\]
The higher coefficients \(2\le j\le p-2\) in (5) contribute at valuation at least \(2k+1\), since \(v_\pi(1/A(P))=k\). The last two coefficients are integral and also meet this bound for \(p\ge5\). Expanding both logarithms at their physical units thus gives the genuine approximation
\[
 \log_\pi \operatorname{Norm}_{M_{k+1}/M_k}\Delta_{k+1,v'}
       \equiv p\,\phi\log_\pi\Delta_{k,v}+p e\log_\pi V
                        \pmod {p^{2k+1}}.
 \tag{6}
\]
In this computation one only uses \(\log(1+x)=x+O(p^{2k})\) for \(x\in p^k\mathcal O\), then multiplies by \(p\), and sums the full \(\mu_e\)-orbit. In particular \(D_{k,v}=\phi^{-k}(\Delta_{k,v}/V^{ke})\) satisfies the untwisted local estimate
\[
     p^{-1}{\rm Tr}_{M_{k+1}/M_k}\log_\pi D_{k+1,v'}
                   \equiv \log_\pi D_{k,v}\pmod {p^{2k}} .
 \tag{7}
\]
Here the trace on logarithms denotes the Galois sum in a common physical embedding. An invariant interpretation is to take the logarithm of the global norm before completing; no claim about a particular splitting degree of the physical place in the single layer is necessary.

## Why the displayed defect is not a function on the old elliptic base

This last assertion is over characteristic zero. View \(E^\natural\) as the nonsplit extension of \(E\) by its one-dimensional vector group. A convenient local algebraic coordinate on a Zariski open is \(Y\) such that the torsion lift of \(P\) has \(Y=A(P)\). To check this directly, \(a(P)=\zeta(P)-\bar P/A_\Lambda\) has the usual rational Weierstrass addition term, giving the standard vector extension in a rational splitting, and at a torsion point its graph is torsion. It is nonsplit because a rational additive correction would give a rational primitive of \(x\omega\), which has a single double pole. More explicitly, differentiating the rational addition formula at \(O\), after its principal term, forces the derivative of a rational splitting to equal \(-x+\text{constant}\); the same pole argument applies. The coordinate \(A(P)\) differs from \(a(P)\) by the rational function \(d^{-1}D\log(s/\sigma^d)\) because their degree-one nonholomorphic linear terms agree. CM multiplication by \(\gamma\) on the vector direction is \(\bar\gamma\), as follows from the cancellation in \(\gamma a(\gamma P)-N\gamma\,a(P)\). Equivalently this is the action on \(H^1(E,\mathcal O)\).

The torsion lifts of \(\bigcup_k E[V^k]\) are Zariski dense in this extension. Their underlying subgroup is divisible and dense in \(E\), so their closure is a connected algebraic subgroup surjecting to \(E\). If it omitted the vector part it would give an isogenous elliptic subgroup, splitting the extension after a finite isogeny. Pullback of a nonzero class of \(H^1(E,\mathcal O)\) along an isogeny is injective in characteristic zero. Therefore the whole extension occurs. Since \(\Xi_p\) has a pole of order \(p\) in the extra coordinate \(Y=0\) generically, (4) cannot be replaced on the whole tower by a fixed rational function of \(P\) alone.

This also applies after the **actual** complete tame norm, as follows. Take one representative of each class of \(\mu_e/\mu_6\), and let \(A_0\) be the connected abelian closure in the product \(E^m\) of the tuples \(([\lambda]P)_\lambda\) on the same divisible subgroup. Each coordinate is onto. For two distinct representatives the coordinate maps are not proportional over \(K\); otherwise restriction to the torsion subgroup would imply that their quotient as \(p\)-adic scalars lies in \(K\), whose roots of unity are only \(\mu_6\). The analogous closure of the torsion lifts is the image \(A_0^\natural\subset(E^\natural)^m\). Here are details sufficient for this fact. Choose an isogeny from \(E^r\) to \(A_0\) and express its inclusion into \(E^m\) by a CM matrix of rank \(r\). Its induced map of vector extensions has finite kernel and on the vector parts is the entrywise conjugate matrix. All torsion lifts in the tuple belong to its image, since torsion lifts uniquely through a vector extension and torsion in \(A_0\) lifts to torsion of \(E^r\). A connected proper subgroup of that image which still surjects to \(A_0\) would omit some vector direction. A nonzero linear functional around that omission would split a nonzero vector extension of \(E^r\) after isogeny: the coordinate classes in \(H^1(E^r,\mathcal O)=H^1(E,\mathcal O)^r\) are independent, so each nonzero pushed-out vector direction has nonzero class. This is impossible. More explicitly, pull the subgroup back to \((E^\natural)^r\), take its identity component, then quotient the vector group by the kernel of the selected functional containing its vector intersection; the resulting surjective subgroup has finite kernel over \(E^r\), providing precisely the forbidden splitting after isogeny.

Over the geometric generic base point of \(A_0\), the functions \(Y_\lambda\) in these coordinates are affine-linear on the vector fiber with pairwise nonproportional linear parts (the conjugate rows of the matrix). The generic hyperplane \(Y_{\lambda_0}=0\) is a genuine order-\(p\) pole for the \(\lambda_0\) norm factor in (4); its numerator has nonzero constant term there. The other coordinates vary nontrivially on that hyperplane, so their \(\Xi_p\) factors neither vanish nor have a pole identically along it. When there is only one representative the first assertion alone suffices. The other \(\mu_6\) terms in the same class are identical factors: \(W(uL)=u^{-1}W(L)\) and \(A(uP)=u^{-1}A(P)\). Thus the product has a vertical pole of order \(6p\), precluding descent to any single fixed rational function on the underlying abelian base, even after including all the tame coordinates. This conclusion is about a proposed identity for the full tower with a fixed algebraic base correction; it does not exclude approximation, a level-dependent scalar, or a Coleman function. The original physical criterion remains the nonvanishing of \(H'_1(0)\) for infinitely many primes.

### Primary reference for the algebraic logarithm theorem

The Baker–Brumer input used in the two supplements is A. Brumer, “On the units of algebraic number fields,” *Mathematika* **14** (1967), 121–124, Theorem 1, [doi:10.1112/S0025579300003703](https://doi.org/10.1112/S0025579300003703). It concerns linear independence of algebraic-number logarithms over the algebraic numbers in the fixed physical completion. It supplies no quantitative lower bound uniform in the division level; the distinction between nonzero finite forms and their possibly zero limit is retained above.


## Supplement: exact norm accuracy and the fixed old second trace

### The exact accuracy of the Frobenius norm on the primitive wild tower

Use (1)–(7) of [the pure wild norm](../notes/2026-12-08-the-pure-wild-logarithms-and-their-exact-ordinary-isogeny-norm.md), including its given generators, old theta section and physical prime. We determine the error in (6) there. At each fixed sufficiently large study prime, for all sufficiently large \(k\) and **every** primitive label \(v\), the valuation of this error is exactly \(2k+1\). This applies after the complete tame norm. The proof identifies its leading term as a nonzero rational function on the actual characteristic-\(p\) abelian variety of the tame labels. Its nonvanishing controls a norm defect on individual orbits; it does not assess the original derivative's sum against the zero-mass toric row.

Set \(P=[V]L,\ U=[\pi]L,\ w_T=W(L+T)/(dV)\) for \(T\in E[V]\), \(w_*=p^{-1}\sum_Tw_T\). The first coefficient of the norm polynomial gives \(w_*=D\log g_{\pi,s}(P)/(pd)\). At the physical place it is integral at all primitive \(P\). One direct verification, valid on the complement of the old pole locus as a function of the special fiber, uses
\[
       g_{\pi,s}=\frac{s(\pi P)}{s(P)^p}
                   =G_\pi(P)\frac{f([\pi]P)}{f(P)^p}\equiv1\bmod p.
\]
Here \(G_\pi\equiv1\) and \([\pi]\) is the original Frobenius on the rational old function \(f\). Clearing the horizontal poles on the smooth model therefore makes the logarithmic derivative divisible by \(p\). At a primitive \(P\) all the relevant denominators reduce to units.

The centered second trace is the rational function
\[
       C_p(P)=\frac1p\sum_{T\in E[V]}(w_T-w_*)^2.
 \tag{1}
\]
To reduce it integrally, use \(t=[\pi]T,\ h_t=-p a(t)\), with \(h_O=0\), and
\[
       l_t(U)=A(U+t)-A(U)-a(t),\qquad l_O=0 .
\]
For \(t\ne O\) these are good rational functions on the elliptic curve, of at most simple poles after reduction. Indeed for every old CM multiplier \(\gamma\) apply the reduced zeta addition formula to \(\gamma U,\gamma t\), then use \(A(t)-a(t)=d^{-1}D\log(s/\sigma^d)(t)\), a fixed rational function integral at the nonzero étale point \(t\). The usual addition rational function has simple poles at \(O,-[\gamma]t\), which remain distinct when reduced. Pullback by the good étale \(\gamma\)'s preserves this assertion. The multiples of \(t\) do not meet the fixed old torsion in the special fiber.

The identity defining \(W\) gives
\[
      w_T-w_O=\frac{-h_t+p l_t(U)}{V^2}.
\]
The sums of \(h_t\) and of \(h_t^2\) over the complete kernel vanish exactly by their respective \(\mu_6\)-weights \(-1,-2\). Hence (1) is integral on the indicated ordinary open, with reduction given by
\[
       \overline{V^4 C_p(P)}
         =-2\sum_t\bar h_t\,\bar l_t(U)
                       -\Big(\sum_t\bar l_t(U)\Big)^2 .
 \tag{2}
\]
Here the \(t\)'s are the whole original étale kernel on the special fiber. To see why the last term survives, one has the exact distribution
\[
     \sum_t l_t(U)=V A([V]U)-p A(U)
            =\frac1d D\log\frac{s(VU)}{s(U)^p}.
 \tag{3}
\]
For the first equality \(\sum_t a(t)=0\) by oddness. The functions \(\sum_t A(U+t)\) and \(V A([V]U)\) have the same antiholomorphic linear term and the same simple polar divisor with residues, since \(V\) permutes the fixed old kernels. Their difference is elliptic holomorphic and is odd, hence zero. The last identity follows from the logarithmic derivative of the true section.

At \(U=t_0\in E[V]-\{O\}\), the quotient in (3) has a zero of order six, because \(s\) has that multiplicity at \(O\), \([V]\) is étale, and the section is nonzero at \(t_0\). The reductions of the horizontal divisors retain these properties. Thus (3) has a simple pole of nonzero residue \(6/d\) there. The first term in (2) has only simple poles in \(U\), while the square of (3) has an actual double pole. In particular \(\bar C_p\) is a nonconstant rational function on the base curve. Pullback by the purely inseparable \([\pi]\) in the \(U\) argument multiplies both pole orders by \(p\), preserving the distinction. Its pole lies over \(P=O\), since \(Vt_0=O\) and \([\pi]\) is bijective on geometric points in the special fiber.

For every primitive \(P\) of depth \(k\), write
\[
       {\cal E}_k(P)=\log_\pi \Xi_p(P,A(P))
                 -p\log_\pi\left(\frac{\phi B_{k,P}}{V B_{k,P}}\right).
\]
The second logarithm has argument \(1+w_*/A(P)\) by the exact first-coefficient formula. Expand each logarithm around 1. The linear parts cancel. For \(k\ge2\) all the terms of degree \(j\ge3\) have valuation at least \(jk-v_p(j)\ge2k+2\), since both the individual \(w_T\)'s and their mean are integral. Using \(A(P)=-B_{k,P}/p^k\), one obtains the entire next digit
\[
          \overline{p^{-2k-1}{\cal E}_k(P)}
                     =-\frac{\bar C_p(P)}{2\bar B_{k,P}^{\,2}}.
 \tag{4}
\]
Summing (4) over the original tame orbit and recalling \(B_{k,[\lambda]P}/B_{k,P}\equiv\lambda\bmod p\) gives
\[
 \overline{\frac{\log_\pi{\rm Nm}_{M_{k+1}/M_k}\Delta_{k+1,v'}
                  -p\phi\log_\pi\Delta_{k,v}-pe\log_\pi V}{p^{2k+1}}}
   =-\frac{1}{2\bar B_{k,P}^{\,2}}\sum_{\lambda\in\mu_e}
                    \bar\lambda^{-2}\bar C_p([\lambda]P).
 \tag{5}
\]
The scalar \(\lambda\) is a Teichmüller **label** in the physical residue. In particular for \(u\in\mu_6(K)\) acting on the étale curve it is the scalar of \(u\) in the opposite embedding, namely the physical reduction of \(u^{-1}\). Since \(W(uL)=u^{-1}W(L)\), the function \(C_p\) has CM-weight \(-2\). Thus the six terms for each class of \(\mu_e/\mu_6\) coincide in (5).

For completeness we show that the remaining projections of the function in (5) cannot cancel at infinitely high primitive levels. In the algebraic closure of the physical residue field let \({\cal H}=\bigcup_kE[V^k]\) and let \(A_0\subset E^m\) be the reduced Zariski closure of \(P\mapsto([\lambda_i]P)_i\), for representatives \(\lambda_i\) of \(\mu_e/\mu_6\). As in [the residual independence proof](../notes/2026-12-08-residual-independence-and-the-centered-primitives-of-the-two-physical-theta-measures.md), it is a connected abelian variety, and its coordinate maps \(\ell_i:A_0\to E\) are surjective and pairwise nonproportional in \({\rm Hom}^0(A_0,E)\) over \({\rm End}^0(E)=K\). A proportionality would put a nontrivial ratio of the Teichmüller scalars in the étale \(p\)-adic image of \(K\), whose only roots of unity are \(\mu_6\). For any \(i\), on an irreducible component of the fiber \(\ell_i^{-1}(O)\), every \(\ell_j,\ j\ne i\), is nonconstant and hence surjective. Thus the pullback of the actual pole of \(\bar C_p\) there cannot be cancelled by the other terms. If \(m=1\), the pole already gives the assertion. The rational function
\[
                  F=6\sum_i \bar\lambda_i^{-2}\ell_i^*\bar C_p
\]
on \(A_0\) is nonzero.

We need a stronger fact than graph density alone to assert *every* label is eventually nonzero. The function and its supports on \(A_0\) are defined over a finite field. Let \(Z_0\) be any proper closed subset of \(A_0\) defined over a finite field, for example the union of the relevant zero and pole loci. Its intersection with this one-sided graph consists of points of bounded order. In fact some power of Frobenius preserves \(Z_0\) and acts on \({\cal H}\) by a unit of \(\mathbf Z_p\) of infinite order, a positive power of the étale image of \(\pi\). This unit is non-torsion because \(\pi\) has complex norm \(p\). Its generated procyclic group contains \(1+p^a\mathbf Z_p\) for some fixed \(a\). Consequently the orbit of any graph point of exact order \(p^k\), \(k>a\), contains its entire additive translate by the graph of \(E[V^{k-a}]\). If such points belonged to \(Z_0\) for a sequence \(k\to\infty\), take the decreasing Zariski closures of the tail unions of these finite cosets. The closures stabilize by Noetherianity. The stable nonempty closed subset is invariant under translation by every fixed graph torsion point, because all high cosets contain its translation subgroup. The graph is dense in \(A_0\), so this closed set is all of \(A_0\), contrary to its inclusion in \(Z_0\). This argument permits the threshold to depend on \(p\) and on the specified rational function.

It follows that the right side of (5) is nonzero for all sufficiently high \(k\) and every primitive label, proving the exact valuation claimed. In particular the extra digit in the physical Frobenius norm congruence cannot be iterated even once by declaring its scalar correction zero. Its exact leading trace comes from the original rank-two section and original full tame orbit. The logarithmic moment \(H'_1(0)\) still involves the coefficients \(h_{k,v}\) of the original zero-mass measure; this calculation of an individual norm defect does not remove those weights from the question.

## A fixed old rational function for the entire second trace

In fact the moving étale sum in (2) can be eliminated **in characteristic zero**. For this last statement one may restrict to the positive-density subray on which \(V\) fixes every point of the original section divisor. This amounts to adding the fixed old division order (including the two order-seven kernels) to the ray. Without fixing the individual points the same computation retains the finite permutation of the original marks. Nothing in this restriction changes the original curve or its physical derivative.

Let \(D_s=\sum_i m_i[R_i]\) with the \(R_i\) distinct, and put \(r_i=m_i/d,\ \sum_i r_i=1\). The mass at \(O\) is \(r_O=6/d\). The complete reduced logarithmic derivative has the exact decomposition
\[
                 A(P)=\sum_i r_i a(P-R_i).
\]
Both sides have the same simple poles and residues and the same antiholomorphic linear term. Their difference is elliptic holomorphic, and is zero since both sides are odd, using the symmetric divisor. Set \(x_i=x(P-R_i),\ a_i=a(P-R_i)\), and put
\[
 \begin{split}
 K_2(P)&=a(P)^2-x(P),\qquad X_2(P)=\sum_i r_i^2 x_i,\\
 l_i^0&=-2r_i\sum_{j\ne i}r_j\,a(R_j-R_i),
       \qquad A_1(P)=\sum_i l_i^0 a_i,\\
 c_0&=\sum_{i<j}r_ir_j K_2(R_j-R_i).
 \end{split}
\]
All coefficients here are fixed algebraic numbers, and \(\sum_i l_i^0=0\) by oddness. Thus \(A_1\) is rational on \(E\): its nonholomorphic terms cancel, and its elliptic third-kind expression is algebraic by the zeta addition formula, pairing it with any fixed translated \(a\). The coefficients and the entire rows descend by their symmetric definition to the original marked field; on the chosen split old ray Frobenius fixes them. In the present \(\mu_6\)-invariant divisor \(c_0=0\), since rotation multiplies every \(K_2\)-term by the same nontrivial weight \(-2\). We keep the constant temporarily to display the distribution calculation.

For \(i\ne j\) the Weierstrass addition identity gives
\[
 (a_i-a_j-a(R_j-R_i))^2=x_i+x_j+x(R_j-R_i).
\]
It follows on grouping the pairs that
\[
            A(P)^2=\sum_i r_i K_2(P-R_i)+X_2(P)+A_1(P)+c_0.
 \tag{6}
\]
The coefficient of \(a_i^2\) on the right is \(r_i\), and the cross-term computation subtracts \(r_i-r_i^2\) times \(x_i\), giving exactly the indicated coefficients. This argument retains multiplicities, including coincident kernels.

For the distribution needed in (6), the reduced Kronecker function on the equianharmonic lattice can be written
\[
  {\bf K}(z,w)=e^{-\bar z w/A_\Lambda}
       \frac{\sigma(z+w)}{\sigma(z)\sigma(w)}
       =w^{-1}+a(z)+\tfrac12 K_2(z)w+O(w^2).
\]
The absence of a quadratic holomorphic correction in this chosen sigma normalization follows from the equianharmonic symmetry. There is the exact distribution
\[
           \sum_{t\in E[V]} {\bf K}(z+t,w)
                         = V\,{\bf K}(Vz,w/\pi).
\]
Here is a direct verification. Multiply the difference by \(e^{\bar z w/A_\Lambda}\); its antiholomorphic factors then disappear. At \(z=-t\), where \(Vt\) is a period, the residues agree by periodicity of the reduced function in its first variable, local derivative \(V\) and its simple residue one at zero. Thus the difference becomes an entire holomorphic section of the flat theta line with multipliers \(e^{\bar\lambda w/A_\Lambda}\) on periods \(\lambda\). For generic \(w\) this degree-zero line is nontrivial (the standard degree-one polarization), so this section is zero. Equivalently a nonzero entire pole-free section of degree zero has no zeros and can only occur on the trivial bundle. Varying \(w\) gives the identity meromorphically. Comparing the coefficients yields \(\sum_t a(U+t)=V a(VU)\) and \(\sum_t K_2(U+t)=(V/\pi)K_2(VU)\). Differentiating the first identity with respect to the holomorphic variable also gives \(\sum_t x(U+t)=V^2 x(VU)\). Since \(V R_i=R_i\), all three formulas apply termwise to the fixed shifted rows in (6).

Finally the centering in (1) eliminates the term \(-A(P)\) in \(w_T=(\pi/V)A(U+t)-A(P)\). Using (6) gives
\[
 \begin{split}
 C_p(P)&=(\pi/V)^2
    \left(\frac1p\sum_t A(U+t)^2-\frac{1}{\pi^2}A(VU)^2\right),\\
 \boxed{\quad V^2 C_p(P)&=(p-1)X_2([\pi]P)+(\pi-1)A_1([\pi]P)
                                      +(\pi^2-1)c_0 .\quad}
 \tag{7}
\end{split}
\]
In the first line \(VU=\pi P\); the coefficient of the genuinely nonholomorphic \(K_2\) distribution is \(V/(p\pi)=\pi^{-2}\), so it cancels **exactly**. In particular on the special fiber
\[
       \bar C_p(P)=-\alpha^{-2}\bar R(P)^p,\qquad
                  R=X_2+A_1+c_0 .
 \tag{8}
\]
This \(R\) is a fixed rational function of the old curve. Its double-pole coefficient at \(R_i\) is \(r_i^2\), since \(A_1\) has only simple poles. Consequently \(s(P)^2R(P)\) extends to an entire section of the **fixed** degree-\(2d\) theta line. Its precise order at \(O\) is ten; its CM-weight is \(-2\). The original tame normalization in (5) is still required when using (8). Neither the existence of the fixed degree-\(2d\) section nor its nonzero tenth jet identifies its projections with an unweighted value of \(H'_1(0)\).
