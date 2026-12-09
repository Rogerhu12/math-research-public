# R625. The actual signed turning profiles and both finite-core corrections

**已证明。** On the two actual southern characteristic feet of R607, the retained endpoint density $C_S(u)$ is strictly positive:
$$
 1.0766934<C_S(u)<8.452729,\qquad
 \|C_S'\|_\infty<158.603689.
$$
Its complete true-Jost-to-plane correction on $0<s_S\le .0000115$, with both spatial signs and all their cross terms, satisfies
$$
 \boxed{\quad
 D^{1/6}\int_0^{.0000115}s_S^{-2/3}
 (A_{\kappa,s_S}^*T_{C_S}A_{\kappa,s_S}-T_{C_S})\,ds_S
 D^{1/6}<-.0714 I,\qquad |j|\ge16384 .
 \quad}                                                     \tag{1}
$$
Here the same signed-angle and normalized $L^2(du/(2\pi))$ conventions as [R624](R624-signed-root-resolvents-and-the-true-jost-core.md) apply. R624 already gives the northern reference inequality with margin .1598 at every $|j|\ge355$. These are the specified endpoint reference terms $p'_{0,e}$ in the actual finite-interval Jost amplitude. The remaining physical potential and subsequent matching terms retain their separate errors.

## 1. The two actual angular functions

At either true root let
$$
 Z_c=B_e+\frac9{35}(\mu'_0/\mu_0)^2,\qquad
 C_e=\frac23(3/2)^{1/3}(r_0\sqrt{\mu_0})^{-4/3}Z_c .
                                                               \tag{2}
$$
Thus the [signed reference primitive](../notes/2026-12-09-e68bc6c3-R617-signed-turning-density.md) is $p_{0,e}=3C_e s_e^{1/3}$, and its derivative is $C_e s_e^{-2/3}$. The following are whole-circle closed-cell enclosures, not samples of a truncated Fourier function.

| Endpoint | Reference density $C_e$ | Full leading density at the actual root | Bound for $|C'_e|$ |
|---|---:|---:|---:|
| South | $(1.0766934,8.4527290)$ | $(1.0786008,8.4869815)$ | $158.603689$ |
| North | $(37.3471622,55.8733483)$ | $(37.3286809,55.8219911)$ | $278.106445$ |

Both feet have these enclosures. The independently proved global northern interval in R624 is narrower for the reference value, and can be intersected with this table. The derivative column applies to $C_e$; no derivative bound for the full leading density is inferred from it.

The full leading density includes the signed terms
$$
 Z_{\rm full}=Z_c-\frac37\frac{\mu''_0}{2\mu_0}
 -\frac6{35}h_e\frac{\mu'_0}{\mu_0}
 -\frac{11}{140}h_e^2-\frac1{14}D_0h_e
$$
in place of $Z_c$ in (2). These are the exact root-limit coefficients previously derived by the signed second moment.

### Physical evaluation

The [signed-root consumer](../notes/r508_physical_material_integral/r617_signed_turn_profiles.py), source commit **227a61c7744e4cd2f9bccc22ac0068e362fd3246**, reads the original R497 scalar export, the complete R607 perturbation arrays, the already measured material density tapes at both ends, and the directed moving-root metric point. It evaluates the physical regular $B_e$ and its tangential derivative using the original differentiated formula in [r607_counter_regular_wave.py](../notes/r508_physical_material_integral/r607_counter_regular_wave.py). Only the designated pure additional third radial derivative is removed from $B_{\rm reg}$, exactly as in that formula; the other field terms remain.

The held pulse vanishes on open neighborhoods of both true roots. Its closed support is
$[R_N^{\rm ref}-31/2048,R_N^{\rm ref}-1/1024]$, from the literal pulse in [material_terminal_phase_row.py](../notes/r508_physical_material_integral/material_terminal_phase_row.py). The actual root boxes in [R612](R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md) remain separated from that support. Therefore setting the pulse flags to zero at either root omits no radial derivative, including the derivatives used in the regular formula. A root-containing P6 element may also contain the end of the pulse support; the element number does not identify the support.

The physical functions are evaluated on 1,024 closed cells of the permanent material angle. The original signed foot tapes have 256 cells at the already paid material faces
$4.67218$ and $6.23017$. To relate these faces to the root, integrate
$$
 |dy/d\tau|\le7.527\bigl(|M/C_{\rm phys}|+\sqrt q/Q\bigr),
 \qquad |d\log r/d\tau|\le|H|.
$$
Every intervening original material cell and every perturbation or sleeve boundary is included. The resulting complete angular travel bounds are
$.003418884$ south and $.001622147$ north; the corresponding logarithmic density changes are below $.000034323$ and $.000027352$.

For each root cell, include every seed cell whose closed angular arc could reach it under this travel. Map the two seed foot intervals to the common target label, preserving the identity $u_+-u_-=6S$ at the north and zero at the south. A true root point supplies a candidate in both of these interval families; their density hulls may therefore be intersected. The separately certified bounds
$r_0=1/(\bar Q_e\Psi'_e)$ are also intersected. Taking the union over all compatible physical cells covers each of the 1,024 closed target $u$ bins. The program rejects an uncovered bin or inconsistent intersection.

The derivative bound uses the exact physical-to-foot factor
$(3Qr_0)^{-1}$ and
$$
 |C_e'|\le
 \left[\frac23(3/2)^{1/3}(r_0\sqrt{\mu_0})^{-4/3}\right]
 \left[\frac{|B_\theta|}{3Qr_0}
  +\frac43|Z_c|\left|\frac{\Psi''_e}{\Psi'_e}\right|\right].
$$
The actual endpoint AD gives $|B_\theta|<56.208368$ south and
$3.265048$ north. The already proved real label bounds give
$|\Psi''/\Psi'|<11.363128/.8103879867$ and
$3.363889/.9015611125$. All arithmetic uses outward balls; every numerical cube-root endpoint is additionally checked by cubing that endpoint inside the same arithmetic.

### Signed centers and full errors

A real Fourier polynomial is selected from the midpoints of the closed label-bin enclosures. The consumer checks this candidate by direct interval trigonometric summation on every bin, adding the candidate's derivative times the bin radius. Its reference-density choices have degrees 128 south and 64 north, with uniform errors below **3.103229** and **9.010110**. The corresponding full-leading-density errors are below **3.122014** and **9.008371**. These errors are retained when applying a center; the strict positivity and (1) use the whole-cell envelopes instead.

[Run 48230488909, job 148052781840](https://github.com/Rogerhu12/math-research-public/actions/runs/48230488909/job/148052781840) completed the original two-end reading. Artifact **16250180935** has ZIP SHA256 **d9789ac75188d5819efb914edade08bdfef8c39cc9025e44db8da5e95b57c792**. The signed bins and four Fourier representations are in the NPZ with SHA256 **35010443834986555c3f65eafc0853abb4cc3e62ea3daf4be390194a7b75000b**. The complete field, clock and two sector SHA256 values are retained in its receipt.

The actual partial checkout and pull was at **2026-12-09 04:42:31.321457815 UTC**, HEAD **b38f02d6ea0fe634da6e118cb46d2fd81b4cd066**. The root and topic README blobs were respectively **b9484a599d60e395cafa7258690df32bca330fc2** and **7e2b93d66ee7dc61b0962cd6f2545dceb01daf12**, unchanged. No original physical wave or characteristic trajectory was regenerated.

## 2. A complete weighted bound for cutting off the Mellin model

Use R624's notation $K=P(-i\partial_u)P$, $D=|K|$, $T_C=PM_CP$ and the single common signed resolvent law
$$
 A_s=\mathbb E\,K(K+i\sigma b/s)^{-1},\qquad b=YT/6 .
$$
For any real Lipschitz $C$, let $C_{\max}=\|C\|_\infty$ and
$L=\|C'\|_\infty$. For $s_0>0$, the complete tail satisfies
$$
\begin{aligned}
\left\|D^{1/6}\int_{s_0}^\infty s^{-2/3}
  (A_s^*T_CA_s-T_C)\,ds\,D^{1/6}\right\|
\le{}&
 \frac{77(C_{\max}+L/J)}
      {15552\,(Js_0)^{5/3}}\\
&+\frac{5(L/J)}{144\,(Js_0)^{2/3}} .
\end{aligned}                                                   \tag{3}
$$
This is a bound on the full single-foot operator, including the cross terms between the spatial signs.

To prove it, expand the scalar integrand in R624's gamma representation. With $\nu=1/6$ and $Y\sim\operatorname{Gamma}(5/6,1)$,
$$
 (1+iz)^{-\nu}=1-i\nu z+R(z),\qquad
 |R(z)|\le\tfrac12\nu(\nu+1)z^2 .
$$
Since $\mathbb E Y^2=55/36$, the purely imaginary first-order term cancels in the real part. Using $|a(x)|\le1$,
$$
 0\le1-|a(x)|^2\le2(1-\Re a(x))
                  \le\frac{385}{5184x^2}.                       \tag{4}
$$
The diagonal anticommutator part of the integrand is therefore bounded, after the two $D^{1/6}$ weights, by
$$
 \frac{385(C_{\max}+L/J)}
      {46656\,J^{5/3}s^2}.
$$
The coefficient conjugation costs at most $C_{\max}+L/J$ by the signed-$K$ interpolation proved in R624.

For the difference from that anticommutator, the same resolvent commutator gives
$$
 \|D^{1/6}[T_C,A_s]D^{1/6}\|
 \le L\,\mathbb E(b/s)J^{-5/3}
 =\frac{5L}{216J^{5/3}s}.
$$
Both adjacent amplitudes have norm at most one, so this bounds the complete polarization remainder. Integrating these two expressions against $s^{-2/3}$ over $[s_0,\infty)$ gives exactly (3).

## 3. A rational lower bound for the leading constant

A modest explicit gamma lower bound suffices. On $[0,1]$,
$e^{-x}\ge1-x+x^2/2-x^3/6$. On $[1,2]$, $[2,3]$ and $[3,4]$, respectively,
$x^{-1/3}>.79,.69,.62$. Consequently
$$
\begin{aligned}
\Gamma(2/3)>{}&
 \frac32-\frac35+\frac3{16}-\frac1{22}\\
&+.79(.3678-.1354)
 +.69(.1353-.0498)
 +.62(.0497-.0184)\\
={}&1.3040424545\ldots>1.3 .
\end{aligned}                                                    \tag{5}
$$
The displayed exponential endpoint bounds follow directly from
$2.71828<e<2.71829$. For completeness, the sum through $1/10!$ gives the lower enclosure for $e$, and the remaining positive series is at most
$12/(11\cdot11!)$. Every comparison in (5), including the cube-root and reciprocal-exponential bounds, is checked by the exact-rational source linked below.

Since $12^{1/3}<2.29$ and $\pi<22/7$,
$$
 C_B3^{-1/3}
 =\frac{3\Gamma(2/3)^2}{12^{1/3}\pi}
 >\frac{21(1.3)^2}{22(2.29)}.                                 \tag{6}
$$

## 4. The original southern finite-core inequality

Take the actual southern bounds in §1 and
$$
 J=16384,\qquad s_0=.0000115,\qquad
 c=1.0766934,\quad C_{\max}=8.452729,\quad L=158.603689.
$$
This $s_0$ lies inside the original .0003 material collar: indeed
$$
 s_0^2<(4/9)(.7369748)^2(20.35)(.0003)^3 .
$$
Also $\Omega s_0<1/2$ for the original $\Omega<4.59$.

The full Mellin operator of R624 is bounded above, after the two weights, by
$-C_B3^{-1/3}c+.86L/J$. Subtract its tail, using (3), to restrict the integral to this finite collar. Replace the Bessel amplitude by the actual finite-interval amplitude using R624's uniform $.386/\kappa$ estimate. That replacement costs at most
$$
 3s_0^{1/3}gJ^{-2/3}(2+g/J)(C_{\max}+L/J),
 \qquad g=.386(4.59)/3=.59058 .
$$
The outward rational calculation gives:

| Complete term | Strict bound |
|---|---:|
| Positive size of the leading negative term | $>.758472583684$ |
| Removed infinite-model tail | $<.677628248431$ |
| R624 angular Mellin remainder | $<.008325144809$ |
| True finite-amplitude comparison | $<.001049263340$ |
| Remaining negative margin | $>.071469927105$ |

This proves (1). The [standalone BigInt verifier](../notes/2026-12-09-e68bc6c3-R625-southern-root-gate.mjs) uses the printed rational inputs and directed cube roots. Its lower and upper calculations are exact integer comparisons, not rounded floating-point tests.

Together, R624 and (1) give a negative northern reference correction on every original high order from 355 and a negative southern reference correction on every original high order from 16384. The lower southern orders remain a finite part of the original problem. Applying these signs to the full matching problem still requires the physical potential minus the two references, opposite-foot terms, all subsequent frequency histories, original port transformations, and their actual low feedback. None is discarded in this conclusion.
