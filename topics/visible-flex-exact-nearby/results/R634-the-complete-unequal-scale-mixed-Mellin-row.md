# The complete unequal-scale mixed Mellin row, with no angular derivative charge

Use the [two actual root means](../notes/2026-12-10-e68bc6c3-R634-both-mixed-robin-root-means-on-the-retained-list.md) and the [full two-carrier normalization](../notes/2026-12-09-e68bc6c3-R624-complete-two-temporal-root-reference.md). We keep the entire Bessel insertion in the mixed pair, including the reflected plane contribution. Only the co-travelling plane term is subtracted. The two kernels below have Schur multiplier norms less than **.841** and **2.164**, uniformly on all angular orders. In particular neither kernel requires the first absolute Fourier moment of a root coefficient.

## 1. The precise two kernels

For positive $x$ put
$$
 Y(x)=\sqrt{\pi x/2}\, e^{5\pi i/12}H^{(1)}_{1/3}(x),\quad
 L(x)=\Re(e^{-i\pi/4}Y(x)),\quad P(x)=\Re(e^{i\pi/4}Y(x)).
$$
For positive scales $m,n$, let $A=L$ or $P$, and let $A_0,L_0$ denote the same functions made with $e^{ix}$ instead of $Y$. Define
$$
 k_A(\log(m/n))=(mn)^{1/6}\int_0^\infty s^{-2/3}
 [2 A(ms)L(ns)-D_A(ms,ns)]\,ds. \tag{1}
$$
Here $D_A(u,v)=\cos(u-v+\theta_A-\theta_L)$, where $\theta_L=-\pi/4,\theta_P=\pi/4$; it is exactly the same-carrier part of $2A_0(u)L_0(v)$. The integral converges ordinarily: at infinity the plane remainder has frequency $m+n$ and the other differences are absolutely integrable by the Hankel estimate. At zero $Y=O(x^{1/6})$. The diagonal values from the two original integrals are
$$
 k_L(0)=-C_B/2,\qquad k_P(0)=\sqrt3 C_B/2.
$$
Indeed the opposite-carrier phase in the product is $-\pi/2$ for the first and zero for the second. The same-carrier difference has coefficient one and zero respectively on the diagonal. This subtraction is essential for the estimates that follow.

## 2. Mellin factorization of the *difference*

Put $z=1/6+it$. With the Mellin convention $x^z\,dx/x$, rotation as in the two-carrier proof gives
$$
 {\cal M}Y(z)=e^{i\pi z/2}G(z),\qquad
 G(z)=\sqrt{2/\pi}\,2^{z-3/2}
 \Gamma(z/2+5/12)\Gamma(z/2+1/12).
$$
Indeed $Y(ix)=\sqrt{2x/\pi}\,K_{1/3}(x)$, and integrating the same positive Schwinger formula as there gives this product. The two arcs vanish by the small-argument power and the exponential large-argument bound on the quadrant. The conjugate wave has the opposite exponential factor, with the same $G$. For the plane waves substitute $\Gamma(z)$ for $G$. Write
$$
 U=\cosh(\pi t)(|G|^2-|\Gamma(z)|^2),\qquad V=|G|^2/2 .
$$
The Fourier densities of (1), with inversion measure $dt/(2\pi)$, are
$$
 F_L=U+V,\qquad F_P=\sqrt3\,V\ \pm i\tanh(\pi t)U. \tag{2}
$$
The imaginary sign depends on the direction used for the logarithmic difference. To see the formulas, the full product has Mellin multiplier $2\cos(\pi z/2+\theta_A)\overline{\cos(\pi z/2+\theta_L)}|G|^2$. The subtracted product has just the two same-carrier terms with $|\Gamma(z)|^2$.

Here one cannot apply an unqualified $L^2$ identity to an individual plane wave. First multiply each profile by $e^{-\epsilon x}$, $\epsilon>0$, and apply the logarithmic correlation identity to the damped terms. The damped plane transforms are $\Gamma(z)(\epsilon\mp i)^{-z}$ and are uniformly polynomially bounded for $0<\epsilon<1$ by the vertical-line gamma bound. The non-plane difference is absolutely Mellin integrable uniformly in $\epsilon$ by the estimates after (1). Thus the Fourier products converge in tempered distributions. On compact intervals of the log ratio the original correlations of the differences converge uniformly: use dominated convergence for the non-plane terms and the explicit Abel gamma integral at the sum frequency for the plane remainder. This proves (2) distributionally there. The integrability proved below then identifies the continuous kernels everywhere. The same proof for the same-carrier part alone yields $\int U\,dt/(2\pi)=-C_B$.

## 3. Controlling both signs of the gamma difference

Put $v=t/2$, $a=1/6$, $b=1/4$, $c=1/3$, $d=b^2-a^2=5/144$. Duplication gives
$$
 r=\frac{|G|^2}{|\Gamma(z)|^2}=
 \left|\frac{\Gamma(c-a+iv)\Gamma(c+a+iv)}
 {\Gamma(c-b+iv)\Gamma(c+b+iv)}\right|^2 .
$$
Thus
$$
 \log r=-2\int_a^b\int_{-u}^u \Re\psi'(c+w+iv)\,dw\,du.
$$
For $v\ge4$ Euler summation of $f(q)=(x+q+iv)^{-2}$ gives, uniformly in $1/12\le x\le7/12$,
$$
 \Re\psi'(x+iv)\le v^{-2}
 \left(x-\frac12+\frac{3x^2}{2v^2}+\frac{\pi}{8v}\right).
$$
In detail the integral contributes $x/(x^2+v^2)$, half the initial value contributes $(x^2-v^2)/(2(x^2+v^2)^2)$, the real part of $-f'(0)/12$ is negative, and the periodic Bernoulli remainder is bounded by $\int_0^\infty |f''(q)|dq/12\le\pi/(8v^3)$. Averaging $x$ exactly and using $x^2\le(7/12)^2$ makes the bracket strictly negative. Hence $r\ge1$ on the tail $|t|\ge8$. The same summation gives $|\log r|=O(t^{-2})$ there. Since $\cosh(\pi t)|\Gamma(z)|^2=O(1)$ (also by the bound below), both densities are integrable.

For $0\le t\le8$ use the convergent product
$$
 r=\prod_{j=0}^{\infty}\left(1+
 \frac{d[2v^2-2(j+c)^2+a^2+b^2]}
 {[(j+c-a)^2+v^2][(j+c+a)^2+v^2]}\right).
$$
This follows by gamma recurrence, or the Euler product with equal sums of arguments. The tail from $j=16$ has logarithm at least $-2d(1/16+1/16^2)$ by the same double integral shifted by 16 and absolute summation; use one plus this bound for its product. For the first 16 factors take the lower numerator on each mesh interval and the lower denominator for a negative numerator, upper otherwise. All factors so obtained remain positive.

The majorant for the plane density follows from $|\Gamma(1/2+it)|^2=\pi/\cosh(\pi t)$:
$$
 \frac{\cosh(\pi t)|\Gamma(z)|^2}{\pi}
 \le 1.105\,\frac{t^2+1/4}{t^2+1/36}
 \prod_{j=1}^{8}\frac{1+t^2/(j+1/2)^2}{1+t^2/(j+1/6)^2}.
$$
The omitted factors are at most one. At zero the needed constant is $4\Gamma(7/6)^2/\pi$; log convexity between 17 and 18 after shifting by 16 gives the checker’s rational test with $\pi>3.14159$. Evaluate the majorant at each left endpoint. For the extra factor in $F_L$ use $1+e/(1+e^2)$ at the right endpoint $u$ with $e=(1-355u/(113\cdot65536))^{65536}\le e^{-\pi u}$.

The [integer checker](../notes/r508_physical_material_integral/r634_unequal_scale_mellin.mjs) uses step $1/400$, unit $10^{-30}$, rounding each lower product down, upper products up. Its two numerator integers, divided by $400\cdot10^{30}$, give
$$
 \int_0^8 \frac{(-F_L)_+}{\pi}\,dt < .696044,\qquad
 \int_0^8 \frac{(-U)_+}{\pi}\,dt < 1.155353.
$$
As $F_L,U$ are even with no negative part on the tail, their total variations in the inversion measure are less than $2(.696044)-1.103056/2<.841$ and $2(1.155353)-1.103056<1.208$. Also $\int V\,dt/(2\pi)=C_B/2$. Therefore $\int |F_P|\,dt/(2\pi)<1.208+\sqrt3(1.103057)/2<2.164$.

For any bounded angular operator $T$ on any two subsets, entrywise multiplication by $k_A(\log(m/n))$ is the weak integral of the two-sided unitary transforms $m^{it}T n^{-it}$ against this density, possibly with the opposite $t$ convention. This proves the claimed norm bounds even for infinite rectangular matrices, repeated scales and both signs of angular order, without taking absolute values entry by entry. In particular one can take the entire compressed cosine multiplication, including the sum frequencies. This argument applies to the entire semi-infinite Bessel reference in (1); finite-clock substitution, variable coefficients away from the root, and higher insertions remain in the actual matching problem.
