# Signed primitives with both exterior halfweights

At R607 the pure additional third radial derivative has complete
signed ray integral less than \(2.76\,10^{-7}\) in modulus. Its arbitrary
initial ray segment has modulus less than .175967. Consequently the
regular potential alone has the certified bounds
\[
 \sup_{\sigma,t,u}\left|\int_{\mathrm{south}}^t
                 U_{\rm reg}\,ds_\sigma\right|<297.440170,
 \qquad
 \sup_{\sigma,u}\left|\int_{\mathrm{south}}^{\mathrm{north}}
                 U_{\rm reg}\,ds_\sigma\right|<38.918339277 .
\]
The signed primitive can enter a complete weighted evolution estimate
through the commutator identity proved below. The identity retains the
frequency-edge term and the separate complementary histories.

## Removing the pure third derivative from the signed primitive

Use \(X=3\theta\), the actual two R607 labels, \(z=\sqrt q\),
\(r_\sigma=(u_\sigma)_X/Q\), and
\(D_\sigma=\partial_\tau+c_\sigma\partial_\theta\). Thus
\(D_\sigma s=z r_{-\sigma}\), \(D_\sigma r_\sigma=-H r_\sigma\), and
\(m=.7369748<r_\sigma<M=1.216867\) on the complete band.
Let \(h=t-s_{\rm field}\), \(a_0=-p/(Ww^2)\).
The separate held metric pulse is in the regular reference.

Take the indicator \(\chi\) between the same two inward .000019 faces
used in the [turning-core proof](2026-12-09-e68bc6c3-R617-the-turning-cores-and-the-two-state-wave-primitive.md).
On each actual characteristic put
\[
 B_\sigma=\frac{a_0h_{\tau^2}}{z r_\sigma}.
\]
The exact weak differential identity along that characteristic is
\[
 U_3\,ds_\sigma=d(\chi B_\sigma)
 -\chi\frac{(D_\sigma a_0+Ha_0-a_0q'/(2q))h_{\tau^2}
                +a_0c_\sigma h_{\tau^2\theta}}
                {z r_\sigma}\,d\tau
 -B_\sigma\,d\chi+(1-\chi)U_3\,ds_\sigma .
\]
It follows by differentiating \(B_\sigma\), using the two identities
for \(D_\sigma s,D_\sigma r_\sigma\) before taking magnitudes.
The two indicator jumps are retained as measures.
All internal physical seams cancel because \(h_{\tau^2}\) is continuous.

The first, second and fifth rows of the turning-core table are
\(M_0=1.15284\,10^{-7}\),
\(T_0=4.65755\,10^{-8}\), and
\(F_0=1.54188\,10^{-8}\).
They already include both complete physical legs and the two faces.
The remaining inner-core material mass is at most \(2.6040\,10^{-8}\).
Even if one uses only that material statement, conversion to a ray costs
at most
\[
 \frac{z r_{-\sigma}}{\ell}
 =\frac{r_\sigma+r_{-\sigma}}{2r_\sigma}
 \le\frac{1+M/m}{2},\qquad
 \ell=\frac{2zr_+r_-}{r_++r_-}.
\]
The whole variation of the three remainder terms is therefore below
\[
 \varepsilon_3=
 \frac{M_0+T_0+F_0}{m}
 +\frac{1+M/m}{2}(2.6040\,10^{-8})
 <2.76\,10^{-7}.                                      \tag{1}
\]
In the stated decimal certificates the right side before the final
inequality is exactly \(50679330059/184243700000000000\); the comparison
in (1) is an integer cross multiplication. This prices an arbitrary
moving angle on a ray: the table's angular
supremum was taken at each physical time, before integration.

On the active support, the estimates used for the
[material-leaf shear](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md)
give \(|a_0|\le1.515/(.6299\cdot.89)\),
\(|h_{\tau^2}|<.00031\), and
\(z\ge\sqrt{2.1964(.000019-3.011\,10^{-12})}\).
Together with \(r_\sigma\ge m\), these give
\(|B_\sigma|<.175966\). The same lower bound was used for the leaf
primitive: no comparison between two different foot values is needed.
An arbitrary prefix of the displayed identity is thus bounded by
\(.175966+\varepsilon_3<.175967\).
At both true roots \(\chi=0\), so its whole integral is bounded by (1)
alone. Subtract these pure bounds from the
[complete signed ray certificate](2026-12-09-e68bc6c3-R617-complete-signed-ray-prefixes.md):
the full-potential prefix and complete integral there are
297.264202 and 38.918339. This proves the two regular-potential claims.

The same full-ray estimate gives a useful normalization check.
The one-leg symbol \(q_{\rm leg}=-\frac12\int U\) changes by at most
\(1.38\,10^{-7}\) when the pure term is removed; the paired first symbol
\(a=-[U_-+U_+\circ R]/6\) changes by at most \(9.2\,10^{-8}\).
Both retain the original mean and finite gauge. They are symbol
comparisons, before the remaining full return and cap terms are added.

## A general diagonal-weight evolution identity

Let \(\mathcal H\) be a Hilbert space with a positive diagonal operator
\(D\ge dI>0\). Let \(M(t)=M(t)^*\) be strongly measurable,
\(\int_0^T\|M(t)\|dt<\infty\), and put
\[
 N(t)=\int_0^t M(v)\,dv,\quad
 A(t)=D^{-1/2}M(t)D^{-1/2},\quad
 F(t)=D^{-1/2}N(t)D^{-1/2}.
\]
Let \(U'=iA U,\ U(0)=I\), so \(U\) is the exact unitary evolution on
all of \(\mathcal H\). Define
\[
 \delta_D(M)=\|[D^{-1},M]\|,\quad
 Q=\int_0^T\delta_D(M(t))dt,\quad
 C(t)=M(t)D^{-1}N(t)-N(t)D^{-1}M(t).
\]
No angular cutoff or finite-dimensional approximation is required.
Then the bounded extension of the doubly weighted difference satisfies
\[
 \boxed{\ 
 \|D^{1/2}[U(T)-e^{iF(T)}]D^{1/2}\|
 \le\frac12 e^{Q/2}\int_0^T\|C(t)\|\,dt .\ }          \tag{2}
\]
A useful fully explicit bound for the integrand is
\[
 \|C(t)\|\le
 \|M(t)\|\delta_D(N(t))+\|N(t)\|\delta_D(M(t))
       +d^{-1}\|[M(t),N(t)]\| .                       \tag{3}
\]
It uses the actual signed primitive \(N(t)\).

For the proof, \(D^{1/2}U(t,s)D^{-1/2}\) has generator \(iM D^{-1}\).
The Hermitian part of that generator has norm at most
\(\delta_D(M)/2\). The reverse halfweight conjugation has the same
bound. Thus both norms are at most
\(\exp(\frac12\int_s^t\delta_D(M))\).
These bounded differential equations also justify preservation of the
two halfweight spaces when \(D\) is unbounded.

Put \(V(t)=e^{iF(t)}\). The norm derivative formula gives
\[
 V'-iAV
  =i\int_0^1\{e^{i(1-v)F}Ae^{ivF}-Ae^{iF}\}\,dv .
\]
Expand the braces by one exact commutator integral. After multiplication
by the two outer \(D^{1/2}\)'s, its integrand contains \(C(t)\);
the two exponential factors cost at most
\(e^{\delta_D(N(t))/2}\).
The triangular integration region has area \(1/2\).
Duhamel's identity for \(U-V\) now proves (2), because
\(\delta_D(N(t))\le\int_0^t\delta_D(M(v))\,dv\).
This is an exact estimate for the convergent complete evolution, rather
than a truncation of its ordered series.
Finally,
\[
 C=M[D^{-1},N]-N[D^{-1},M]+[M,N]D^{-1}
\]
proves (3). In a commuting case the exact \(C\) vanishes; its separate
triangle bounds need not be sharp.

## Toeplitz multipliers and the explicit cutoff edge

For one Hardy half take
\(P=P_J,\ \mathcal H=P L^2(\mathbb T)\), \(Q_0=I-P\), and
\(T_f=P M_fP\). Suppose \(f(t,x)\) is real and set
\(b(t,x)=\int_0^t f(v,x)\,dv\). In (2)--(3) use \(M=T_f,N=T_b\).
The only multiplier-commutation defect is exactly
\[
 [T_f,T_b]=P M_bQ_0M_fP-PM_fQ_0M_bP.                 \tag{4}
\]
It must be included. For \(f=\cos x,\ b=\sin x\), its norm is \(1/2\)
at the first retained mode, for every cutoff \(J\).

If both symbols are angular polynomials of degree at most \(B\),
(4) is supported on the \(B\) retained modes next to \(J\).
It is an explicit finite interface, wherever the cutoff lies.
For \(f=f_0+e_f,\ b=b_0+e_b\), one may retain the polynomial interface
and bound the rest by
\[
 2\{\|e_f\|_\infty\|b\|_\infty+
            \|f_0\|_\infty\|e_b\|_\infty\}.
\]
This follows by taking the two commutators in the difference separately.
The infinite coefficient remainder is paid once, rather than independently
at every output index.

For \(D_j=1+j\) on \(j\ge J\), an exact identity gives
\[
 [D^{-1},T_f]=iD^{-1}T_{f_x}D^{-1},\qquad
 \delta_D(T_f)\le\|f_x\|_\infty/(1+J)^2 .              \tag{5}
\]
The derivation commutes the full diagonal \(D\) with the compression;
it does not discard (4). On the negative Hardy half use the positive
weight \(1+|j|\) and the corresponding reversed derivative sign.
For a general positive diagonal \(d_j\), a directly summable price is
\[
 \delta_D(T_f)\le
 \sum_{\ell\in\mathbb Z}|\widehat f_\ell|
 \sup_{\substack{j\ge J\\j+\ell\ge J}}
             |d_{j+\ell}^{-1}-d_j^{-1}|.             \tag{6}
\]
Each summand is the norm of one weighted partial shift.
The whole \(\ell^1\) tail has weight at most \(2/d\).
In particular the original exact Wronskians \(d_j=W_j\) can be used
directly, without treating them as equal to \(6j\).

## Relation to the actual material-leaf wave

For a single spatial and temporal sign let
\(u=x+3\sigma f_{\rm leaf}(\tau,x)\), with \(u'>.754\).
Changing variables in the plane-wave part of the true leaf quadratic
form gives exactly
\[
 f_\sigma(\tau,u)=\frac{\ell U_{\rm reg}}{u'}
                  =z r_{-\sigma}U_{\rm reg}.
\]
Its signed time primitive is the true regular ray primitive bounded
above, with the original foot orientation. The exact Jost amplitudes
remain in the actual height evaluation. They can instead be retained as
explicit diagonal factors and true angular multipliers in \(M(t)\);
the general form (2) still applies, but their complete signed \(N(t)\),
commutators and approximation errors need their own prices.
The first-symbol scalar primitive alone cannot replace that matrix
primitive.

For a matrix already bounded in the two \(W^{1/2}\) weights on
\(|j|\ge L\ge1\), conversion to the free weights
\(1+3|j|\) costs at most \((1+3L)/(6L)\), because \(W_j\ge6|j|\).
For the final R518 weights \(1+|j|\) the factor is \((1+L)/(6L)\).
The two actual standard endpoint maps, and the final R518 row factor,
are additional explicit operations. The R548 northern row, mean,
other wave signs, physical caps and parameter/phase rows remain in the
original full problem.

Finally, applying (2) to a high Galerkin generator gives its complete
high evolution. The exterior compression of the full physical evolution
has in addition the exact Duhamel term
\[
 i\int_0^T U_P(T,t)\,P A(t)(I-P)U_{\rm full}(t)P\,dt .
\]
This term contains all excursions through the complementary frequencies.
Neither the finite interface in (4) nor these histories is removed by
the signed-primitive estimate. The remaining full finite inverse and
nonlinear ball are still open.
