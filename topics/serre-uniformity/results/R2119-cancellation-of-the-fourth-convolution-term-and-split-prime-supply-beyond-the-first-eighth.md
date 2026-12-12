# Extending the sparse interval criterion to nine eightieths

**Theorem (proved).** The split prime conclusion of [the sparse eighth theorem](R2119-split-primes-just-above-the-square-root-when-the-first-eighth-is-sparse.md) still holds with $1/8$ replaced by $9/80$ in the primitive ideal supply hypothesis. In the notation of [the positive convolution theorem](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md) it suffices that every vague limit of $\nu_D$ vanish on $(0,9/20)$.

Use §1 of the sparse eighth theorem, with $9/80$ and $9/20$ in the two normalizations. Only the bounded $M_D$ case remains. All decimals below are exact rationals.

## 1. The convolution at 2

Set $r=9/20=0.45$. The bounded case gives

$$
 \mu=m\delta_0+g(t)\,dt,\qquad
 t\mu=\mu*(\psi\,dt),\qquad
 g=1\text{ a.e. on }(1,\infty),\qquad
 0\le\psi\le2,\qquad \psi=0\text{ a.e. below }r.
$$

As in the sparse eighth theorem, $m>0$ and for $f(t)=\psi(t)/t$ one has $\mu/m=\exp_* f$, with convolution exponential including the unit $\delta_0$. These identities may be used as finite series on any compact interval, since the density is supported in $[r,\infty)$. Convolution powers of order at least two are continuous, so $f$ has a continuous representative above 1, given by subtracting the higher powers from $g/m=1/m$.

Put $a=1/m$, $S=f\,1_{[r,1]}$, $J=\int S$, and write

$$
 B=\iint_{x+y<1} S(x)S(y)\,dx\,dy,\qquad T=S^{*3}(2).
$$

Then

$$
                        f(2)=a(1-J+B/2)+T/3.                    \tag{1}
$$

To verify this, let $V=\exp_*S$. At times up to 2, at most one factor of $f$ can come from $t>1$. Thus

$$
       f\,1_{(1,\infty)}
           =\big(a\,1_{(1,\infty)}-V|_{(1,\infty)}\big)
                                  *\exp_*(-S)
$$

on this range, with the unrestricted terms read as densities. At 2, the first term on the right contributes $a(1-J+B/2)$ since $3r>1$. In the second term only powers through order four can occur since $5r>2$. The orders one and two vanish at 2 by support. At order three the coefficient before the outer minus sign is $1/3!-1/2!=-1/3$, because any two of the three variables summing with the third to 2 have sum greater than 1 almost everywhere. At order four the coefficient is zero. Indeed average over subsets of the four variables with sum greater than 1; complementary subsets have the same sign, and exactly one member of each complementary pair qualifies except on a null set. The signed sum over all subsets is zero. This proves (1).

Let

$$
  w(x)=xS(x)/2,\quad s=\int_r^1 w,\quad
  l=\int_r^{1-r}w,\quad c=\int_{1-r}^1(1-w)=r+l-s .
$$

Thus $0\le w\le1$, $0\le l\le0.1$. Taking the right limit at 1 in the convolution exponential gives

$$
 a\le 2+\tfrac12 S^{*2}(1)
   \le 2+\frac{2l}{r(1-r)}
   \le 2+8.1l=:a_0.                                           \tag{2}
$$

If $1-J+B/2>0$ then (1) suffices. Otherwise $J\ge1$, and (1) remains a lower bound upon replacing $a$ by $a_0$.

## 2. The two overlap terms

As in the sparse eighth theorem, $xy+xz+yz\le4/3$ on $x+y+z=2$ implies

$$
 T\ge18\int_r^1\frac{w(x)}x
                         \int w(y)w(2-x-y)\,dy\,dx.
$$

For $x\le1-r$, the inner integral is over $[1-x,1]$, of length $x$. Reflection and $uv\ge u+v-1$ give the lower bound

$$
                    2s-x-2\int_r^{1-x}w(y)\,dy.
$$

For $x\ge1-r$, the interval is $[r,2-x-r]$, and the corresponding lower bound is

$$
                    2s-x+2\int_{2-x-r}^1(1-w(y))\,dy .
$$

Define

$$
 A=\iint_{\substack{1-r\le x,y\le1\\x+y>2-r}}w(x)(1-w(y))\,dx\,dy .
$$

Using $1/x\ge1$ in the positive correction, averaging $1/x$ and $1/y$ in the negative correction, and adding $a_0B/2$ from (1) gives

$$
 f(2)\ \ge\ (6s-a_0)(J-1)+12A-E,                              \tag{3}
$$

where

$$
 E=\iint_{\substack{x,y\ge r\\x+y<1}}
       (6(x+y)-2a_0)_+\frac{w(x)w(y)}{xy}\,dx\,dy .
$$

The two estimates needed for $E$ are

$$
 E\le \frac{(2-16.2l)l^2}{r^2}<0.023,\qquad
 E<0.0044+0.4(0.1-l).                                        \tag{4}
$$

For the first estimate both variables belong to $[r,1-r]$, and the cubic on the right attains its maximum at $l=4/48.6$. It is $<0.011$ for $l\le0.04$. For the second put $\lambda=0.1-l$, so $a_0=2.81-8.1\lambda$. Replacing $a_0$ by 2.81 in the positive part costs at most $16.2\lambda(0.1)^2/(2r^2)=0.4\lambda$. Write $z=x+y-2r$. The remaining integral is bounded by

$$
 \frac{1}{r(r+11/300)}\int_{11/300}^{1/10}(6z-0.22)z\,dz
                         <0.0044 .
$$

Indeed $xy\ge r(r+z)$ and the allowed interval for $x$ at fixed $z$ has length $z$.

For $A$ put $u=1-x$, $v=1-y$ and $h(u)=w(1-u)$ on $[0,r]$. We integrate $h(u)(1-h(v))$ over $u+v<r$, unchanged upon replacing $h$ by $1-h$. Take the choice with smaller mass $p=\min(c,r-c)$, and let its mass on $[0,r/2]$ be $b$. The lower square gives $b(r/2-b)$. On $u\ge r/2$ the inner integral is at least $(r-u-b)_+$; moving the mass $p-b$ to the right gives at least $(p-2b)_+^2/2$. Interchanging the variables and using the complementary function on the lower half gives at least $(2b-p)_+^2/2$ for the other triangle. Thus

$$
 A\ge b(r/2-b)+(p-2b)^2/2
   =p^2/2+(r/2-2p)b+b^2
   \ge p^2/2-(p-r/4)_+^2 .
$$

In particular, for $0\le c\le0.3375$,

$$
 12A\ge L(c):=
 \begin{cases}
  6c^2,&0\le c\le0.1125,\\
  -6c^2+2.7c-0.151875,&0.1125\le c\le0.3375 .
 \end{cases}                                                   \tag{5}
$$

## 3. Finishing the inequalities

Replacing $w$ on $[r,1-r]$ by 1 and moving the mass on $[1-r,1]$ as far left as possible gives

$$
 0\le J-1\le 2\log\!\frac{1-c}{r}-1-\frac{2\lambda}{1-r}
       \le U(c)-\frac{2\lambda}{1-r},
 \quad
 U(c)=0.5971-2c-c^2-\tfrac23 c^3 .                            \tag{6}
$$

Here $2\log(20/9)-1<0.5971$ and the cubic is the upper Taylor bound for $2\log(1-c)$. In particular $c\le1-r\sqrt{\mathrm e}<0.26$. In the reverse direction, moving the high interval mass to the right gives

$$
 J-1\ge 2\log\!\frac{1}{1-r+c}-1+\frac{2l}{1-r}
       \ge 0.19-3.64c+3.63l .                                 \tag{7}
$$

The two elementary logarithm bounds can for example be checked from
$\log x=2\sum_{j\ge0} t^{2j+1}/(2j+1)$, $t=(x-1)/(x+1)$, bounding the tail geometrically after ten terms.

Set $g_0=a_0-6s=6c-0.49-2.1\lambda$.

**Case $g_0\le0$.** For $0.067\le c\le0.26$, (5) gives $12A>0.023$, so (3) and (4) suffice. For $c<0.067$ we have $-g_0\ge0.49-6c>0$. If $l\le0.04$, then the first two terms in (3) are bounded below by

$$
           (0.49-6c)(0.19-3.64c)+6c^2>0.011 .
$$

If $l\ge0.04$, use instead

$$
           (0.49-6c)(0.335-3.64c)+6c^2>0.023 .
$$

Both bounds follow by minimizing the indicated quadratics. They exceed the respective error bounds in (4).

**Case $g_0>0$.** By (6),

$$
 g_0(J-1)\le (6c-0.49)U(c)
         -\lambda\left(2.1U(c)+\frac{2g_0}{1-r}\right).
$$

The parenthesis exceeds $0.4$. For $c\le0.17$ this follows from $2.1U(0.17)>0.4$; for $c\ge0.17$ use $g_0\ge6(0.17)-0.49-0.21=0.32$. It suffices by (3)–(5) to check

$$
           R(c):=L(c)-(6c-0.49)U(c)>0.0044,\qquad
                              0.49/6<c<0.26 .
$$

For $c\le0.1125$, $R''>0$ and $R'(0.1125)<0$ using the first piece, so the minimum there is at the right endpoint. On the second piece, $R''\ge12$ since $U'\le-2$ and $U''<0$. Direct rational substitution gives

$$
           R(0.136)>0.0049,\qquad |R'(0.136)|<0.01 .
$$

The quadratic lower Taylor bound thus gives $R(c)>0.0049-0.01^2/24>0.0044$ on the entire second piece, including the shared endpoint.

This proves $f(2)>0$ in every case. The compact exhaustion argument and the return to rational primes are exactly those of the sparse eighth theorem.

In particular, take an actual sequence of [enhanced products](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) with $P=D^{\theta+o(1)}$ and $\theta>1/4$. The argument of §5 of the sparse eighth theorem now forces positive limiting prime mass on $(0,9/20)$ in every subsequential vague limit. The conclusion concerns the same Cartan field as the actual primes making up $P$. The remaining case allows initial mass arbitrarily near zero and the convolution logarithm need not truncate there.
