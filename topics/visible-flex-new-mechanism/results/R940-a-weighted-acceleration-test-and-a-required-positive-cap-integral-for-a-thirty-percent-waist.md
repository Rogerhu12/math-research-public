# A weighted acceleration test and a required positive cap integral for a thirty percent waist

**Proved.** In the [three-mirror setting of the long-axis bound](R940-a-single-nonsteepening-negative-waist-with-one-rim-shear-sign-cannot-reach-thirty-percent-on-the-axes.md), suppose only $C^2$ regularity of the embedding and intrinsic radius, with the same single negative belt and positive cap. Use unscaled lengths in this statement. Let $S$ be the meridian arclength of the belt from the waist, $L$ that from waist to pole, $a,c$ the long and short half-widths at the waist, $r=D/10$ the required reach. Write $\alpha$ for the signed turning angle of the long meridian from the upward direction, positive toward the polar axis, and $\epsilon=-\alpha(S)$.

If $a-c\ge3r$ and
$$
       \int_0^S(1.23-.23s/S)R''(s)\,ds
                              \le1.112\, S R''(0),                           \tag{1}
$$
then $\cos\epsilon\ge13/20$ and the following excess is necessary:
$$
 \begin{aligned}
    C&=\frac{(R'(S)-\sin\epsilon)_+}{\cos\epsilon},\\
    \mathcal P&=\int_S^L
             \big(\sin\alpha+R'-C\cos\alpha\big)_+\,ds
                                  >.012\,r .                                 \tag{2}
 \end{aligned}
$$
There is no sign assumption on the mixed entry $m$ of $dN$. For a $C^4$ open cap the earlier condition $m\le0$ on the parabolic rim between the two axes forces $\mathcal P=0$. Thus (1) and that rim sign exclude the required opposed-axis movement even for profiles where $R''$ has large local peaks. The integrated test and the previous pointwise test are complementary. The weight in (1) has average $1.115$.

Here is another version of (2) that uses the angular rate $n$ on the long meridian. Put $k=\alpha'$, denote height on the meridian by $z$, and let $H=z(L)$. Under the same hypotheses we must have
$$
         \int_S^L k\,\frac{H-z}{\cos^2\alpha}
                       (1-R n\cos\alpha+R'\sin\alpha)_+\,ds > .012\,r .     \tag{3}
$$
Indeed on the open cap, $k>0$ and $\cos\alpha>0$. The derivative of $(\sin\alpha+R')/\cos\alpha$ equals $k(1-R n\cos\alpha+R'\sin\alpha)/\cos^2\alpha$. Bound the positive change from its starting value by the integral of the positive derivative, multiply by $\cos\alpha$, and exchange the two integrations of nonnegative functions. This bounds $\mathcal P$ from above by the left side of (3).

## Two moments on the belt

For the proof measure all lengths, including $\mathcal P$, in units of $r$. Use the notation and the elementary inner-center estimates of the [previous calculation](R940-a-single-nonsteepening-negative-waist-with-one-rim-shear-sign-cannot-reach-thirty-percent-on-the-axes.md):
$$
 \begin{gathered}
   X=a-1,\quad Y=c-1,\quad 3+Y\le X\le4,\quad 0<Y\le1,\quad
   J=16-X^2,\quad S\le\sqrt J,\quad H\le5,\\
   U=R(0)>1,\quad B=|K(0)|\le 2/19,\quad p=R'(S)>0,\quad t=p/U .
 \end{gathered}
$$
All these bounds precede the use of either acceleration or shear sign in that calculation. Put
$$
        e=\frac{R(S)-U}{pS},\qquad
              G=\frac{1.112 B}{1+.23 e},\qquad V=t/G .
$$
We have $0<e<1$ by monotone increase of $R'$ from zero to $p$. By integration by parts the left side of (1) is $p(1+.23e)$, so $V\le S$. At every point in the belt,
$$
         0\le R'(s)/U\le t\le GS,\qquad
         \sin(-\alpha(s))\ge\lambda R'(s)/U,\qquad
                 \lambda=\frac{1-JG^2/6}{1+JG/4}.                          \tag{4}
$$
For the second bound use the weighted Cauchy estimate from the previous calculation,
$$
      -\alpha(s)\ \ge\ \frac{R'(s)/U}{1+s R'(s)/(4U)}.
$$
Its proof uses only $R''\ge0$, the curvature bound from reach and the integral of $R'(v)(R'(s)-R'(v))$ for $0\le v\le s$. The right side is at most $G\sqrt J$, so the Taylor lower bound for sine gives (4). No shorter subinterval has been assumed to satisfy (1).

At the end of the belt the two coordinates of the long meridian's inner center are bounded below by
$$
             X+\lambda^2t^2/2+\lambda e t S,\qquad
                          S+(X-2)\lambda t/2 ,
$$
using (4) in the horizontal integral and the previous estimate (3) vertically. Therefore
$$
       V^2\le\frac{J}{X((\lambda G)^2+2e\lambda G)
                                      +(1+(X-2)\lambda G/2)^2}.             \tag{5}
$$
As before we used $S\ge V$ and the center's squared norm at most $16$.

## Charging the remaining width to the cap

The whole long meridian gives, with no assumption about rim data,
$$
 \begin{aligned}
  X+1-U
    &=\int_0^L (\sin\alpha+R')\,ds\\
    &\le (U-\lambda)e t S+
                     (p-\sin\epsilon)_+(5/\cos\epsilon-S)+\mathcal P .
 \end{aligned}
$$
The bounds (5) and the waist length estimate below give $p=U G V<1$ as also explicitly checked by the script. Thus the second term can only increase on replacing $\sin\epsilon$ by $\lambda t$. Indeed on its positive part the derivative in $\epsilon$ is $S\cos\epsilon-5(1-p\sin\epsilon)/\cos^2\epsilon<0$, as shown previously. At the lower value $p-\lambda t=(U-\lambda)t>0$. Substituting $t=GV$ and $S\ge V$ gives
$$
    -\mathcal P\le U-X-1+
      (U-\lambda)G\left(
               \frac{5V}{\sqrt{1-(\lambda GV)^2}}-(1-e)V^2\right).          \tag{6}
$$

## Finite upper bound

The [integer script](../scripts/r940_bound_the_long_axis_using_only_two_integrals_of_the_negative_belt.js) runs in Node with no dependencies. The two waist variables $y=X-3$ and $\xi=(X^2+y^2)/(2y(B^{-1}-1))$ lie in $[0,1]$, by the two moment estimates of the previous calculation. Use its equations (8) and (9) and the same outward rounding for
$$
       X=3+y,\qquad B=\frac{2\xi y}{X^2+y^2+2\xi y},\qquad
       U\le 1+\frac2\pi H_0\frac{\arcsin z_0}{z_0},\qquad
       H_0=X+(1-\xi)y,\quad z_0=\frac{B H_0}{1-B}.
$$
The last quotient takes value one at zero. Divide each of $y,\xi$ into 512 equal intervals and bound $e$ on $[e_0,e_1]$ by adaptive subdivision of $[0,1]$ to at most seven levels. Bounds for $G$ use both endpoints in decreasing order of $e$. For the upper bound $\bar V$ of (5) use upper $J$ and lower $X,e,\lambda,G$ in the appropriate positions. The program checks $\bar V<3$, $\lambda>0$ and $\bar U\bar G\bar V<1$.

With $T=(\bar G\bar V)^2$ set $F=1+T/[2(1-T)]$. An upper bound on the bracket in (6) is the maximum of
$$
                      5F v-(1-e_1)v^2,\qquad 0\le v\le\bar V .
$$
If $2(1-e_1)\bar V\le5$ take the right endpoint. Otherwise use the unconstrained maximum. In (6) take upper $U,G$ and lower $X,\lambda$. Every operation uses integer upper or lower bounds in units of $2^{-44}$. The 476930 final boxes give an overall upper bound of $-211112395589/2^{44}<-.012$ for the right side, proving (2).
