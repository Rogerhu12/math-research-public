# R1405 — 两原秩二曲线的正型二元比较、完整三处旧投影及27点两轴恒等式

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md)。以下保留全部证明正文。

# The positive binary comparison and the three complete old projections for the two cubic curves

Let \(E_d:y^2=x^3+d\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), \(\omega=(-1+\delta)/2\). Use the true rank-two targets \(D=E_{-648},D'=E_{-200}\) and the rank-zero curves \(C=E_{81},C'=E_{25},B=E_{5625}\). The nonvanishing of \(L(B,1)\) was proved with strict error bounds in the [primitive single-source comparison](R1362-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md); for \(C'\) it follows from the homogeneous argument with the actual five-adic vector in [the degree-120 section](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). The second positive factor we shall use is \(B\), whose cubic component at 5 is inverse to that of \(C'\). Simply replacing it by a second \(C'\) gives zero in the same packet. In particular the nonzero comparison below involves the original \(D'\) and a real, nonzero rank-zero central reference. It does not rely on a negative-signature formal replacement of one of the two Hecke characters.

Write \(M=\left(\begin{smallmatrix}1&2\\-2&1\end{smallmatrix}\right)\), so \(M^tM=5I_2\). In the common degree-360-by-360 complex model the pullbacks are \(F(M(z,w))\) of the degree-72-by-72 model and \(G(\delta(z,w))\) of the scalar-five model in the degree-120 analytic coordinate (the second factor can require a cover before the pullback by \(\delta\)). Use \(s_1^2=3\sqrt3,\ s_5=\sqrt5\,s_1\) for the real Hermite scale, and \(c_5/c_1=\sqrt5/\delta\) for the fixed translations from the two old-coordinate calculations. Both sides have the same common theta variable after the factor \(\delta\) on \(G\). Before integration the change of rational summation variable \(\boldsymbol u=M\boldsymbol t\) in the positive Gaussian on \(K^2\) sends the old finite wavefunction to
\[
                       \Phi(\boldsymbol t)=\varphi(M\boldsymbol t).
\]
Indeed \(s_1^2|\boldsymbol u|^2=s_5^2|\boldsymbol t|^2\), and the new linear Hermite variable before pullback is multiplied by \(M/\sqrt5\). Equivalently this is a rational isometry of the Hermitian form with scalar \(5\) to the direct sum with scalar \(1\). On the common space use the two splitting characters \(\phi_{25}N^{-1/2},\phi_{5625}N^{-1/2}\). Their product is the product of the two old splittings \((\phi_{81}N^{-1/2})^2\): the ratio \(25\cdot5625/81^2=(5/3)^6\). The same identity holds for the two target pairs since \((-200)\,5625/((-648)\,81)=(5/3)^6\). All these are identities of the complete CM characters, in the same CM type. The bad quadratic \(-8\) on the first factor is the actual torus character at 2.

Let \(P_0\) denote the product of the local projectors onto the two target-side reference lines at \(2,3,5\), and \(P_1\) the analogous product with the \(-8\) twist on the first factor. They are defined by Haar probability on the two independent compact norm-one tori at each of these primes, with their genuine local splitting. At other finite primes the two transported waves are the same spherical vacua since \(M\) is integral and invertible there. With the unnormalized finite rows below we prove
\[
 \begin{split}
 P_0(\varphi_{81}\boxtimes\varphi_{81})(M\boldsymbol t)
      &= k_0\,(\varphi_{25}\boxtimes\varphi_{5625})(\boldsymbol t),\\
 P_1(\varphi_{-648}\boxtimes\varphi_{81})(M\boldsymbol t)
      &= k_1\,(\varphi_{-200}\boxtimes\varphi_{5625})(\boldsymbol t),
      \qquad k_0\ne0,\quad {k_1\over k_0}=-{1\over\sqrt3}.                       \tag{1}
 \end{split}
\]
Here \(P_i\) acts *after* \(M\)-pullback. Projecting the first source before the change of variables uses a different product of tori. The meaning of (1) is an identity of finite Schwartz vectors, hence also an identity when either side is paired with the same infinite Schwartz vector and summed over \(\mathbf Q^2\).

## Five and the inverse cubic

Use the notation \(v=A_5\) of the explicit five-adic row and choose it real with \(v(1)=1\) on \(j=5t\bmod5\). In the common unramified splitting the actual \(\omega\)-operator is
\[
 H_{ij}=-\frac1{\sqrt5}\zeta^{4(i^2+j^2)+ij},\qquad \zeta=\psi_5(1/5).
\]
Its odd two-dimensional restriction has spectrum \(\omega,\omega^2\). The \(C',D'\) line has eigenvalue \(\omega^2\) for \(H\); the true ramified splitting multiplies the operator by \(\omega\). The curve \(B\) has inverse tame cubic at 5 because its exponent of 5 is 4 versus 2 for \(C'\), and any effect of the other unit is unramified there. Both genuine splittings restrict to the same quadratic character on \(\mathbf Q_5^\times\). The change from the unramified splitting for \(B\) is \(\omega^2\) at \(\omega\). Define \(Jv(j)=v(2j)\): \(H J=J\overline H\) follows from \(2^2=-1\) in \(\mathbf F_5\). Since \(v\) is real, \(Jv\) is the desired opposite cubic eigenvector. We take this as the five-adic normalization of the \(B\)-row. The norm-one principal subgroup is trivial on these tame lines by the finite-model construction. Thus both new waves are \(v\otimes Jv\) at this prime.

The old waves were \({\bf1}_{\mathbf Z_5}\otimes{\bf1}_{\mathbf Z_5}\); after pullback the wave on \(j,k\bmod5\) is \({\bf1}_{L}\), \(L=\{j+2k=0\}\). Indeed \(M\boldsymbol t\) integral is equivalent to \(\boldsymbol t\in(1/5)\mathbf Z_5^2\) and \(M(j,k)^t=0\bmod5\). With counting measure in this chart
\[
 \langle {\bf1}_{L},v\otimes Jv\rangle
     =\sum_{k\bmod5}v(-2k)v(2k)=-\sum_{k\bmod5}v(k)^2\ne0.                      \tag{2}
\]
Haar measure differs here by a common positive normalization. In contrast \(L=L^\perp\), with \(j^2+k^2=0\) on \(L\), so \((H\otimes H){\bf1}_L={\bf1}_L\) by finite Fourier inversion, whereas \(v\otimes v\) has eigenvalue \(\omega\). The two-positive-copy \(D'\boxtimes D'\) and \(D'\boxtimes C'\) comparisons at 5 would give zero. For mixed signature \(M'=(\begin{smallmatrix}3&2\\2&3\end{smallmatrix})\) the corresponding linear algebra is different: the mod-5 kernel is the diagonal and the true second representation is the complex conjugate representation. The finite wave is the identity in \(\operatorname{End}(\mathbf C^5)\); its projection onto the \(v\otimes\bar v\) line is the rank-one orthogonal projector, with squared normalized overlap \(1/5\). We use (2) in the positive signature in (1).

## The complete ramified test at three

Here put \(w=\delta/9=\delta^{-3},\ \mathcal L=\delta^{-1}\mathcal O_{K,3}\). Denote the Schrödinger vacuum by \(\phi={\bf1}_{(1/3)\mathbf Z_3}\). For scalar \(\alpha\) define \(f_a^{(\alpha)}=D_{-a}^{(\alpha)}\phi\), with \(D_{A+B\delta}^{(\alpha)}\phi(t)=\psi_3(-3\alpha A(t+B/2))\phi(t+B)\). The commutator form in scalar 1 is \(B(A+B_0\delta,C+D_0\delta)=3(AD_0-B_0C)\); the product cocycle uses half this form. For the units \(\alpha=1,5\), the \(f_a\)'s are orthogonal for distinct classes modulo \(\mathcal L\). When the classes agree their scalar is \(\psi_3(\alpha B(a,b)/2)\), i.e. \(f_a=\psi_3(\alpha B(a,b)/2)f_b\).

Both old scalar-one factors are \(\sum_{g\in\mu_6} f_{wg}^{(1)}\), the full conductor-four row calculated in the [original degree-eighteen quotient](../notes/2026-12-08-one-explicit-sigma-quotient-at-the-origin-and-at-primitive-four-torsion.md). The first scalar-five factor for \(C'\) or \(D'\) is, up to the same sign for both, \(\sum_{e=\pm1}e f_{-e/3}^{(5)}\). The scalar-five factor for \(B\) has conductor four at three by its conductor \(24300=2^2 3^5 5^2\). In Yang's [Propositions 1.2, 1.6](https://people.math.wisc.edu/~tonghaiyang/rank.pdf) its required row is
\[
                \sum_{k\in\mu_6}\xi'(k) f_{wk}^{(5)},\qquad
                     \xi'(-1)=-1,\quad\xi'(\omega)=\omega^2 .                    \tag{3}
\]
In detail the local Hecke character at the unit \(\omega\) is \(\omega^2\) by the rational principal idele, since its values at 2 and 5 are both \(\omega\) and its infinity value is \(\bar\omega\). Its value at \(\delta\) at 3 is \(i\), the other finite factors being trivial at \(\delta\). Hence the lattice character at \(\omega\) is \(\chi_3(3\omega^2)=\omega\) and that at \(-1\) is \(\chi_3(5\delta)(-i)=-1\). Equation (3) uses the inverse of the lattice character. Existence is independent of a choice of representative for \(w\): by the genuine nonzero central value of \(B\), the local sign is the one for \(\alpha=5\) (all other local signs and the positive real sign already fix this class at 3). Any allowed \(w\) has valuation \(-3\) in \(\delta\); its norm has leading unit 1 modulo 3. The Proposition 1.6 test on \(G_2/G_4\) depends only on this leading unit, so one may use the displayed \(w\).

The vacuum is unchanged by \(M\) at 3, and pullback of a two-dimensional center \(\boldsymbol a\) replaces it by \(M^{-1}\boldsymbol a\) and the form by \(5B\). For each \(e,k\) only one old pair \(g,h\in\mu_6\) can meet this center. It satisfies
\[
              (g,h)\equiv(e\delta+2k,-2e\delta+k)\pmod{3\mathcal O_{K,3}}.        \tag{4}
\]
Both components are units. The six roots of unity represent the six units modulo 3, so there is exactly one such pair. Here \(-1/(3w)=\delta\). With the inner product linear in the first argument, the contribution divided by the common positive vacuum norm is
\[
 e\,\overline{\xi'(k)}\,
 \psi_3\!\left(\frac{B(g,e\delta+2k)+B(h,-2e\delta+k)}{54}\right).
\]
The denominator includes the half-cocycle and \(Nw=1/27\). For \(k=1,e=1\) one gets \(g=-\omega,h=\omega^2\), phase \(\psi_3(1/6)\). For \(e=-1\) the two roots are the conjugates and the phase is \(\psi_3(-1/6)\). Joint negation of \(k,e\) leaves each summand unchanged. On sending \(k\) to \(\omega k\), \(e\) stays unchanged and \((g,h)\) changes to \((\omega g,\omega h)\). The phase then gains
\[
       \psi_3\!\left({B(\omega(g-2h),e(1-\omega)\delta)\over54}\right)
               =\psi_3(-5/12)=\omega^2 .
\]
Indeed \(g-2h\equiv5e\delta\bmod3\), \((1-\omega)\delta\in3\mathcal O\), and \(B(\mathcal O,\mathcal O)\subset3\mathbf Z_3\). This gain cancels \(\overline{\xi'(\omega)}\) exactly. The complete overlap is consequently the common positive norm times
\[
                           6\big(\psi_3(1/6)-\psi_3(-1/6)\big)\ne0.                 \tag{5}
\]
The norms and phases here are identical in both lines of (1).

## Two and the relative coefficient

Write \(u_\pm=e_0\pm c e_1\), \(c=(1+\sqrt3)/\sqrt2\), with \(e_0=(-1)^t{\bf1}_{\mathbf Z_2},e_1={\bf1}_{1/2+\mathbf Z_2}\). The scalar-one reference is \(u_+\) while the scalar-five references for \(C'\) and \(B\) are both \(u_-\). Indeed \(75\) as well as \(5\) is a cube in \(\mathbf Q_2\), so \(E_{5625}\) also has the \(E_1\) local splitting at 2. There is a pointwise equality
\[
                u_+(t_1+2t_2)u_+(-2t_1+t_2)=u_-(t_1)u_-(t_2).
\]
The support on either side is \((\frac12\mathbf Z_2)^2\). On a mixed integral/half-integral pair exactly one integral-coordinate sign changes under \(M\); on two integral or two half-integral entries neither side acquires a relative sign. This proves the identity on all four cosets.

The change from the reference to the first target in either original frame is the orbit average \(\tfrac12\sum_{g\in\mu_6}D_{g/2}\) of the first vacuum. In the common coordinates the first source instead uses \(M^{-1}(g/2,0)=(g/10,g/5)\). The difference between \(g/10\) and \(g/2\), or between \(g/5\) and \(g\), lies in \(2\mathcal O\), which fixes \(u_-\). These differences are parallel to the shifts, so the half-product has phase one. On the vacuum space \(D_g u_-=D_{-g}u_-\); this space has only even functions. The three first-component even sums indexed by \(g\bmod\{\pm1\}\) belong to distinct cells. The common scalar \(\langle D_g u_-,u_-\rangle\) is independent of \(g\) by genuine torus covariance and equals \(1-c^2\) at \(g=1\) (the two dyadic axes have opposite eigenvalues there). The first target orbit sum has squared norm 3. Hence the overlap of the two target pairs at 2 is \(3(1-c^2)\); the projection coefficient relative to the reference is
\((1-c^2)/(1+c^2)=-1/\sqrt3\). This proves (1), including the claim that nothing at \(3,5\) or infinity was counted in that relative coefficient.

## Eliminating the other two local projectors at the physical angular degrees

There is a smaller operator realizing (1) after theta summation at every pair of archimedean degrees \(n_1,n_2\in6\mathbf Z_{\ge0}\). First apply just the following three-adic operation in the first new coordinate:
\[
 \Pi_3=\left(\tfrac13\sum_{e=0,\pm1}D_{4e}^{(5)}\right)
                                    (1-\mathcal P_{1,3})/2,                          \tag{6}
\]
where \(\mathcal P_{1,3}f(t_1,t_2)=f(-t_1,t_2)\). At 3 the waves are periodic modulo \(\mathbf Z_3\) in both variables and supported in \((\frac19\mathbf Z_3)^2\). The first average restricts \(t_1\) to \((1/3)\mathbf Z_3\). Equivalently its accepted centers \(w r\) have \(r\in\delta\mathcal O/3\mathcal O\): for \(g,h\) units in (4) and general \(r,s=M^{-1}(g,h)\) modulo 3, the three-adic modulation at \(4\) depends on the real part of \(r\) modulo \(\delta\), since the translation part of \(wr\) is \(\Re(r)/9\). Once \(r\in\delta\mathcal O/3\), \(s\) must be a unit. In this low space of dimension three, parity kills \(f_0\) and keeps the difference of \(f_{-1/3},f_{1/3}\). The coefficient of \(f_{wk}\) in the other variable is now proportional to the difference of the two phases computed in (4)–(5) for that \(k\). The calculation of their covariance under \(-1,\omega\) shows that this coefficient is precisely proportional to \(\xi'(k)\) for all \(k\). Thus (6) alone produces the required *two* three-adic factors, with the same nonzero multiplier as the two torus projections.

At the other two bad places we may now use rational equivariance of the theta distribution separately in each new global coordinate. Both dyadic variables are even. For the target pair this follows also directly from the transported sum: the two signs of \(g\) have the same second vector \(D_g u_-\) and combine to an even first vector. Both three-adic variables after (6) are odd. At good primes the unit balls are even, and the two archimedean Hermite functions considered here are even. Global parity therefore retains only the odd five-adic wave in each coordinate when the distribution is evaluated. One can see the local-to-global signs directly by dividing the \(-1\) eigenvalue by that on the exhibited global pure target tensor, so that any common splitting constants cancel.

In the **second** dyadic coordinate both unprojected inputs belong to the two-dimensional vacuum space with genuine \(\omega\)-spectrum \(\{1,\omega\}\). In the odd second five-adic coordinate the genuine \(B\)-spectrum is again \(\{1,\omega\}\), since it is \(\omega^2\) times the odd spectrum of \(H\). The three-adic line has the correct trivial torus character, all good unit balls are fixed and \(6\mid n_2\). The rational global \(\omega\) thus retains only pairs of eigenvalues with product 1. There is just one possibility: \(1\) at both 2 and 5. The corresponding second-coordinate projections already give the required first factors. At 2 this follows by projecting the three \(D_g u_-\) to the vacuum with their common coefficient; at 5, contraction of \({\bf1}_L\) with \(Jv\) returns a nonzero multiple of \(v\) by (2). This proves the claimed removal of the other projectors for the theta evaluation. It uses the two actual five-adic cubics in opposite orientations and the actual archimedean parity. It is not an equality of unprojected finite Schwartz vectors.

## An exact trace of one degree-360 section

We give a finite translation formula for (6). In its low three-dimensional space write \(r=3t_1\bmod3\). For \(a,b\in\mathbf F_3\) the operator \(D_{4(a+b\delta)/3}^{(5)}\) acts by
\(\psi_3(-20a(r+2b)/3) f(r+b)\). Consequently its sum over the nine pairs divided by 3 acts by parity: the sum over \(a\) forces \(r+2b=0\), leaving \(f(-r)\). The \(4\)'s in this construction make all the rational lifts act trivially at 2, even on the quarter lattice; they also fix the complete five-adic waves since all centers lie in the inverse-five lattice and the modulation has its factor 5. More explicitly the transported dyadic target is fixed by shifts with first real and imaginary coefficients in \(4\mathbf Z_2\): the translation changes neither support nor the relative phase on any of the quarter shells, as checked from (3) of the [five-adic old vector](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). This follows as well from the \(2\mathcal O\)-vacuum and the source shifts in \((\frac12\mathcal O)^2\), whose pairing with \(4\mathcal O\) is integral. The unit balls at the other primes are unchanged. Thus we can perform every one of these Weyl operations by its actual rational translate. The half-product when combining \(4e\) with \(4(a+b\delta)/3\) has argument \(\pm40be\in\mathbf Z\); there is no residual prime-to-three phase.

In the old coordinates the rational shift in the first new variable gives \(M(v,0)=(v,-2v)\). In each degree-72 argument the original Weyl comparison sends \(v\) to \(\delta\bar v\Omega/12\), with its reduced translation constant. As \(a,b,e\) range, the resulting shifts are exactly \((T,-2T)\), for \(T\) in \(E[\delta]\) in the first average or in \(E[\delta^3]\) in the combined one. Representatives for the latter are
\(\Omega((a+3e)\delta+3b)/9\), with \(a,b,e=0,\pm1\). Reduced translations of degree 72 do not depend here on changing these representatives by periods: their denominator divides 9 and \(72/9\) is even. Put
\[
             w(T)=\tfrac16{\bf1}_{E[\delta]}(T)
                        -\tfrac1{18}{\bf1}_{E[\delta^3]}(T).
\]
Let \(f_i,g\) denote the degree-72 old rows in their original finite/Hermite normalization, \(g=f_0\), \(f_1\) the \(D\)-row. Let \(h_0,h_1,j\) denote the corresponding new analytic rows for \(C',D',B\), in the coordinate \(F(c_5 z/2)\). The first two descend in degree 120 on \(E_1\); the conductor-four three-adic row of \(B\) need only descend on the cover before pullback by \(\delta\). Indeed that row is fixed by \(D_{\delta\mathcal O_{K,3}}\), and all its other invariance conditions are met by \(v\in4\delta\mathcal O_K\). Hence \(j(\delta z)\) itself is a section in the common degree-360 physical line. Normalizing instead by the center or sixth coefficient changes the constants by fixed nonzero factors. Then with \(\mathcal A_{6,6}\) the two separate averages over the sixth roots on the archimedean variables, the equality at every pair of degrees is the entire-function identity
\[
 k_i h_i(\delta z)\,j(\delta w)
  =\mathcal A_{6,6}\sum_{T\in E[\delta^3]}w(T)
       (\mathcal T_T^{72} f_i)(z+2w)\,
       (\mathcal T_{-2T}^{72}g)(-2z+w).                                          \tag{7}
\]
The tensor normalizations in (1) may be used in (7) by using the same Hermite generating variables on both sides as above. All functions have been restricted to the same binary polarization; no one-variable endomorphism comparing degrees 72 and 120 is presumed.

Setting \(w=0\) makes the simultaneous reduced translate precisely the reduced translate in degree 360 of one section \(F_i(z)=f_i(z)g(2z)\); \(g\) is even. The sum over \(T\) is already invariant under the six rotations, which permute its points and preserve \(w(T)\). It follows that
\[
             k_i j(0)h_i(\delta z)=
              \left(\tfrac16\sum_{T\in E[\delta]}\mathcal T_T^{360}
                   -\tfrac1{18}\sum_{T\in E[\delta^3]}\mathcal T_T^{360}\right)F_i(z).
                                                                                   \tag{8}
\]
Here \(j(0)\ne0\) is a genuine rank-zero central mass. The other axis gives the distinct exact identity
\[
 k_i h_i(0)j(\delta z)=
   \sum_{T\in E[\delta^3]} w(T)(\mathcal T_T^{72}f_i)(2z)
                                      (\mathcal T_{-2T}^{72}g)(z).                  \tag{9}
\]
The left side of (9) is identically zero for \(i=1\), while for \(i=0\) it has nonzero central constant. Equations (7)–(9) preserve all odd-odd contributions in the translated factors. For example in the first sum over \(E[\delta]\) an even derivative of either translated unary row at a nonzero \(T\) is \(-1/2\) times the original even derivative by the separate three-term traces and parity. On the two nonzero points the odd derivatives change sign together, so their products add. The larger trace includes all the \(\delta^3\)-division translates as displayed. A proof of simultaneous nonvanishing of one of the two original prime-index carries still needs arithmetic control of this complete trace.
