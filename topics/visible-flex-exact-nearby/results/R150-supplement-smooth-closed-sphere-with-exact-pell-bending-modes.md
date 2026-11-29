# A smooth embedded sphere with infinitely many exactly matched pole-regular infinitesimal modes

**Proved, for infinitesimal bendings as stated.** There is one smooth embedded rotational sphere, with two sign changes of curvature, for which every positive Pell frequency $m=2,12,70,408,\ldots$, given by $x+m\sqrt2=(3+2\sqrt2)^j,\ j\ge1$, has a nonzero smooth global infinitesimal bending. Its mixed second-form variation vanishes at the reflection waist and it is regular at both poles. The conclusion is infinitesimal and the displayed lacunary frequencies alone do not give a held open patch.

Use the same variables as in the signed-control calculation: $b$ is the revolution radius, $r$ meridian arclength, $p=b_r$, $a=\sqrt{1-p^2}$, $d\tau/dr=a/b^2$, $P=-b^3p_r/a^4$. A convenient exact geometric reconstruction is
$$
 w=1/b,\quad w''=Pw,\quad
 b=1/w,\quad a=(1+w'^2)^{-1/2},\quad p=-aw',\quad
 z_\tau=w^{-2},\quad r_\tau=\sqrt{1+w'^2}/w^2 .
$$
Primes on $w$ are $\tau$-derivatives. This follows by differentiating $w'=-p/a$. The revolving profile is $(b(\tau)\cos\theta,b(\tau)\sin\theta,z(\tau))$.

Take $P=1-2\operatorname{sech}^2(2\tau)$, $w(0)=1,w'(0)=0$. For $\tau\ge0$ compare $w_*(\tau)=\operatorname{sech}(2\tau)^{1/2}$, which solves $w_*''=(1-3\operatorname{sech}^2(2\tau))w_*$. The quotient satisfies
$$
 (w_*^2(w/w_*)')'=\operatorname{sech}^2(2\tau)w_*^2(w/w_*) .
$$
Thus the quotient stays positive, increases, and its weighted derivative is bounded below by a positive constant from any fixed positive $\tau$ onward. This forces $w\gtrsim e^\tau$ at infinity. With $y=e^{-\tau}$, the ODE is regular singular with coefficient $P=1+O(y^4)$ analytic in $y^4$. The two independent local branches are $y^{-1}A(y^4), y B(y^4)$ with $A(0)=B(0)=1$; both follow by power substitution, with exponent difference $2$ not a multiple of $4$. The growing coefficient in $w$ is positive by the lower bound. Hence $b=y B_1(y^2)$, $B_1(0)>0$, and $z_\mathrm{pole}-z=y^2 B_2(y^2)$, analytic at $y=0$. The reflected end has the same property. The profile therefore has regular smooth poles, and $z_\tau>0$ proves global embedding. In particular $a\asymp b$ at either pole; the principal curvatures $N_0=a/b,\ L_0=P(a/b)^3$ extend and are positive there.

In the normal-curvature Fourier component $m>0$, let $V=ab\,\delta h_{22}$, $Z=i b^2\,\delta h_{12}$ in the meridian and parallel orthonormal frame. The linearized determinant imposes $\delta h_{11}=-(L_0/N_0)\delta h_{22}$. The Codazzi equations reduce to $V'=mZ,\ Z'=mPV$. For $t=\tanh(2\tau)$, the scalar equation is
$$
 (1-t^2)V_{tt}-2tV_t+
 \left(\frac{m^2}{2}-\frac{m^2/4}{1-t^2}\right)V=0 .
$$
In the Pell sequence $m$ is even, $x$ odd, and $x-m-1$ is divisible by four, since multiplication by $3+2\sqrt2$ preserves this congruence. Put $\ell=(x-1)/2,\ \mu=m/2$; then $\ell(\ell+1)=m^2/2$ and $\ell-\mu$ is even and nonnegative. The associated Legendre function $V=(1-t^2)^{\mu/2}\partial_t^\mu P_\ell(t)$, with $P_\ell$ the ordinary Legendre polynomial, is a nonzero even solution and decays as $O(e^{-m|\tau|})$ at both ends, as does its $\tau$-derivative. Thus the real and imaginary parts of the complex angular mode give bounded linearized second forms at the poles and $Z(0)=0$.

For precision on pole regularity, a bounded linearized Codazzi tensor on this punctured disk extends as a distributional solution across the removed point, since its integration-by-parts boundary term is bounded by a constant times the shrinking circumference. The algebraic linearized Gauss constraint extends almost everywhere. Near a positive definite $h_0$, the constrained Codazzi system is elliptic: the symbol kernel of unconstrained Codazzi at $\xi\ne0$ is spanned by $\xi\otimes\xi$, and contraction with $\operatorname{cof}h_0$ excludes that line. Smooth elliptic regularity yields a smooth tensor at both poles. Finally the linearized Euclidean frame and position equations are integrable, since the linearized Gauss, Codazzi and torsion equations hold on the simply connected sphere. They give a global smooth infinitesimal isometry, modulo ambient Killing fields. Nonzero second-form variation excludes an ambient motion, and different Fourier frequencies are independent.
