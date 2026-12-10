# R57.401. The two original signed integer roots are derivatives of fixed unary theta series

For $d=137,219$ write $d=b\ell$, where $(b,\ell)=(1,137),(3,73)$. Put
$$
 (\epsilon_1,\nu_1)=(0,1),\quad(\epsilon_3,\nu_3)=(1/2,2),\qquad
 h_1(m)=1,\quad h_3(m)=(-1)^m\left(\frac{2m+1}{3}\right).
$$
Write $\chi=(\cdot/\ell)$, $e_b(z)=\exp(2\pi i[b^{-1}z]_\ell/\ell)$ on $\mathbf F_\ell$, and choose a root $r^2=-1$ in that field. Define the real, even finite weight
$$
 v(x)=\ell^{-1/2}\sum_{\alpha\in\mathbf F_\ell^\times}
        \chi(\alpha)e_b\left(-r x^2/2+x\alpha+r\alpha^2/4\right).
                                                                    \tag{1}
$$
The square root of $\ell$ here is positive. For $t_m=m+\epsilon_b$, use its reduction modulo $\ell$ in $v$ and its ordinary real value elsewhere. The fixed unary theta series is
$$
 \Theta_d(x)=\sum_{m\in\mathbf Z} h_b(m)v(t_m)\exp(-\pi x t_m^2/d).
$$
With $x=(1-w)/(1+w)$, $C=\theta_3(1)$ and $\Phi$ as in R399, the following coefficients select **one signed sequence of integers**, with no prime-dependent choices:
$$
 Y_d(j)=
 \frac{d^{2j+1}\sqrt{\nu_b}}{C\Phi^j}(2j)!
      [w^{2j}]\frac{\Theta_d(x)}{\sqrt{1+w}},
 \qquad
 Y_d(j)^2=I_d(4j)\quad(j\ge0).                                       \tag{2}
$$
In particular $Y_d(0)=0$ and no subsequent term vanishes. This gives both original curves the analogue of the theta and eta formulas for their references in R399. The proof works on the full primitive marked sum, without a period comparison up to unknown scalars.

## 1. The finite factorization

For $H,Y\in\mathbf F_\ell$ define
$$
 A(H,Y)=\ell[H=Y=0]+\sum_{t\in\mathbf F_\ell}
            \chi(1+t^2)e_b(t(H^2+Y^2)/4).
$$
We claim
$$
 v(u)\overline{v(v')}=
  \frac1\ell\sum_{Y\in\mathbf F_\ell} A(u+v',Y)e_b(-Y(u-v')/2).         \tag{3}
$$
On the right the point term and the $t=0$ term give respectively $[u=-v']$ and $[u=v']$. The other terms, by the classical quadratic Gauss sum ($\ell\equiv1\bmod4$), give
$$
 \frac{\chi(b)}{\sqrt\ell}\sum_{t\ne0}
 \chi(t(1+t^2))e_b\left(\frac{t(u+v')^2-t^{-1}(u-v')^2}{4}\right).     \tag{4}
$$


On the left put the second summation index equal to $q\alpha$, $q\ne0$. One can insert $\alpha=0$ after this substitution since $\sum_q\chi(q)=0$. The phases are
$$
 -r(u^2-v'^2)/2+(u-qv')\alpha+r(1-q^2)\alpha^2/4.
$$
For $q=\pm1$ the linear Gauss sums give the two indicators above. Otherwise, after completing the square the phase is
$-r(u^2-v'^2)/2-(u-qv')^2/(r(1-q^2))$
and the character factor besides $\chi(b)$ is $\chi(rq(1-q^2))$. The substitution $t=r(1-q)/(1+q)$ gives exactly (4), including the character since $1+t^2=4q/(1+q)^2$; it omits $t=\pm r$ where the summand is zero. This proves (3).

Expression (4) is real by $t\mapsto-t$. Also $v(0)$ is real by $\alpha\mapsto r\alpha$ since $\chi(r)=1$ for $\ell\equiv1\bmod8$. It is nonzero: in the sum of powers of a primitive $\ell$-th root the coefficient at exponent zero is zero but at a represented nonzero exponent it is $2\chi(\alpha)$, whereas the only rational relation is the sum of all powers. Equation (3) with $v'=0$ proves reality of every $v(u)$. Replacing $r$ by $-r$ conjugates (1) by $\alpha\mapsto-\alpha$, so does not change the answer. Evenness follows by the same substitution.

## 2. Twisting the actual weight-one section

Write $E_b$ for the full weight-one lattice series in R389 and R399, with the plus dyadic marking. The two reference identities in R399 imply
$$
 E_b(ix)=c_b\sum_{H,Y\in\mathbf Z} W_b(H,Y)
                   \exp(-\pi x(H^2+Y^2)/(2b)),
$$
where
$$
 c_1=\pi/2,\quad W_1=(-1)^{HY},\qquad
 c_3=\pi/3,\quad W_3=(-1)^{H+Y+HY}(3[3\mid H,Y]-1).
$$
For the first identity split into even and odd $H$ as in R399 (3); for the second use R399 (5) and the signed even-even sublattice there. The formulas hold by continuation for $\Re x>0$.


For every $t\bmod\ell$ take a lift $T_t$ divisible by $4b$. The primitive twist is exactly
$$
 E_d(\tau)=E_b(\ell\tau)+\frac1\ell\sum_{t\bmod\ell}
                     \chi(1+t^2)E_b((\tau+T_t)/\ell).
$$
Indeed in the Gaussian lattice variable $m+n i$ the character $\chi(m^2+n^2)$ is the weighted sum of line indicators: the $n=0\bmod\ell$ line has weight 1, and $m=t n\bmod\ell$ has weight $\chi(1+t^2)$. At the origin these sum to zero since $\sum_t\chi(1+t^2)=-1$ (count the pairs $y^2-t^2=1$). The substitutions $n=\ell n'$ and $m=\ell m'+T_t n$ preserve the old labels since $\ell\equiv1\bmod4b$. In the regularization of R389 the dilation factors specialize at zero as in R399 (5). On inserting the two Gaussian formulas this becomes
$$
 E_d(ix)=\frac{c_b}{\ell}\sum_{H,Y\in\mathbf Z}
 W_b(H,Y)A(H,Y)\exp(-\pi x(H^2+Y^2)/(2d)).                             \tag{5}
$$
In the first term scale both indices by $\ell$; in the other terms the shift gives the phase $e_b(t(H^2+Y^2)/4)$ since $4b\mid T_t$.

## 3. Mehler with the same signs at every weight

Put $M_k=\sum_m h_b(m)v(t_m)e^{-\pi t_m^2/d}
 H_k(\sqrt{2\pi/d}\,t_m)$ with the Hermite convention of R399. Mehler's identity gives
$$
 \sum_{k\ge0}\frac{M_k^2}{2^k k!}w^k
  =\frac1{\sqrt{1-w^2}}\sum_{H,K'\in\mathbf Z}
  B_b(H,K')v((H+K')/2)v((H-K')/2)
     \exp\left(-\frac{\pi}{2d}(xH^2+K'^2/x)\right),
$$
where $H=t_m+t_n,\ K'=t_m-t_n$. In the finite $v$'s the halves are taken modulo $\ell$. Here $B_1=[H\equiv K'\bmod2]$; for $B_3$ one has
$
 [H\not\equiv K'\bmod2](-1)^{H-1}\chi_3(H+K')\chi_3(H-K')
$
with $\chi_3$ the Legendre symbol. These are just the images of the two reference weights under the sum and difference substitution.


Apply Poisson summation in $K'$ modulo $2d$. The prefactor is $1/(\sqrt{2d}(1+w))$. The finite sum at frequency $Y$ factors by CRT, since
$$
 e^{2\pi i YK'/(2d)}
       =e^{2\pi i YK'/(2b)} e_b(YK'/2)
$$
on reducing on the two factors ($\ell\equiv1\bmod2b$). The $2b$-sum is $W_b(H,Y)$, by the two elementary parity and ternary computations in R399. The $\ell$-sum is $A(H,Y)$ by Fourier inversion in (3) and reality. Thus (5) gives exactly
$$
 \frac{\sqrt d E_d(ix)}{\Omega(1+w)}
            =\frac{\nu_b}{C^2}\sum_k\frac{M_k^2 w^k}{2^k k!},           \tag{6}
$$
because $b\sqrt2 c_b/\Omega=\nu_b/C^2$.

Extract $w^{4j}$ by R391 (2) and $U=\sqrt{2\Phi}\,w$. This gives
$$
 I_d(4j)=\left(\frac{d^{2j+1}\sqrt{\nu_b}M_{4j}}
                           {C\,4^{2j}\Phi^j}\right)^2.
$$
Romik's elementary generating identity (27) as used in R399 now gives (2). Its signed root is an integer: it is real, and R399 already proves that its square is a square in $\mathbf Z$. Thus no possible nonrational square class or denominator remains.

## 4. The entire centered series and its scale

In fact the transform has no missing odd Taylor data. The finite transform satisfies
$$
 \ell^{-1/2}\sum_y v(y)e_b(xy)=v(x).
$$
To check this insert (1) and complete the square in $y$. The Gauss scalar is $\chi(-r/(2b))=1$ in both cases, since $(3/73)=1$. The new phase is $-r x^2/2-rx\alpha-r\alpha^2/4$; substitute $-r\alpha$ for the new variable. Hence $\Theta_d(1/x)=\sqrt x\,\Theta_d(x)$ by Poisson summation. For $b=1$ apply it modulo $\ell$. For $b=3$ apply it to the shifted lattice modulo $6\ell$. With frequency $k$ the phase is $\exp(2\pi i k(2m+1)/(12\ell))$. Since $73\equiv1\bmod12$ the old sum is
$$
 \sum_{m\bmod6} h_3(m)\exp(2\pi i k(2m+1)/12)
  =\begin{cases}0&2\mid k,\\2\sqrt3\,h_3((k-1)/2)&2\nmid k.\end{cases}
$$
The other sum is $\sqrt\ell\,v(k/2)$ by the finite transform. The Poisson prefactor besides $\sqrt x$ is $\sqrt d/(6\ell)$, canceling these constants, and $k^2/(4d)=t_{(k-1)/2}^2/d$ on the surviving frequencies.


Consequently the centered series is even and, setting $U=\sqrt{2\Phi}\,w$, we have the full identity
$$
 \frac{d\sqrt{\nu_b}}{C\sqrt{1+w}}\Theta_d(x)
       =\sum_{j\ge0}\frac{Y_d(j)}{(2j)!}
                           \left(\frac{U}{d\sqrt2}\right)^{2j}.          \tag{7}
$$
In particular the left side has a double zero at $U=0$ by R392 and no vanishing even coefficient after that. For the reference $b$, omit $v$ and replace $d$ by $b$ in the series and its scaling; R399 gives the corresponding $Y_b$. The quotient of their $2j$-th derivatives in $U$ is $Y_d(j)/(\ell^{2j}Y_b(j))$, whose square is $\ell^2 R_d(j)^2$. This supplies a fixed sign convention for the two original quotients *before* working at the study primes. It does not identify that convention with the analytic choice at 2, nor does it infer an ordinary or supersingular derivative from complex nonvanishing alone.
