# A regular raising operator on the degree-17 source and its five torsion measures

Date: 2026-12-07 (Asia/Taipei). Fix \(E:y^2=x^3+B,\ B=17,\ K=\mathbf Q(\delta),\ \delta^2=-3\), and the invariant parameter \(dz=dx/(2y)\). Write \(X=x^3,\ D=d/dz,\ \zeta=D\log\sigma\). The original [degree-17 factors](2026-12-07-the-degree-seventeen-core-cubic-spectrum-and-original-type-zero-descent.md) are
\[
 U=\sigma^{17}xy(X-8B),\qquad
 V=\sigma^{17}xy(X^2-4BX/7+16B^2/7),\qquad UV=S.
\]
This note computes the connection term in differentiating every vector of their three-dimensional space. Its negative first moment is an explicit nonzero logarithm for every good split \(p>3\). The derivative of an original vector involves the connection multiplied by that vector; the resulting mixed moment remains to be evaluated.

## 1. A regular algebraic part of the derivative

Put \(F_A=\sigma^{17}xy A(X)\) for \(\deg A\le2\), and \(F_*=\sigma^{17}x^7y\). The latter has value \(-1\) at \(O\). Since \(F_A/F_*=A(X)/X^2\) and \(DX=6x^2y\),
\[
 \mathcal R_* F_A:=F_*D(F_A/F_*)=6\sigma^{17}(X+B)(XA'-2A).
\]
The apparent poles cancel. The polynomial on the right has degree at most two; its section vanishes at \(O\) to order at least five. This is a rank-two operator with kernel spanned by \(F_*\). On the original factors it gives
\[
 \mathcal R_*U=-6\sigma^{17}(X+B)(X-16B),\qquad
 \mathcal R_*V=(24B/7)\sigma^{17}(X+B)(X-8B).
\]
In particular \(DF=\mathcal R_*F+F\Lambda\), with
\[
 \Lambda=D\log F_*=17\zeta+14y/x+3x^2/y
       =7\delta\zeta(\delta z)+2\zeta(2z)-8\zeta(z).
\]
For the last equality, the division functions for \(\delta\) and 2 are nonzero constant multiples of \(x\) and \(y\), respectively. Equivalently \(F_*\) is a nonzero constant times \(\sigma(\delta z)^7\sigma(2z)/\sigma(z)^8\). Its finite zeros are the two nonzero points of \(E[\delta]\), each of order seven, and the three nonzero points of \(E[2]\), each simple. At \(O\) we have \(\Lambda=O(z^5)\). The term \(F\Lambda\) is part of the actual derivative even where the initial expansion of \(F\) has nonzero constant. For example \(DF_*=17\{\sigma^{17}(x^9+14Bx^6/17)+\zeta F_*\}\), and the two indicated terms have respective residues \(+1,-1\) at \(O\).

## 2. Negative first moments of the actual connection

Let \(P\ne O\) be prime-to-\(p\) torsion and let \(F_{P,1}\) be the first coefficient after the pole of the reduced Kronecker theta function translated by \(P\), with the normalization of Bannai–Kobayashi–Tsuji. The origin function \(F_{O,1}=\zeta\) because the equianharmonic lattice has vanishing Eisenstein constant of weight two. The distribution relation gives
\[
 D_a(z):=a\zeta(az)-\zeta(z)
       =\sum_{P\in E[a]\setminus\{O\}}F_{P,1}(z),
 \qquad \Lambda=7D_\delta+D_2.
\]
Here \(a\) is prime to \(p\). For the two stated \(a\)'s, these are five ordinary bounded measures. For every regular source \(H\) used below, write \(\nu_H\) for its Amice measure with transform \(H(\Omega\log(1+u))\) as a series at zero. The multiplicative formal parameter \(u\) extends it throughout the origin residue disc. For \(p>3\) of good split reduction use the study embedding, \(\pi\bar\pi=p,\ v_p(\pi)=1\). Write \(G=\mathbf Z_p^\times,\ \ell(x)=\log_p(x)/\log_p(1+p)\). Define
\[
 N_a(Z)=\int_G x^{-1}(1+Z)^{\ell(x)}d\nu_{D_a}(x).
\]
Then the following are exact characteristic-zero evaluations:
\[
 \Omega N_a(0)=(1-p^{-1})\log_p a,\qquad
 \Omega N_\Lambda(0)=(1-p^{-1})\log_p(2\delta^7),
 \quad N_\Lambda:=7N_\delta+N_2.                                  \tag{1}
\]

Here is a normalization proof. The Coleman function \(\Xi=E_{1,1}^{\rm col}=-\log_p\theta-\frac1{12}\log_p\Delta\) satisfies \(d\Xi=-F_1^{\rm col}dz\) and \(\sum_{C\in E[k]}\Xi(W+C)=\Xi(kW)\). The transform of \(\nu_{F_{P,1}}\) restricted to \(G\) is, on the origin disc centered at \(O\),
\[
 F_{P,1}(z)-\bar\pi^{-1}F_{\pi P,1}(\pi z).
\]
Indeed the excluded part averages the transform over the \(p\) points of \(E[\pi]\) in this disc; the distribution relation gives \(\pi/p=\bar\pi^{-1}\). A primitive of this differential in the formal group variable \(W\) is
\[
 H_P(W)=-\Xi(P+W)+p^{-1}\Xi(\pi(P+W)).
\]
Another primitive is \(\Omega\int_G x^{-1}(1+u)^x\,d\nu_{F_{P,1}}\) with \(W=\beta(u)\), where \(\beta\) is the ordinary formal isomorphism with \(z=\Omega\log(1+u)\) near zero. Both primitives are analytic on the whole origin disc because the indicated translates of \(P\) stay away from \(O\). Their difference is constant. Its sum over \(E[\pi]\) vanishes: the first primitive has sum zero by the distribution of \(\Xi\), and the second by orthogonality on \(G\). Hence their values agree at \(O\). Multiplication by \(\pi\) permutes the nonzero \(a\)-torsion. Finally \(\Xi(aW)-\Xi(W)\) tends to \(-\log_p a\) at \(O\), since \(\theta\) has a simple normalized zero there. Summing the primitive identity gives (1). This proof uses no special congruence of \(\pi\) at 2 or 3.

For an all-weights comparison, set \(q_a(Z)=(1+Z)^{\ell(a)}-1\). Commuting the two integral dilations gives the identity
\[
 bD_a(bz)-D_a(z)=aD_b(az)-D_b(z).
\]
On the inverse-weight Mellin transform its two sides are \(q_bN_a=q_aN_b\), since the leading scalar in each dilation cancels the inverse \(x\)-weight. Dividing by \(Z\) and comparing logarithmic derivatives at zero yields
\[
 \frac{N_\delta'(0)}{N_\delta(0)}
 -\frac{N_2'(0)}{N_2(0)}=\frac{\ell(\delta)-\ell(2)}2.              \tag{2}
\]
Both denominators in (2), the right side of (2), and \(N_\Lambda(0)\) are nonzero for each indicated \(p\). For instance \((\delta/2)^2=-3/4\) and \((2\delta^7)^2=-4\cdot3^7\). These rational numbers are units at \(p\) and are not roots of unity. The assertions concern full \(p\)-adic logarithms; they give no uniform statement on their first nonzero digit.

## 3. An explicit two-kernel description of the three original vectors

There is a second use of the same torsion measures. Write \(Q=x^{-3}\), \(P=(0,t)\) with \(t^2=B\), and \(H_\pm=F_{P,1}\pm F_{-P,1}\). Then
\[
 Q=-\frac{D^2 H_-+4t}{16Bt},\qquad
 Q^2=-\frac{D^5 H_++96B+5760B^2Q}{7680B^3}.                       \tag{3}
\]
Indeed the addition law gives \(x_\pm=x(z\pm P)=2t(t\mp y)/x^2\). By differentiating \(x_- -x_+=4t y/x^2\) one gets \(y_+-y_-=2t(1+4BQ)\). Also \(x_+^3+x_-^3=48B^2Q+64B^3Q^2\). Now \(DF_{\pm P,1}=-x_\pm\) and \(D^4x=120x^3+48B\). These identities prove both formulas. The sign choices cancel under replacing \(t\) by \(-t\).

In particular all original vectors are of the form \(F_*(c_0+c_1Q+c_2Q^2)\), including
\(U=F_*(Q-8BQ^2)\) and \(V=F_*(1-4BQ/7+16B^2Q^2/7)\). Equations (3) identify the two rational multipliers with actual torsion Eisenstein–Kronecker measures, differentiated in the Amice sense. Constants correspond to Dirac measures at zero. Multiplication of the source functions gives additive convolution on \(\mathbf Z_p\).

More explicitly write \(\mathcal M_F(Z)=\int_G(1+Z)^{\ell(x)}d\nu_F(x)\). Because \(\Omega\nu_{DF}=x\nu_F\), the true shifted weight identity for every original factor is
\[
 \mathcal M_F(Z)=\Omega\int_G x^{-1}(1+Z)^{\ell(x)}\,d\nu_{\mathcal R_*F}(x)
 +\Omega\iint_{u+v\in G}\frac{(1+Z)^{\ell(u+v)}}{u+v}\,
                       d\nu_F(u)d\nu_\Lambda(v).                    \tag{4}
\]
The second kernel depends on the sum \(u+v\) and its unit restriction. Equations (1) and (2) evaluate moments of the five-point factor without this extra summand \(u\). A comparison of the mixed integral in (4), and the further additive product \(S=UV\), is still required to deduce nonvanishing of the original \(J_S=\mathcal M'_S(0)\) on infinitely many primes.

The ordinary-measure construction and normalization are in Definitions 2.6 and 2.13 of [Bannai–Kobayashi–Tsuji, On the de Rham and p-adic realizations of the elliptic polylogarithm for CM elliptic curves](https://arxiv.org/pdf/0711.1701). The translated distribution relation, the choice of Coleman primitives and the Kronecker limit formula used here are Proposition 3.10, Definition 4.10, Theorem 1.2 and Corollary 5.5 of [Bannai–Furusho–Kobayashi, p-adic Eisenstein–Kronecker series for CM elliptic curves and the Kronecker limit formulas](https://arxiv.org/pdf/0807.4007).
