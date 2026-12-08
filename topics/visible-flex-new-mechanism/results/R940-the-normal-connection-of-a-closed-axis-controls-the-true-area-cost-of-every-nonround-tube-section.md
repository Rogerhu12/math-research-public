# The true area cost of nonround sections about a closed space curve

Consider a smooth, regular, closed center curve with oriented periodic normal frame \(N,B\), unit tangent \(T\) and material coordinate \(u\) of period \(2\pi\). Write \(L=|C_u|>0\), \(\omega=B\cdot N_u\), \(n=N\cos\theta+B\sin\theta\), \(e=n_\theta\), \(k=T_u\cdot n\). Each section is a smooth strictly convex curve in its normal plane given by its support \(h(u,\theta)\). Its point relative to the center is \(P=h n+h_\theta e\). Assume its perimeter is \(2\pi R\), its boundary arclength centroid is the center, its radius of curvature \(H=h+h_{\theta\theta}\) is positive, and its longitudinal projection \(Q=L-hk-h_\theta k_\theta\) is positive.

The exact area difference from the circle with the same perimeter and axis is
\[
\Delta=A-2\pi R\int_0^{2\pi} L\,du
=\iint H\,\frac{|h_u-\omega h_\theta|^2}
{\sqrt{Q^2+|h_u-\omega h_\theta|^2}+Q}\,d\theta\,du .
\]
Indeed \(Y_\theta=H e\), \(Y_u\cdot T=Q\), and \(Y_u\cdot n=h_u-\omega h_\theta\). The centroid condition gives \(\int H P\,d\theta=0\). It cancels precisely the curvature part of \(\int H Q\,d\theta\).

## The global constraint on a transported section

Put \(\Omega=\int_0^{2\pi}\omega\,du\), \(\nu=\Omega/(2\pi)\), and \(\psi(u)=\int_0^u(\omega-\nu)\,ds\). The periodic gauge \(h=\sum_m b_m(u)e^{im(\theta+\psi(u))}\) transforms \(h_u-\omega h_\theta\) into \(\sum_m(b_m'-im\nu b_m)e^{im(\theta+\psi)}\). Expanding the periodic \(b_m\) in \(e^{iju}\) gives the exact eigenvalue \((j-m\nu)^2\) for the squared transport operator. Changing the periodic frame shifts \(\nu\) by an integer and relabels the longitudinal Fourier modes. The lowest coefficient for a fixed azimuthal order \(m\) is \(\operatorname{dist}(m\nu,\mathbb Z)^2\).

Zero area difference holds exactly when every section is transported parallel to itself in the normal bundle. A nonzero angular coefficient of order \(m\) then requires \(m\Omega\in2\pi\mathbb Z\). In particular, an irrational \(\nu\) forces \(h=R\) at that phase. If a continuous family of periodic frames has a nonround section at every time and the area is exactly minimal at every time, its continuous lift \(\nu(t)\) is rational at every time and hence constant on the entire connected time interval.

A small positive area difference admits a quantitative conclusion when the low angular orders stay away from resonance. Assume \(H\ge H_*>0\), \(Q\le Q^*\), and \(|h_u-\omega h_\theta|\le V^*\); define \(K_*=(\sqrt{(Q^*)^2+(V^*)^2}+Q^*)/H_*\). For \(M\ge1\) with \(\sin(m\Omega/2)\ne0\) for \(1\le m\le M\),
\[
\sup_{u,\theta}|h-R|
\le \sqrt{\frac{K_*\Delta}{2}\,\sum_{m=1}^{M}\frac1{\sin^2(m\Omega/2)}}
+R\left(\frac1M+\frac1{M+1}\right).
\]
For the proof let \(d=h_u-\omega h_\theta\) and take its ordinary angular coefficients \(d_m\). Multiplying \(h_m'-im\omega h_m=d_m\) by the unit integrating factor and going once around \(u\), starting at an arbitrary \(u_0\), gives \(2|\sin(m\Omega/2)|\,|h_m(u_0)|\le\sqrt{2\pi}\|d_m\|_2\). The positive frequencies obey \(\sum_{m\ge1}\|d_m\|_2^2=\|d\|_2^2/(4\pi)\) because \(d\) is real with zero angular mean. Cauchy–Schwarz gives the first term with \(\|d\|_2^2\le K_*\Delta\). Convexity gives \(|(1-m^2)h_m|=|H_m|\le H_0=R\); summing the resulting high-frequency bound telescopes and gives the second term. The estimate includes the first harmonic induced by recentering a noncentrally symmetric curve.

## A periodic family of real world sections

For a fixed \(m\ge2\) and fixed integers \(j,l\), set
\[
h=R[1+a\{(1-b)\cos(m\theta+m\psi+ju+\phi)
+b\cos(m\theta+m\psi+(j+l)u+\phi+\phi_1)\}].
\]
When \(0\le b\le1\) and \(|a|<1/(m^2-1)\), every section has positive \(H\), the prescribed perimeter, and zero boundary arclength centroid by its \(m\)-fold symmetry. Both angular and axial labels close and the longitudinal winding stays fixed throughout time. The two transport frequencies are \(j-m\nu\) and \(j+l-m\nu\). Choosing \(j\) once over the entire time range and adding a second longitudinal order supplies a genuine area-adjustment variable even at isolated resonances of the first order. An individual prescribed excess still requires a regular, continuous branch of physical amplitude roots. The metric, global radius, diameter and motion use the resulting true world positions and derivatives.

The actual source is `cd75c501773c95c799c4df089de1e7c773ae64ee`, in [the closed normal-connection experiment](../scripts/r940_transport_a_nonround_cross_section_by_the_actual_normal_connection_of_every_closed_moving_axis_and_fit_one_common_area.py). This theorem controls area and physical sections. A complete common metric additionally requires the marked conformal periods and the full area density in the same registered conformal coordinates.

## Whole-body computation

The original unoffset centerlines had measured normal holonomy divided by (2π) from 0.89518103 to 0.99937174 on 41 phases. The released-center family ranged from 0.93810758 to 0.98829793. For each entire family the scan fixed the same longitudinal integer (j=m) at every phase. Of 24 combinations for each family, 12 admitted a regular physical amplitude root at every one of the nine screening phases. The three selected combinations per family were then priced on 25 phases with complete physical derivatives and both signed rolling-ball tests.

The largest checked amplitude for the original center reached 0.101791 and for the released center 0.095150, despite a common area excess of only 0.0004377433. The six selected whole tori all failed the radius target. Their maximum focal products ranged from 1.093816 to 1.179331, and their minimum ball margins from −0.006533 to −0.016366 for the original centers and from −0.007333 to −0.014971 for the released centers. The smallest inverse-coordinate tensor discrepancy, 0.810686, occurred for the released centers with order 2, longitudinal order 2, (l=1), mixing 0.45 and angular phase 1.45. That physical field had a focal product of 1.0972625 and a signed ball margin of −0.0073333. Its harmonic material displacement witness was 0.256595 times the sampled initial diameter. The stable area root alone could therefore support substantial changes of section, while the genuine thickness and material-registration tests rejected this particular choice.

Run 48034522144, job 147367754912, artifact 16155242302, 12,578,998 bytes, SHA256 `6be9502775d939101d2ffa9ea75598a6e37f402d845e37164e26473d4274ea1f`.
