# The degree-fourteen spherical reading has an exact nonzero component on the original six-sigma line

Use the [degree-fourteen marking and the split spherical reading](2026-12-07-the-degree-fourteen-six-sigma-section-and-the-definite-discriminant-seventeen-test.md), with $\lambda=2+\delta$, $\delta^2=-3$. Write $A=\sigma(\lambda z)$, $A'=\sigma(\bar\lambda z)$, and $C=-\sigma(z)\sigma(\delta z)\sigma(2z)\sigma(2\delta z)/84$. Here the projection at the last step is the true degree-34 CM13 projector of [R300, (19)](../results/R300-jzero-full-theta-prime-core-and-single-euler-measure.md). It acts on the first elliptic variable. It is important to retain this specification when interpreting the calculation.

## The actual relative scalar of the two spherical endpoints

In the split configuration model let $e$ be the delta line and $t$ the constant line; choose $e$ to be the $\lambda$ endpoint. If $h$ is the 7-coordinate, the delta-line vector of coefficient $\bar h+u h(0)$ is exactly $(P_eP_t+uP_e)h$, where
$$
u=\frac{7\chi(7)-1}{7(7-\chi(7))}.
$$
Thus the magnetic average determines all relative phases without comparing arbitrary tensor frames. We have suppressed the common scalar $49/48$.

Under $w$-isogeny descent the two individual averages have $\sigma(w)^2x(w)$ coefficient $cCA^2$ and $\bar c C(A')^2$, where $c$ is the normalized degree-one pull/trace eigenvalue. The second application of $P_e$ involves the actual analogous degree-two pull/trace value. In degree one on $\sigma$ and in degree two on both $\sigma^2 x,\sigma^2$ the raw eigenvalue of $M_\lambda=[\lambda]_*[\bar\lambda]^*$ is exactly $-\lambda$. The normalized average is $-\lambda/7$ in each case. Consequently the $w=0$ coordinate after the full spherical reading and descent along $\lambda$ is
$$
\tfrac17 C(A')^2+u c CA^2,\qquad c=-\lambda/7 .
$$

Here are the ingredients of an exact calculation of the three eigenvalues. Scale to $B=1$ and put $a=(2+6\delta)/7$, $a'=\bar a$, $L=\lambda^2$. This is the correct ordered labeling: $\lambda$ is a unit times $\bar\gamma_7$ in [R297, (1),(5)](../results/R297-jzero-actual-cm13-mass-kernel-cm7-product-and-angular-source.md). Define
$$
N_a(X)=X^2+(28a+12)X+7a^2+24a,\qquad
x(\lambda z)/x(z)=\frac{N_a(x(z)^3)}{L(x(z)^3-a)^2}.
$$
The latter identity follows by twice differentiating $\log[\sigma(\lambda z)/\sigma(z)^7]$. On the monic seven-sheet fiber $f(s)=s N_a(s^3)-L(s^3-a)^2=0$ over target $x=1$, the relevant traces are those of $D$, $N_{a'}(s^3)/N_a(s^3)$ and $D^2$, where $D=(\bar\lambda/\lambda)(s^3-a')/(s^3-a)$. All denominators are invertible on the fiber. The two degree-two lines are separated by their distinct $\mu_3$ characters. Evaluation uses $\operatorname{Tr}(v)=[s^6](v f'\bmod f)$. The [exact script](../scripts/certify_degree_fourteen_native_spherical_component.mjs) also applies R297's complete CM13 matrix.

## The dyadic sign

After either $w$-descent the dyadic polarization is $\operatorname{diag}(34,2)$. Dividing its hermitian lattice form by 2 gives the unimodular split plane $\operatorname{diag}(17,1)$ over the unramified quadratic extension of $\mathbb Q_2$: choose an integral unit of norm $-17$, an isotropic primitive column, and its dual. An integral hyperbolic basis exists because the trace of the unramified integers surjects onto $\mathbb Z_2$. In this basis the finite oscillator is the four-dimensional space of functions on $\mathbb F_4$. The upper transvection acts by $(-1)^{N(x)}$ and the Weyl element by minus the finite Fourier transform divided by 2. Indeed the polarization pairs by the trace, and the sum of $(-1)^{N(x)}$ is $-2$. The $\mathrm{SL}_2(\mathbb F_2)=S_3$ sign subspace consists of functions supported on the three nonzero elements whose sum is zero. These satisfy both negative-transposition identities, and each negative eigenfunction must vanish at zero and have sum zero. Equivalently, this is the sum of the two nontrivial characters for multiplication by $\mathbb F_4^\times$.

In each original coordinate write $J=\sum_{0\ne T\in E[2]}U_T$ using the symmetric lifts of R300 (15). The three lifts square to one and anticommute, so $J^2=3$. The order-three rotation cycles the three lifts, and its trace-$-1$ normalization has two different primitive cubic eigenvalues, one on each $J$ line. The orientations of the two rotations agree: their coefficients $34/2$ and $2/2$ are congruent modulo 4, so the products of the ordered lifts have the same central phase. The tensor product rotation has trace 1, as does the permutation by $\omega$ on $\mathbb F_4$; the two implementations of the same Heisenberg automorphism thus have the same scalar. The two nontrivial joint cubic characters are precisely the two matched choices of $J$ eigenline. The sign projector is $(1+J_zJ_w/3)/2$.

For $b_T=x(T)$, $b_T^3=-B$, the translation formula is $x(z+T)=b_T(x+2b_T)/(x-b_T)$. Write $d_0$ for the common constant in $U_T^{(2)}\sigma^2/\sigma^2=d_0(x-b_T)/b_T$. Existence follows by comparing divisors; $\mu_3$ symmetry makes it common and applying the translation twice gives $d_0^2=1/3$. Thus $J_w\sigma^2x=3d_0\sigma^2x$. Write $G=CA^2$, $r=x(\lambda z)/x(z)$. Direct translation gives
$$
\frac{U_T^{(20)}C}{C}=\frac{(x-b_T)(x+2b_T)}{3b_Tx},\qquad
\frac{U_T^{(14)}A^2}{A^2}=-d_0\frac{x(\lambda z)-b_T}{b_T}.
$$
For the first identity use $C/\sigma^{20}$ proportional to $x^2(X+B)(X-8B)$, $X=x^3$, and the translation formula. Its leading constant at $x=\infty$ is $1/3$. For the second use $A^2=\lambda^2\sigma^{14}(X-aB)^2$: its constant relative to the degree-two one is $\lambda^2(1+a)^2/27=-1$. Summing the three products gives $J_zG=d_0(1+2r)G$. All formulas conjugate for $G'=C(A')^2$. On the $\sigma^2x$ coordinate the true sign projector therefore sends $G$ to $G(2+r)/3$. This coordinate is the entire $w=0$ reading, since the other degree-two line $\sigma^2$ vanishes at 0.

## The final degree-34 native projection

Still at $B=1$ remove the common nonzero constant in $C/\sigma^{20}=c_C x^2(X+1)(X-8)$. In the basis of R297 (9) normalize the native target column as $s=(-2,-5,-3,-53,28,0)^{\mathsf t}$. Write $P$ for R300 (19). Exact multiplication, with the two displayed half-period derivations, gives
$$
P(G/c_C)=P(G(2+r)/(3c_C))=(-192+128\delta)s/9 .
$$
The conjugate endpoint has coefficient $(-192-128\delta)/9$; the same fixed $P$ is used on both. The opposite dyadic part has zero projection on this line. For the auxiliary representation $\sigma_a$ of the preceding note the two normalized Satake quotients at 7 are $\chi(7)=(13\pm3\delta)/14$. Indeed the direct point counts give $a_7(E_1)=-4$, $a_7(E_{17})=-5$, and the ideals identify $\psi_1(\lambda)=-\lambda$, $\psi_{17}(\bar\lambda)=-(5+\delta)/2$. Use $\psi_a(\lambda)/\psi_a(\bar\lambda)=\psi_1(\lambda)/\psi_{17}(\bar\lambda)$. With the same omitted scalar $49c_C/48$, the spherical, dyadic and native projections give the following two exact coefficients of $s$ in that order:
$$
\frac{-3264-3904\delta}{2331},\qquad
\frac{-187584-301888\delta}{114219}.
$$
Fixed sextic scaling transports nonvanishing back to $B=17$. Both local refinements therefore admit a nonzero native $z$-coordinate on the *specified* holomorphic source. Identifying a global ordinary toric theta lift on the definite quaternion algebra requires an actual splitting, representation and period map. In particular, the computation of this tame coefficient does not calculate a nonzero first ordinary derivative at any new prime.
