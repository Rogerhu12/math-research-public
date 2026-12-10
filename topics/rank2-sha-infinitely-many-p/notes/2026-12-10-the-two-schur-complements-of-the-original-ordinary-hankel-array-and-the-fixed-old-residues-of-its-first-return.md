# The two Schur complements of the original ordinary Hankel array and the fixed old residues of its first return

Let \(q=\pi b\) be a sufficiently large split prime, \(\pi\) the connected place, \(b=\bar\pi\), and let \(N=q^s\). Write \(C=\sigma^{90}P\), \(P=P_{225}(x^3)\), on \(E:y^2=x^3+1\), with \(h_i=D^iC(0),\ D=d/dz\). Denote by \(\mu\) the full ordinary Igusa measure of \(C\), by \(\Omega\) its unit period and by \(\tau_m(z)=\det(D^{i+j}C(z))_{i,j<m}\) the true Toda section. With empty determinant one, set
\[
    \Delta_m=\det\left(\int\binom xi\binom xj\,d\mu\right)_{i,j<m}
             =\Omega^{m(m-1)}\tau_m(0)\big/\prod_{i<m}(i!)^2 .
\]
All residue statements below take place at the connected ordinary place. Write \(m_j=\mu(j+N\mathbf Z_q)\). The [actual cylinder and block formulas](2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md) give \(m_0=0\), and all \(m_j,\ 1\le j<N\), are units. The computations use the original numerator and no auxiliary reference measure.

## The incomplete block over all opposite-ray labels

Let \(t+1<q,\ 0\le r\le N\). Suppose \(\Delta_{tN}\) is a unit. At each \(j\in\mathbf Z/N\) push the restriction of \(\mu\) on that cylinder forward by \(v=(x-j)/N\). Write \(\Delta^{(j)}_t\) for its \(t\)-row binomial Gram determinant. Then
\[
 \frac{\Delta_{tN+r}}{\Delta_{tN}}\equiv
 \det\left(\sum_{j=0}^{N-1}\binom ji\binom jk\,w_{j,t}\right)_{0\le i,k<r},
 \qquad
     w_{j,t}=\frac{\Delta^{(j)}_{t+1}}{\Delta^{(j)}_t}.                 \tag{1}
\]
The quotient on the right is integral at all labels by the complete-block formula. To verify (1), order the tests by \(i=a+Nl\). Lucas gives \(\binom{x}{a+Nl}\equiv\binom ja\binom vl\) on the \(j\)-th cylinder. For each \(l<t\), all \(N\) tests occur and the Pascal matrix on \(j=0,\ldots,N-1\) is unit triangular. Separate them by cylinder. Orthogonal elimination of these first \(t\) rows on each cylinder against its next test \(\binom vt\) leaves the scalar \(w_{j,t}\). The last \(r\) tests retain precisely the coefficients \(\binom ji,\ i<r\). This proves (1) even when some residual weights vanish.

In the original torsion frame at \(Q_j\in E[b^s]\), the [opposite isogeny](2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) and the complete-block formula give explicitly
\[
       w_{j,t}=\kappa^s
          \frac{(\Omega/b^{2s})^{2t}}{(t!)^2}\,
                    (\tau_{t+1}/\tau_t)^{Q_j}(0),
                      \qquad \kappa=\eta_C(b)/b.                     \tag{2}
\]
Indeed the exponential transform on the conditional variable is \(\kappa^s e^{-jz/N}C^{Q_j}(\Omega z/b^{2s})\). A common exponential shifts a moment and leaves the two unit-diagonal triangular determinants equal to one. The ratio of consecutive determinants retains one copy of the rigidified theta line and the two displayed leading factors.

In particular \(t=7\) is available at every depth for a density-one subset of split primes by the cited complete-block theorem. The meromorphic section in (2) then has exactly 630 simple poles over characteristic zero. The [seventh divisor](2026-12-10-the-fixed-seventh-toda-divisor-has-630-simple-nontorsion-points-in-one-orbit-modulo-rotation.md) has 630 simple zeros away from the origin. At every such zero \(A\), the Toda identity gives
\[
                    \tau_6(A)\tau_8(A)=-(D\tau_7(A))^2\ne0 .
\]
In a fixed analytic theta frame the principal coefficient with respect to \(z-z_A\) is \(-D\tau_7(A)/\tau_6(A)\). Thus none of the poles is cancelled in the weights of the actual incomplete Gram matrix. The distinct poles and their orders persist away from finitely many primes.

## Complementary rows at the top of the first complete grid

Write \(M=N-1\). For \(0\le k<q-1,\ k\le M\), one has
\[
  \frac{\Delta_{M-k}}{\Delta_M}\equiv
   \left(\prod_{i=1}^k(i!)^{-2}\right)
     \det\left(\sum_{a=1}^{N-1}\frac{(a\bmod q)^{i+j+2}}{m_a}\right)_{0\le i,j<k}.
                                                                        \tag{3}
\]
Use \(\binom{x-1}{i}\) as the integral unit-triangular change of basis on each initial segment. The full evaluation matrix at \(a=1,\ldots,N-1\) is now the square unit-triangular Pascal matrix \(B_{a,i}=\binom{a-1}{i}\). The Gram matrix reduced modulo \(q\) is \(B^{\mathsf t}\operatorname{diag}(m_a)B\). The complement identity for its principal minors takes the final \(k\) rows and columns of its inverse. For \(i=N-2-h,\ 0\le h<k\), the corresponding row of \(B^{-1}\) has entries \((-1)^{i-a+1}\binom{i}{a-1}\). Reducing \((1+Z)^{N-2-h}\) through degree \(N-2\) identifies this with \((-1)^{h+1}\binom{a+h}{h+1}\). Signs and reversal of order cancel between the two axes. Since \(k<q-1\) these last polynomials form a triangular basis of the span of \(a,\ldots,a^k\), with leading coefficients \(1/(h+1)!\). This proves (3).

Set \(S_{6u,s}=\sum_{a=1}^{N-1}(a\bmod q)^{6u}/m_a\bmod q\). Exact invariance of \(\mu\) under multiplication by \(\mu_6\) makes every positive nonmultiple-of-six reciprocal moment zero. Consequently (3) at \(k=5\) equals \(S_{6,s}^5/\prod_{i=1}^5(i!)^2\). At \(k=6\) it equals \(S_{6,s}^5 S_{12,s}/\prod_{i=1}^6(i!)^2\). The first five rows pair on their reverse diagonal, whose sign is positive. Thus these two unscaled characteristic-zero determinants attain their factorial lower bound exactly under the indicated nonvanishing tests.

## The complete depth-one reciprocal moments from fixed old residues

For this part take \(s=1,\ q>97\). Let \(\psi_b\) be the CM division function normalized by \(\sigma(bw)/\sigma(w)^q\). Let \(c_\pi\) be the nonzero constant reduction of \(\psi_\pi\). For \(1\le u\le15\), the following fixed-support residue expression evaluates the complete moment in (3). Set
\[
   G_u=(D^2\psi_b)^{6u}(D\psi_b)^{90-6u},
   \qquad
   e_u=\frac{\Omega^{6u}(-45/b)^{6u}}
                    {\kappa\,c_\pi^{90}b^{90}} .
\]
All these scalars and functions are specialized at \(\pi\). With \(\mathcal C\) the Cartier operator relative to the perfect residue field, one has
\[
  S_{6u,1}=e_u\sum_{0\ne T\in E[b]}\frac{G_u(T)}{P(T)^q}
       =-e_u\left(\sum_{A\in\{O\}\cup\{P=0\}}
          \operatorname{Res}_A\frac{\mathcal C(G_u\,d\log\psi_b)}{P}\right)^q .    \tag{4}
\]
In particular the only local reads on the right outside \(O\) use at most the second jet of the Cartier differential at each of the fixed old zeros. Its quotient by \(P\) has at most a simple pole at \(O\). The numerator still depends on the actual \(b\); the residues in (4) include all fixed old zeros.

For the calculation use the [full ordinary Frobenius return](2026-12-10-the-complete-ordinary-frobenius-return-of-the-original-toda-section-on-the-whole-elliptic-curve.md). On the étale cover \(z=[b]w\) the spectral weight is \(\kappa H\), the spectral variable is \(X=D_z\log H\), and the Igusa moment variable on the fibre at \(O\) is \(\Omega X\). The last identity also follows by comparing all the moments at \(O\) of the two finite spectral measures: the roots after multiplying by the Igusa period are precisely \(\mathbf F_q\), since the height-one formal-group isomorphism gives \(\Omega^{q-1}a=1\) for \(D^q=aD\). Vandermonde uniqueness then identifies their individual weights. On the special fibre \([\pi]\) is Frobenius and
\[
        H(w)=\frac{c_\pi^{90}P(w)^q}
                         {\psi_b(w)^{90}(x([b]w)+1)^{45}} .
\]
At \(w=T+t\) with \(0\ne T\in E[b]\), in a local parameter with invariant differential normalized at the point and with zero quadratic change from the additive coordinate, \(\psi_b\) has first two coefficients \(D\psi_b(T)\), \(D^2\psi_b(T)/2\). The other denominator factor has leading term \((bt)^{-90}\) and zero next coefficient relative to it. Thus
\[
 H(T)=c_\pi^{90}b^{90}P(T)^q/(D\psi_b(T))^{90},\quad
       X(T)=-\frac{45}{b}\frac{D^2\psi_b(T)}{D\psi_b(T)} .
\]
These two terms give the first identity in (4). All nonzero \(b\)-division points are simple zeros of \(\psi_b\), disjoint from \(\{P=0\}\). The residue theorem applied to \(G_u\,d\log\psi_b/P^q\) transfers their sum to the indicated fixed points. The identities \(\mathcal C(g^q\alpha)=g\mathcal C(\alpha)\) and \(\operatorname{Res}\mathcal C(\alpha)=(\operatorname{Res}\alpha)^{1/q}\) give the second identity.

Away from \(O\) the six-factor divisor bounds the largest multiplicity of \(P\) by three. Indeed the only common nonzero points of the \(3\sqrt{-3}\) and \(2\sqrt{-3}\) kernels are in \(E[\sqrt{-3}]\); the norm-five-squared and two norm-seven factors are disjoint from them and each other away from \(O\). The differential inside Cartier is regular at these old zeros. At \(O\), \(\psi_b\) has leading order \(1-q\) in \(t=-x/y\); all subsequent terms differ by multiples of six by rotation. Also \(Dt=1+O(t^6)\). Thus \(D\psi_b\) has pole order at most \(q\), and \(D^2\psi_b\) at most \(q-5\), since its apparent leading derivative vanishes in characteristic \(q\). It follows that \(G_u\,d\log\psi_b\) has pole order at most \(90q-30u+1\). After Cartier the pole order is at most \(1+\lfloor(90q-30u)/q\rfloor\le90\). Dividing by \(P\), of pole order 84, leaves a differential with pole order at most six. It is rotation invariant: the weights of the two derivatives in \(G_u\) give a multiple of six, Cartier preserves invariance, and \(P\) is invariant. A rotation-invariant differential in the uniformizer \(t\) has exponents congruent to \(-1\bmod6\), so the only possible pole remaining at the origin is simple. The residue sum may cancel; (4) specifies the precise arithmetic quantity for the first two complementary tests without assuming their nonvanishing.