# A primitive double Steinberg component at the two fixed primes over 137

**已证明。** 在同时惰于 $K,I$ 的辅助射线上，固定 $137$ 的两处均投到有限 Steinberg 表示以后，实际完整二阶矩仍是单位。甚至只需固定一条端线的 $136^2$ 对剪切函数，就至少有一对给出单位，且可沿无穷研究素数固定这一对。原目标正好是同一张表的二次字符加权和；本定理确定其无权和，不断言这个不同的加权和非零。

Let $r=137$, $k=\mathbf F_r$, $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$ and $H=KI$. Use any sufficiently large study prime of the [double inert comparison](R1082-the-two-genus-rows-of-one-quartic-katz-measure-at-the-doubly-inert-ring-prime.md) and $m=p^a$, $a\ge1$. Choose $q$ in its simultaneous Chebotarev set. Use the original group $C=\langle Z\rangle$, angular digit, full $q$-Hall trace and horizontal elliptic $32$ flag. Let $R=\mathcal O[C]$, where the coefficient ring can also contain the roots of unity of order $136$. At each of the two primes of $K$ over $r$ order the two primes of $H$ above it. This gives coordinates $(u,v;u',v')\in k^4$ in $\mathcal O_H/r$. The boundary character without the fixed genus or moving angular factor is $\lambda=(\bar\psi\circ N_{H/I})^{-1}$. Write $K^{\min}_q$ for its angular array at the Gaussian tame modulus times the two primes above $q$, using Hida–Tilouine's standard measure. The previous comparison at the minimal modulus gives
$$
 K_q^{\min}\equiv V A_{q,1}^2\pmod {mR},\qquad
 V\in R^\times,\quad \operatorname{aug}A_{q,1}=0,\quad M_1(A_{q,1})\in\mathcal O^\times.       \tag{1}
$$
Indeed the full modulus version differs by the four omitted Euler factors at $137$, each a unit; $K_0/B_0$ is a unit by the [direct fixed calibration](R1082-the-quartic-katz-calibration-is-a-unit-multiple-of-the-actual-fixed-elliptic-square.md). In particular the complete quadratic moment of (1), evaluated modulo $p$, is nonzero and its zero and first terms vanish there.

## The finite linear functional, including the axes

For use with a test $w:k^4\longrightarrow\mathcal O$, one needs its value also on the strata where a prime over $r$ divides the ideal. We define an integral $R$-valued functional $D_q(w)$ on this entire space. The definition again works with any of the interpolating classical characters in place of $\lambda$. It uses only genuine ray measures at levels dividing the one full marked modulus and explicit ideal translations.

The class number of $H$ is one. Average $w$ under the image of $\mathcal O_H^\times$ in $(k^\times)^4$. Its order divides $136^4$, prime to $p$; the original angular digit and ideal Hecke character are unaffected by changing a generator by a global unit. Each subset $J$ of the four primes indexes the stratum where precisely the coordinates in $J$ are nonzero. On this stratum expand the averaged function in characters $\xi$ of $(k^\times)^J$ using its finite Fourier transform. The denominators divide $136^4$. Every character with nonzero coefficient kills the image of the global units. It defines a genuine finite Hecke character $\xi$ on ideals of $H$ prime to the primes in $J$, by evaluating the residue character at a generator. It is unramified at the primes outside $J$, so its ideal value there is defined.

For this one character on the stratum $J$, use the standard Katz measure twisted by $\lambda\xi$ at the full moving and Gaussian modulus enlarged by precisely the primes in $J$. Write
$$
       z_{\mathfrak R}=Z^{-d_q(N_{H/K}\mathfrak R)}
              \quad(\mathfrak R\mid r).
$$
Multiply that measured polynomial by
$$
                \prod_{\mathfrak R\notin J}
                       (\lambda\xi)(\mathfrak R)z_{\mathfrak R} .                       \tag{2}
$$
Sum with the Fourier coefficients. All the factors in (2) are $p$-integral. The reason for the positive power in (2) is the condition that precisely these coordinates vanish. In the absolutely convergent ideal series, divisibility by $\mathfrak R$ removes one copy of that prime from each ideal and contributes its Hecke value and its actual angular translation. Requiring a coordinate in $J$ to be nonzero instead omits that prime's Euler factor. These identities extend first to the critical complex values by meromorphic continuation. On the $p$-adic side (5.6a) has the prescribed deletions for every tame conductor dividing the modulus, including the characters imprimitive at members of $J$. The $\mathfrak R$-values in (2) at the positive weights interpolate to the displayed boundary factors along the common progression. This verifies the functional on every stratum, without constructing any test by a division by $q+1$. The unchanged periods and study factors use one common frame. [Hida–Tilouine, Theorem 5.1, (5.6a)](https://www.numdam.org/item/10.24033/asens.1671.pdf).

In particular for any pattern of coordinatewise zero/nonzero restrictions with no residue character, $D_q$ is $K_q^{\min}$ times the product of $t_{\mathfrak R}=\lambda(\mathfrak R)z_{\mathfrak R}$ at each coordinate required zero and $1-t_{\mathfrak R}$ at each required nonzero. Leaving a coordinate unrestricted gives $1$ there. For a weight supported on the four nonzero coordinates whose character is the product of the four quadratic characters, $D_q$ is exactly $K_{q,\gamma}$ on the original fully marked modulus: on a principal ideal the product is $\chi_r(N_{H/\mathbf Q}(y))$. The two identifications are equalities of $R$-valued functionals on the specified masks. They do not identify the original $137$-genus with an arbitrary change of coordinates.

## The two one-ended shears

Let $\chi$ be the quadratic character of $k^\times$, extended by zero at zero. On $k^2$ define
$$
            f_t(u,v)=\chi\big(u(u+t v)\big),\qquad t\in k^\times .
$$
It vanishes at the origin, is constant under simultaneous scalar multiplication, and descends on the punctured plane to $\mathbf P^1(k)$. At $\infty=(1:0)$ it is $1$ and its sum over the finite affine line is $-1$: the sum of $\chi(z(z+t))$ is $-1$ by completing the square, or counting the factorizations $(2z+t-2w)(2z+t+2w)=t^2$. Thus every $f_t$ is in the sum-zero subspace of $\mathcal O[\mathbf P^1(k)]$. The original $\chi(uv)$ is also there. This subspace modulo $p$ is the Steinberg representation of $\mathrm{PGL}_2(k)$; alternatively its irreducibility follows from two-transitivity and the fact that $p\nmid r(r-1)(r+1)$. The test $f_t$ is the elementary shear of the original character fixing the line $u=0$.

Averaging over just these shears gives the exact functions
$$
 \frac1{r-1}\sum_{t\in k^\times} f_t(u,v)
   = \mathbf1_{u\ne0,v=0} -\frac1{r-1}\mathbf1_{uv\ne0},
 \qquad
 \sum_{t\in k^\times}\chi(t) f_t(u,v)=-\chi(uv).                 \tag{3}
$$
For the right identity on $uv\ne0$ put $b=t v/u$ and use $\sum_b\chi(b(b+1))=-1$. On either axis the character-weighted sum vanishes. Both averages commute with the subsequent unit averaging in $D_q$.

In one ordered pair of primes write $t_1,t_2$ for their two Euler monomials. Applying the first identity of (3) in that pair gives
$$
           (1-t_1)t_2-\frac{(1-t_1)(1-t_2)}{r-1}
                =\frac{(1-t_1)(r t_2-1)}{r-1}=:E_{\rm sh}.
$$
At angular augmentation the two primes of a pair lie over conjugate Gaussian primes, so $\operatorname{aug}(t_1t_2)=r^{-1}$. Thus
$$
         \operatorname{aug} E_{\rm sh}
          =\frac{(1-\operatorname{aug}t_1)^2}
                 {(r-1)\operatorname{aug}t_1}\in\mathcal O^\times.
$$
Indeed $\operatorname{aug}t_1$ is the inverse of a conjugate primary Gaussian generator $\pi$ of norm $137$, and $|N(1-\pi)|$ is a nonzero even integer at most $163$, prime to every $p>137$. This works for either ordering in each of the two pairs. All the fixed monomials are retained at nontrivial angles.

Write $L_m$ for the earlier integral centered quadratic functional and define the $136$ by $136$ table
$$
      b_{t,t'}=L_m D_q\!\left(f_t(u,v)f_{t'}(u',v')\right).
$$
The unweighted sum divided by $136^2$ is exactly $L_m(E_{\rm sh} E'_{\rm sh}K_q^{\min})$. It is a unit by (1) and the two unit augmentations. The product of the two signs in the right identity of (3) gives
$$
       \sum_{t,t'\in k^\times}\chi(tt')b_{t,t'}=L_m(K_{q,\gamma}).                 \tag{4}
$$
These two assertions refer to the identical actual table. In particular a pair $(t,t')$ has a unit entry at each selected $q$ and $p$. For a fixed $p,a$, one of the finitely many pairs occurs for infinitely many such $q$. Taking $a=1$ and applying the same finite pigeonhole argument to the infinitely many allowed $p$ fixes a single pair with a unit entry at infinitely many $q$ for each of infinitely many $p$.

More symmetrically, the mean-zero function $\mathbf1_{uv\ne0}-(r-1)(r+1)^{-1}\mathbf1_{(u,v)\ne(0,0)}$ is in the same representation. Its Euler monomial is $(1-t_1)(1-t_2)-(r-1)(r+1)^{-1}(1-t_1t_2)$. At augmentation this equals $(4r-(r+1)a_r(f))/(r(r+1))$, with $a_{137}(E_1)=-22$ from the primary Gaussian generators $-11\pm4i$. Its numerator is $3584=2^9\cdot7$, so using this test at both primes gives another unit value in the same double Steinberg component.

The rank-two criterion still requires the specific weighted sum (4). A single genuine elliptic descending neighbor for the original toric character moves inside one split-torus orbit and scales that character by its value at the transport. The shears in (3) can contain other split-torus characters. Their analytically verified unit value supplies a nonzero linear functional on the double Steinberg component, not its value on that designated line.
