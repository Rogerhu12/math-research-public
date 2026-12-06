# The actual weighted top from étale division points and the two fixed triples of zeta values

Date: 2026-12-07 (Asia/Taipei). This computes the mod-\(p\) top of the [native Cartier polynomial](2026-12-07-the-degree-p-isogeny-and-cartier-polynomial-of-the-original-generic-integral.md) on \(E:y^2=x^3+17\). The first divided operator and the unfixed holomorphic part of its third-kind differential disappear from the answer.

## 1. Data on the actual source

Use the prime conditions, invariant differential \(\omega=dx/(2y)\), \(D=d/\omega\), parameter \(t=-x/y\), \(a=a_p\bmod p\), \(b=\bar\pi\), \(\tau=dt/t\) and notation of the native calculation. In particular \(p>7,\ p\ne13,17,\ \pi,b\equiv1\bmod68\) and the reductions are at the distinguished ordinary place. Write \(N=17,\ \delta^2=-3,\ \lambda=2+\delta\). The two source sections are the actual products
\[
 F=U=\prod_{c\in C_U}\sigma(cz),\quad G=V=\prod_{c\in C_V}\sigma(cz),
 \qquad C_U=(\delta,\lambda,\bar\lambda),\quad C_V=(1,2,2\delta).
\]
Write \(v=F/\sigma^N,\ z_0=G/\sigma^N\). Their product is the rational coordinate of \(-84S\), with \(S\) the original section. Fix a generator \(T\) of the étale lift \(E[b]\), \(E_i=-iT\), \(1\le i\le p-1\), using these integer representatives throughout. For rational inputs \(v_i=v(E_i), z_i=z_0(E_i)\), a prime on \(v_i,z_i\) means applying \(D\) before evaluation. All nonzero \(b\)-division points avoid the zeros and poles of these two rational inputs by the displayed triples.

Use the functions \(w_i=w_{iT}\), differentials \(\eta_i\), and scalar lifts \(\theta_i\) of the [marked first-divided calculation](2026-12-07-the-first-divided-cartier-transfer-and-its-actual-etale-torsion-marks.md). Over the perfect residue field put
\[
 s=(\bar\theta_1)^{1/p},\quad s_i=i s,\quad
 h_i=\overline{(Dr_b(iT)/b)^N},\quad c_i=(a h_{-i}^{1/p})^{-1},
 \qquad r_b=\sigma(bz)/\sigma(z)^p .
\]
Subscripts on \(h\) are taken modulo \(p\). The reductions of all \(h_i\) are nonzero. For an elementary recipe for \(s\), set \(d_Q=D^2r_b(Q)/(2Dr_b(Q))\). The expansion of \(w_1\) at \(O\) is a unit scalar times \(t^{Np}(1+Nd_Tt+\cdots)\), so \(s=\overline{Nd_T}/a\), using \(\bar\theta_1^p=a\bar\theta_1\). In fact \(r_b=b\prod_{\{\pm Q\}\subset E[b]\setminus\{O\}}(x-x_Q)\), by its divisor and leading coefficient.

Let \(m(A,B)\) be the usual chord slope, with its tangent value when \(A=B\). Define, already in the special fiber,
\[
 \gamma_1=0,\qquad \gamma_i=\sum_{n=1}^{i-1}m(E_n,E_1),\qquad
 P_i^F=(v_i'+N\gamma_i v_i)/(is),\qquad P_i^G=(z_i'+N\gamma_i z_i)/(is).
\]
None of the chords is vertical. For \(i/l\notin\mu_6(\mathbf F_p)\) write \(q=i/l\bmod p\), \(u=q^3\). Use the ordinary \(p\)-adic logarithm of the indicated rational unit, normalized by \(\ell_p=\log_p/\log_p(1+p)\). The formula is
\[
\boxed{\quad
 504 I_{\rm gen}=-\sum_{i/l\notin\mu_6}c_i c_l
 \left[
 v_i z_l\,\ell_p\!\left(\frac{l^3+i^3}{l^3-i^3}\right)
 +\frac{6u}{a(1-u^2)}
 (P_i^F z_l-v_i P_l^G)
 \right]\pmod p .\quad}                                             \tag{1}
\]
The rational logarithm uses the actual integers \(i,l\). The second summand is required even at these generic ratios.

## 2. The common marked term and the first-order pole both cancel

For each \(i\) let \(m_i\) be the Miller function of divisor \(i(E_1)-(E_i)-(i-1)(O)\), normalized to leading coefficient one at \(O\). The usual chord-over-vertical recursion constructs it. Since a normalized chord has leading expansion \(t^{-3}(1+m(E_n,E_1)t+O(t^2))\), and the vertical denominator has zero first correction, \(m_i=t^{1-i}(1+\gamma_i t+O(t^2))\), with reduction as above. From the characteristic-zero divisor of \(w_i/w_1^i\) this ratio is a constant times \(m_i^{Np}\). Thus
\[
 \eta_i=i\eta_1+N\,d\log\bar m_i
          +a\left(\overline{(i\theta_1-\theta_i)/p}\right)^{1/p}\omega.
\]
Here Cartier fixes logarithmic differentials and sends \(\omega\) to \(a\omega\). Write \(e_i=[t^0](\eta_i/\omega)\); its polar part at \(O\) is \(N/t\). The invariant parameter satisfies \(\omega=(1+O(t^6))dt\). Since \(\theta_i=[i]\theta_1\) for the Teichmüller lift, \((i-[i])/(pi)\equiv\ell_p(i)\bmod p\). Therefore
\[
                  \frac{e_i}{s_i}=\frac{e_1}{s}
                         +\frac{N\gamma_i}{i s}+a\ell_p(i).          \tag{2}
\]

Here is the full top extraction, including the frame correction. Put \(f=r_b^N v\circ[b]\), \(g=r_b^N z_0\circ[b]\) and \(B(f)=(D^pf-a_p Df)/p\). Write \(\bar f=\sum f_i^p\bar w_i\) and similarly for \(g\), now including \(i=0\) with \(w_0=1\). The marked transfer gives for \(i\ne0\)
\[
 f_i=\frac{(x-x_{iT})^N}{a(h_i h_{-i})^{1/p}}\,v(P-iT),
 \qquad (\overline{B(f)})_i=-Df_i-(\eta_i/\omega)f_i.              \tag{3}
\]
For the second equality, set \(K_i^p=\bar w_i\bar w_{-i}=h_i h_{-i}(x-x_{iT})^{-Np}\). Apply the marked identity to \(w_{-i} B(f)\) and use \(C(w_{-i}\bar f\omega)=aK_i f_i\omega\). The two logarithmic terms combine by \(\eta_i+\eta_{-i}=d\log K_i\), since already in characteristic zero \(w_iw_{-i}\) is a scalar times \((x-x_{iT})^{-Np}\) and \(\theta_i+\theta_{-i}=0\). This proves (3). The analogous formulas hold for \(g\).

For \(j\equiv3\bmod6,\ 1\le j<p-1,\ k=p-1-j\), derivative exponents \(j-1,k-1\) are positive. The zero labels in (3) drop out. Put \(\mathcal K_{il}=C(\bar w_i\bar w_l\tau)\). Its expansion at \(O\) starts with \((h_i h_l)^{1/p}t^{2N}\tau\). Acting by \(D^j\) on a component multiplies it by \(\bar\theta_i^j\). Extract \([t^{-2N}]\) after Cartier and division by \(\tau\). For \(D^j f D^k g\) the result is \(\sum_{i,l}s_i^js_l^k c_i c_l v_i z_l\), because the first two coefficients of \(f_i\) after its pole \(t^{-2N}\) are \(v_i,v'_i\) divided by \(a(h_i h_{-i})^{1/p}\).

For the divided term \(R_j-Nt^{-p}W_j\) of the native calculation, the contribution before taking this coefficient is the sum of \(\mathcal K_{il}/\tau\) times
\[
 s_i^js_l^k
 \left[-\frac{g_l}{s_i}\{Df_i+(\eta_i/\omega+N/t)f_i\}
 +\frac{f_i}{s_l}\{Dg_l+(\eta_l/\omega+N/t)g_l\}\right].
\]
The anticipated order \(2N+1\) pole of either brace cancels **inside that brace**: its derivative contributes \(-2N\), its two correction terms \(N,N\). At order \(2N\) the first brace has numerator \(v_i'+e_i v_i\), and likewise for the second. Consequently no higher coefficient of \(\mathcal K_{il}\) enters. By (2), the selected divided coefficient is
\[
 \sum_{i,l}s_i^js_l^k c_i c_l
 \left[-P_i^F z_l+v_iP_l^G+a v_i z_l(\ell_p(l)-\ell_p(i))\right]. \tag{4}
\]
In particular the undetermined common finite part \(e_1\) cancels on each pair.

## 3. Fourier inversion on the actual ratios

For \(u=q^3,\ q\notin\mu_6\), write \(A_0(q)=L(-u)/(1+u)-L(u)/(1-u)\), \(A_1(q)=6u/(1-u^2)\), \(L(X)=\sum_{n=1}^{p-1}X^n/n\); extend both functions by zero at the six excluded ratios. Both are of type three under \(\mu_6\). Their ordinary finite multiplicative Fourier coefficients are \(6H_j+C_p,\ -3(1+2j)\), respectively, on the indicated indices, as shown in the native calculation. The term \(C_p\) can be restored before inversion since the full original sum of \(h_j(U)h_k(V)\) is zero modulo \(p\). This uses the zero unit mass of \(S\) and \(UV=-84 S\).

Now \(s_i^j s_l^k=a q^j\). Fourier inversion has group-order factor \(p-1=-1\bmod p\). Substituting (4) and the undivided coefficients in equation (3) of the native note yields (1), because
\[
 A_0(q)+A_1(q)(\ell_p(i)-\ell_p(l))
 =\ell_p((l^3+i^3)/(l^3-i^3))\pmod p
\]
on the generic ratios, by the two-digit finite-log identity there. This also explains why exceptional ratios disappear only after restoring the constant in the full sum.

## 4. The fixed CM functions in the geometric correction

For the complex equianharmonic period lattice let \(\eta(z)\) be the real-linear extension of its quasi-periods and let \(Z^*(z)=\zeta(z)-\eta(z)\). It is defined modulo the lattice, and \(\eta(cz)=\bar c\,\eta(z)\) for these CM integers. At a nonzero \(b\)-division point \(Q\), the finite term of \(D\log r_b=b\zeta(bz)-p\zeta(z)\) is exactly
\[
                           d_Q=-p Z^*(Q).
\]
Indeed \(bQ\) is a period and \(b\eta(bQ)=p\eta(Q)\). This expression puts each zeta value at these torsion points in the algebraic division field and specifies its \(p\)-adic interpretation. On the characteristic-zero lifts, the addition law \(Z^*(P+Q)=Z^*(P)+Z^*(Q)+m(P,Q)\) shows that the same sum of chords lifts \(\gamma_i\) to \(Z^*(E_i)-i Z^*(E_1)\). Also \(D\log v(P)=\sum_{c\in C_U}c Z^*(cP)-N Z^*(P)\) by \(\sum c\bar c=N\), with the analogous equality for \(G\). Thus
\[
 \frac{P_i^F}{v_i}-\frac{P_l^G}{z_l}
 =\frac1s\,\overline{\left\{\frac1i\sum_{c\in C_U}c Z^*(cE_i)
               -\frac1l\sum_{c\in C_V}c Z^*(cE_l)\right\}}.         \tag{5}
\]
The difference inside the bar is integral by the chord and rational-function expressions above. Individual zeta values can have a \(p\)-denominator and should not be reduced separately. Equations (1) and (5) identify both fixed triples at the geometrically specified varying points. A cross-prime nonzero value of the combined weighted sum remains open.

There is a single logarithm with no chosen integer representatives in its argument. Put \(\mathcal Z_F(Q)=\sum_{c\in C_U}cZ^*(cQ)\) and similarly \(\mathcal Z_G\). The exact equalities on the lifts give, with the characteristic-zero chord sum \(\widetilde\gamma_i\),
\[
 H_i^F=\frac{\mathcal Z_F(E_i)}{N Z^*(E_1)}
     =i+p\,\frac{D\log v(E_i)+N\widetilde\gamma_i}{N d_T},
 \qquad p Z^*(E_1)=d_T,\qquad \overline{N d_T}=a s .
\]
In particular \(H_i^F\equiv i\bmod p\), and the correction to \(\ell_p(i)\) in \(\ell_p(H_i^F)\) is \(P_i^F/(a v_i)\) modulo \(p\). The same identities hold for \(G\). These logarithms use the unramified extension with \(\log_p\) zero on its roots of unity. For generic \(q\), perturbing the argument \(H_i^F/H_l^G\) through one \(p\)-digit changes the logarithm of \((1+r^3)/(1-r^3)\) by \(6q^3/(1-q^6)\) times the perturbation of \(\log r/\log(1+p)\). Both denominators \(1\pm q^3\) are units. Applying this expansion to (1) yields
\[
 \boxed{\quad 504I_{\rm gen}
 =-\sum_{i/l\notin\mu_6}c_i c_l v_i z_l\,
 \overline{\ell_p\!\left(
 \frac{\mathcal Z_G(E_l)^3+\mathcal Z_F(E_i)^3}
      {\mathcal Z_G(E_l)^3-\mathcal Z_F(E_i)^3}\right)} .\quad}       \tag{6}
\]
The ratio is an algebraic unit at the indicated place. The generic condition intrinsically excludes \(E_i=\zeta E_l\) for \(\zeta\in\mu_6\), because the units act through all six scalars on the cyclic \(b\)-kernel. The coefficient \(c_i\) admits a generator-independent calculation as well. Frobenius acts on the special étale points by \([\pi]=[a_p]\) since \([b]\) vanishes there. The normalized division function and differential are defined over \(\mathbf F_p\) after reduction. Hence \(h_{-i}^{1/p}=\overline{(Dr_b([a_p]^{-1}E_i)/b)^N}\), using the inverse on the étale kernel. This makes the remaining \(p\)-level data visible: the points, the division polynomial and its derivative, the normalized logarithms and the congruence itself. Equation (6) does not assert an equality of unreduced logarithms with the full Mellin derivative.