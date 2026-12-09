# The complete fixed-temporal regular evolution and its true beta exponential

At the original R607 field and R609 labels, fix a temporal sign \(\rho\).
Let \(U_\rho(T,0)\) be the full regular evolution on all angular orders,
including its mean. Let \(P_L=1_{\{|j|\ge L\}}\), \(E_J=1_{\{|j|\ge J\}}\),
and retain the actual Wronskian \(D_j=W_j\).
Define the complete compressed matrix primitive
\[
 F_L=D^{-1/2}\left(\int_0^T P_LM_\rho(t)P_L\,dt\right)D^{-1/2}.
\]
The exponential below contains the original beta amplitudes and both
different-foot angular quadrants. With the original two endpoint Gamma
maps, the complete fixed-temporal comparison is
\[
 \|\Gamma_ND^{1/2}E_J[U_\rho(T,0)-e^{i\rho F_L}]
       E_JD^{1/2}\Gamma_S\|\le 1.733 A_L+\varepsilon_{L,J}.       \tag{1}
\]
For \(J=2L\ge2^{26}\), \(\varepsilon_{L,J}<10^{-100}\), and the following
outward endpoints include that allowance.

| Exterior \(J\) | Retained \(L\) | Complete two-Gamma upper bound |
|---:|---:|---:|
| \(2^{26}\) | \(2^{25}\) | .081255751970915 |
| \(2^{29}\) | \(2^{28}\) | .001269620946939 |
| \(2^{30}\) | \(2^{29}\) | .000317405236207 |
| \(2^{32}\) | \(2^{31}\) | .000019837827253 |
| \(2^{36}\) | \(2^{35}\) | .000000077491513 |

Here \(A_L\) is the actual beta commutator term from the
[complete single-Hardy calculation](2026-12-09-e68bc6c3-R617-true-beta-frequency-commutators.md):
\[
 A_L={e^{Q_L/2}\over2L^2}(2.35\Phi\Psi+.142\Phi^2),\qquad
 Q_L={\Psi/6+.142\Phi\over L^2},\quad
 \Phi=23400,\quad\Psi=1920000000.                              \tag{2}
\]
Every visit to low orders before returning to \(E_J\) is included in (1).
The distinct opposite-temporal interactions, designated pure third-radial
term, true polar matching and remaining finite feedback are not part of
\(U_\rho\). [R630](../results/R630-a-two-temporal-buffer-for-the-complete-physical-negative-wave.md)
separately retains all those temporal and pure-term insertions in its
physical propagation buffer; it does not replace them by (1).

## Actual different-foot suppression, with the coefficient order unchanged

The [R629 complete parent](../results/R629-the-complete-analytic-regular-parent-and-its-returning-history-buffer.md)
uses \(a=.00028\), complex beta evaluation cost \({\cal L}<3.326\), and
\[
 \int F(t)\,dt<79600,\qquad
 F(t)=\max_\sigma\sup_{|\Im u_\sigma|\le a}
          |z r_{\mathrm{opp}}U_{\rm reg}|.
\]
In a cross quadrant \(m>0,n<0\), the two feet are related by the actual
analytic lift \(\Phi_t\). On the downward output contour \(u-ia\),
\[
 (\Re\Phi_t(u-ia))'>.44,\qquad
 .44a\le-\Im\Phi_t(u-ia)\le2.233a.                            \tag{3}
\]
The extra \(a\) in R629's displayed Poisson interval
\([1.44a,3.233a]\) came from its input exponential similarity. It is not
part of the unweighted height in (3).

After contour shift the output Fourier factor supplies \(e^{-am}\).
Extract \(e^{-.43a|n|}\) from the input. Its remaining negative-Hardy
Poisson height \(b(u)\) is in \([.01a,1.803a]\).
For a variable height in \([b_{\min},b_{\max}]\), the exact argument of
R629 applies after the monotone coordinate change:
\[
 \|f\longmapsto (P_{b(x)}f)(x)\|
 \le .44^{-1/2}
 \left(1+{\log(b_{\max}/b_{\min})\over\sqrt2\,e}\right)<3.55.   \tag{4}
\]
For completeness, integrate \(\partial_bP_b\), whose norm is at most
\(1/(eb)\), from \(b_0=\sqrt{b_{\min}b_{\max}}\) to the variable height.
The two corrections on \(b\le b_0\) and \(b>b_0\) have disjoint output
supports. The squared sum of their two logarithmic bounds gives the
factor \(1/\sqrt2\). The Jacobian costs at most \(.44^{-1/2}\).
Here \(b_{\max}/b_{\min}=180.3\).

Each exact beta amplitude is
\(I-\int_0^1 M_{\partial_vF_s}B_v(K)\,dv\), with its CDF contraction
on the original input Fourier diagonal. In the cross form, apply the
two CDFs to the input and test vectors first. The actual two coefficient
multipliers and density then multiply at the common output contour,
followed by the same variable-height evaluation in (4).
The extracted constant-height diagonals commute with the CDFs.
No coefficient multiplier has been moved through a variable Poisson
operator. Thus, on \(P_L\),
\[
 \|M_{+-}(t)\|\le
 3.55(3.326)^2 F(t)e^{-1.43aL}.                              \tag{5}
\]
The other quadrant is its real-slice adjoint. Write
\(M=M_{\rm d}+M_{\rm o}\), retaining both whole diagonal Hardy blocks
and both off-diagonal blocks. Since
\(\|[\begin{smallmatrix}0&C\\C^*&0\end{smallmatrix}]\|=\|C\|\),
\[
 \int\|M_{\rm o}(t)\|\,dt
 \le C_L:=3200000e^{-.0004004L}.                             \tag{6}
\]
The constant follows from \(3.55(3.326)^2(79600)<3200000\).
This is a norm bound for the complete different-foot cross operator,
not an estimate of individual matrix entries followed by an
unjustified infinite row sum.

## Two weighted evolutions and the complete matrix exponential

For both diagonal blocks use the same material-time majorants from
the single-Hardy proof. They can be chosen before time integration:
the real density is bounded by the common
\(1.342\) times the physical leaf-density majorant; the complex density
and its derivative use R629's maximum \(F(t)\) over both feet and Cauchy
on width \(a\). The beta variation is bounded uniformly over the two
feet. Therefore the integrated common envelopes remain
\(\Phi<23400,\Psi<1920000000\); taking a block-diagonal operator does not
double these constants.

Let \(U_L\) be the actual \(P_L\)-Galerkin evolution and \(V_L\) the
evolution with \(M_{\rm o}\) omitted. The omission will be paid in full.
The original \(6j\le W_j\) gives
\(\|D^{-1}\|\le1/(6L)\). For either weight
\(D^{1/2}(\cdot)D^{-1/2}\) or its inverse, the real logarithmic norm of
the diagonal generator is at most
\(\|[D^{-1},M_{\rm d}(t)]\|/2\).
Its integral is at most \(Q_L/2\).
The off-diagonal addition costs at most
\(\|M_{\rm o}(t)\|/(6L)\).
Duhamel, with the time intervals outside the insertion adding to the
full interval, now gives
\[
 \|D^{1/2}(U_L-V_L)D^{1/2}\|
 \le C_Le^{Q_L/2+C_L/(6L)}.                                 \tag{7}
\]
Indeed the central two-weight insertion is precisely
\(i\rho M_{\rm o}\); it carries no additional \(D^{-1}\) loss.
The right propagator can equivalently be handled by its inverse-time
adjoint. The two logarithmic costs use complementary time intervals.

Set \(F_{\rm d}=D^{-1/2}\int M_{\rm d}D^{-1/2}\).
The identical Duhamel argument on the constant-generator interval
\(0\le s\le1\) gives
\[
 \|D^{1/2}(e^{i\rho F_L}-e^{i\rho F_{\rm d}})D^{1/2}\|
 \le C_Le^{Q_L/2+C_L/(6L)}.                                 \tag{8}
\]
Thus the endpoint in (1) still contains both complete cross blocks.
The single-Hardy result, applied to both diagonal blocks, already
includes the exact Fourier-complement edge and yields
\[
 \|D^{1/2}E_J(V_L-e^{i\rho F_{\rm d}})E_JD^{1/2}\|
 \le A_L+B_{L,J},
\quad
 B_{L,J}={900000^2\over12L}
 e^{900000/(6L)-2a(J-L+1)}.                                 \tag{9}
\]
Its block-diagonal norm is the maximum, not the sum.
Equations (7)--(9) price all different-foot excursions within \(P_L\).

## Restore every low-order history and both Gamma maps

On the original full space, the R629 analytic-parent mass is
\(B=2500000\). The exact double-Duhamel theorem in
[R627](../results/R627-a-quadratic-spectral-buffer-with-every-returning-history.md)
keeps the complete middle \(QU_\rho Q\), including arbitrarily many
visits in either direction. For the present \(J,L\), it gives the
two-Gamma bound
\[
 R_{L,J}=
 {1.733(6.012J)B^2\over2(.63)(6L)}
 e^{2a(L-1)-2aJ+B/(6L)}.                                   \tag{10}
\]
The high endpoint estimate uses \(J>1/(2a)\), which is automatic
throughout the table. The mean satisfies \(W_0>.63\).
The two actual Gamma norms have product \(<\sqrt3<1.733\).
Consequently one can take
\[
 \varepsilon_{L,J}=
 1.733\{B_{L,J}+2C_Le^{Q_L/2+C_L/(6L)}\}+R_{L,J}.            \tag{11}
\]

For \(J=2L\ge2^{26}\), (9) is below \(3000e^{-18000}\),
(10) below \(2\,10^{13}e^{-18000}\), and (6) below
\(3200000e^{-13000}<1\). Also \(Q_L/2<1\) and \(e^2<8\).
The complete (11) is therefore below
\[
 (20000000005200)e^{-18000}+90000000e^{-13000}<10^{-100}.
\]
The last inequality follows using just
\(e^x\ge x^{40}/40!\) in each term, by exact integer multiplication.

Finally the single-Hardy rational majorant is
\[
 A_L\le {5(105580877753520)\over2(5L^2-800008307)}.
\]
Multiplication by \(1733/1000\) and rounding upward at \(10^{-15}\)
gives the table. Each rational rounding slack exceeds \(10^{-100}\),
as verified by the [twenty exact gates](2026-12-09-e68bc6c3-R617-complete-fixed-temporal-beta-exponential.mjs).

The different-foot contour, CDF order, two weighted Duhamel identities
and retention of the full matrix primitive were independently checked.
No physical producer, trajectory, or previously registered estimate
was recomputed. This extends the earlier single-Hardy statement to
the full specified temporal regular block with all low returns.
It supplies a propagation comparison, while the finite matching
and full nonlinear equation remain the separate unresolved tasks.
