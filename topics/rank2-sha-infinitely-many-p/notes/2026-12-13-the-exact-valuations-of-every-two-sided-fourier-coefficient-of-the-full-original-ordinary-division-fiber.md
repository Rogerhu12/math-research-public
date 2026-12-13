# The exact valuations of every two-sided Fourier coefficient of the full original ordinary division fiber

Let $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$. There is a fixed refinement of the strong split ray and one fixed torsion point $U$ of order prime to the old data with the following property. For every sufficiently large prime $p=\pi\bar\pi$ on this ray, every $b\ge1$, and the [actual integral numerator](2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md) $Y_{p^b}\in A(L_{p^b})$, take **any** $Q$ with $[p^b]Q=Y_{p^b}$. Put
$$
   H_1=A[\pi^b],\quad H_2=A[\bar\pi^b],\quad
   R_f(\chi_1,\chi_2)=
     \sum_{T_1\in H_1,\,T_2\in H_2}
         \chi_1(T_1)\chi_2(T_2) f(Q+U+T_1+T_2)
$$
for $f=x$ of weight $w=2$, or $f=y$ of weight $w=3$. Write $\operatorname{ord}\chi_i=p^{j_i}$, allowing $j_i=0$. At the place $\pi$ where $H_1$ is connected and at the place $\bar\pi$ where $H_2$ is connected, respectively, **all** these genuine sums satisfy
$$
  v_\pi R_f(\chi_1,\chi_2)=w(b-j_1)+j_1,\qquad
  v_{\bar\pi}R_f(\chi_1,\chi_2)=w(b-j_2)+j_2,                         \tag{1}
$$
with $v(p)=1$ and at every extension of the indicated place. This includes every point in the full original ordinary division fiber and every pair of characters, irrespective of the unknown native denominator.

In particular every resolvent is nonzero. Over $F=K(A[p^b],U)$ its conjugation under $G_F$ is the inverse character of the actual Kummer translation of $Q$. Dividing the resolvent by $\pi^{w(b-j_1)+j_1}\bar\pi^{w(b-j_2)+j_2}$ yields an explicit element which is a unit at both study places, has a $p^b$-th power in $F$, and detects exactly the corresponding character quotient of the original division field over $F$. The defining characters take values in $F$ by the Weil pairing. This construction provides nonzero scalar representatives even for the trivial Kummer character.

## A fixed translation valid at every depth

Choose a rational prime $\ell\ge7$ outside the old ramification, a primitive $U\in A[\ell]$, and require arithmetic Frobenius on $A[\ell]$ at both places over $p$ to act by the scalar $2$. This is obtained by prescribing the strong-ray generator of the split prime to be $2$ modulo $\ell\mathcal O_K$, in addition to the old conditions. The conjugate generator then has the same residue. The CM principal-ray description and Chebotarev give a positive-density refinement. In particular $p\ne\ell$. The ratio extension $L_{p^b}/K$ is totally ramified at each study place since the local unit group at that place maps onto the entire projective ratio group. Thus the reduction of $Y_{p^b}$ at either place is defined over $\mathbf F_p$.

Put $P=Q+U$. The reduction of $[p^b]P$ satisfies
$$
                 (\operatorname{Fr}_p-1)\overline{[p^b]P}
                                      =[p^b]\bar U ,
$$
which has exact order $\ell$. In particular $\overline{[p^b]P}$ has order divisible by $\ell$. Every partial isogeny multiple of $P$, and every translate used below by a $p$-power torsion point, also has reduction of order divisible by $\ell$. At every such point $x$ and $y$ are regular units, since their poles and zeros have order dividing $1$, $2$ or $3$.

## The primitive connected coefficient on the special fiber

At an ordinary study place write $M=p^j$, $j\ge1$. After unramified base extension the connected kernel of order $M$ in the ordinary curve is the multiplicative-type group scheme $\mu_M$: its Cartier dual is étale and becomes constant over the strict henselian base. Fix compatible multiplicative coordinates on the ordinary formal group, over the completed maximal unramified base as needed. On the geometric special fiber this identifies the formal group with $\widehat{\mathbf G}_m$. At a point $Z$ with all relevant translates away from the pole, translation by $\mu_M$ decomposes the integral function into characters. In characteristic zero its coefficient of weight $i$ is exactly $M^{-1}$ times the corresponding Fourier sum (up to the choice of reciprocal character). This coefficient is integral and reduces to the weight-$i$ projection for the group scheme in characteristic $p$. Indeed the coaction takes values in the free algebra with basis $1,t,\ldots,t^{M-1}$, $t^M=1$, and evaluation at all characteristic-zero roots yields this Fourier inversion. Regularity can be checked on the formal neighborhood of the reduction of $Z$.

Denote the resulting special-fiber rational functions by $x_i,y_i$. They are regular on $A\setminus\{O\}$ because this open is stable under infinitesimal translation. At the origin choose the multiplicative formal coordinate $t=1+z$. The invariant differential is a nonzero scalar times $dt/t$. The principal part of $x$ is
$$
                             c\,t/(t-1)^2,\qquad c\ne0.
$$
Indeed $x$ has a double pole, and the residue of $x\,dt/t$ is zero since that differential has no other pole on the projective elliptic curve. The regular remainder has regular weight projections. This follows also from the free decomposition of $k[[z]]$ in the basis $t^i$ over $k[[z^M]]$ on the special fiber with algebraically closed constant field $k$. In characteristic $p$ one has
$$
       t(t-1)^{M-2}=-\sum_{i=1}^{M-1} i\,t^i ,
$$
by differentiating the geometric sum $(t^M-1)/(t-1)$. The denominator $t^M-1=z^M$ is invariant. Therefore each $x_i$ with $p\nmid i$ has a unique pole of order exactly $M$ at $O$. The relation $dx=2y\,\omega$ for the invariant differential $\omega$ shows that $y_i$ is a fixed nonzero scalar times $i x_i$. It has the same pole for these primitive indices.

At any geometric point, a local parameter obtained by translating the multiplicative parameter gives the weight-$i$ Laurent subspace $t^i k((z^M))$. Every zero of $x_i$ has order a multiple of $M$. Its pole degree being $M$, there is exactly one zero, of multiplicity $M$. The principal-divisor class shows that this zero belongs to $A[M]$. The same holds for $y_i$. It follows that at any reduction having a nonzero $\ell$-primary component the normalized primitive connected coefficient is a unit for **each** primitive character. For $j=0$ the needed coefficient is $f$ itself and its unit property was checked above.

## Taking both ordinary directions with their actual characters

Work at $\pi$. First sum over the kernel of $\chi_1$, of size $p^{b-j_1}$. By the exact distribution of the two [affine coordinates](2026-12-13-both-affine-coordinates-give-normal-bases-on-the-distinguished-orbit-of-the-original-mixed-division-fiber.md), this introduces the scalar $\pi^{w(b-j_1)}$, sends $P$ through $[\pi^{b-j_1}]$, and leaves a primitive connected character of order $p^{j_1}$. It simply permutes the étale group and transports its character. Divide the remaining connected sum by $p^{j_1}$, obtaining the integral projection just proved. The current valuation lower bound is $w(b-j_1)+j_1$.

It remains to show that the ensuing full étale sum is a unit. Reduce the integral projections modulo the maximal ideal. All values of the transported étale character become $1$, because they too are $p$-power roots of unity. The resulting sum now agrees modulo that ideal with the sum using the trivial étale character already in characteristic zero, taken **after** the connected normalization. For that sum, the full étale trace commutes with the connected projection. The exact coordinate distribution removes it by applying $[\bar\pi^b]$ and multiplying by $\bar\pi^{wb}$, a unit here. This isogeny merely permutes the primitive connected characters. The remaining normalized primitive coefficient is a unit by the special-fiber calculation, since the new center still has the specified $\ell$ component. This proves the first equality in (1). Interchanging the places and the two kernels proves the second.

For comparison, on the distinguished one-sided native orbit of size $p^k>1$ alone one may use the same $U$. Its center after the one-sided isogeny lies in $L_{p^b}$, so the same residue argument applies with $p^b$ replaced by the isogeny of norm $p^k$. The valuation of an order-$p^j$ resolvent is $w(k-j)+j$ on the connected side and zero on the étale side. The determinant of that conjugate matrix is a unit on the étale side and has connected valuation exactly
$$
                    k p^k+(w-1)\frac{p^k-1}{p-1}.
$$
Thus its conjugates give an integral normal basis of the local splitting algebra over the completion of $F$ on the étale side, also when the local algebra is split. Formula (1) itself holds even when the native denominator is one. Its explicit valuations give no positive lower bound for the order of the native Kummer character.
