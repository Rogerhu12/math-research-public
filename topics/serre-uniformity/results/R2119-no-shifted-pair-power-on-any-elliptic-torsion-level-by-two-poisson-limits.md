# No shifted pair quotient is a power identity on the elliptic torsion tower

Use any original balanced odd profile of [the scalar gluing](R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md), so
$$
         \sqrt p/50<r\le \sqrt p/25,\qquad n=fp.
$$
Let $R_i$ be the three signed ratios of [the anharmonic test](R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles.md) as modular functions in the complex elliptic source with the full graph and binary marking. **Theorem (proved).** For every sufficiently large $p$, **simultaneously for all $a\in\mathbf C^\times$**, every ordered pair quotient $R_i/R_j-a$ has a simple zero in the interior of the marked elliptic modular curve. In particular no such shift is a $d$th power, $d>1$, in the union of the elliptic torsion-level function fields, even over algebraically closed constants. Products with distinct shifts have the corresponding independent power classes, by the valuations at these simple zeros. This is a function-field assertion and makes no claim that the value cannot become a power at a particular arithmetic point.

The pair of abelian targets is related by a bounded-degree isogeny. Indeed reversing the third source slot identifies the two $p$-graphs and interchanges the scalar and negative scalar at $f$. From the common $p$ quotient each target is obtained by an isogeny of degree $f^2$. Factoring $[f]$ through one of these and composing with the other gives degree $f^6$. Thus this bounded correspondence does not force a shifted-power identity.

## 1. Choosing the cusp and reducing the binary shear

Call the marks $[0,0]$ and $[0,e_0]$ numbers 1 and 2, using the character basis of the scalar gluing. We prove the assertion for $R_2/R_1$. Any ordered pair can be put in these positions by the elliptic binary frame. Independently one may choose the matrix of the prescribed operator $u$ in the Tate frame to have diagonal zero and arbitrary lower-left entry $\gamma\ne0$, with upper-right entry $c/\gamma$ for $u^2=cI$. Indeed all such matrices belong to the same symplectic conjugacy class: the characteristic polynomial is irreducible and the determinant of the centralizer surjects by the nonsplit norm. The changes of the binary and $p$ frames are simultaneous by the surjective reduction of $\mathrm{SL}_2(\mathbf Z)$ onto full finite level. Thus these choices may be used in varying the elliptic source on a single connected marked component.

In the scalar gluing write $B$ for the adjugate binary matrix. Choose integers $k_0,s$ with $rk_0=nb-s$ and $|s|\le r/2$, and put
$$
  y=Y+k_0x,\qquad \alpha_p=s/r,\qquad h_p=Y-\alpha_p x,\qquad
                    \Lambda_p=fp/r^2.
$$
Then $B[x,y]/r=h_p^2+\Lambda_p x^2$. We have $625f\le\Lambda_p<2500f$. Fix an integer $m\ge1$ and choose
$$
               (2f\gamma)^{-1}=mr\bmod p .
$$
This is possible for all sufficiently large $p$ for each fixed $m$. Use a variable $\tau\in\mathfrak H$, with
$$
       Q=\exp(2\pi i fp\tau/r),\qquad T=\exp(2\pi i f\tau/r).
$$
At the two marks take lower index $\beta=0,1$ and $z=fk+z_1y$ with the even $z_1$ of the scalar gluing. Since $m r y=m r h_p+m n b x$, the angular factor in [the individual evaluation formula](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md) (2) is exactly $\exp(\pm 4\pi i m r h_p z/p)$: the removed term is an integral multiple of $2\pi i$. In particular the angular coefficient is small in both reduced directions. The two analytic series are
$$
 \theta_\beta^\pm=
 \sum_{x,Y,k\in\mathbf Z}(-1)^{\beta k}
   \exp\left(\pi i\tau(h_p^2+\Lambda_p x^2+z^2/r)
                       \ \pm4\pi i\,m r h_p z/p\right).
$$
By the common theta comparison in the individual evaluation formula,
$$
                    R_2/R_1=X_p^{16},\qquad
             X_p=\theta_1^+\theta_0^-/(\theta_1^-\theta_0^+).
$$

## 2. Poisson summation including all transverse terms

Suppose a counterexample sequence exists, with $p\to\infty$ and shifts $a_p\ne0$. Pass to a subsequence with $f,\mu,z_1$ fixed, $k_0$ fixed modulo $2f$, say $k_0\equiv k_*$, and
$$
          \alpha_p\to\alpha,\qquad \Lambda_p\to\Lambda,\qquad
                       a_p\to a\in\mathbf P^1(\mathbf C).
$$
For each fixed $m$, apply Poisson summation in $k$. Multiply each $\theta_\beta^\pm$ by the same nonzero sign-independent normalization
$$
             \frac{f\sqrt{-i\tau}}{\sqrt r}
               \exp\left(\frac{\pi i r\beta}{4f^2\tau}\right).
$$
The result is the sum over $x,Y\in\mathbf Z$ and $u\in\mathbf Z-\beta/2$ of
$$
 \exp\left(
   \pi i\tau(h_p^2+\Lambda_p x^2)
   +2\pi i u z_1(Y+k_0x)/f
   -\frac{\pi i r}{\tau}
      \left[\left(\frac u f\mp\frac{2mr}{p}h_p\right)^2
                              -\frac{\beta}{4f^2}\right]\right).       \tag{1}
$$
Indeed the sign $(-1)^{\beta k}$ changes the Fourier frequency to $u$; changing variables from $k$ to $z$ in its transform gives the indicated positive shift phase.

On any fixed compact subset of $\mathfrak H$ the absolute value in (1) is bounded by
$$
       \exp\left(-c(h_p^2+\Lambda_p x^2)-c r(u^2-\beta/4)
                                             +C_m|u h_p|\right).
$$
The pure quadratic term in $h_p$ in the last bracket of (1) has nonpositive real contribution; the mixed term is bounded as stated since $m r^2/(fp)=m/\Lambda_p$. Absorb $C_m|u h_p|\le c h_p^2/2+C'_m u^2$. Away from the minimal $u$, we have $u^2-\beta/4\gg u^2$. Their total is therefore $O_m(\exp(-c' r))$, since $h_p^2+\Lambda_p x^2\gg Y^2+x^2$ uniformly. The minimal frequencies are dominated by a summable Gaussian times a constant. Their quadratic correction from the bracket is $O_m(h_p^2/r)$ in the exponent, so tends to zero for each $x,Y$. All these estimates are uniform on the compact set.

Write $h=Y-\alpha x$, $z_0=z_1/(2f)$ and $w=m/(\Lambda\tau)$. For $\beta=0$ the normalized limit for both signs is
$$
                     H_0(\tau)=\sum_{x,Y} e^{\pi i\tau(h^2+\Lambda x^2)} .
$$
This is nonzero near $i$, by its positive value there. For $\beta=1$ the limits are
$$
 H_\pm(\tau)=2\sum_{x,Y}
  \exp\left(\pi i\tau(h^2+\Lambda x^2)
           +2\pi i z_0(Y+k_*x)\ \pm2\pi i w h\right).               \tag{2}
$$
Indeed the two minimal frequencies $u=\pm1/2$ agree after replacing $(Y,x)$ by $(-Y,-x)$. All limits are holomorphic locally uniform limits.

## 3. A second rescaling in the upper half-plane

Take $N\to\infty$ through positive multiples of $f$, and for each such $N$ take $m$ nearest to $\Lambda N$. Put
$$
        b_N=\sqrt{m/(\Lambda N)},\qquad
        \tau=i b_N+\xi/(2N),\qquad v=N(\tau+b_N^2/\tau) .
$$
Then $b_N\to1$, $v\to\xi$ on compact $\xi$-sets, and $w=-N\tau+v$. In the plus sum (2) shift $Y$ by $+N$, and in the minus sum by $-N$. Completing the square gives respectively the factors
$$
        2\exp(-\pi iN^2\tau+2\pi iNv\ \pm 2\pi i N z_0).
$$
They are equal because $f\mid N$. Removing them, the two series tend uniformly on compact sets to $F(\xi),F(-\xi)$, where
$$
 F(\xi)=\sum_{x,Y\in\mathbf Z}
       \exp\left(-\pi(h^2+\Lambda x^2)
                    +2\pi i z_0(Y+k_*x)+2\pi i\xi h\right).
$$
This follows by Gaussian domination after the shift. The order of limits throughout is important: one takes $N,m$ large and fixed for the chosen subsequence, and only then takes $p$ sufficiently large for the limits in §2.

## 4. Nonconstant limiting function and disjoint zero sets

The function $F$ is entire and
$$
 F(\xi+i)=\exp(\pi-2\pi i(z_0+\xi)) F(\xi).
$$
This follows by changing $Y$ by one. On $|\Im\xi|\le1/2$ the terms with $x\ne0$ have sum of absolute values at most
$$
 e^{\pi/4}\sup_{u\in\mathbf R}\sum_{Y\in\mathbf Z}e^{-\pi(Y+u)^2}
                  \sum_{x\ne0}e^{-\pi\Lambda x^2}<10^{-4},
$$
using $\Lambda\ge625f$. The $x=0$ series is $\theta(z_0+\xi,i)$ with $\theta(z,i)=\sum_{Y}e^{-\pi Y^2+2\pi i zY}$.

The zero lattice of this elliptic theta function is $\mathcal Z=(1+i)/2+\mathbf Z+i\mathbf Z$, all zeros simple. On the strip $|\Im z|\le1/2$, at distance at least $1/50$ from $\mathcal Z$, its absolute value exceeds $1/100$. To check the bound by the Jacobi product, the smallest candidate factor is $|1-\rho e^{2\pi i x}|$, $\rho=e^{-2\pi(1/2-|\Im z|)}$, $x=\Re z-1/2$. If $1/2-|\Im z|\ge1/80$ it is at least $1-e^{-2\pi/80}$. Otherwise $\operatorname{dist}(x,\mathbf Z)\ge1/80$ and it is at least $2\sqrt{\rho}|\sin\pi x|\ge4e^{-\pi/80}/80$. The remaining product is larger than $1/2$ by summing its deficits.

Since $\operatorname{dist}(2z_0,\mathbf Z)\ge1/17$, at least one of $z_0\pm\xi$ is at distance at least $1/34$ from $\mathcal Z$. Consequently $F(\xi)$ and $F(-\xi)$ have no common zero on the strip, hence none anywhere by the common vertical translation law. Also $F$ has a simple zero: apply Rouché's theorem on the circle of radius $1/50$ about $(1+i)/2-z_0$. The comparison with its $x=0$ series holds on this circle since both transform by the identical nonzero multiplier when shifting any point back into the strip. Thus the quotient
$$
                         G(\xi)=F(\xi)/F(-\xi)
$$
has a simple zero and a simple pole. In particular it is nonconstant.

## 5. Passing back to full elliptic level

By the classical ramification bound in Nevanlinna's second main theorem, a nonconstant meromorphic function on the plane has at most four totally ramified values, counting omitted values as well. See R. Nevanlinna, *Zur Theorie der meromorphen Funktionen* (1925), and the statement in R. Osserman, [*Mathematical Mapping from Mercator to the Millennium* (2004), Theorem 5](https://www.math.purdue.edu/~eremenko/dvi/osserman-merc.pdf). Thus if $a\ne0,\infty$ there is some sixteenth root $A$ of $a$ with a simple preimage under $G$. Choose sixteenth roots $A_p$ of $a_p$ with $A_p\to A$. If $a=0$, take a simple zero of $G$ as above and $A=0$. If $a=\infty$, apply the same argument to $G^{-1}$ and $a_p^{-1}$.

Take a small closed disk about the simple preimage where $F(-\xi)$ never vanishes and $F(\xi)-A F(-\xi)$ has exactly the one simple zero and is nonzero on the boundary, interchanging signs in the reciprocal case. By the convergence in §3 choose $N$ and its $m$ sufficiently large and fixed to preserve those conditions by Rouché, also ensuring $H_0\ne0$. By §2 the same zero count holds for $X_p-A_p$ for all sufficiently large members of the subsequence, with nonzero denominator, and with both $\beta=0$ factors nonzero. Since $A_p\ne0$ the zero is simple for $X_p^{16}-a_p$ as well and all four theta factors there are nonzero. The change of variable to the elliptic source parameter $fp\tau/r$ is locally invertible on this disk. This proves the assertion by contradiction. Further full torsion levels over the interior are étale, so their pullbacks preserve the order one at every point above such a zero.
