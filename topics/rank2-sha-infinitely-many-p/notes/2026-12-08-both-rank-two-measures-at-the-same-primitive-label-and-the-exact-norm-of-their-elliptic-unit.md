# Both rank-two measures at the same primitive label and the exact norm of their elliptic unit

Use the equal-leading normalizations from [the six sigma factors and the common physical axes](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md), and put
\[
 s_A(z)=-\tfrac{27}{64}s_{225}(2z),\qquad
 s_B(z)=h_{-200}(\delta z),\qquad d=360.
\]
They are two genuine degree-\(d\) sections with the same trivial semicharacter on \(E:y^2=x^3+1\), and \(s_A=\mathcal U s_B\). In this normalization \(\mathcal U(O)=1\). The fixed elliptic function \(\mathcal U=\rho/\rho_0\) uses
\[
 \rho=\frac{\prod_{\alpha\in I}\sigma(\alpha z)}
                {\prod_{\beta\in J}\sigma(\beta z)},\qquad
 I=(4\delta,10,2\lambda,2\bar\lambda),\quad
 J=(\delta,5\delta,3\lambda,3\bar\lambda),\quad
 \rho_0=(2/\delta)^5=-32\delta/27,
\]
where \(\lambda=2+\delta\). We use these concrete balanced divisors rather than an arbitrary trivialization of the theta line. Both rank-two values at zero vanish. The theorems below compare their physical mass, first logarithmic derivatives and entire additive cell series. Their actual label dependence is essential.

## One common theta transform

Let \(p=\pi V\) split, \(V=\bar\pi\), with \(p\) sufficiently large and the generators selected by \(\pi,V\equiv1\bmod 2d\mathcal O_K\). We may further split the fixed old fields as in [the ordinary two-measure construction](2026-12-08-the-two-ordinary-theta-measures-and-the-bounded-height-cells-in-the-opposite-cm-ray.md), imposing a positive-density ray. Normalize the connected coordinate at \(\pi\) by \(z(T)=\Omega_*\log(1+T)\), with one common \(\Omega_*\). Let \(\mu_i\) be the two bounded measures represented by \(s_i\) in this frame. The ordinary construction applies on the entire even-degree theta space with a fixed integral algebraic numerator, after discarding its finitely many bad primes and clearing fixed scales. In detail, for the rigidifying point \(Z=(-1,0)\) of [the complete Fourier duality](2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md), take \(S_Z\) as there, \(S_Z(0)=1\), and define
\[
     P_i(W)=\left(s_i/S_Z^d\right)(W-Z).
\]
The right hand side is an elliptic function in \(W\), with its only possible pole at \(W=O\); the two flat multipliers cancel since \(dZ=O\). These are algebraic numerators. For example \(S_Z(z)^2=(x(z)-x(Z))\sigma(z)^2\), and \(s_i/\sigma^d\) is rational by the explicit division polynomials of the two sections. Algebraic translation by \(Z\) preserves algebraicity. These \(P_i\) give exactly \(s_i(z)=S_Z(z)^dP_i(Z+z)\); no invariance under translation by \(Z\) is assumed.

For \(a=\pi^k,\ \bar a=V^k,\ N=p^k\), let \(P_k\) be the primitive connected point with cyclotomic label \(\zeta_N\). On \(E[\bar a]\times E[a]\) use
\[
 e_{dN}(t,v)=\exp(dN(\bar t v-t\bar v)/A_\Lambda).
\]
As in the duality formula, define \(t_c\in E[\bar a]\) by \(e_{dN}(t_c,v)=\zeta_N^{-cj}\) whenever \([\bar a]v=[j]P_k\), and set \(Q_{k,c}=[a]t_c\). The pairing is perfect; in particular a unit label gives exact \(V^k\)-division order. For compatible \(P_k,\zeta_N\) these labels have the actual parent relation \([V]Q_{k+1,c'}=[\pi]Q_{k,c}\) for \(c'\equiv c\bmod p^k\). One way of tracking both factors of \(\pi\) is to take \(q_k\) Weil-dual to \(P_k\) in the underlying \(e_N^d\) pairing, with sign fixed above. Then \(Q_{k,1}=[\pi^{2k}]q_k\) by adjunction on the two complementary axes, and \([p]q_{k+1}=q_k\); these two identities give the displayed parent relation. The label of a point is the same for \(s_A\) and \(s_B\).

The Schur operator in the Fourier duality proof commutes with the entire level-\(d\) Heisenberg group, because \(\pi,V\equiv1\bmod2d\). It is consequently scalar on all of \(H^0(E,L^d)\), including these two sections. Its scalar is exactly \(a=\pi^k\) in the original orientation: the norm computation and the section \(S_Z^d\) bound its phase up to \(\mu_6\); the calibration by \((-y\sigma^3)^{d/3}\) removes that phase modulo 3. Here \(6\mid d\) as required, this calibrating section has value one at \(O\), and its zeros are still the three nonzero two-division points, so the integrality and orbit proof at 3 is unchanged. The same coprime-power argument at both completions gives the rigidified value of \(S_Z^d\) on the corresponding division axes. In particular the cell mass \(b^i_{k,c}=\mu_i(c+N\mathbf Z_p)\) satisfies
\[
 V^k b^i_{k,c}= S_{Z,\bar{\mathfrak p}}(Q_{k,c})^d P_i(Z+Q_{k,c}).
\]
When \(c\) is primitive both masses are nonzero, by their explicit old divisors. Their ratio is **exactly \(\mathcal U(Q_{k,c})\)**: evaluating the ratio of the two \(P_i\) at \(Z+Q\) evaluates the ratio of the original sections at \(Q\). The complete-germ equality in the same orientation is
\[
 \frac{\int_{c+N\mathbf Z_p}(1+T)^x\,d\mu_A(x)}
      {\int_{c+N\mathbf Z_p}(1+T)^x\,d\mu_B(x)}
       =\mathcal U\big(Q_{k,c}+ (a/\bar a)z(T)\big)                   \tag{1}
\]
in the characteristic-zero local Taylor ring at \(T=0\); addition on the right means translation on \(E\) using its invariant logarithm coordinate. Both reduced exponentials cancel. Formula (1) follows from the full-germ identity, including the common factor \(\bar a^{-1}\), not from interpolation of finitely many derivatives. The opposite torsion point is not substituted into a connected power series outside its domain. In particular the two measures on the same unit cells give the exact finite conditional identity
\[
 \sum_{c'\equiv c\bmod p^k} b^B_{k+1,c'}\mathcal U(Q_{k+1,c'})
                  =b^B_{k,c}\mathcal U(Q_{k,c}).                     \tag{2}
\]

For comparison with the characteristic-zero logarithmic test, use \(A_i(P)=d^{-1}D\log s_i(P)-\bar P/A_\Lambda\) in the reduced coordinate and \(B^i_{k,P}=-p^k A_i(P)\) on the true primitive division labels. Here \(D\log\) of a section is formed in its additive coordinate; the expression with the antiholomorphic correction is invariant on the torsion lift. Then
\[
       B^A_{k,P}-B^B_{k,P}=-(p^k/d)D\log\mathcal U(P).              \tag{3}
\]
At the physical \(\pi\)-place \(\mathcal U\) and its inverse are integral units at every primitive \(V\)-power point, because reduction there preserves the entire \(V\)-power order and the horizontal divisors have fixed old order. The rational \(D\log\mathcal U\) is integral there as well. The two \(B\)'s are physical units by the same conditional-mean argument as for the old sections: each nonzero primitive mass is a physical unit on this ray, since the fixed section divisor avoids the primitive point after good reduction and its common integral rigidification is a unit there. The normalized first moment on \(c+p^k\mathbf Z_p\) is therefore \(c\bmod p^k\), and in the invariant differential frame it equals one common unit times \(B^i_{k,Q}\). It follows from (3) that \(\log_p B^A_{k,P}-\log_p B^B_{k,P}\in p^k\mathcal O_\pi\). For the trivial-tame logarithmic moments \(\mathcal M_i=\int_{\mathbf Z_p^\times}\log_p x\,d\mu_i(x)\), both aggregate unit masses are zero by the common nonunit Euler identity and \(s_i(0)=0\). Approximating \(\log_p x\) on each unit cell by the logarithm of its conditional mean consequently gives
\[
  \mathcal M_B\equiv\sum_{c\in(\mathbf Z/p^k)^\times}
       b^B_{k,c}\log_p B^B_{k,Q_{k,c}}\pmod {p^k},
 \quad
  \mathcal M_A\equiv\sum_{c\in(\mathbf Z/p^k)^\times}
       b^B_{k,c}\mathcal U(Q_{k,c})\log_p B^B_{k,Q_{k,c}}\pmod {p^k}. \tag{4}
\]
A common logarithmic kernel is thus tested against two explicit, distinct multipliers. The fixed common scalar converting a conditional mean to \(B^i_{k,Q}\) drops out of both sums by the stated zero masses.

## The multiplicative norm with the same true children

For the **unnormalized** unit \(\rho\) the product formula is
\[
        \prod_{V^k T=P}\rho(T)=\rho(P).                              \tag{5}
\]
Take the split subray on which \(V\) fixes every point in the old support, a further fixed compatible ray condition. Pushforward then preserves \(\operatorname{div}\rho\). Thus the two sides of (5) differ by a constant. To find it, evaluate at \(P=O\). For \(N=p^k\) take a generator \(v\) of \(E[V^k]\) with \(Nv\in\Lambda\), and representatives \(jv,\ -(N-1)/2\le j\le(N-1)/2\). For every one of the eight old multipliers \(\eta\) there is an integer \(m\) prime to \(p\) and a period \(\tau\) with \(\eta v=mv+\tau\). Use \(\widehat\sigma(z)=e^{-|z|^2/(2A_\Lambda)}\sigma(z)\); the corresponding multiplier for a period \(\tau\) is its sigma sign times \(\exp((\bar\tau z-\tau\bar z)/(2A_\Lambda))\). The balanced norm sums make the total real metric factor in \(\rho\) exactly one. On taking the product of \(\widehat\sigma(j\eta v)\) over \(j\ne0\), the factors from the periods \(j\tau\) have signs paired at \(j,-j\). The symplectic phase has exponent proportional to \(m\sum j^2\), and
\[
   \sum_{j=-(N-1)/2}^{(N-1)/2}j^2=\frac{N(N^2-1)}{12}\in 2N\mathbf Z
\]
for odd \(N\) prime to 3. Since \(Nv\in\Lambda\), the total phase is one. Reducing \(j m v\) back to centered representatives modulo \(Nv\) introduces only paired period signs and has zero symplectic phase, because these shifts are parallel. Hence every multiplier gives the very same product over the nonzero kernel. Four numerator and four denominator copies cancel. The full product at zero includes \(\rho(O)=\rho_0\), which proves (5). Applying (5) to the true \(p\) children of a primitive parent gives
\[
      \prod_{c'\equiv c\bmod p^k}\mathcal U(Q_{k+1,c'})
                 = \rho_0^{\,1-p}\mathcal U([\pi]Q_{k,c}).            \tag{6}
\]
Thus the additive identity (2), involving the actual theta masses, and the unweighted multiplicative norm (6) have different scalar and label actions. In particular \(\log_p\rho_0=5\log_p(2/\delta)\ne0\), as \(\rho_0\) is a \(p\)-unit which is not a root of unity, but a constant logarithm has zero pairing with either of the original mass rows.

## Separation of the labels and the degree bound on multipliers

The exact ratio has expansion
\[
                   \mathcal U(z)=1+7150 z^6+O(z^{12}).               \tag{7}
\]
Indeed \(\log(\sigma(z)/z)\) has sixth coefficient \(-G_6/6=1/210\), since \(g_3=140G_6=-4\) for this Néron frame. For \(x=2^6=64,\ y=\delta^6=-27,\ c=5^6,\ l=\lambda^6+\bar\lambda^6=-286\), the difference of the four sixth-power sums is \(y(x^2-1)+(x-y)c+(x-y^2)l=1501500\). The normalized quotient has constant one, giving (7). Over the opposite connected place a primitive \(Q\) of exact \(V^k\)-order has integral formal parameter of valuation \(1/((p-1)p^{k-1})\). One uses this integral parameter, not the formal logarithm evaluated at torsion: substituting a parameter with linear coefficient one preserves the exact first unit in (7) and the later coefficients of the rational function are integral near \(O\). Thus for \(p\nmid7150\) outside the fixed bad set,
\[
      v_V(\mathcal U(Q)-1)=6/((p-1)p^{k-1}).
\]
The degree of \(K(E[V^k])/K\) is \((p-1)p^{k-1}\) and the corresponding local extension is totally ramified by the CM character on the ordinary connected line. Rotations by \(\mu_6\) fix \(\mathcal U\). The displayed valuation shows that \(\mathcal U(Q)-1\) is a uniformizer of the \(\mu_6\)-fixed local field, and that \(\mathcal U(Q)\) alone generates the global fixed field as well. Consequently (1) separates the primitive labels exactly up to their \(\mu_6\)-orbit. This separation does not give all polynomial multipliers within the space of ordinary physical tests.

For instance, at a point of exact annihilator \(3\lambda\), the denominator section \(s_B\) has precisely one simple zero and the numerator \(s_A\) is nonzero. At a point of exact annihilator \(10\) the roles are reversed, again with a simple zero. This follows immediately from the two complete degree-360 kernel divisors. Therefore \(s_B\mathcal U^j\) is a global holomorphic section of this same line for integer \(j\) exactly when \(0\le j\le1\). More generally in degree \(360h\) the indicated family \(s_B^h\mathcal U^j\) is holomorphic precisely for \(0\le j\le h\), \(h\ge1\). Interpolating arbitrary functions of the separating label by taking large powers of \(\mathcal U\) therefore changes the physical input. Equations (1)–(7) establish the two weighted tests on precisely the same labels at every level; they do not show that either limiting moment in (4) is nonzero at infinitely many primes.


## Passage from these two logarithmic moments to the usual groups

The test has the ordinary interpretation for each of the two original curves. Let \(M_i(X)\) be the Mellin series on the trivial tame component, with \(\langle x\rangle=(1+p)^{\ell(x)}\) and kernel \((1+X)^{\ell(x)}\). Then \(M_i(0)=0\) and \(\mathcal M_i=\log_p(1+p)M_i'(0)\). Put \(n_r=(p-1)p^r\). Use [the primitive ordinary interpolation and the Selmer bound](2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), together with [the two actual binary axes, (6)–(7)](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) for \(E_{225}\), and [the scalar-five construction for \(E_{-200}\)](2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md) with its own rank-zero reference. Here is the order argument explicitly. On this split ray \(12\mid n_r\), so the complete tame vectors are precisely those giving the real Hermite coefficients. The corresponding central-value ratio, after division by its rank-zero comparison, has valuation twice that of the ratio of the derivatives of the two sections of order \(n_r\). The fixed constants and the fixed nonzero CM scalings raised to \(n_r\) are units after the finite exclusions. The exponents \(\delta^{n_r}\), \(2^{n_r}\) from the common polarization are units as well. In the formal-group measure the same ordinary period to power \(n_r\) multiplies both derivatives. Removing the mass of \(p\mathbf Z_p\) multiplies them by the common factor \(1-V^{-1}(\pi/V)^{n_r}\), a unit for \(n_r>0\). Thus the valuation of the Hermite ratio is exactly that of the two bounded unit-restricted Mellin specializations at \(X_r=(1+p)^{n_r}-1\). For the rank-zero reference its base specialization is nonzero: its degree-\(d\) section has nonzero value at zero and the base Euler factor is \(1-V^{-1}\ne0\). Consequently the reference Mellin valuations are constant for large \(r\). The primitive ordinary Katz interpolation for the same reference likewise has nonzero base specialization. Both ordinary parameters have valuation \(r+1\) along this sequence, as in the ordinary Selmer bound. Comparing the eventual slopes of the valuations therefore gives the ordinary Katz augmentation order of the curve as twice \(\operatorname{ord}_X M_i\) whenever the latter is finite. In particular \(\mathcal M_i\ne0\) implies ordinary Selmer corank at most two, hence finiteness of the corresponding whole usual \(\Sha(E_i/\mathbf Q)[p^\infty]\) by the two independent rational points and cofiniteness. The reference need only be nonzero in this slope argument. It supplies no nonvanishing of either of the two sums in (4).
