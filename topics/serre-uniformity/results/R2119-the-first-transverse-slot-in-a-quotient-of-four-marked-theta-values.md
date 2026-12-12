# The first transverse slot of a quotient of four marked theta values

Use the notation of [the corrected row](R2119-a-corrected-row-ratio-supported-on-complete-splitting-or-a-single-involution.md) and the charts of [the swapped free-mark calculation](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md). Fix an ordering $a,b,c$ and take a place where the nonzero angular two-torsion is $c$. In the period basis $e_0,e_1,e_3$ write $s=\alpha_3$ for the third upper bit of $(a,a,c)$. Set
$$
           Y=\frac{W_{b,a,c}}{R_{a,c}},\qquad
           D_s=\begin{cases} l_2/2&s=0,\\ l_1/2&s=1.\end{cases}
$$

**Theorem (proved).** At a true pole $q$, with $h_q=-v_q(j(E))$ and $v_q(q)=1$,
$$
                         v_q(Y-1)=D_s h_q/p .                    \tag{1}
$$
At a complex embedding with $\log|j(E)|\ge c_0p$, $c_0>0$ fixed, put $L=p^{-1}\log |Q|^{-1}$ as in the archimedean period theorem. For the small logarithm one has
$$
                \log|\log Y|=-D_s L+O_{c_0}(L+\log p).          \tag{2}
$$
Here $\min(n,l_1,l_2,l_2-l_1)>(\log p)^2$ as for the swapped free-mark calculation. The bits in the assertions depend on the multiplicity and period bases and the indicated angular labels, independently of the other Tate choices.

## 1. Four characteristics

Consider the unswapped pair $(a,a,c),(b,a,c)$ and the corresponding swapped pair. Relative to angular two-torsion the first two refinements both give the functional supported on the third dot-product slot. For the other pair it is supported on the second slot. The two functionals are distinct and interchanged by the swap. In period coordinates the swap on upper bits adds $\alpha_1$ to $\alpha_0$ and does not change the other two bits. Thus the upper bits of the pairs, in one order or the other, are
$$
                             (0,1,s),\quad (1,1,s).
$$
In each pair the change of label translates by $(c,0,0)$ in the multiplicity basis. It changes the lower vector by the same binary vector $\delta$ in both pairs. Its zeroth entry vanishes because the period index $e_0$ in intermediate coordinates is $(0,1,-1)$, the generator modulo two of the image of swap minus identity. The swap-compatible basis adjustment preserves this generator in the dual multiplicity module, so it pairs trivially with the first angular axis. Since the change is nonzero and preserves parity with both upper vectors we get
$$
                             \delta=(0,s,1).
$$
One may use these exact integer increments on the lower bits since any sign for changes by twice an integer disappears on raising to the sixteenth power. The angular changes of basis here are the same as in §1 of the swapped free-mark calculation. In particular they can be used simultaneously at every chosen place with angular label $c$.

## 2. Parity splitting after the common elliptic sum

Use the series there with indices $(k,i,j)$, $k\in\mathbf Z+\alpha_0/2$, $i\in\mathbf Z+1/2$, $j\in\mathbf Z+s/2$. The quadratic exponent numerator is
$$
           k^2+(k-i)^2+n i^2+l_1(i-j)^2+l_2 j^2 .
$$
The lower change multiplies a term by $(-1)^{s i+j}$, with integral exponent. Separate each of the two original series into $U_\rho+V_\rho$, $\rho=\alpha_0$, where $U_\rho$ has the same sign as the head $(i,j)=(1/2,s/2)$ under this change and $V_\rho$ the opposite sign. Thus the changed series is $\pm(U_\rho-V_\rho)$. Up to inverting the whole quotient we have
$$
 Y=\left(\frac{1-z_0}{1+z_0}\frac{1+z_1}{1-z_1}\right)^{16},
                         \qquad z_\rho=V_\rho/U_\rho.              \tag{3}
$$
The leading slots up to common negation are
$$
       U_\rho:(1/2,s/2),\qquad
       V_\rho:(1/2,s/2+\epsilon),\qquad \epsilon=(-1)^s.
$$
Indeed if $s=0$ the opposite sign requires $j$ odd. The extra cost is at least $l_2$, with equality at $i=1/2,j=1$ up to common negation. If $s=1$ the opposite sign requires $i-j$ odd and costs at least $l_1$, attained at $i=1/2,j=-1/2$ up to common negation. For each sign the three separate minima in $i^2,(i-j)^2,j^2$ under its parity condition are attained together. Every other slot of that sign increases at least one of them by at least one. The additional first two squares have minimum $1/4$ for $i=1/2$ in both $k$ cosets, with unique $k=0$ and $1/2$ respectively. Evenness makes opposite terms equal.

At a true pole the two $z_\rho$ therefore have valuation $D_s h_q/p$. The quotient of their leading coefficients is, up to sign, $\exp(\pi i\epsilon v)$ with $v=\Omega_{03}$, in cyclotomic notation. In fact the difference between slots in the same series only changes $j$ by $\epsilon$. The horizontal period terms are common to the two comparisons, the lower-bit changes give signs, and the difference of the leading $k$'s is $1/2$. This quotient squares to a primitive $p$th root by [the period theorem, §1](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md). It cannot reduce to one in characteristic $q\ne p$. Since the linear term in (3) is $32(z_1-z_0)$ up to sign, this proves (1).

## 3. The complex determinant

At the complex place sum over all $k$ first. Use $\tau=\Omega_{00}$, $w=\Omega_{01}$, $v=\Omega_{03}$, so $\Im\tau=L/\pi$, $\Im w=-\Im\tau/2$, $v$ real of order $p$ modulo one. The head and next arguments are
$$
                     x=(w+s v)/2,\qquad x+\epsilon v.
$$
Put $A=\vartheta[0,\beta_{0,0}]$, $B=\vartheta[1,\beta_{0,1}]$ for the two elliptic functions, where $\beta_{0,\rho}$ is the zeroth lower bit in the series with $\alpha_0=\rho$. They are evaluated at modulus $\tau$. The quotients of the leading slots for $z_0,z_1$ are respectively
$$
           C\,A(x+\epsilon v)/A(x),\qquad
           \eta C\,B(x+\epsilon v)/B(x),\qquad
                    |C|=e^{-D_s L},\quad \eta\in\{1,-1\}.
$$
This follows by factoring out the horizontal quadratic exponential, since $i$ does not change and the lower bits contribute only the indicated relative sign. The estimates for the individual functions and [the quarter-period determinant](R2119-an-elliptic-two-by-two-theta-determinant-at-the-quarter-period.md) give absolute value $\exp(-D_s L+O_{c_0}(L+\log p))$ for their difference, including both choices of $\eta$.

The errors in the two leading-slot quotients are negligible even relative to that difference. Indeed after summing the $k$ direction the magnitude of the horizontal exponential is
$$
       \exp\big(-((n+1)i^2+l_1(i-j)^2+l_2j^2)L/2\big).
$$
The elliptic sum at $iw+jv$ costs at most $\exp(O_{c_0}((1+i^2)L))$ by completing the square. The gap to every other slot of the same sign is at least $(\log p)^2$ in the horizontal quadratic form, growing at least as a constant times $(i^2+j^2)(\log p)^2$ outside a fixed box by the simultaneous minima. This absorbs all fixed losses $\exp(O_{c_0}(L+\log p))$ after summation. Finally $D_s>(\log p)^2/2$, so quadratic and higher errors when taking the small logarithm in (3) are negligible as well. This proves (2).
