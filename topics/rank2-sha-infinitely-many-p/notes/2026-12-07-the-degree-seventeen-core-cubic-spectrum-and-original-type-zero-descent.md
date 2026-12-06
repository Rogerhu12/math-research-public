# The actual degree-17 core, its cubic CM spectrum, and a degree-lowering term for the original derivative

Date: 2026-12-07 (Asia/Taipei). This note computes a common scalar on the two different theta spaces of degrees 17 and 34, and uses a type-zero factorization of the original \(S\). One factor has nonzero central mass. An additional, explicitly specified angular integral remains in the first-derivative identity.

## 1. The two actual type-zero factors

Use \(E:y^2=x^3+B,\ B=17,\ K=\mathbf Q(\delta),\ \delta^2=-3,\ \omega=(-1+\delta)/2,\ X=x^3\). Use the original R295/R297 section, ordinary measure and parameter of the [six-cone calculation](2026-12-07-six-sigma-factors-and-the-original-exceptional-cones.md). This time group the polynomial factors as
\[
 U=\sigma^{17}xy(X-8B),\qquad
 V=\sigma^{17}xy(X^2-4BX/7+16B^2/7),\qquad UV=S.             \tag{1}
\]
This is the exact original normalization, since \(y^2=X+B\). Both factors are invariant under the argument action of \(\mu_6\). They are holomorphic integral sections, with \(U=-z^6+\cdots,\ V=-1+\cdots\). Indeed the type-zero part of \(\mathcal S_{17}=\sigma^{17}L(17O)\) is \(\sigma^{17}y\langle x,x^4,x^7\rangle\). The division identity used in the six-cone note gives also
\[
                  U=-\sigma(z)^5\sigma(2\delta z)/(2\delta).
\]
Its divisor has six zeros at \(O\) and one at each of the eleven nonzero points of \(E[2\delta]\). The same polynomial \(S\) admits two other type-zero splittings: in the three factors with roots \(8B,B(2+6\delta)/7,B(2-6\delta)/7\), choose any one for \(U\) and the other two for \(V\), retaining \(\sigma^{17}xy\) in both.

## 2. Scalar normalization at the study prime

Let \(p>7\) be split and good, \(p\ne13,17\), and use the actual \(\pi=\psi(\mathfrak p)\) of positive valuation, \(b=\bar\pi\), as in R300. Require \(\pi,b\equiv1\bmod68\). Writing \(\pi=u+v\omega\), we have \(68\mid v,\ v\ne0,\ h=u+v\) prime to \(3v\). Indeed \(\gcd(u,v)=1\) by the prime norm; at 3 the norm reduces to \(h^2\). Moreover \(h=1\bmod3\), since the actual R300 finite character at \(\pi\) is one, and its 2- and 17-parts are one on this ray. Thus its 3-part is one, or \(\pi\equiv1\bmod\delta\). These conditions hold on a fixed positive-density ray as in the six-cone note.

For \(a=\pi\) write \(M_{a,N}\) for the R300 (9) pull-trace of degree \(N\), with its actual sigma frame and without division by \(p\). In this notation
\[
                         M_{\pi,17}=\pi I,\qquad M_{\pi,34}=\pi I.       \tag{2}
\]
Here is a normalization calculation independent of a degree-17 interpolation formula. Scale the complex period lattice to \(\mathcal O_K\) with \(\operatorname{Im}\delta>0\). The correspondence \(([\pi],[b])\) has simple fixed points indexed by \(\lambda\in\mathcal O_K/(v\delta)\), with representative \(z=\lambda/(v\delta)\). The two maps are étale and the derivative of the local branch is \(b/\pi\). The trace on sections is the sum of the fixed-fiber scalars divided by \(1-b/\pi\), by the coherent Lefschetz formula for a transverse correspondence with the diagonal (SGA 5, Exposé III, 6.10–6.11). Locally the branch is a graph, giving the stated denominator. \(H^1(E,\mathcal O(NO))=0\) for \(N>0\), so there is no other term in this trace. [Coherent correspondence formula](https://grothendiecksga.com/read/sga5/en/III-6.html)

The actual section at \(bz=\pi z-\lambda\) transforms relative to \(\pi z\) by the \(N\)-th power of
\[
 (-1)^{\operatorname{Norm}\lambda}
       \exp(-\eta_\lambda(bz+\lambda/2))
          =\exp(2\pi i\,h\operatorname{Norm}\lambda/(3v)).
\]
For \(\lambda=m+n\omega\), the sigma sign \((-1)^{m+n+mn}\) equals the displayed sign. The quasi-period is \(\eta_\lambda=2\pi\bar\lambda/\sqrt3\) by equianharmonic symmetry and the Legendre relation. Also \(bz+\lambda/2=(\pi+b)\lambda/(2v\delta)\) and \(\pi+b=2u-v\). These give exactly \(h=u+v\). This fiber calculation applies in the theta trivialization even at \(O\), where the rigidified scalar is one. The trace uses a single branch at each fixed point in the correspondence, not an additional factor \(p\).

For \(N\mid v\), write \(w=v/N\). Reducing \(\lambda\) modulo \(w\delta\) gives \(N^2\) lifts and hence
\[
 \operatorname{Tr}(M_{\pi,N})=\frac{\pi N^2}{v\delta}G(w,h),\qquad
 G(w,h)=\sum_{\lambda\in\mathcal O_K/(w\delta)}
       \exp(2\pi i\,h\operatorname{Norm}\lambda/(3w)).
\]
For the even lattice \((\mathcal O_K,w\operatorname{Tr}(x\bar y))\) its discriminant group is the group in this sum, with quadratic form \(\operatorname{Norm}\lambda/(3w)\). Its order is \(3w^2\), and the signature is \(2\operatorname{sgn}(w)\). Gauss–Milgram gives \(G(w,1)=w\delta\). Applying the automorphism indexed by \(h\) of the \(3|w|\)-th cyclotomic field gives \(G(w,h)=(h/3)w\delta=w\delta\), with \((h/3)\) the quadratic character modulo three. [Gauss–Milgram formula, Theorem 5.1](https://arxiv.org/abs/2110.06783)

For completeness the trace here determines the operator. On holomorphic sections \(j_aF(z)=F(az)\) is an isometric embedding from degree \(N\) to degree \(Np\) for the reduced theta metric and probability Haar measure, for \(a=\pi,b\). The unitary lift of the deck translations fixes precisely its image; write \(C_a\) for their average. In the actual frame \(j_\pi M_{\pi,N}=p C_\pi j_b\), by summing the \(p\) local branches. The two lines \(E[\pi],E[b]\) have perfect cross-commutator in the theta group of degree \(Np\): it is the \(N\)-th power of the perfect \(p\)-Weil pairing between the complementary lines, and \(p\nmid N\). Thus \(C_b C_\pi C_b=C_b/p\). For each nonzero shift from \(E[\pi]\), conjugation by an \(E[b]\) shift multiplies it by a nontrivial phase, killing that summand between the \(C_b\)'s; the identity shift contributes \(C_b/p\). It follows that \(M_{\pi,N}^\dagger M_{\pi,N}=pI\). Its trace for \(N=17,34\) is \(N\pi\), of absolute value \(N\sqrt p\). Equality in the triangle inequality for the eigenvalues of the normalized unitary operator proves (2). The proof uses the odd-degree theta frame itself. It also works for a fixed finite set of positive \(N\)'s after imposing \(N\mid v,\ p\nmid N\) for each.

The same ordinary root-of-unity average as in R300 (11)–(12) now gives, for either degree and every section \(F\) in that degree, on the original additive coordinate
\[
      \nu_F|_{p\mathbf Z_p}=c[\kappa]_*\nu_F,\qquad
                c=1/b,\quad\kappa=p/b^2 .                          \tag{3}
\]
That average uses the actual division identity for the odd norms of \(\pi,b\): the \(\mu_p\)-fiber goes to \(E[\pi]\) under the original formal isomorphism, and \([b]\) permutes it. No evenness assumption on the exponent of the sigma frame is needed. In particular the two unit masses in (1) are \(0\) and \(-(1-c)\), the latter nonzero in characteristic zero.

There is a corresponding zero-order formula on rational differentials on \(E_{\mathbf F_p}\). For \(F=\sigma^N v_F\) set \(s_b(F)=r_b^N v_F\circ[b]\), \(r_a=\sigma(az)/\sigma(z)^{\operatorname{Norm} a}\), and write \(\omega_E=dx/(2y)\). Then
\[
                         C(s_b(F)\omega_E)=v_F\omega_E.             \tag{4}
\]
Indeed the finite-flat dualizing trace for \([\pi]\) reduces to Cartier for Frobenius. In characteristic zero, on rational differentials it is \(\operatorname{Tr}_{[\pi]}(g)\omega_E/\pi\) for \(g\omega_E\). Apply it to \((r_b/r_\pi)^N(v_F\circ[b])\omega_E\) and use (2). In the ordinary integral Laurent parameter \(r_\pi=1\bmod p\) since the special-fiber isogeny is Frobenius and the sigma coefficients lie over \(\mathbf F_p\) after reduction. This holds as a rational function on the special fiber. The reductions of the input differentials coincide on a dense open, so the base-change-compatible dualizing trace gives (4) there and thus on the function field. Formula (4) applies simultaneously to the six original degree-34 basis vectors. The divided first derivatives in the [Cartier polynomial](2026-12-07-the-degree-p-isogeny-and-cartier-polynomial-of-the-original-generic-integral.md) involve additional terms.

## 3. The three old eigenlines of degree 17

For \(\gamma=(7+\delta)/2\) return first to \(B=1\) by the fixed sixth-power scaling. In the ordered basis \(\sigma^{17}y(x,x^4,x^7)\) the complete matrix is
\[
 M_{\gamma,17}=\frac1{864}
 \begin{pmatrix}
 -144+1168\delta&1152-1024\delta&103680-28928\delta\\
 720-328\delta&-864-896\delta&76608+32576\delta\\
 27-11\delta&36+20\delta&1008-272\delta
 \end{pmatrix}.                                                    \tag{5}
\]
Here are reproducible quotient-ring identities for all its entries. Use \(Q_a=r_a,\ x_a=N_a/D_a\) from R297 (4), (7), (8), for \(a=\gamma,\bar\gamma\), and put \(P_s=(N_\gamma-sD_\gamma)^{\rm monic}\). For \(s=2,3,4\) use \(\mathbf Q(\delta)[x]/(P_s)\). For \(j=1,4,7\) the value computed in that fiber is
\[
 \frac1s [x^{12}]\left[
  P_s'\left(\frac{Q_{\bar\gamma}}{Q_\gamma}\right)^{17}
  \frac{\gamma x'_{\bar\gamma}}{\bar\gamma x'_\gamma}\,
  x_{\bar\gamma}^{\,j}\bmod P_s\right].
\]
The derivative ratio is \(y([\bar\gamma]P)/y([\gamma]P)\), by pullback of \(\omega_E\). The monic degree-thirteen trace formula gives the coefficient shown. Substitution of (5) gives this value as its corresponding column dotted with \((1,s^3,s^6)\), at all three indicated \(s\), in exact quadratic-field arithmetic. The three distinct \(s^3\) determine the matrix since the CM trace preserves this three-dimensional type-zero block, as follows from the division frame and morphism trace. Direct multiplication gives \(M_{\gamma,17}^3=-\omega\gamma^3 I\). The cubic \(Y^3+\omega\gamma^3\) is irreducible over \(K\): a cube root in \(K\) of the primitive sixth root \(-\omega\) would be a root of unity of order 18 in \(K\).

For \(\rho^3=-\omega\gamma^3\), the three true projectors are \(e_\rho=(I+M/\rho+M^2/\rho^2)/3\). The origin functional in the displayed basis is minus the last coordinate. Applied to \(U=(-8,1,0)\) and \(V=(16/7,-4/7,1)\) it gives
\[
\begin{split}
 (e_\rho U)(O)&=-\tfrac13\left(\frac{-5+3\delta}{24\rho}
                       +\frac{-23-7\delta}{24\rho^2}\right),\\
 (e_\rho V)(O)&=-\tfrac13\left(1+\frac{17-5\delta}{14\rho}
                       +\frac{34+3\delta}{7\rho^2}\right).
\end{split}
\]
Each is nonzero by irreducibility. Their respective sums are \(0,-1\). On \(E_{17}\), for \(\xi=17^{1/6}\) one has \(U_{17}(z)=17^{-1}U_1(\xi z)\) and \(V_{17}(z)=V_1(\xi z)\). Hence the first list of masses is multiplied by \(17^{-1}\), the second list is unchanged. The actual unit masses are obtained by (3). This calculation determines a cubic old spectrum; identifying the derivatives of its individual lines would require their full ordinary weight deformations.

For comparison, a calculation entirely in the R297 **degree-34** matrix gives \(\Pi_S((X+B)S)=-3B S\), with \(\Pi_S\) the R300 projector. For \(B=1\) insert the column \(s_j+4s_{j-1}\) in the R300 projector (19), where \(s_j=4^j(-128,-80,-12,-53,7,0)_j/7,\ s_{-1}=0\); its six output coordinates are \(-3s_j\). Sixth-power scaling gives the stated coefficient for \(B=17\). Thus \((X+4B)S\) has zero \(S\)-projection and origin mass one.

## 4. The actual surviving mixed term

Let \(J_F=G'_F(0)\) be the original derivative in the coordinate \(T\) of R295, so \(J_F=\int_{\mathbf Z_p^\times}\ell(x)\,d\nu_F\) with \(\ell=\log_p/\log_p(1+p)\). Use \(d\mu=d\nu_U(x)d\nu_V(y)\) and \(G=\mathbf Z_p^\times\). Owing to the two **type-zero** factors, the test \(1_G(x+y)\ell(x+y)\) can be averaged over \(x\mapsto\zeta x\) with coefficient \(1/6\) and no signs. On the double-unit locus subtract the baseline \((\ell(x)+\ell(y))/2\). Its integral over that entire locus is \((1-c)V(0)J_U/2\) because the unit mass of \(U\) is zero. At the generic ratios \(t=x/y\bmod p\notin\mu_6\), the remaining test is \(\ell(t^{-3}-t^3)/6\), where the logarithm uses the actual \(p\)-adic \(t=x/y\). On the mixed loci the averaged test agrees with the logarithm of the unit coordinate modulo \(p^5\), since the correction is one sixth the log of \(1\) minus a sixth power divisible by \(p^6\). Their total contribution is \(cV(0)J_U\bmod p^5\) by (3).

The six remaining unit cones have identical integrals. On \(x/y=-1\bmod p\) put \(e=x-y,\ D=x+y,\ z=D/e\); here \(D\in p\mathbf Z_p,\ e\in G\). The five retained unit sums have product \(y^5(1+s+\cdots+s^5)\) for \(s=-x/y=(1+z)/(1-z)\). After subtracting the baseline, six times their averaged test is exactly
\[
 -\ell(e)+\ell(12)+
        \ell\left(\frac{1+(10/3)z^2+z^4}{(1-z^2)^3}\right).
\]
The last term is in \(p\mathbf Z_p\). The two-variable transform \(U(u+v)V(u-v)\) is an element of \(\mathcal S_{34}\otimes\mathcal S_{34}\), by the equal-degree automorphy calculation in the six-cone note. Partial use of (3) in its first coordinate multiplies the marginal on the \(D\)-deep cone by \(c\). The full \(e\)-marginal is \(U(v)V(-v)=S(v)\), since \(V\) is even. Its unit mass is zero. Thus the net six-cone correction after subtracting the baseline is \(-cJ_S\bmod p\).

Combining these terms gives the original one-digit relation
\[
 \boxed{\quad (1+c)J_S\equiv\frac{1+c}{2}V(0)J_U
       +\frac16\int_{\substack{x,y\in G\\(x/y)\bmod p\notin\mu_6}}
                    \ell\big((x/y)^{-3}-(x/y)^3\big)\,d\mu
                         \pmod p .\quad}
\]
The first summand involves one lower-degree derivative with the nonzero actual mass \(V(0)=-1\). Neither this degree-17 derivative nor cancellation with the remaining integral has been decided across primes. Formula (4) is a zero-order mother identity; the divided first moments are not obtained by applying it to each scalar derivative separately.
