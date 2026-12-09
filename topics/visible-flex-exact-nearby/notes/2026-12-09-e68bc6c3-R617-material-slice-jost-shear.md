# The third radial derivative in the full material-time Jost evolution

At R607 the material-time integral of the third-radial-derivative generator has norm bound .000063664201 on all Wronskian-normalized Jost coefficients, including both zero-order modes. Its generator compression to orders \(|j|\ge355\) on both sides costs \(3.712515\,10^{-8}\).

## Material slices

Use the true labels and real conventions of the [turning-core proof](2026-12-09-e68bc6c3-R617-the-turning-cores-and-the-two-state-wave-primitive.md). Write \(X=3\theta,\ x=(u_++u_-)/2,\ s=(u_+-u_-)/6,\ \Omega=\pi/S,\ z=\sqrt{-w^2K},\ Q=-wC/\sqrt W,\ r_\pm=u_{\pm,X}/Q\). On both complete legs \(m=.7369748<r_\pm<M=1.216867\). At fixed material time the surface is \(s=f(\tau,x)\). With \(R=r_++r_-\),
\[
 \ell=f_\tau=2zr_+r_-/R,\quad 3f_x=(r_+-r_-)/R,\quad
 d=(r_+c_++r_-c_-)/R,\qquad c_\pm=-M_{\rm geom}/C\mp z/Q.
\]
A dot denotes differentiation at fixed \(x\), or \(\partial_\tau+d\partial_\theta\) in material coordinates. Each leaf satisfies \(|3f_x|<.246\).

R592 integrates both signs of the per-cell full complex-slice real envelope (.006101509 and .255926759). R609 changes \(H\) by \(<.0017\) on physical \(|\Im\theta|\le.00235\), including clock alignment. Thus \(\int\operatorname{osc}\Re H<.267336\) on entire angular slices. Subtract the midpoint of the range in the disk Poisson derivative of radius .007 in \(X\) to get
\[
 \int\|H_X\|_\infty\,d\tau < 2(.267336)/(\pi\,.007).
\]
[Complex-width transfer](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) · [Time-slice envelopes and the common varying angle](2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md)

On a foot write \(r_\sigma=f_N'(F_\sigma)k_\sigma/q_N\), \(F_{\sigma,X}/Q=k_\sigma/q_N\) and \(D_\sigma\log k_\sigma=-H\), \(D_\sigma=\partial_\tau+c_\sigma\partial_\theta\). The signed continuity equation gives \(|\partial X_v/\partial X_\tau|/Q_\tau\le e^{.267336}/Q_v\). Use \(1/Q<1.977,\ q_N>.919527,\ |f_N''|<4.591\) from the true inverse root jets (the unscaled second derivative already suffices). Thus
\[
 |r_{\sigma,X}|/Q
 \le4.591(e^{.267336}/.919527)^2+
 M e^{.267336}(1.977)\int\|H_X\|_\infty <85.685275 .
\]
On the .0008 cores use \(|H|<.03, |H_\theta|<1.07,Q>.16,q_S>1.00700424,|f_S''|<21.352\). It gives \(21.2,5.46\) respectively. [Actual endpoint jets](2026-12-08-e68bc6c3-R616-real-curvature-and-subcollar-prices.md)

Put \(\Delta=r_+-r_-\). It vanishes at both roots by the two constant boundary translations, and \(D_+\Delta=-H\Delta+6(z/Q)r_{-,X}\). Integrating in each direction gives \(|\Delta|\le6 e^{.267336}(86.1)\min(A_S,A_N)\), \(A_e=\int_e^\tau z|d\tau|\). Meanwhile \(s,S-s\ge m A_S,m A_N\) respectively, by integrating \(\ell\) at fixed \(x\). For \(u=x\pm3f\),
\[
 .754<u'<1.246,\quad |u''|\le86.1/m^2<158.526,\quad
 |(1/u')'|<278.841,\quad
 D_x=\sup_\tau\frac{\Omega\sup_x|f_x|}{\inf_x\sin(\Omega f)}<325.328 .
\]
Indeed \(u''=4(r_{\pm,X}r_\mp-r_\pm r_{\mp,X})/(Q R^3)\). Use \(\sin(\Omega f)\ge2\Omega\min(f,S-f)/\pi\) for the last estimate.

## The leaf Hamiltonian

Write \(\phi=y(f,x), A=(1-9f_x^2)/\ell,\ B=9f_x\). The physical conormal is \(p=A\dot\phi+B\phi_x=y_s+9 f_x y_x|_s\). The flat Hamiltonian on a leaf, including its changing position, is
\[
 \tfrac12\int\big[A^{-1}|p-B\phi_x|^2+
              9\ell|\phi_x|^2+\ell(V_*+U_{\rm reg}+U_3)|\phi|^2\big]\,dx/(2\pi),
 \qquad V_*=(5/36)\Omega^2\csc^2(\Omega s).
\]
Use both free columns \(e^{ijx+i\rho |3j|s}a_{j,\rho}(s)/\sqrt{W_j}\), with original absolute Wronskian \(W_j\). Integration of the conserved bilinear flux between a horizontal section and the leaf gives the same inverse symplectic matrix \(\mathfrak J\), diagonal unitary on coefficient \(\ell^2\). On an interior horizontal section the independent columns, Wronskian and amplitude bounds identify traces with \(H^{1/2}\oplus H^{-1/2}\). The spacelike Cauchy problem transfers this isomorphism to every interior leaf: the energy identity on the compact intervening slab, bounded \(V_*\) and \(|3f_x|<.246\) give the two-sided \(H^1\oplus L^2\) bounds. Flux duality, interpolation and smooth density give the stated trace scale. Denote the free height and conormal maps by \(E_\tau,P_\tau\).

Set \(h=t-s_{\rm field}\), \(a_0=-p_{\rm scalar}/(Ww^2)\), where \(p_{\rm scalar}=v_\tau\). Use the indicator \(\chi\) between the two fixed .000019 inward faces of the turning-core proof. Define
\[
 b=2\chi a_0 h_{\tau^2}/(zR),\qquad \mu=\ell b=(1-9f_x^2)\chi a_0h_{\tau^2}.
\]
For the original \(U_3=a_0h_{\tau^3}/(qr_+r_-)\), \(q=z^2\), one has \(\ell U_3=\dot b+\ell R_0\). In the interior of the indicator,
\[
 \ell R_0=-2\big[(K_d-a_0q'/(2q))h_{\tau^2}
              +a_0d h_{\tau^2\theta}\big]/(zR),\qquad
 K_d=\sum_\sigma(r_\sigma/R)A_\sigma-
 (3a_0/R)\sum_\sigma(d-c_\sigma)r_{\sigma,X},
 \quad A_\sigma=D_\sigma a_0+Ha_0 .
\]
Outside it use \(\ell R_0=\ell U_3\). At each face include the atom \(-[b]\) in \(\ell R_0\). Use \(D_\sigma r_\sigma=-Hr_\sigma\) and continuity of \(h_{\tau^2}\) at the internal seams. Changing to \(p_1=p+b\phi\) gives the Hamiltonian correction relative to the regular evolution, on two free waves \(F,G\),
\[
 \big\langle H_\delta F,G\big\rangle =
 \int [\ell R_0+b^2/A]\bar F G-
           b(\overline{\dot F}G+\bar F\dot G)\,dx/(2\pi),\qquad
 \dot F=\ell F_s .
\]
The generator is \(\mathfrak J H_\delta\) plus \(\mathfrak J E_\tau^*M_{\ell U_{\rm reg}}E_\tau\). The atom gives the exact jump \(p_1^+=p_1^-+[b]\phi\). On open turning collars the original variables agree, hence interior uniqueness and integrability give the original Frobenius transport.

## Scalar prices

Call the five turning-core rows \(M_0,T_0,C_0,E_0,F_0\), in order. Then
\[
 B_0=\int\sup|\mu|<1.252734\,10^{-10},\qquad
 B_1=\int\sup|\mu|\Omega/\inf\sin(\Omega f)<6.111145\,10^{-7}
\]
by dividing \(C_0,E_0\) by \(M\). This also bounds the integral of \(\chi\sup|a_0h_{\tau^2}|\). The body integrals of \(\sup|h_{\tau^2}|\) sum to \(3.435762\,10^{-11}+1.510133\,10^{-10}\), and those of \(\sup|h_{\tau^2\theta}|\) to \(8.395306\,10^{-9}+1.771085\,10^{-8}\). On the active root pieces divide the measured \(C_0,T_0\) contributions \(1.169492\,10^{-12},4.800515\,10^{-9}\) respectively by \(1.39M,4(1.39)\), lower bounds on the positive *computational envelopes* used there, including \(1/z\ge1\). Using \(|a_{0,X}|<110\) from \(p_\theta=w^2M_{\rm geom}+uv_\theta,\ W_\theta=-2(pM_{\rm geom}+v_\theta C)\), \(|a_0|\le A_* =1.515/(.6299\cdot.89)\) and \(|X_x|\le1.977/m\) gives
\[
 B'_0=\int\sup|\mu_x|\le 2(.246)(158.526) B_0+
 (1.977/m)\int\chi\sup(110|h_{\tau^2}|+A_*|h_{\tau^2\theta}|/3)
 <1.298463\,10^{-7}.
\]
Also \(|b|<.175966\) since \(|h_{\tau^2}|<.00031,\ q>2.1964(.000019-3.011\,10^{-12})\) on the active support. In particular the integrated absolute scalar part of \(H_\delta\), with both atoms, costs
\[
 S_0\le(M_0+T_0+F_0)/m+12(86.1)B_0/(2m)^2
       +2.6040\,10^{-8}+1.065(.175966)B_0 <3.261891\,10^{-7}.
\]
Here \(|d-c_\sigma|\le2z/Q\) was used for the \(r_{\sigma,X}\) terms; \(1/(1-9f_x^2)<1.065\) for \(b^2/A\).

## Endpoint norms

For one angular sign and one temporal sign let \(Tz=\sum_j a_{j,\rho}(f(x))z_j e^{iju(x)}\); the zero order belongs to one angular group. The turning-core Abel bounds are \(2.610\) for \(T\) and \(1.61\,\Omega/\inf\sin(\Omega f)\) for its amplitude derivative before the change to \(dx\). The inverse coordinate Jacobian costs at most \(1/\sqrt{.754}\). Thus \(L_0=3.025,L_1=1.86\) bound the two operators after the change. Summing four orthogonal input groups costs at most two in norm, and four for a pair of evaluations.

Put \(\nu_\lambda(j)=\sqrt{\lambda^2+9j^2}\). Differentiating \(T\) bounds its \(H^1_\lambda\) norm by \(t_+=1.246L_0+3L_1D_x/\lambda\). For \(T^*\) integrate each Fourier coefficient by parts in \(x\), retaining both the amplitude derivative times \(f_x/u'\) and the derivative of \(g/u'\) for the test \(g\). Its \(H^1_\lambda\) bound is \(t_-=L_0(1/.754+3\|(1/u')'\|/\lambda)+3L_1D_x/(.754\lambda)\). Interpolating \(L^2\) and using duality yields \(\|T\|_{H^{\pm1/2}_\lambda}\le C_\pm=\sqrt{L_0t_\pm}\). Similarly
\[
 \int\|M_\mu\|_{H^{1/2}_\lambda}\le
 m_\lambda=\sqrt{B_0(B_0+3B'_0/\lambda)} .
\]
At order one combine value and leading derivative in the Hilbert norm.

For an external order threshold \(L>0\) use \(w_L=6L\), \(w_0=.63\). The Frobenius rows have moduli \(A,F\), and their unit-phase determinant has modulus \(\sqrt3\). Thus \(W_j=(2/3)\sqrt3 AF\ge 2|3j|\). At zero Euler's formula gives \(AF=\sqrt3\Omega/(2\pi)\), so \(W_0=1/S>.63\). Set \(y_L=(\lambda^2+9L^2)^{1/4}/\sqrt{6L}\) when \(L>0\) and \(y_0=\sqrt{\lambda/.63}\) for \(\lambda\ge1\). Then \(y_L\) bounds \(\sqrt{\nu_\lambda/W_j}\), while \(|3j|/\sqrt{W_j\nu_\lambda}\le1/\sqrt2\). For port thresholds \(L,N\), the entire integral of the compressed pure generator is bounded by
\[
 \frac{4L_0^2 S_0+8L_0L_1B_1}{\sqrt{w_Lw_N}}+
 \frac{4 C_+C_-}{\sqrt2}\,(y_L+y_N)m_\lambda .
\]
The second term pairs the phase derivative in \(H^{-1/2}_\lambda\) with multiplication of the other wave in \(H^{1/2}_\lambda\).

| Threshold | Both ends | This end to every order |
|---:|---:|---:|
| 0 | .000063664201 | .000063664201 |
| 7 | .000001067835 | .000008258032 |
| 47 | .000000189549 | .000003509428 |
| 355 | .00000003712515 | .000001611248 |
| 8192 | .000000008410907 | .000000754670 |
| 80000 | .000000006365267 | .000000602217 |
| 170000 | .000000006132470 | .000000579692 |

Adjunction gives the reverse crossing. The [directed calculation](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.mjs) selects the internal \(\lambda\); the \(y_L\) and derivative factors already convert back to coefficient \(\ell^2\). In the original standard slow/fast variables the endpoint matrices to and from Wronskian-normalized Jost coordinates each have norm \(3^{1/4}\): the two unit-phase rows have squared lengths two and mutual product of modulus one, \(F/A=R_*\) and \(W_j=2AF/\sqrt3\). Thus a complete **transport** bound converted at both ends costs at most \(\sqrt3\). The separate two R518 outer weights and the R548 northern left operator remain in the terminal matching form. On a finite band each original \(D^{1/2}\) costs \(\max_j\sqrt{D_j}\); an unbounded outer weight needs the corresponding additional operator estimate. [Gamma formulas and the finite-mask conventions](2026-12-09-e68bc6c3-R617-signed-first-insertion-on-the-finite-mask.md)

The complete Duhamel difference costs at most \(e^{\int\|G_{\rm reg}\|}(e^{.000063664201}-1)\), including both jumps. External masks leave both complementary histories. Inserting the smaller compressed bounds at every time describes a Galerkin evolution. The causal material particular, two true caps, 710 histories and the low inverse with phase/mean rows remain in the finite saddle, whose gap is open.

## Common optical time

On 4,747,704 closed boxes at common optical time \(\int\sup(|\beta|,|\gamma|,|R|)<(.000373122,.000073574,.046495)\). The 355..170000 Galerkin generator costs .025199923. On the infinite 355 exterior the direct Lipschitz bound is 64.447302. The \(dx/(2\pi)\)-normalized variations \(<.15435585,.04935787\) include third-derivative tilt components .154355738 and .049357751, giving 1.177489 by the half-order variation estimate.

[Common-time calculation and tables](https://github.com/Rogerhu12/math-research-public/actions/runs/48209609388) (artifact 16238914066, NPZ SHA-256 9dacf1a625fe3d4e8e773246fe533735cfa4b696d44350d300497be5b1e209d6) · [Variation calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48211417280) (16241925074, NPZ 6f154985ab84e1e509dcdd144428dc63b5f885e5f31aa79b03436a788d0e2efb) · [Half-order multiplier estimate](2026-12-09-e68bc6c3-R617-variation-priced-half-order-multipliers.md).


## The entire same-foot first insertion with both exterior halfweights

Take a characteristic direction \(\sigma=\rho\,\operatorname{sgn}(j)\), assigning \(j=0\) to positive angular sign. Its two component groups have the same phase coordinate \(u=x+3\sigma f\). For an input \(n\) and a test \(m\) in this family the sum of the two temporal plane derivatives in the form above is \(i3\sigma(n-m)\). Hence the actual potential and both phase derivatives can be paired without any largest frequency: integrate \(-3\sigma(\mu/u')\partial_x e^{i(n-m)u}\) over the full periodic circle, retaining the derivative of both amplitudes. Since \(1-3\sigma f_x/u'=1/u'\), the resulting form has scalar multiplier
\[
 \ell R_0+b^2/A+3\sigma(\mu/u')_x
\]
and amplitude-derivative multiplier \(-\mu/u'\) applied to
\(\overline{\partial_s a_m}a_n+\bar a_m\partial_s a_n\). The cutoff atoms are already included in \(S_0\). For a first variation linear in the added third derivative omit \(b^2/A\); the same upper bound applies by its absolute construction. The free coefficient forms of the original and sheared first variations agree on the full interval because the change of conormal vanishes at both ends.

Here \(\int\sup|(\mu/u')_x|\le B'_0/.754+278.841 B_0<2.071414\,10^{-7}\). For one foot the two angular groups cost a factor two on the bilinear form. The two distinct foot blocks are orthogonal in the four-sign coefficient space, including the stated zero-order convention. With both free-wave halfweights \(\mathcal D_j^{1/2}=\sqrt{1+|3j|}\) and both endpoint Gamma matrices, the direct-sum bound is therefore
\[
 2\sqrt3\,\sup_{|j|\ge L}\frac{1+|3j|}{W_j}
 \left[L_0^2(S_0+3\cdot2.071414\,10^{-7})
        +2L_0L_1B_1/.754\right].
\]
Using the separately rounded inputs above gives **.000097830** for all orders, **.000030846** for \(L=355\) and **.000030817** for \(L=170000\). For the first bound use \(1/.63\); for \(L>0\) use \((1+3L)/(6L)\). These are bounds for the term with equal foot selectors on the two sides of this insertion, followed by the two genuine endpoint transforms. Opposite-foot entries, the R548 left operator and combinations with other insertions retain their own prices. The smaller final R518 weights \(1+|j|\), or \(|j|\) on a positive Hardy block, are consequently covered. Any subsequent matching-row multiplier, including the R518 factor \(2e^{-imS}\) where that normalization is used, must still be applied. The unitary temporal sign of the Hamiltonian is \(\rho\), which also depends on the angular sign inside either foot.
