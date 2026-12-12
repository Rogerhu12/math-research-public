# Many even minima and long free-theta depths in the actual negative genus

Let $p$ tend to infinity through actual exceptional primes and fix $1/4<u<1/2$. Put $X=p^u$. Take the profiles and depth $A_\lambda=(n+1+l_1)/2$ of the [swapped free ratio](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md).

**Theorem (proved).** On each actual threefold there are $p^{u+o(1)}$ distinct retained polarizations with binary minimum $r=2m$, $X<m\le2X$, $m$ odd, and
$$
                    A_\lambda\asymp p^{1-u}.                      \tag{1}
$$
The assertion is uniform in the elliptic curve. In particular the large depth does not require an extra splitting assumption about any small prime.

## 1. Primitive ideal counts and a genus restriction

Let $D=8p$, $K_*=\mathbf Q(\sqrt{-2p})$, $\chi=\chi_{-8p}$, $\xi=(\cdot/p)$, and $a=1*\chi$ the integral ideal counts in this auxiliary maximal order. On odd integers $\chi=\xi\psi$ with $\psi$ a primitive quadratic character of conductor eight, by quadratic reciprocity. Explicitly $\psi(n)=(-2/n)$ for $p\equiv1\bmod4$ and $(2/n)$ for $p\equiv3\bmod4$, on odd $n$. For $Y<p$, put
$$
        A_o(Y)=\sum_{\substack{m\le Y\\m\ {\rm odd}}}a(m),\qquad
        B_o(Y)=\sum_{\substack{m\le Y\\m\ {\rm odd}}}\xi(m)a(m).
$$
For any fixed $v>1/4$ there is a $\delta>0$ such that, uniformly at $p^v\le Y<p$,
$$
        A_o(Y)=\tfrac12 L(1,\chi)Y+O_v(Yp^{-\delta}),
       \qquad B_o(Y)=O_v(Yp^{-\delta}).                            \tag{2}
$$

For the first estimate use the Burgess hyperbola bound of [the positive convolution theorem, §1](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md) with any fixed exponent strictly between $1/4$ and $v$. Since $a(2m)=a(m)$, subtract the count up to $Y/2$. For the second sum the coefficients on odd integers are those of $\xi*\psi$, since $\chi(n)\xi(n)=\psi(n)$ for odd $n<p$. Choose $1/4<v'<v$ and cut the $\xi$ variable at $p^{v'}$. Up to the cut the inner $\psi$ sums cost $O(1)$ each by periodicity and nonprincipality. Above the cut sum over the other variable $d\le Y/p^{v'}$. The inner difference of initial odd $\xi$ sums costs $O((Y/d)p^{-\delta'})$ for some $\delta'>0$ by D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524), taking a sufficiently large fixed Burgess parameter. Subtract the even terms by halving each endpoint, which retains a fixed margin over $p^{1/4}$. This proves (2) after summing and reducing the saving.

Write $a_{\rm pr}(m)$ for the number of ideals of norm $m$ not divisible by any rational integer $>1$. Every integral ideal has a unique rational content, so
$$
          a_{\rm pr}(m)=\sum_{d^2\mid m}\mu(d)a(m/d^2).
$$
In the signed count on the present range $\xi(d^2)=1$. Apply (2) at $X/d^2,2X/d^2$ for odd $d\le p^\eta$, choosing fixed $\eta>0$ with $u-2\eta>v>1/4$. For larger $d$ the total error in either count is $O(Xp^{-\eta}\log(2X))$ by $a(n)\le\tau(n)$ and the elementary divisor sum. Thus for some $\delta''>0$
$$
 \sum_{\substack{X<m\le2X,\ m\ {\rm odd}\\\xi(2m)=-1}}
              a_{\rm pr}(m)
    =\frac{L(1,\chi)X}{4}
           \prod_{\ell\ {\rm odd\ prime}}(1-\ell^{-2})
                              +O_u(Xp^{-\delta''}).
$$
Here completing the absolutely convergent series costs $O(Xp^{-\eta}\log p)$ using the elementary upper bound for $L(1,\chi)$. Siegel's lower bound gives $p^{u+o(1)}$ in the two-sided exponent sense. Since each multiplicity is $p^{o(1)}$, there are $p^{u+o(1)}$ distinct such $m$.

## 2. The long direction in the period graph

For each such $m$ there is a square root of $-2p$ modulo $m$. Indeed an inert prime cannot divide the norm of a primitive ideal in an unramified quadratic extension, and $m$ is prime to $2p$. Take an even lift $s$ of the square root modulo $m$, up to sign with $0<s\le m$, using representatives modulo $2m$. The endpoints $0,m$ are impossible. Set
$$
        r=2m,\qquad t=\frac{2p+s^2}{2m}.
$$
This is a reduced positive binary Gram matrix with diagonal $r,t$ and off-diagonal $-s$, since $t\gg p/X\gg X$ for large $p$. It has determinant $2p$, $t$ odd, and its form is primitive (a common odd prime would divide the determinant twice). Its symbol is negative by $\xi(r)=-1$. The [exact genus-three spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) therefore gives an actual polarization for each such minimum, with inequivalent classes for different minima.

In the [period superbase, §1](R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md) the vector of norm $r$ is the even vector. The other two are odd since their norms are $t$ and $r+t-2s$. Thus
$$
                2n+1=t-s,\qquad \{2l_1,2l_2\}=\{s,r-s\}.
$$
Consequently $2n+1\asymp p/X$ and $l_1,l_2\ll X$, proving (1). The exclusions in the swapped free ratio theorem cost only $p^{o(1)}$ classes. Conversely the number of possible reduced forms at these minima is $O(Xp^{o(1)})$ by the square-root count modulo $m$. This proves the stated size.
