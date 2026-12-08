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


## Supplement: the complete first divided tensor functional

# The first divided bidifferential under the fixed norm-five change of axes

Let \(p\equiv11\bmod12\) be sufficiently large and put \(n=p+1\). Use the same physical parameter \(dz=dx/(2y)\) on \(E_1:y^2=x^3+1\) for both sections. Take \(f=s_{-648}\) and \(g=s_{81}\), in their common degree \(m=72\) chart after pullback by \([2]\), and write \(u_j=f^{(j)}(0), v_j=g^{(j)}(0)\). The same calculation below holds for any two full \(\mu_6\)-invariant sections of the same positive degree \(m\) with \(u_0=0\) and the stated integral jet normalization. In the original pair \(u_0=0,\ v_0=1\), and \(u_j=v_j=0\) unless \(6\mid j\). Both jet arrays are integral away from a fixed denominator, by shifting to the regular half-period frame of [the unary differential recurrence](../notes/2026-12-08-two-fixed-unary-theta-sections-and-an-algebraic-recurrence-for-the-rational-square-root.md).

For a polynomial in two commuting indeterminates put \(E(X^iY^j)=u_i v_j\) and extend \(E\) linearly. Put \(L=aX+bY,\ K=cX+dY\) with integer coefficients satisfying \(ac+bd=0,\ a^2+b^2=c^2+d^2=t\); in the application the two columns of the norm-five matrix give \((a,b)=(1,-2),\ (c,d)=(2,1)\) and \(t=5\). The evaluated operator \(E((LK)^n)\) is the actual bidegree \((n,n)\) mixed derivative of \(f(az+cw)g(bz+dw)\). For the rank-two target's native bad-prime condition the [signed interpolation bound](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md) and the calibrated [same-degree square](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md) give \(u_n,u_{2n}\in p^2\mathcal O\). Indeed \(n,2n\) are both divisible by twelve, the reference jets are units by the restricted-power formula with \(k=1,2<p\), and each normalized central-value ratio has valuation at least four. The fixed comparison constants and their powers are units at these primes. For general sections impose \(u_n,u_{2n}\in p^2\mathcal O\) as hypotheses.

With \(\kappa_p=\binom{(p-1)/2}{(p-2)/3}\bmod p\), the exact first divided relation is
\[
 \frac{E((LK)^n)}p\equiv m t \kappa_p
    \frac{E(L^n)+E(K^n)}p\pmod p .                                     \tag{1}
\]
On the right \(E(L^n)=(f(az)g(bz))^{(n)}(0)\), and the second term uses \(c,d\). The orthogonality of the two columns is essential. Their common degree \(mt\) on each restriction is fixed.

To prove (1), write \(L^{[p]}=a^pX^p+b^pY^p\) and \(H_L=(L^p-L^{[p]})/p\in\mathbf Z[X,Y]\). Likewise define \(K^{[p]},H_K\). Then
\[
 (LK)^n\equiv LK L^{[p]}K^{[p]}
             +p LK(H_L K^{[p]}+H_K L^{[p]})\pmod{p^2}.
\]
After \(E\) the first term uses only \(u_{2n}v_0,u_nv_n,u_0v_{2n}\). The other candidate indices have a nonzero residue modulo six in one of the two slots, since \(p\equiv-1\bmod6\). Our hypotheses make this entire first term zero modulo \(p^2\). For any integral polynomial \(T\), the original inert restricted iterate at the origin in the regular frame gives
\[
 E(X^p T)\equiv m\kappa_p E(\partial_X T),\qquad
 E(Y^p T)\equiv m\kappa_p E(\partial_Y T)\pmod p .
\]
This follows term by term from \(u_{p+j}\equiv m\kappa_p j\,u_{j-1}\) (and the corresponding formula for \(v\)), including \(j=0\). Reducing \(c^p,d^p\) to \(c,d\), the term containing \(K^{[p]}\) is thus \(m\kappa_p E(D_K(LK H_L))\), with \(D_K=c\partial_X+d\partial_Y\). Orthogonality gives exactly
\[
 D_K(LK H_L)=t L H_L - LK(ca^pX^{p-1}+db^pY^{p-1}).
\]
Indeed \(D_KL=0,\ D_KK=t\) and differentiate \(L^p-L^{[p]}\) over \(\mathbf Z\) before dividing by \(p\). The last two terms after evaluation can only involve \(u_nv_0\) or \(u_0v_n\): for example \(X^{p-1}LK\) has second exponent \(0,1\) or \(2\), and only zero survives the two original unit projections. Both evaluations vanish modulo \(p\). The contribution from \(L^{[p]}\) with the two axes interchanged is \(m\kappa_p t E(K H_K)\). Finally \(LH_L=(L^n-L L^{[p]})/p\); the omitted term after evaluation uses only \(u_n v_0,u_0 v_n\), both zero modulo \(p^2\). Interchanging \(L,K\) finishes (1) and also proves the indicated individual divisions are integral.

Geometrically, if \(F=f(z+2w)g(-2z+w)\), then \(F\) is in the line of degrees \((360,360)\) on \(E_1^2\) with zero mixed polarization. On the other side, pullback of a pair of degree-120 sections along \((z,w)\mapsto(\delta z,\delta w)\), \(\delta^2=-3\), gives that same polarization. The original bidegree of the untransformed left-hand pair is recovered by \(5^{-2n}((\partial_z+2\partial_w)(-2\partial_z+\partial_w))^n\) on \(F\). Evaluating a different bidifferential requires the mixed terms above. To use a finite old projector on (1) one must verify its action on *the complete old tensor*, and retain the hypotheses at the true origin in each row to which this proof is applied. The two restricted derivative values on the right have not been shown to have nonzero sum modulo \(p^2\) at infinitely many primes.

## The full integral section space and the 27 old translates

There is a stronger proof after the change of variables. It applies to the full trace in [the positive binary comparison, (7)–(9)](../notes/2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md), including every term from nonzero old points. In the following, a jet means the derivative in the invariant variable \(dz=dx/(2y)\), with its factorial included. We use the same reduced analytic theta frame as the two physical sections.

Let \(m=360\), and let \(V_m\) be the integral lattice of algebraic sections in that frame. Here is an explicit model. Take \(Q_0=(-1,0)\) and the reduced half-period section \(S\) of the unary recurrence, with \(S(0)=1\). Write each section as
\[
       S(z)^mP\big(x(Q_0+z),y(Q_0+z)\big).
\]
In a fixed number field containing the old points and the algebraic coefficients of the compared rows, take the basis \(1,x,\ldots,x^{\lfloor m/2\rfloor}\) together with \(y,xy,\ldots,x^{\lfloor(m-3)/2\rfloor}y\) for \(P\). Their distinct pole orders at infinity give precisely the functions having pole order at most \(m\) and no other pole. Their integral span over the ring of integers localized at a fixed finite set of primes thus supplies a lattice for the entire linear system. In particular the basis has \(m\) elements. Use the tensor product lattice in degrees \((m,m)\). The external tensor products of these basis vectors span all sections on the product, by Künneth for global sections. Each of the 27 fixed old translates in (7) belongs to that lattice after excluding a single further finite set of primes: the reduced translations are rational torsion theta-group operators after a fixed number-field extension and the degree-72 normalizations are the algebraic half-period normalizations. Equivalently one may clear the finitely many algebraic coordinates of the 27 vectors in the product basis. Fixed row-specific common complex scalars can be canceled before using this model. Sixth-root rotations preserve it after the same localization. There is one choice of denominators for all subsequent primes and orders.

Write \(e(s)=s(0)\) and \(j_l(s)=s^{(l)}(0)\). All these functionals are integral on \(V_m\) away from the fixed finite set. Indeed the unary differential operator of R1397 is
\[
       \mathcal L=\partial-x\partial_Z +m Z,\qquad
       \partial=2y\partial_x+3x^2\partial_y,
       \qquad j_l(s)=(\mathcal L^lP)(-1,0,0).
\]
This formula is linear in the arbitrary input \(P\) and requires no finite-character symmetry of the section. For an inert prime \(p>3\) put \(n=p+1\). In (5) of R1397 take the free input \(P\) and the recurrence index 1. The Hasse scalar is zero, and \(\partial^{p-2}x\) vanishes at \(Q_0\) by oddness. The result on the entire lattice is
\[
       j_n-\mu e\in pV_m^\vee,\qquad
       \mu\equiv m\binom{(p-1)/2}{(p-2)/3}\pmod p.                \tag{2}
\]
Any integral lift of the displayed binomial expression can be used. For \(J\in V_m\otimes V_m\) put \(J_{ab}=(\partial_z^a\partial_w^bJ)(0,0)\). Tensoring the *two differences* in (2) gives
\[
       J_{nn}\equiv \mu(J_{n0}+J_{0n})-\mu^2J_{00}\pmod{p^2}.    \tag{3}
\]
The expression on the right is independent modulo \(p^2\) of the chosen common lift, by (2) on each axis. Formula (3) holds for each of the individual translated tensors before applying either angular projection. For these tensors \(J_{00}\) and individual mixed angular coefficients can be nonzero. The proof retains them. More generally, for \(0\le a,b<p\), put \(\mu_a=a!(m\kappa_p)^a\) using an integral lift of \(\kappa_p\). For each basis input, (5) of R1397 with recurrence index \((a-1)p+a\) gives \(j_{a(p+1)}\equiv a m\kappa_p j_{(a-1)(p+1)}\pmod p\). Induction starts from \(e\); there is no angular restriction on the initial section. Applying the resulting congruences on both factors gives
\[
 J_{an,bn}\equiv \mu_b J_{an,0}+\mu_a J_{0,bn}-\mu_a\mu_b J_{00}
                \pmod {p^2}.                                      \tag{4}
\]

Now apply (3) to the complete finite sum in (7), with the weights \(\tfrac16{\bf1}_{E[\delta]}-\tfrac1{18}{\bf1}_{E[\delta^3]}\), followed by the two genuine sixth-root averages. For the original two-curve application take \(p\equiv11\pmod{12}\), so that all the displayed jets occur in the retained archimedean component. Equations (7)–(9) identify the resulting entire tensor with
\[
       J(z,w)=k_1 h_1(\delta z)j(\delta w).
\]
Here \(h_1\) is the true \(E_{-200}\) row, \(j\) is the true \(E_{5625}\) rank-zero row, \(h_1(0)=0\), and \(k_1 j(0)\ne0\). In an algebraic normalization this fixed nonzero product is a unit outside finitely many primes. The section \(j(\delta w)\) lies on the degree-360 line even if \(j(w)\) was originally defined on a cover. Exactly,
\[
 J_{00}=J_{0n}=0,\qquad J_{n0}=k_1j(0)\delta^n h_1^{(n)}(0),\qquad
 J_{nn}=k_1\delta^{2n} h_1^{(n)}(0)j^{(n)}(0).                    \tag{5}
\]
Equation (2) on the numerator implies that \(J_{n0}\) is divisible by \(p\). Consequently
\[
       J_{nn}/p\equiv \mu k_1j(0)\delta^n
                   h_1^{(n)}(0)/p\pmod p .                        \tag{6}
\]
The change of invariant variable is visible here: since \(\delta^p\equiv-\delta\pmod p\), one has \(\delta^n\equiv3\). Thus the restricted scalar for \(h_1(\delta z)\) is \(3\cdot120\kappa_p=360\kappa_p\), agreeing with (2). On the unprojected change of axes with \(f(0)=0\), (3) also gives (1) with \(mt=360\) directly. After the complete old projection the mixed first divided value is exactly the fixed nonzero multiple in (6) of the original \(E_{-200}\) first carry. The 27-point sum removes the other-axis and constant terms through the identities of entire sections. Hence its mixed first divided value and its first-axis first divided value supply one congruence at these primes.


## Supplement: two actual six-element graphs and their rank-zero inputs

# The two six-element graphs and the rank-zero sections at the original three-division point

We use the [positive binary comparison](../notes/2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md). The curves, differential \(dz=dx/(2y)\), CM lattice generator \(\Omega\), and reduced translation \(\mathcal T\) have the same normalization there. Denote by \(f,g\) the degree-72 target and reference for \(E_{-648},E_{81}\). The two surviving output factors are \(h,j\) for \(E_{-200},E_{5625}\), with \(h(0)=0,\ j(0)\ne0\). We will evaluate the whole 27-point projector as two six-element graphs. Its two underlying functions are translates of the actual rank-zero sections for \(E_{-8}\) and \(E_1\). A translate contributing to \(f\) has a simple zero at its own origin; the six-member sum gives the original zero of order six.

## Two graphs in the high three-adic orbit

At 3 keep \(w=\delta/9\), \(\zeta=\psi_3(1/6)=\omega\), and the old scalar-one wave functions \(f_{wg}^{(1)}\) for \(g\in\mu_6\). In equations (4)–(6) of the binary comparison the second new center \(k\) is a unit. Pulling its projected wave back to the old coordinates gives only pairs of unit centers. At \(k=1\) they are
\[
 (g,h)=(-\omega,\omega^2),\quad (-\omega^2,\omega)
\]
for \(e=+1,-1\) respectively. Thus \(h/g=-\omega,-\omega^2\). In the new frame the coefficients were \(e\,\xi'(k)\), and when that new basis vector is expressed in the old basis the scalar is the inverse of the phase in the inner-product calculation (5). At \(k=1\) the resulting coefficients are \(\omega^2,-\omega\). At \(k\mapsto\omega k\) the forward phase acquires \(\omega^2=\xi'(\omega)\), precisely cancelling in the inverse change. Simultaneous negation of \(e,k\) preserves the coefficients. Each of the resulting two graphs runs once over all six \(g\)'s. Therefore in the old coordinates the complete three-adic operation, up to a common nonzero normalization, replaces the wave by
\[
 \sum_{g\in\mu_6} f_{wg}^{(1)}\boxtimes
              \big(\omega^2 f_{-w\omega g}^{(1)}
                        -\omega f_{-w\omega^2g}^{(1)}\big).                         \tag{1}
\]
This statement uses the odd low part in the new coordinates. It retains neither an uncalibrated choice of a sign nor a low-center vacuum in the old pair. The other finite places on the old side are still precisely the ones of \(f\) and \(g\), since the remaining two old projectors were already removed at the specified archimedean degrees.

## The actual single-center functions

First replace the three-adic finite factor by its vacuum \(\phi={\bf1}_{(1/3)\mathbf Z_3}\). This reference at 3 is the vacuum for the splitting of \(E_1\). Its Hecke conductor is \(\delta\) at 3 and the vacuum has trivial torus character (the values at \(\omega,-1\) are both one and it is trivial on the first principal group). At 2 the \(E_1\)- and \(E_{81}\)-splittings are already the same. At good nonsplit places their unramified components agree on the whole compact torus and at good split places the vacuum gives the indicated spherical test for each curve. Thus with the two respective old dyadic waves the vacuum functions are the actual fixed rank-zero rows \(E_{-8},E_1\). The defining theta sums in the common argument do not depend on relabeling these splittings. The two reference centers can alternatively be verified nonzero by the homogeneous section argument below.

The dyadic reference vacuum is fixed by \(D_{2\mathcal O_2}\), and the three-adic vacuum by \(D_{\delta^{-1}\mathcal O_3}\). Thus for all \(v\in2\delta^{-1}\mathcal O_K\) the rational Weyl shift is trivial on the complete reference. In the old degree-72 coordinate the corresponding shift is \(\delta\bar v\Omega/12\), hence these are exactly the shifts by \(\Lambda/6\) with their reduced constants. The descending degree-two section divided by \(\sigma^2\) is elliptic with only a pole of order at most two at \(O\), and is of character \(g^{-2}\) under the six unit rotations. It is therefore a nonzero multiple of \(x\). Nonzeroness holds already for the entire function, by a simultaneous nonzero even CRT coefficient of its finite waves (or by the known \(E_1\) central value). Its normalization with value 1 at \(O\) is
\[
              G_1(z)=\sigma(z)^2 x(z)={\sigma(\delta z)\over\delta\sigma(z)}.
\]
The reference vacuum in the original coordinate is a fixed multiple of \(G_1(6z)\).

The target dyadic change is the same six-member Weyl average as for \(E_{-648}\). The three-adic vacuum stays fixed for \(v=g/2\), so it is the entire six-member translate of the preceding section. In the degree-two coordinate the six shifts are the unit orbit of \(\delta\Omega/4\). After pullback by \([2]\) all six share a degree-eight line with trivial semicharacter, and their sum is \(\mu_6\)-invariant. In this smaller coordinate the entire target vacuum is therefore \(\sigma^8 x(a x^3+b)\): the invariant numerator has only the indicated powers, by its pole order and CM character. In the original coordinate this degree-eight function is evaluated at \(3z\). Its entire theta series is nonzero, by the same even CRT argument with the dyadic target wave.

Restore the individual center \(w g\). The actual operation is \(D_{-wg}^{(1)}\phi\). Take its global lift \(v_g=8wg\): at 3 the difference from \(-wg\) is \(\delta g\) in the vacuum lattice, collinear with \(wg\); at 2 it fixes even the quarter shells and at all other places it fixes the unit balls. Hence the actual analytic shift of either original vacuum is \(\bar gT\), where
\[
                              T=2\Omega/9 .
\]
For \(g=1\) denote the shifted functions by \(U,V\) for the \(E_{-8},E_1\) vacua. Equivariance with the reduced exponential included shows that the other five are \(U(gz),V(gz)\). In particular \(f(z)=\sum_gU(gz)\), \(g_{\rm ref}(z)=\sum_gV(gz)\) in the finite-wave normalization. The original \(f(0)=0\) implies \(U(0)=0\) individually. The point \(3T=2\Omega/3\) is a nonzero three-division point outside \(E[\delta]\); there \(x^3=-4\). Thus the aforementioned coefficients satisfy \(b=4a\). If \(a=0\) the entire target vacuum would vanish, already excluded. The center-normalized degree-eight vacuum is consequently
\[
               G_{-8}(z)=\sigma(z)^8 x(z)(x(z)^3+4)
                                   ={\sigma(3z)\over3\sigma(z)}.                   \tag{2}
\]
Its zeros are all eight nonzero three-division points, simple.

Put \(R=\Omega/3\), and \(S_A(z)=e^{-\bar A z/A_\Lambda}\sigma(z+A)/\sigma(A)\) with \(A_\Lambda=\operatorname{area}(\Lambda)/\pi\). The quotient for a given nonzero division point is independent of its lift. Applying the reduced shift to \(G_{-8}(3z)\), respectively \(G_1(6z)\), gives
\[
            {U(z)\over U'(0)}
              ={\sigma(9z)\over9S_{-R}(3z)},\qquad
            {V(z)\over V(0)}
              ={S_{\delta R}(6\delta z)\over S_R(6z)}.                             \tag{3}
\]
Indeed \(9T\in\Lambda,\ 3T=-R,\ 6T=R\) in the elliptic group. The linear exponential cancels by the exact degree in each quotient, including the sign on \(\delta\) in the second numerator. In particular \(U'(0),V(0)\) are nonzero. Their values only set the common fixed scalar for subsequent identities. For \(6\mid a\), the derivatives of \(U,V\) in the original finite-wave normalization are exactly one sixth of the old complete derivatives of \(f,g_{\rm ref}\).

## Original first carry with both endpoint corrections accounted for

Write \(d_a=U^{(a)}(0),v_b=V^{(b)}(0)\), set
\[
                  e_b=\omega^{2+b}-\omega^{1+2b},\qquad
                  W(z)=\omega^2 V(\omega z)-\omega V(\omega^2 z).
\]
Thus \(e_b=0\) for \(b=1\bmod3\), \(e_0=-\delta\), and \(e_b=\delta\) for \(b=2\bmod3\). Inserting (1) in the two *different* axes of the positive binary comparison yields, for every \(6\mid n\),
\[
 \begin{split}
 A_n&=\sum_{b=0}^n {n\choose b} 2^b e_b\,d_{n-b}v_b,\\
 0&=\sum_{b=0}^n {n\choose b}(-1)^b 2^{n-b} e_b\,d_{n-b}v_b .                    \tag{4}
 \end{split}
\]
Here \(A_n\) is a fixed nonzero scalar times \(\delta^n h^{(n)}(0)j(0)\); the six equal terms are absorbed in that scalar. In the first axis the old variables are \((z,-2z)\), so the two elements \(-\omega,-\omega^2\) on the second center graph produce \(+2\omega z,+2\omega^2z\). In the other axis the old variables are \((2z,z)\), and the negative signs remain. The left side of that second axis is zero because \(h(0)=0\). These explanations do not require omission of either total or separately odd archimedean derivatives. A common normalization of \(U,V\) by (3) multiplies both equations by the same scalar. All such relative constants can be normalized in a fixed number field by evaluating the algebraic Taylor series at a single nonzero coefficient; they and fixed CM units then have zero valuation outside finitely many primes. For the first identity the nonzero sixth coefficients on both sides suffice.

In particular take \(n=p+1\), \(p\equiv11\bmod12\). Add \(2^{p-1}\) times the second equation to the first. The \(b=p\) coefficient is *exactly* zero over characteristic zero. The \(b=1\) term vanishes because \(e_1=0\), and \(b=n\) vanishes because \(d_0=0\). At \(b=0\) the term is \((1+2^{2p}) e_0 d_n v_0\), in which \(d_n\) is the old physical carry times \(p\), with its known fixed normalization. All other \(b\) have \(2\le b\le p-1\) and \({p+1\choose b}/p\equiv(-1)^b/(b(b-1))\bmod p\). For the normalized series (3) their ordinary Taylor jets in these lower degrees are integral away from the fixed bad primes and the exceptional supersingular \(p+1\) degree. For instance \(\sigma(z)/z\) and \(x(z)^{-1/2}/z\) through \(p-1\) are integral by the inert formal coordinate of the [physical coefficient formula](../notes/2026-12-08-two-integral-polynomials-for-the-complete-old-theta-row-and-its-first-physical-carry.md); for each \(S_R\) use its reduced translated line and the addition law for zeta at prime-to-\(p\) torsion. Equivalently integrate \(D\log S_R(z)=a_R+g(z,R)+\zeta(z)\) in this range; the simple pole cancels, the Néron coefficients and \(a_R=\zeta^*(R)\) are integral and all integration and exponential denominators below \(p\) are units. Hence
\[
 \frac{A_{p+1}-(1+2^{2p})e_0 d_{p+1}v_0}{p}
    \ \equiv\ 
 \sum_{b=2}^{p-1}
    e_b\,{(-2)^b+4\,2^{-b}\over b(b-1)}\,d_{p+1-b}v_b\pmod p .                  \tag{5}
\]
In particular simultaneous vanishing of both original physical carries forces the right side to vanish. The two inputs there are exactly (3), with no unidentified local lines or unsummed endpoint terms. A nonzero right side for infinitely many physical primes would settle the requested existence by the two original usual-primary criteria. Nonvanishing of an individual coefficient, including \(U'(0)\), does not establish that infinitude.

## A single rank-zero section and a fixed three-division cover

In (3) the two vacuum sections have the same degree and the same reduced translate. Before taking that translate there is the exact rational quotient
\[
 \frac{G_{-8}(s)}{G_1(2s)}
 =\frac{\delta}{3}\frac{\sigma(3s)\sigma(2s)}{\sigma(s)\sigma(2\delta s)}
 =r(s),\qquad r(P)=\frac{x(P)^3+4}{x(P)^3-8}.                         \tag{6}
\]
Indeed \(G_{-8}(s)=\sigma(s)^8x(s)(x(s)^3+4)\), while doubling gives \(G_1(2s)=\sigma(s)^8x(s)(x(s)^3-8)\): here \(\sigma(2s)=-2y(s)\sigma(s)^4\) and \(x(2s)=x(s)(x(s)^3-8)/(4y(s)^2)\). Both sides of (6) have value one at \(O\). Their ratio also satisfies \(r(s)\,d\log x(\delta s)=d\log x(s)\), by \(x(\delta s)=-(x(s)^3+4)/(3x(s)^2)\). At the actual old point, \(r(-R)=0\) and \(Dr(-R)=-x(-R)^2y(-R)/2\ne0\), where \(D=d/ds\). The common reduced shift in (3) cancels when dividing the two entire functions. Thus in the derivative and value normalizations of that formula,
\[
       \frac{U(z)}{U'(0)}=\frac{r(3z-R)}{3Dr(-R)}\,\frac{V(z)}{V(0)}.                \tag{7}
\]
This compares all Taylor coefficients in the same invariant parameter.

The flat factor of \(V\) relative to \(G_1(6z)\) is also algebraic on one fixed cover. For a nonzero three-division point \(A\), let \(L_{-A}(P)\) be the tangent line at \(-A\), normalized to have coefficient one on \(y(P)\). Its divisor is \(3[-A]-3[O]\); in the invariant parameter its leading coefficient at the pole is \(-1\). Cubing the reduced translation has trivial relative multipliers because \(3A=O\). Comparing its divisor and value at zero gives \(S_A(z)^3=-\sigma(z)^3 L_{-A}(P(z))\). Consequently, with \(P=P(6z)\),
\[
 \left(\frac{V(z)}{V(0)G_1(6z)}\right)^3
     =\delta^3\frac{L_{-\delta R}([\delta]P)}{L_{-R}(P)}.                           \tag{8}
\]
The divisor on the right is triple the degree-zero divisor
\(
 [\delta]^*([-\delta R]-[O])-([-R]-[O]).
\)
Its class in \(E=\operatorname{Pic}^0 E\) is
\(\bar\delta(-\delta R)-(-R)=-3R+R=R\), of exact order three. Thus (8) defines a geometrically connected étale cyclic cubic cover in characteristic zero, and at every prime of good reduction outside a fixed finite set. The specified branch at \(O\) has value one, since the quotient of tangent lines has value \(\delta^{-3}\) there. Pullback by \([6]\) kills the class and selects the actual translated germ. In particular the fixed cover accounts for the finite old character in (5); the remaining positive-degree factor is the same \(G_1\) at the requisite multiples of its argument.

There is a fixed ordinary-power-series reading of (5). In the physical normalization put
\[
       B_*(z)=U(z)\{W(2z)+4W(-z/2)-5W(0)\}.
\]
Then the right side of (5) equals \(-[z^{p+1}]B_*(z)\bmod p\). To see the integrality and exact endpoints, first replace \(4\) by \(2^{2p}\) and \(5\) by \(1+2^{2p}\). At degree \(n=p+1\) the second identity of (4) says exactly \([z^n]U(z)W(-z/2)=0\). Thus the resulting coefficient equals the left numerator of (5) divided by \(n!\). The coefficient of its difference with \(B_*\) is \(-(2^{2p}-4)W(0)[z^n]U(z)\), zero modulo \(p\), since \(d_n\in p\mathcal O\) by \(U(0)=0\) and the restricted-power identity (or by the original sixth-root sum). Finally \(n!/p\equiv-1\bmod p\). Equivalently, for the interior terms \((p+1-b)!(b-2)!\equiv(-1)^{b-1}\bmod p\); this cancels the apparent double Euler denominator in the divided-power expression. Equations (7) and (8) give a single rank-zero theta factor and explicit algebraic factors for this entire computation. The three summands of \(B_*\) have respective degrees \(360,90,72\) in the original analytic variable, the middle term being taken on the double cover. After the common substitution \(z=2w\) these degrees are \(1440,360,288\). Thus (8) algebraizes a flat ratio of sections, while \(B_*\) still involves a direct sum of different positive degrees. The nonvanishing of its indicated coefficient at infinitely many primes remains open.


## Supplement: the complementary projection and its two nonzero central products

# The complementary three-adic projection gives two rank-zero products with opposite central contributions

Use the fixed positive norm-five comparison and its notation \(D=E_{-648}\), \(D'=E_{-200}\), \(C=E_{81}\), \(C'=E_{25}\), \(B=E_{5625}\), \(R=E_{-45000}\), \(E_d:y^2=x^3+d\). The nonzero primitive central values of \(R,C',B\) are those of the original source packet. In the same binary input \((\varphi_D\boxtimes\varphi_C)(M\boldsymbol t)\) apply the operation \(\Pi_3\) of (6) of [the binary comparison](../notes/2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md) in the **second** new coordinate. Denote the result, after the two angular evaluations, by \(\mathcal B(z,w)\); both angular degrees are multiples of six. There are now two contributing products. With their genuine finite Schwartz vectors and fixed nonzero normalizations \(A,B_1\), they have the form
\[
 \mathcal B(z,w)=A\,\Theta_R(z)\Theta_{25}(w)
                + B_1\,\Theta_{-450}(z)\Theta_{2500}(w).                 \tag{1}
\]
All functions in this formula are in the same scalar-five Hermite variables, including the common adjustment by \(\delta\) if one uses the physical degree-360 product chart. A CM line on a finer cover may be evaluated in these variables before descent. The key arithmetic equality at the center is
\[
   0=A\,\Theta_R(0)\Theta_{25}(0)
       + B_1\,\Theta_{-450}(0)\Theta_{2500}(0),\qquad
                            A\,\Theta_R(0)\Theta_{25}(0)\ne0 .           \tag{2}
\]

**The common ramified three-adic factor.** At 3 the two original finite rows are identical. Both equal the high orbit \(\sum_{g\in\mu_6}f_{wg}^{(1)}\), with \(w=\delta/9\); each is even. The signed coordinate swap \(J(x,y)=(-y,x)\) commutes with \(M=\left(\begin{smallmatrix}1&2\\-2&1\end{smallmatrix}\right)\). It fixes the old product and exchanges the two low parity projectors. Thus the opposite projection has the high line of \(B\) in the first factor and the low line of \(C'\) in the second, with the same nonzero overlap up to a fixed sign. Both resulting lines are odd under sign change. Its pullback to the old coordinates is the signed swap of the two surviving six-element graphs in [the calculation of their weights](../notes/2026-12-08-the-two-six-element-graphs-and-the-rank-zero-sections-at-the-original-three-division-point.md). In particular every term has a nonzero old center in both coordinates. This fact does not require guessing the phases of those graphs.

**The two and five factors.** At 2 the transported first target has the form, up to a common constant,
\[
        \sum_{g\in\mu_6} D_{g/2}u\ \boxtimes\ D_gu,\qquad
          u=e_0-c e_1,\quad c=(1+\sqrt3)/\sqrt2 .
\]
The vacuum space in the second factor has orthogonal basis \(u,\ v=c e_0+ e_1\) with respective full-torus characters trivial and tame of order three. In the splitting of \(E_{25}\) their eigenvalues at \(\omega\) are \(1,\omega\). The principal subgroup acts trivially on the second space. In that space \(D_g=D_{-g}\), so the first coordinates of the three paired terms are in three distinct high cells. In the sign-paired combination they have norm one in the normalization of R1405. For \(g=1\) the second vector is proportional to \(e_0+c e_1\), since \(D_1\) acts diagonally with opposite signs. Its two projections are nonzero, their coefficients in the displayed orthogonal basis being proportional to \((1-c^2)/(1+c^2)\) and \(2c/(1+c^2)\). At the other two \(g\)'s modulo sign they change by the corresponding powers of the cubic character, by torus covariance. Neither projection of the full tensor vanishes because the three first-coordinate cells are orthogonal. The first projected coordinate has the genuine high quadratic torus character \(\vartheta\) or its product with the inverse of the tame character of the second coordinate. Indeed the diagonal compact norm-one torus has character \(\vartheta\) on the whole input and commutes with \(M\). This proves the assertions on the full dyadic torus including its principal part.

As before the original five-adic wave is the indicator of \(L=\{(i,j):i=-2j\}\) in the new \(\mathbf F_5^2\) model. Rational parity in each coordinate forces the two odd factors, by comparison with the pure target splitting (both three-adic factors are odd, the two dyadic factors are even). Use the notation \(v_5(i)=v_5(-i)(-1)\) for the real odd old vector of \(E_{25}\), \(J_5v_5(i)=v_5(2i)\) for the other real odd line. The raw five-adic operator \(H\) has respective eigenvalues \(\omega^2,\omega\) on these two lines. In the genuine \(E_{25}\)-splitting on the second coordinate its eigenvalues are \(1,\omega^2\). The new operator in the first coordinate uses the inverse cubic splitting from \(B\). The only paired lines with nonzero contraction on \(L\) are \(J_5v_5\boxtimes v_5\) and \(v_5\boxtimes J_5v_5\); the two equal-line contractions vanish by the simultaneous \(H\otimes H\)-eigenvalue. Their unnormalized overlaps are respectively \(+\sum_j v_5(j)^2\) and \(-\sum_j v_5(j)^2\), since \(2(-2j)=j\) in \(\mathbf F_5\). In either case the relative normalization is a fixed nonzero number. Good places outside \(2,3,5\) retain their spherical vectors.

In the second coordinate the possible products of the two dyadic and the two five-adic eigenvalues that equal one are \((1,1)\) and \((\omega,\omega^2)\). Indeed the three-adic factor has its correct eigenvalue, the infinite angular degree is a multiple of six and the good unit balls have their true trivial character in a reference splitting. Global rational \(\omega\) therefore kills the remaining two combinations. For each of the surviving combinations the projections just computed already specify the first coordinate. Its relative character is inverse to the second by simultaneous torus covariance (with the original quadratic \(-8\) in the first factor). There are no other local summands at the original archimedean degrees.

**Identifying the two global characters.** For \((1,1)\) the second character is that of \(C'\) and the first that of \(R\). In particular even the actual full torus projection onto these two desired local lines before evaluation has nonzero overlap. For the second pair the change in the second coordinate inverts the five-adic cubic of \(C'\). The corresponding cubic twist of \(C'\) by the Kummer parameter \(10\) has the required local lines. At 5 the new parameter \(5\cdot10=50\) has valuation two rather than one, giving precisely the inverse tame cubic. The quotient by \(B\)'s cubic at 5 has unramified Kummer parameter \(50/75\) there; an unramified character is trivial on the compact norm-one torus. At 3 the cubic of \(10\) is trivial as \(10\in1+9\mathbf Z_3\), which consists of cubes in \(\mathbf Q_3^\times\). Outside 2 and 5 it is unramified; at 2 its nontrivial tame cubic is the compensating one. To fix its orientation without a choice of cubic-residue convention, apply the principal-idele relation to the rational torus element \(\omega\): the relative action is trivial at infinity, at 3 and at all other finite units, so its change at 2 is the inverse of its change at 5. The two nontrivial eigenvalues just determined are the only available pair. Twisting the two genuine splittings inversely preserves their product exactly, and the twist has order three with no extra quadratic character. In the \(E_d\) notation the two coefficients are \(25\cdot10^2=2500\) and \(-45000/10^2=-450\). Their product equals \(25(-45000)\) exactly. This proves (1) with the same split good-place spherical normalization; a change of normalization of one univariate vector only changes the fixed constants.

At the old origin the two-graph evaluation of the *same* expression is zero term by term: a high center in the first old coordinate evaluates to \(U(g\cdot0)=0\) for every \(g\in\mu_6\), by the simple zero at the physical three-division point in (3) of the two-graphs calculation; the other factor is \(V(h\cdot0)\). This remains true for the signed swap of the graph, since all the old coordinates are still high-unit centers. The nonzero first contribution in (2) is the product of the fixed nonzero central masses for \(R,C'\) and the nonzero finite overlaps. Equation (2) implies the other two masses are each nonzero as well. Yang's primitive central value formula in these genuine local splittings yields nonvanishing of \(L(E_{-450},1)\) and \(L(E_{2500},1)\). The two extra curves are thus rank-zero references. A sum of the two physical first derivatives with these fixed central calibrations remains; their cancellation at weight zero alone does not transfer a high-valuation condition at nonzero weights from \(D\) or \(D'\).

For comparison, varying only the sixth roots in \(M\) does not provide two distinct equations for these two products. Conjugating \(M\) by diagonal sixth-root rotations amounts to changing rational old torus labels and rotating the arguments. In each of (1)'s two products the dyadic and five-adic phase changes are inverse, by the displayed pair of eigenvalues; all archimedean rotations are trivial in the specified degrees. A rotation by \((2+\delta)/(2-\delta)\) instead introduces nonunit split seven-adic tests. No spherical seven-adic condition may be dropped in seeking a second equation.


## Supplement: all four even projections and their eight rank-zero products

### The eight products in the four even projections of the fixed positive binary comparison

Write \(E_d:y^2=x^3+d\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), \(\omega=(-1+\delta)/2\). Start with the same two finite rows for \(E_{-648},E_{81}\) and the same positive change of coordinates \(M=\left(\begin{smallmatrix}1&2\\-2&1\end{smallmatrix}\right)\) as in the [binary comparison](../notes/2026-12-08-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md). The new scalar is five. Both archimedean Hermite orders belong independently to \(6\mathbf Z_{\ge0}\). A splitting is always in the original holomorphic CM type. We identify coefficients \(d,d'\) differing by a rational sixth power. A common cubic twist with inverse signs in the two factors multiplies their coefficients by \(t^{-2},t^2\). A common quadratic twist by 5 multiplies each by \(5^3\).

At 3 put \(w=\delta/9\) and let \(f_a^{(\alpha)}\) be the translate \(D_{-a}^{(\alpha)}\phi\) of the vacuum \(\phi={\bf1}_{(1/3)\mathbf Z_3}\). After selecting a low coordinate as in the binary comparison, retain its even part. The two lines in this part are distinguished by the centers \(0\) and \(\{\pm1/3\}\). Write \(0,+\) for projection onto \(f_0^{(5)}\) and \(f_{-1/3}^{(5)}+f_{1/3}^{(5)}\), respectively. These are projections in the three-dimensional low space with its original orthogonal center basis. Write \(i=1,2\) for the coordinate so projected.

For each row of the table the whole Hermite evaluation is a sum of precisely the two indicated products of univariate evaluations, with a fixed nonzero coefficient for each. The two coefficients can depend on the normalization of the univariate rows. At the center the two contributions have equal magnitude and opposite signs after the same global scaling. Every one of the sixteen individual curves has nonzero central value and rational rank zero.

| Low coordinate | Low line | Pair with trivial relative cubic at 2 | Pair with nontrivial relative cubic at 2 |
|---|---|---|---|
| second | \(+\) | \((-360,3125)\) | \((-56250,20)\) |
| second | \(0\) | \((-9000,125)\) | \((-90,12500)\) |
| first | \(+\) | \((-25000,45)\) | \((-250,4500)\) |
| first | \(0\) | \((-1000,1125)\) | \((-10,112500)\) |

Here a pair \((d_1,d_2)\) refers to \(E_{d_1}\) in the first output variable and \(E_{d_2}\) in the second. The center identities concern whole products in these physical variables. They do not separately identify the nonconstant terms of the two products.

## The two actual even overlaps at 3

The two old rows at 3 are both \(\sum_{g\in\mu_6} f_{wg}^{(1)}\). In the first-low chart, writing \(k\in\mu_6\) for the second, high, label, each low center \(-e/3\), \(e=0,\pm1\), gets precisely one old pair. The old labels satisfy
\[
     (g,h)\equiv(e\delta+2k,-2e\delta+k)\pmod {3\mathcal O_3}.
\]
Both coordinates are units modulo \(\delta\), and \(\mu_6\) maps bijectively onto the six units modulo \(3\mathcal O_3\). For \(e=0\) the solution is \(g=-k,h=k\). The two half-pairings \(B(-k,2k)\) and \(B(k,k)\) vanish exactly, since their two inputs are rationally proportional. Consequently the remaining high vector is proportional to \(\sum_k f_{wk}^{(5)}\), with all six coefficients equal to one before the common vacuum norm. For the symmetric low line the coefficient at \(k=1\) is the sum of the two phases of the original change of coordinates,
\[
       \psi_3(1/6)+\psi_3(-1/6)=-1.
\]
Under \(k\mapsto\omega k\) each phase is multiplied by \(\psi_3(-5/12)=\omega^2\), as follows from the half-pairing calculation in (5) of the binary comparison. Under \(k\mapsto-k\) the two phases are interchanged. Thus the high vector of this projection has coefficients proportional to \(\gamma(k)\) where \(\gamma(\omega)=\omega^2,\ \gamma(-1)=1\). Independent projectors onto the low vectors give nonzero overlaps in both cases. The signed swap \((z_1,z_2)\mapsto(-z_2,z_1)\) commutes with \(M\) and preserves the old product at 3. This proves the same assertions in the second-low chart. All four resulting pairs of local functions are even in both variables.

The two low lines have different cubic characters on the full local torus. In the scalar-five splitting of \(E_{25}\), the antisymmetric combination of the same two nonzero low centers has trivial character and the vacuum has \(\xi(\omega)=\omega^2,\ \xi(-1)=-1\), as computed in [the scalar-five test](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md) using Yang's lattice model. Changing the antisymmetric combination to the symmetric one changes precisely the sign of the element \(-1\) of \(K_3^1\). Indeed the pro-three subgroup fixes each of the two center classes and acts on them by the same scalar, since parity commutes with the torus. The other unramified quadratic character change below accounts for that sign. To identify the vacuum's cubic component, change the low splitting from that of \(E_{25}\) to that of \(E_1\). The relative character at 3 has value \(\omega^2\) on \(\omega\). One may check this by the principal idele of \(\omega\): the relative character at 2 is trivial, and the \(E_{25}\) cubic at 5 has value \(\omega^2\). The change in the lattice action at \(g=\omega\) is its value at \(\delta(\omega-1)=3\omega^2\), hence is \(\omega\). This makes the cubic eigenvalue of the vacuum trivial. The relative cubic character is trivial on the second principal subgroup, by the conductor-two local character of \(E_{25}\) and the conductor-one character of \(E_1\); the sign on \(-1\) of the vacuum still needs to be reversed. These checks include the whole local character, since the pro-three quotient in question is generated by \(\omega\). They use the change of splitting in [Yang, §1 and Appendix](https://people.math.wisc.edu/~tonghaiyang/rank.pdf).

The character \(\chi_5\circ N\) of \(K^\times\backslash\mathbf A_K^\times\), viewed on the norm-one torus by \(z/\bar z\mapsto\chi_5(Nz)\), supplies the common change of parity. Its component at 2 is trivial since the unramified quadratic extension of \(\mathbf Q_2\) contains \(\sqrt5\). At 3 it is unramified on \(K_3^\times\) and takes value \((3/5)=-1\) on \(\delta\), so it flips just the sign on \(-1\in K_3^1\). At 5 it is the quadratic character on the residue torus, again with value \(-1\) on \(-1\), and it is trivial on the cube roots of unity. Its infinite component is trivial. Twisting both factors by this character preserves the product splitting.

## The true dyadic and five-adic contractions

The dyadic waves are untouched by the three-adic projection. In the second coordinate the two possible genuine components relative to the original local vacuum are \(1,\omega\) at \(\omega\). Both occur with a nonzero first-coordinate vector. Indeed \(u=e_0-c e_1,\ v=c e_0+e_1,\ c=(1+\sqrt3)/\sqrt2\) give an orthogonal basis of the original vacuum space, with \(e_0,e_1\) as in the binary comparison. For \(g=1\) the second wave \(D_gu\) has coordinates proportional to \(1-c^2,2c\) in this basis. The three values of \(g\bmod\{\pm1\}\) label orthogonal high cells in the first coordinate, so neither nonzero component is cancelled. Simultaneous torus covariance gives its inverse relative cubic character in the first factor, retaining the physical character \(\chi_{-8}\circ N\) there. The dyadic factors are even in each variable. See the [complementary odd projection](../notes/2026-12-08-the-complementary-three-adic-projector-and-its-two-rank-zero-cubic-products.md) for the normalization on the full dyadic torus. In our table the two possibilities are \(v_2(t)=a=0,1\bmod3\). The orientation \(a=1\) is fixed by the genuine \(t=10\) component of that comparison, in the same second-coordinate model.

At 5, before imposing any parity projection, the full wave is the indicator of \(L=\{(i,j):i=-2j\}\) in \(\mathbf F_5^2\). Since the infinite degrees are even, the dyadic vectors and the new three-adic factors are even, rational sign change in each variable restricts to the even-even part at 5. In the unramified splitting its one-variable \(\omega\)-operator is the symmetric unitary matrix
\[
 H_{ij}=-5^{-1/2}\zeta^{4(i^2+j^2)+ij},\qquad \zeta=\psi_5(1/5).
\]
The three-dimensional even subspace has trace zero. In fact \(2\operatorname{tr}(H|_{\rm even})=\operatorname{tr}H+\operatorname{tr}(\mathcal P H)\), where \(\mathcal P f(i)=f(-i)\). The two quadratic sums have exponents \(9i^2\) and \(7i^2\); the ratio of their nonzero coefficients is a nonsquare modulo 5. Since \(H^3=1\), all three cubic eigenvalues therefore occur exactly once. The functions here are in the actual finite lattice model, whose norm-one principal subgroup acts trivially. An overall genuine splitting phase permutes the three cubics on this even block.

For each even eigenline choose a real nonzero vector \(v_5\). Existence follows from symmetry and unitarity of \(H\), which make its real and imaginary parts commuting real symmetric matrices. With \(Jv_5(i)=v_5(2i)\) one has \(HJ=J\bar H\). The contraction of \(Jv_5\otimes v_5\) with the original indicator is \(\sum_j v_5(-4j)v_5(j)=\sum_j v_5(j)^2>0\). All crossed eigenspaces other than the inverse pair have zero contraction, because \((H\otimes H){\bf1}_L={\bf1}_L\). This gives exactly one nonzero partner in the first coordinate for each of the three cubics in the second. This argument uses the original line and distinguishes the sign of its slope. No single fifth-place eigenvalue is inferred from a global root number.

## Identifying the rational curve in each surviving slot

Only class numbers and explicit local characters are needed for this identification. At primes outside \(2,3,5\) use the same unramified spherical tests. In each low chart take the odd base pair, namely \((-45000,25)\) for second-low and \((-200,5625)\) for first-low. Multiply both coefficients by \(5^3\) and apply the inverse cubic twists \(t^{-2},t^2\). This preserves the product of the two CM characters, including its old values. The equal powers \(5^3\) are the common quadratic change just computed.

Write \(t=2^a5^c\) modulo rational cubes, \(a,c\in\mathbf Z/3\), \(a=0,1\). On the low symmetric line the initial second-low or first-low cubic splitting stays that of \(E_{25}\) at 3. Hence \(t\) must be a cube at 3. On the low vacuum line the low cubic is instead that of \(E_1\), so the required condition is that \(5t\), respectively \(5/t\), be a cube at 3 for second-low, respectively first-low. These conditions are sufficient on the entire third-place torus by the local calculation above; the complementary high character is determined by simultaneous covariance. Every unit in \(\mathbf Q_3^\times\) is a cube exactly when it is \(1\) or \(-1\bmod9\). In \((\mathbf Z/9)^\times/\{\pm1\}\) the class of 2 generates the cyclic group of order three and the class of 5 is its inverse. The following enumeration now uses exclusively the true character labels.
\[
 \begin{array}{c|c|c|c}
 \text{low}&\text{line}&c\bmod3&(d_1,d_2)\ \text{before sixth-power reduction}\\ \hline
 2 & + & a   &(-45000\cdot125/t^2,\ 25\cdot125t^2)\\
 2 & 0 & a-1 &(-45000\cdot125/t^2,\ 25\cdot125t^2)\\
 1 & + & a   &(-200\cdot125/t^2,\ 5625\cdot125t^2)\\
 1 & 0 & a+1 &(-200\cdot125/t^2,\ 5625\cdot125t^2).
 \end{array}
\]
Here representatives such as \(5^{-1}\) are allowed. The actual labels at 5 do not require a separate choice of tame reciprocity convention. For each choice at 2 and each fixed low sector at 3, varying \(c\bmod3\) gives all cubics at 5. The principal rational element \(\omega\) and the independent angular degrees restrict these three to the unique compensating character. The displayed global Kummer twist supplies exactly that character, since its action at 2 and 3 is the one already found and both its remaining finite-unit actions and its relative infinity character are trivial. At a good split prime an unramified local Kummer factor changes the splitting and its torus character together; its spherical vector is unchanged. The first factor is the inverse cubic twist by the simultaneous-torus calculation. This proves that the preceding list exhausts the projected wave at these angular degrees. Each coefficient is nonzero by the three local contractions, and all finite choices can be normalized once for the entire family of Hermite orders.

For completeness, before changing parity, the same low space has just its antisymmetric line. In the first-low chart the original \(5\)-odd sector admits only \((-200,5625)\); in the second-low chart it admits \((-45000,25)\) and \((-450,2500)\), as in the two earlier comparisons. This exhausts the low-even and low-odd parts for this \(M\) and for the specified two physical input rows. Other choices of binary matrix, auxiliary primes or original local rows give separate problems.

## The original center and the sixteen central values

The center is evaluated after applying the indicated third-place projector alone. Pulling the resulting high and low pair back by \(M^{-1}\) in the third-place variables gives only unit-center pairs in the old coordinates: this follows directly from the displayed congruence for \(e=0,\pm1\). The dyadic and five-adic input waves at this stage are still the original ones. Consequently every old term has the factor \(U(g\cdot0)V(h\cdot0)\) with \(g,h\in\mu_6\), where \(U(0)=0\) is the actual simple zero established in the [two-graph computation](../notes/2026-12-08-the-two-six-element-graphs-and-the-rank-zero-sections-at-the-original-three-division-point.md). Independent rational unit rotations at the zero angular degrees then give exactly the two products in the table. This order of the operations is necessary: projecting either of the two new cubic slots separately can give a nonzero center.

The sixteen individual equations were independently checked on [Actions run 48054647100, job 147436891269](https://github.com/Rogerhu12/math-research-public/actions/runs/48054647100/job/147436891269). The certificate uses the models in the table and script revision beginning \(9e3641f5\), with SHA-256 \(\mathtt{f1a97aee2fe1741fb8f571336883ef7cd222892a5d8fab17f2f63568a8cb98ab}\). For all sixteen the global sign is positive, the descent gives lower and upper rank bounds \([0,0]\), and the rigorous interval for \(L(E_d,1)\) has positive lower endpoint. The primitive theta-value formula in the genuine local lines therefore gives a nonzero central contribution for each product. Their signed sum at the original center vanishes in each of the four projections. The cancellation is thus between two rank-zero products already on the full old rows. It supplies no additional rank-two curve, and it imposes no separate divisibility on the nonconstant terms of these two rank-zero families.


## Computation certificate: all sixteen complementary curves

### Exact ranks and central-value intervals for the sixteen curves in the four complementary local sectors

Write \(E_d:y^2=x^3+d\). The following table concerns the two curves in each of the eight fixed ordered pairs. All sixteen global root numbers are \(+1\). The two-descent bounds returned by PARI are \([0,0]\) for each curve. Every listed interval for the primitive complex \(L(E_d,1)\) is strictly positive. Thus all sixteen curves have both algebraic and analytic rank zero. Applying a finite projector that yields a sum of two such products can still give zero at the origin: each individual central product is nonzero.

| Ordered pair | \(d\) | Conductor | Cremona label | \(\#E_d(\mathbf Q)_{\rm tors}\) | Rigorous interval for \(L(E_d,1)\) |
|---|---:|---:|---|---:|---|
| \((-360,3125)\) | -360 | 388800 | 388800ow1 | 1 | [1.821145422538, 1.821145422539] |
|  | 3125 | 2700 | 2700g1 | 1 | [1.100146879996, 1.100146879997] |
| \((-56250,20)\) | -56250 | 388800 | 388800fo1 | 1 | [0.392353887390, 0.392353887391] |
|  | 20 | 2700 | 2700e1 | 1 | [2.553214736762, 2.553214736763] |
| \((-9000,125)\) | -9000 | 388800 | 388800ff1 | 1 | [2.130024607747, 2.130024607748] |
|  | 125 | 900 | 900b1 | 2 | [1.881224702604, 1.881224702605] |
| \((-90,12500)\) | -90 | 388800 | 388800be1 | 1 | [1.147249726387, 1.147249726388] |
|  | 12500 | 900 | 900a1 | 1 | [1.746374314625, 1.746374314626] |
| \((-25000,45)\) | -25000 | 43200 | 43200gs1 | 1 | [3.593064664140, 3.593064664141] |
|  | 45 | 24300 | 24300f1 | 1 | [2.230438516312, 2.230438516313] |
| \((-250,4500)\) | -250 | 43200 | 43200fk1 | 1 | [1.935255788988, 1.935255788989] |
|  | 4500 | 24300 | 24300c1 | 1 | [2.070555702274, 2.070555702275] |
| \((-1000,1125)\) | -1000 | 14400 | 14400cz1 | 2 | [1.536013537633, 1.536013537634] |
|  | 1125 | 24300 | 24300b1 | 1 | [2.608736714276, 2.608736714277] |
| \((-10,112500)\) | -10 | 14400 | 14400da1 | 1 | [3.309240849836, 3.309240849837] |
|  | 112500 | 24300 | 24300e1 | 1 | [0.605434160140, 0.605434160141] |

The certificate constructs each curve on its indicated original Weierstrass model. It computes the exact conductor by Tate's algorithm and the global sign, retrieves the Cremona Mordell–Weil basis, and calls PARI's rational two-descent. In each row the lower and upper bounds coincide at zero. These are exact rank bounds; no numerical height or conjectural order of a Tate–Shafarevich group enters.

For a positive-sign curve of conductor \(N\), modularity and the functional equation give
\[
 L(E,1)=2\sum_{n\ge1}\frac{a_n}{n}\exp(-2\pi n/\sqrt N).
\]
The computation uses \(T=8(\lfloor\sqrt N\rfloor+1)\) exact Hecke coefficients. With \(q=\exp(-2\pi/\sqrt N)\) the absolute tail is at most \(4q^{T+1}/(1-q)\), by \(|a_n|\le d(n)\sqrt n\le 2n\). The Machin formula for \(\pi\), integer square root, exponential enclosures and the geometric recursion for powers of \(q\) are all rounded outwards on the \(10^{-80}\) grid. This includes the tail before displaying the twelve decimal places. The independent descent computation and these intervals provide two separate checks in all sixteen cases.

The exact inputs, original eight pairs and the local rank and central-value calculations are in [the certificate script](../scripts/certify_fixed_sixteen_cubic_packet.py), committed at [9e3641f5db61fabb30618dec472fd41b9a0809ca](https://github.com/Rogerhu12/math-research-public/commit/9e3641f5db61fabb30618dec472fd41b9a0809ca). Its SHA-256 is `f1a97aee2fe1741fb8f571336883ef7cd222892a5d8fab17f2f63568a8cb98ab`. The source and the integer interval routines were checked out at [edac03d643cddacb62bf3b4d696954425602e6b0](https://github.com/Rogerhu12/math-research-public/commit/edac03d643cddacb62bf3b4d696954425602e6b0). GitHub Actions ran PARI 2.15.4 with pari-elldata 0.20210301-1 on Ubuntu 24.04. The log records all sixteen signs, labels, descent intervals, torsion orders and analytic enclosures. [Successful certificate job](https://github.com/Rogerhu12/math-research-public/actions/runs/48054647100/job/147436891269).

The association of these ordered pairs to the complete local torus eigenspaces uses the separate proofs of the projections at 2, 3 and 5. The numerical certificate proves rank and central-value assertions for the sixteen named curves independently of those projections. It gives no new rank-two curve and no bound at a varying physical prime.

