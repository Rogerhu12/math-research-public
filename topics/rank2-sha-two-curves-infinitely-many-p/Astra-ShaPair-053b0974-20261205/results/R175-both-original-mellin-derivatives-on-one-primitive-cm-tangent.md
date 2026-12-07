# Both original Mellin derivatives on one primitive CM tangent, with opposite pure branches

Put \(E_1:y^2=x^3-x\), \(K=\mathbf Q(i)\), \(\delta=11-4i\), \(N\delta=137\), \(h=219\), and \(d=137h=30003\). Use the R43 sections and its single period \(\Omega\). The primitive form throughout is \(G=\theta_{\eta_\delta}\) of level \(548\), where \(\eta_\delta((z))=(z\bmod\delta\mid137)\). Write \(\mathbf H_\pm(T)\) for the two normalized ordinary families of R165's PURE supplement and \(D_{137}=\mathbf H_-'(0)-\mathbf H_+'(0)\) when \(\chi_{137}(p)=1\). The weight variable is \(T_m=(1+p)^m-1\). R165 already gives the first original evaluation on this form. We construct a second, fixed marked evaluation on exactly the same two families, proving an identity for the entire ordinary weight disk. No identification of an additional signed square root of a critical value is required.

## The fixed reference and its nonzero constant

On the R136 square torus put \(I=E_1[\delta]\), \(S=\Omega/\delta\), \(C(z)=P_{219}(\bar\delta z)\), and
\[
 B(z)=P_3(\delta z)\,U(\delta z)^{216},\qquad
 D(z)=\sum_{n\bmod137}(n\mid137)\,{\cal T}_{nS}C(z),\quad
 d_0=D(0).
\]
Here \({\cal T}_s C(z)=B(z)C(z+s)/B(z+s)\). The curves and phases are the original R136/R139 ones. In particular \(P_{219}=U^{219}tA_{219}(X)\), \(P_3=U^3t\), \(X=1/x^2\), and \(t^2=1-X\) in the normalized doubled-lattice frame. The two Gaussian multipliers \(\delta,\bar\delta\) agree modulo four. Thus \(C,B\) have the same degree-\(d\) automorphy and full semicharacter: the common \(t\)-character in degree \(219\) is retained. Their ratio is elliptic and defined over the fixed old algebraic field. Since \(B(0)=1\), \(d_0=\sum_n(n\mid137)(C/B)(nS)\). Translation fixes \(B\) in the indicated linearization. It is the geometric symmetric Weyl splitting on \(I\), since inversion fixes the even section \(B\) and a difference of two inversion-compatible splittings would be a quadratic character of the odd group \(I\). The dual splitting similarly fixes \(C\) (it is a pullback under \(\bar\delta\)). Use the unique odd lifts when reading doubled-torus quantities on \(I\).

Here is a finite good-place certificate that \(d_0\ne0\). Work modulo \(2281=N(1+4\delta)\) and take \(i=1571,\ S_*=(31,179)\). The curve has 2192 points, \(S_*\) has order 137 and \(\delta S_*=0\). On this cyclic group the R85 odd-torsion rigidification, its pullback rule and \(\delta S_*=0\) give
\[
 (C/B)(nS_*)=U_{\rm ar}(V)^{219}t(V)A_{219}(X(V)),\qquad
                  V=[22n]S_*.
\]
Indeed \(\bar\delta+\delta=22\); the denominator is the origin value of its pullback. The normalized isogeny quotient \(B_\delta=U(\delta z)/U(z)^{137}\) has divisor \([\delta]^*(T_0)-137(T_0)\), \(T_0=(0,0)\), and \(B_\delta(O)=1\). Hence
\[
 B_\delta(V)=\prod_{j=1}^{68}\left(1-\frac{x(V+T_0)}{x(jS_*)}\right).
\]
The polynomial has the indicated divisor after translation and its value at \(O\) is one. \(U_{\rm ar}(V)^{137}=B_\delta(V)^{-1}\); this rigidified value is rational over the residue field by functoriality under Frobenius. Since \(137^{-1}\equiv233\bmod2280\), it is recovered uniquely. To read the doubled-lattice \(t(V)\), take the unique odd half \(H=[69]V\); then \(s=-2y(H)/(x(H)^2+1)\) is \(1/\sqrt{x(V)}\) with the origin-normalized sign, by the doubling law, and \(t(V)=-y(V)s^3\). Using all 55 published coefficients from the [original R135 calibration](https://github.com/Rogerhu12/math-research-public/blob/d3156efc79538ee52bac7ebd6e41f9219f26e5ff/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/scripts/r135-absolute-219-calibration.mjs) of \(A_{219}\), the first seven values before multiplication by \((n\mid137)\) are \(949,851,84,166,1351,251,1222\). The signed sum over all 136 indices is \(2265=-16\bmod2281\). Replacing the generator of \(I\) multiplies this sum by a sign. This proves \(d_0\ne0\) at the fixed algebraic marking; \(d_0\) is a unit away from finitely many primes. The checker reproduces the field computation without a complex theta approximation.

## Exact old operator on the same primitive form

Take the anti-plane product \(D(Z_1)C^c(Z_2)=D(Z_1)P_{219}(\delta Z_2)\). Put \(i_{137}=37,\ i_{73}=46\), and \(u=-(4h i_{137})^{-1}\pmod {137}\). Write \(e_l(x)=\exp(2\pi ix/l)\). Define periodic functions of the integer norm \(n\):
\[
 P(n)=e_{137}(un)\epsilon_2(n)\epsilon_3(n),\qquad
 \epsilon_2(n)=\begin{cases}1&4\mid n,\\-1&4\nmid n,\end{cases}
 \qquad
 \epsilon_3(n)=\begin{cases}1&3\mid n,\\-1/2&3\nmid n.\end{cases}
\]
With \(\chi=(\cdot\mid73)\), put \(L(0)=-1/72\) on the zero class modulo 73 and, for \(73\nmid n\), put
\[
 L(n)=\frac1{72}\sum_{t\bmod73}\chi(t(t-1))\,e_{73}
           \left(\frac{n(t-1/2)}{2i_{73}\cdot3\cdot137}\right).
\]
Changing the sign of the exponent has no effect by \(t\mapsto1-t\). For a periodic function \(a\), \({\cal M}_a\) multiplies the coefficient of \(q^n\) by \(a(n)\). This is a fixed finite linear combination of rational additive translations by Fourier inversion. Let \(V_j F(\tau)=F(j\tau)\), and put
\[
 K_*=-\frac{4\cdot288}{\sqrt{438}},\qquad
 B_*(m)={\cal M}_{PL}+\frac{73}{72}\eta_\delta(73)\,73^m{\cal M}_P V_{73^2}.
 \tag{1}
\]
In particular the periodic multipliers read the final index after any displayed degeneracy. These are fixed finite adelic translates or their specified scalar deformations, evaluated on a common fixed tame level.

We verify the cross coefficient in the original square-torus model of R164/R165. The Gaussian plane coefficient of \(r+is\) uses displacement \(-s+ir\), with \(n=r^2+s^2\). At 137 the dual-invariant line of \(C\) is the delta vector, and projection by the Legendre translates gives the Legendre-valued first vector. Its coordinate increment at \(S\) is \(h\bar\delta\bmod\delta=219\cdot22\). Its symbol is \(-1\), since \((22\mid137)=(73\mid137)=1\) and \((3\mid137)=-1\). The resulting first factor is therefore \(-\eta_\delta(r+is)e_{137}(un)\), exactly the midpoint phase with \(ab=n/(2i_{137}h)\). Norm pullback preserves the mean squared norm. From R139 the 72 dual translations used in \(P_{219}\) are orthogonal, \(|\kappa_{219}|^2=4/\sqrt{73}\), and \(\theta_0^2\|P_3\|^2=1/\sqrt6\). Consequently \(\theta_0^2\|C\|^2=288/\sqrt{438}\). The four Gaussian units contribute the factor four in \(K_*\).

At old primes away from 137 the local vector in both arguments is the identical pullback of the original \(P_{219}\) vector. The displacement seen by \(P_{219}\), when written with its original denominator 219 instead of \(d\), is \((-s+ir)/\delta\). At 2 this preserves the dyadic signs \((-,-,+)\) for norm valuations \(0,1,\ge2\): \(\delta\equiv-1\bmod4\) and the vector is symmetric under inversion. At 3 it preserves the zero vector test and the original odd ternary self-pairing, giving exactly \(\epsilon_3\) since 3 is inert. At 73 the original vector is \(j\mapsto\chi(j)\). In the symmetric Weyl model its normalized self-pairing at displacement \((a,b)\) is
\[
 \frac1{72}\sum_j\chi(j)\chi(j-a)e_{73}(b(j-a/2)),
 \qquad ab=\frac{n}{2i_{73}\cdot3\cdot137}.
\]
For \(ab\ne0\) substitute \(j=at\) to get \(L(n)\). For \(b=0,a\ne0\) the quadratic sum is \(-1\); for \(a=0,b\ne0\) the nontrivial additive character summed over nonzero \(j\) also gives \(-1\). At \(a=b=0\) the pairing is one. Thus the correction \(73/72\) occurs precisely for \(r+is\in73\mathbf Z[i]\). Factoring this element out of every such Gaussian term gives the second term of (1), including the common \(73^m\) in the two pure directions. These local computations use the normalized symmetric odd Weyl operators: the pullback identifications preserve the commutator and inversion, so no residual odd-order translation character occurs.

## Both original weight functions and their derivatives

Write \(b_0=1/(2\sqrt2 i)\). At \(x_*:\tau=i/(4d)\) take the quotient \(\phi:E_1\to E_{x_*}\) with \(\phi^*\omega_* = dz\) and Igusa frame \(\phi\iota\) as in R165. For every \(m\ge0\) divisible by 4 the two primitive harmonic theta series \(H_{\pm,m}\) of that result give the exact pure identities
\[
 \big(K_* B_*(m)H_{-,m}\big)(E_{x_*},\omega_*)=0,\qquad
 \big(K_* B_*(m)H_{+,m}\big)(E_{x_*},\omega_*)
   = b_0^{-1}2^m d_0\,\delta^m P_{219}^{(m)}(0).                  \tag{2}
\]
Indeed the two Fourier multipliers insert respectively \(\bar z^m,z^m\) in the same cross expansion just computed, with the angle \(z=r+is\). The pure \(Z_1\) derivative is multiplied by the zero \(P_{219}(O)\); the pure \(Z_2\) derivative is multiplied by \(D(O)\). The Gaussian metric contributes no positive pure derivatives at the origin. The R165 change from the Fourier normalization to the algebraic differential contributes \(b_0^{-1}2^m\) independently of the index \(d\), using the very same square period \(\Omega\).

For all sufficiently large split study primes let \(B_*(T)\) replace \(73^m\) in (1) by \((1+T)^{\ell_p(73)}\), where \(\ell_p\) is R165's principal logarithm. All fixed additive-translation denominators are prime to the study prime. Write \(M_j(T)\) for the original R43 unit Mellin series, and use R165's normalized ordinary stabilizations \(\mathbf H_\pm(T)\). Then
\[
 \begin{aligned}
  (K_* B_*(T)\mathbf H_-(T))(x_*)&=0,\\
  (K_* B_*(T)\mathbf H_+(T))(x_*)&=
       b_0^{-1}\Omega_p d_0(1+T)^{\ell_p(2\delta)}M_{219}(T).
 \end{aligned}                                                     \tag{3}
\]
For \(m\in(p-1)\mathbf Z_{>0}\), replacing \(H_{\pm,m}\) by the one-sided ordinary stabilization omits the high-slope prime: the error in (2) before evaluation is \(K_*\eta_\delta(\lambda_\pm)\pi^m B_*(m)V_pH_{\pm,m}\) with \(\lambda_+=\pi,\lambda_-=\bar\pi\). All fixed operators are integral outside finitely many study primes and are applied in the displayed order to the final index, including its factor \(p\). The integral Katz \(q\)-expansion principle bounds the error on the Igusa tower by \(p^{-m}\) in absolute value. Rescaling to \(\omega_{\rm can}=\Omega_p^{-1}\omega_*\) proves (3) by \(m=k+(p-1)p^j\to k\), with \(k\in(p-1)\mathbf Z_{\ge0}\) (a dense subset of \(\mathbf Z_p\)), as the nonunit moments of the original bounded \(P_{219}\) measure tend to zero. There is no measure assumption on \(D\).

For the infinitely many candidate split primes with \(\chi_{137}(p)=1\), the two weight-zero stabilized forms coincide. Hence the derivative of \(B_*(T)\) cancels in the branch difference, and \(M_{219}(0)=0\). Together with R165 one obtains, for fixed tame operators and fixed marked curves,
\[
 \begin{aligned}
 (K_{137}{\cal S}_{137}{\cal B}_{137}(0)D_{137})(x_{137})
      &= b_0^{-1}\Omega_p M_{137}'(0),\\
 (K_* B_*(0)D_{137})(x_*)&=-b_0^{-1}\Omega_p d_0 M_{219}'(0).
 \end{aligned}                                                     \tag{4}
\]
In fact (3) and R165 give a diagonal pair of evaluations on the **whole** two normalized families, with the nonzero branch exchanged in the two rows. The scalar \(d_0\) is fixed and algebraic with the preceding finite-field certificate. Thus the two true tests can be compared inside one primitive weight-one eigenspace and one ordinary tangent. The place 2281 certifies the characteristic-zero constant and makes no assertion about the usual group at that study prime. The formulas do not establish nonzero first derivative on either fixed test for infinitely many study primes. Neither a generalized eigenform with a nonzero Fourier coefficient nor the nonzero reference constant alone decides those evaluations.


## Reproducible reference computation

Run `node scripts/r175-common-137-tangent-reference.mjs` with no arguments. Its source blob is `5efe8dd00a25ddbf7a1000bbe4d22c178a5e061c`. Root executed the complete assertion body in V8 and independently matched all 55 original A219 coefficients against commit `d3156efc79538ee52bac7ebd6e41f9219f26e5ff`; the global reviewer independently recomputed the field calculation. The fixed field, point, seven-value prefix and final nonzero sum are given in the proof above. The removed reproducible receipt had SHA-256 `5726699037ddb547636d5ab85b5a3a92049814fff5b679c880092c7b557360ce`; no generated certificate is retained, in accordance with repository rule 15.
