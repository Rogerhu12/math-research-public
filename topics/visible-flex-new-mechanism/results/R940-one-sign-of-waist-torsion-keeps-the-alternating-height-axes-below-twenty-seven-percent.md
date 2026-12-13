# One sign of waist torsion keeps the alternating-height axes below twenty-seven percent

**Proved.** Consider the [alternating-height symmetry](R940-a-waist-resonance-with-alternating-heights-and-two-arithmetic-gaps-on-a-thick-Airy-sphere.md) of an embedded $C^2$ sphere with metric
$$
             ds^2+R(s)^2d\theta^2,\quad -L\le s\le L,\quad
                        \theta\bmod 2\pi .
$$
Take $R$ even, $C^2$ and positive off the poles. The coordinate reflections in the vertical planes act by $\theta\mapsto-\theta,\pi-\theta$. The other symmetry is
$$
       X(-s,\theta+\pi/2)=B X(s,\theta),\qquad B(x,y,z)=(-y,x,-z).
$$
Assume $K=-R''/R<0$ on $0\le s<S$, $K>0$ on $S<s<L$. Assume reach at least $r=D/10$, where $D$ is the diameter.

Suppose the waist at $s=0$ projects regularly to a simple strictly convex horizontal oval of positive curvature, and the mixed entry $m$ of the outward normal derivative has one weak sign **on a quadrant of the waist**. Then the two axial waist heights differ by
$$
                             2h < .27 D .                                    \tag{1}
$$
Here $m$ uses the ordered orthonormal frame in increasing $s$ and $\theta$. The waist is a geodesic, so this sign condition also describes the sign of its torsion up to an orientation convention. Neither the open belt nor the cap nor their common rim needs a mixed-entry sign. The meridians need not be graphs over height. In particular the sign assumption on the waist holds for a vertical slope $b$ proportional to $\sin 2\eta$ in horizontal normal angle $\eta$, for any positive speed compatible with the symmetry.

The axial heights are one possible contribution to marked motion on this sphere. This conclusion does not bound changes of radius and height on other parallels, and it says nothing about a motion of the unmarked image.

## Data in the two meridian planes

Use $r$ as the unit of length until specified otherwise. Thus $D=10$. Identify the first quadrant by its positive $x,y$ coordinates and choose the upper pole to be the higher pole. Horizontal signs and the two material directions may be chosen accordingly. Put the lower of the two axial waist points on the positive $x$ axis in horizontal projection, so that
$$
       P_x=(a,0,-h),\qquad P_y=(0,a,h),\qquad
             P_N=(0,0,H),\qquad Z=H-1\le4 .
$$
If the heights agree there is nothing to prove. Off the poles the two meridian arcs lie on their respective positive radial half-planes from the waist to $P_N$, by reflection and injectivity. In outward radial and vertical coordinates write their tangents and exterior normals as
$$
       T_i=(-\sin\alpha_i,\cos\alpha_i),\qquad N_i=(\cos\alpha_i,\sin\alpha_i).
$$
Indeed the pole on the higher end of the vertical axis has exterior normal upward. A point of the surface on that axis must be fixed by both mirrors, hence is a pole. Reflection gives $T_i(L)=(-1,0)$.

Along each meridian the principal rates in the two material directions are $k_i=\alpha_i'$ and $n_i$ with $k_i n_i=K$. On both open positive caps $dN$ is positive definite. To see the sign choose a support direction off the normal images of the two poles and two zero circles, a set of spherical area zero. The support point must have $K>0$, and both caps are congruent. Along the waist the projected curvature hypothesis and the geodesic property give $n\ne0$: the horizontal component of the space curve's curvature vector in the horizontal normal direction is nonzero. The sign of $n$ is constant along the waist.

If that sign were negative, $k_i$ would be positive on both open intervals of each meridian. The two turns from the waist to the pole sum to $\pi$. In fact the closed section by the $xz$ plane is a simple regular curve, with left half the reflection of its right half. Its signed turn up the right half is $\pi$, by the turning theorem and the orientation at the top pole. Its lower right part is the vertical reflection of the upper $y$ meridian traversed in reverse, and contributes exactly the positive-$s$ turn of that meridian. Thus if both turns are positive they are each less than $\pi$. Both initial angles can then be chosen in $(-\pi/2,\pi/2)$ since they end at $\pi/2$ modulo $2\pi$. The outward normal points radially outward there, forcing $n_i>0$ by horizontal convexity, a contradiction.

Consequently $k_i<0$ in the negative belt and $k_i>0$ in the positive part. At the waist $N_i$ has positive outward radial component. By the combined symmetry we may take the initial angles
$$
                    \alpha_x(0)=-u,\qquad \alpha_y(0)=u,
                    \qquad |u|<\pi/2.
$$
For their continuous lifts the two terminal angles sum to $\pi$ and each equals $\pi/2$ modulo $2\pi$.

We prove two exclusions. For each of the pairs
$$
                  (h_0,J)=(1.35,\,2.7),\quad(1.5,\,2.2)                     \tag{2}
$$
the following conditions are incompatible:
$$
                         h\ge h_0,\qquad a\tan u\ge J .                      \tag{3}
$$
These exclusions use no torsion sign on the waist. Assume (3), so $u>0$. In what follows write $c=\cos u$, $b_*=\sin u$.

## How the waist enters

Here is why the first pair in (2) proves (1), and what the second pair requires in a search allowing both signs. Parametrize the waist quadrant by horizontal outward normal angle $\eta\in[0,\pi/2]$. With $e_\eta=(-\sin\eta,\cos\eta,0)$, write
$$
       X_\eta=w(e_\eta+b e_z),\qquad w>0.
$$
In this notation $b$ is the vertical slope and $w$ the **horizontal** speed. In particular
$$
   a=\int_0^{\pi/2} w\sin\eta\,d\eta,\qquad
   2h=\int_0^{\pi/2} w b\,d\eta,\qquad
   b(0)=b(\pi/2)=0,\qquad b'(0)=\tan u.
$$
The last equality follows by comparing the vertical and radial components of the curvature vector at $\eta=0$.

The fields here have enough regularity even for a $C^2$ surface. In the following formulas a prime means differentiation in $\eta$. Put $\beta=\arctan b$, $E=e_\eta\cos\beta+e_z\sin\beta$, $P=-e_\eta\sin\beta+e_z\cos\beta$. The normal to the surface is the opposite unit curvature direction of the waist, since $n>0$. It is
$$
            N=e_r\cos\zeta-P\sin\zeta,\qquad
           \tan\zeta=\beta'/\cos\beta,\quad |\zeta|<\pi/2,
$$
where $e_r$ is the horizontal outward normal. Thus $\zeta$ is $C^1$ by the regular normal-angle parametrization and the $C^1$ normal, so $b$ is $C^2$. The northward tangent is $T=e_r\sin\zeta+P\cos\zeta$. Taking the derivative of the displayed normal along the waist gives
$$
          m=-\frac{\zeta'+\sin\beta}{w\sqrt{1+b^2}}
            =-\frac{b''+b}{w(1+b^2+(b')^2)}.                               \tag{4}
$$
If $m$ has one sign, $b''+b$ must be nonpositive. Otherwise $b$ would be nonpositive by the Dirichlet Green function for $-\partial_\eta^2-1$ on $[0,\pi/2]$, whose positive kernel is $\sin(\min(\eta,v))\cos(\max(\eta,v))$. This would contradict $h>0$. If necessary the quadrant can be moved by the given symmetries, which preserve the property of having one sign. Now use
$$
   b(\eta)=\tan u\sin\eta+
              \int_0^\eta\sin(\eta-v)\big(b''(v)+b(v)\big)\,dv.
$$
This proves $2h\le a\tan u$ for a single sign, so the first exclusion proves (1). Even without a sign, if $2h\ge .3D$, the second exclusion requires, in the original length units,
$$
   \int_0^{\pi/2} w(\eta)\int_0^\eta
      \sin(\eta-v)\big(b''(v)+b(v)\big)_+\,dv\,d\eta > .08D .                \tag{5}
$$
This is a condition on the actual waist and can be imposed before solving for the two caps.

## The two inner centers

Return to units of $r$. A center $C=X-N$ of a unit inward ball is in a set of diameter at most eight. Indeed the inward balls belong to the compact body bounded by the surface, which has the same diameter as its boundary by maximizing linear functions. One can take the limit from radii below reach. At a meridian point write $C=(Y,V)$ in radial and vertical coordinates. Compare its center with its half-turn image and its image under $B$. This gives
$$
            |Y|\le4,\qquad Y^2+2V^2\le32,\qquad |V|\le4 .                    \tag{6}
$$
The center curve has velocity $(1-k_i)T_i$ and the reach bound gives $|k_i|\le1$. On the negative belt decompose its arclength measure as
$$
                    (1-k_i)\,ds=2(-k_i)\,ds+(1+k_i)\,ds .                  \tag{7}
$$
Both terms are nonnegative. The first measure is twice the decrease in angle. We call its displacement the required displacement. Any remaining displacement is the integral of the same unit tangent with respect to the second measure.

The $x$ center starts at $(a-c,-h+b_*)$. Consider two cases.

* If $\alpha_x$ does not reach $-\pi/2$ in the negative belt or at the rim, its radial velocity per unit center length is at least $b_*$ there. Thus
$$
                         a\le4+c-S b_* .                                    \tag{8}
$$
* Otherwise at its first $-\pi/2$ the required displacement adds $2c$ to the radial coordinate and the remaining part adds a nonnegative amount. Hence
$$
                            a\le4-c .                                      \tag{9}
$$

In either case $\alpha_x$ cannot decrease to $-3\pi/2$. If it did, at $-\pi$ the required displacement would bring the radial coordinate to $a+c+2$, leaving at most $2-a-c$ for the other part up to that station. On the angle interval $[-\pi,-u]$ the vertical component of a tangent is at most $\cot u$ times its nonnegative radial component. From $-\pi$ to $-3\pi/2$ the vertical component is nonpositive. Consequently at $-3\pi/2$ the center height is at most
$$
                     -h-2-b_*+(2-a-c)\cot u .
$$
This is less than $-4$. In fact $t=\cot u$ satisfies $t\le2/J$ by the radial bound, so $b_*=1/\sqrt{1+t^2}>.8$ for the first pair of (2) and $>.7$ for the second. Use $b_*\ge1-t^2/2$, $a\ge Jt$ and $c=b_*t$. The excess $h+b_*-2-(2-a-c)t$ is bounded below by
$$
             h_0-1-2t+(J+b_*-1/2)t^2,
$$
positive in both cases by these bounds. This contradicts (6).

The $y$ center starts at $(a-c,h-b_*)$. If $\alpha_y$ first reaches $-\pi/2$ on the belt including its rim, then $S\ge u+\pi/2$ by the curvature bound. At that station (7) gives the required endpoint $(a+c,h+b_*+2)$ before adding the remaining displacement. Its vertical coordinate is already positive. The rest adds nonnegative height, and can reduce the radial coordinate by at most $\tan u$ times that height increment, since $\sin\alpha\le\tan u\cos\alpha$ on $[-\pi/2,u]$. Necessary conditions are therefore
$$
 \begin{aligned}
  V_*&=h_0+b_*+2\le4,\qquad J\cot u\le a_{\max},\\
  Y_*&=J\cot u+c-(4-V_*)\tan u,\qquad
                        (Y_*)_+^2+2 V_*^2\le32,                             \tag{10}
 \end{aligned}
$$
where $a_{\max}=4+c-(u+\pi/2)b_*$ in (8) and $4-c$ in (9). The one-dimensional check below excludes (10).

Each terminal lifted angle now exceeds $-3\pi/2$, since the two angles increase after the rim. Their sum $\pi$ and terminal congruences force both to equal $\pi/2$. Define
$$
               q=-\alpha_y(S),\qquad T=u+q,\qquad \ell=L-\pi/2.
$$
We have $-u\le q<\pi/2$, $S\ge T$. The total lengths of the two center paths are
$$
                   L_x=\ell-u,\qquad L_y=\ell+u .                          \tag{11}
$$

## An upper bound from the initially higher point

On the $y$ belt the first part of (7) has length $2T$. Its contribution alone moves the initial center to
$$
                   Y_0=a+c-2\cos q,\qquad V_0=h+b_*+2\sin q .
$$
The remaining part of that belt and the whole cap use unit directions with $\alpha\in[-q,\pi/2]$. This includes $\alpha_y(0)=u$ since $u<\pi/2$. Their displacement is $(-Y_0,Z-V_0)$, even though the two parts of (7) need not occur in order. In particular $Z\ge V_0$. Set
$$
                     M=\max\left(1,\frac{1+\sin q}{\cos q}\right).
$$
Then $\sin\alpha+M\cos\alpha\ge1$ throughout this interval, using the maximum of $(1-\sin\alpha)/\cos\alpha$ at $-q$. Integrating yields the length bound
$$
                    \ell\le 2q+u+a+c-2\cos q+M(Z-V_0).                   \tag{12}
$$
Also the center at the rim satisfies (6), so, just as in (10), the following are necessary:
$$
 \begin{aligned}
    V&=h_0+b_*+2\sin q,\qquad R_*=4-V\ge0,\\
    Y&=J\cot u+c-2\cos q-R_*\tan u,\qquad
                    (Y)_+^2+2V^2\le32 .                                   \tag{13}
 \end{aligned}
$$
Indeed $V\ge h_0-b_*>0$ and the remaining part of the belt adds only nonnegative height.

## A lower bound from the initially lower point

In case (8), write $d$ for the $x$ center length to the rim. We have $d\ge S\ge T$. At this station its coordinates are at least $a-c+d b_*$ radially and at most $-h+b_*+dc$ vertically. Its radial coordinate is nonnegative by reflection: for a foot of positive radial coordinate $w$, comparison with the reflected foot and the unit inward ball gives $4w(w-N_{\rm rad})\ge0$. In particular $a-c\ge0$. Use a straight chord from the rim to the pole center for the remaining length. We obtain
$$
    \ell \ge u+T+
          \sqrt{(a-c+T b_*)^2+(Z+h-b_*-Tc)_+^2} .                        \tag{14}
$$
Indeed the bound with $d$ instead of $T$ follows directly. Its right side increases weakly in $d$ since the vector inside the norm is 1-Lipschitz in $d$.

In case (9) extract from (7) just the required displacement up to the first $-\pi/2$. This part has length $\pi-2u$ and takes the initial point to $(a+c,-h+2-b_*)$. The norm of the remaining displacement gives
$$
                \ell\ge \pi-u+\sqrt{(a+c)^2+(Z+h+b_*-2)^2}.               \tag{15}
$$

For both (14) and (15) subtract the lower bound from (12). This difference is nondecreasing in $a$ and $Z$, since the norm is 1-Lipschitz in either scalar and $M\ge1$. Use $Z=4$ and $a=A$ with $A=4+c-T b_*$ or $A=4-c$, respectively. The radial component inside either norm is now 4. Replacing $h$ by $h_0$ also gives an upper bound for the difference. Thus
$$
            A\sin u\ge J\cos u,\qquad C\ge\sqrt{16+D_1^2},                \tag{16}
$$
where in case (8)
$$
   C=4+2c-T b_*+q-u-2\cos q+M R_*,\qquad
                   D_1=(4+h_0-b_*-Tc)_+ ,
$$
and in case (9)
$$
   C=4+2T-\pi-2\cos q+M R_*,\qquad D_1=2+h_0+b_*.
$$
The second case permits turns of the initially lower meridian past the horizontal.

## Exact interval checks

The [Node script](../scripts/r940_compare_the_two_inner_meridian_lengths_of_an_alternating_height_sphere.js) has no dependencies. It first checks (10) on 1609 intervals of length $1/1024$ restricted to $0\le u\le\pi/2$, in each of the four cases. It then covers $0\le u\le\pi/2$ and $-\pi/2\le q\le\pi/2$ with end indices on the same grid. Bisect an unresolved rectangle along a longer grid dimension. The necessary conditions are $T\ge0$, (13) and (16). The following are the leaf counts, with the number using the final squared comparison in parentheses.

| $(h_0,J)$ | (8) | (9) |
|---|---:|---:|
| $(1.35,2.7)$ | 239 (156) | 45 (30) |
| $(1.5,2.2)$ | 191 (130) | 34 (21) |

All arithmetic bounds are integer multiples of $2^{-42}$, with products and quotients rounded outward. Sine and cosine at grid points are evaluated by the degree-26 Taylor polynomials at zero, as exact rational numbers, with an extra unit for the remainder, since $1.572^{27}/27!<2^{-42}$. Use monotonicity on each side of zero, clipping to the half-period bounds at the last grid cut. Use $\pi>3.1415926$ in the two lower estimates involving $\pi$.

In (10) and (13) use lower $J,c,V$ and upper $b_*,R_*,\cos q$ to lower-bound $Y$ or $Y_*$ where the quotients are defined. A test requiring division by an interval containing zero can be omitted or the box split. For (16) use upper $A,b_*$ against lower $J,c$, then upper $M,R_*$ and lower $\cos q$. In (8) take lower $T b_*,u$, upper $c,q$ for $C$, and upper $b_*,T,c$ for the subtractions in $D_1$. In (9) take upper $T$ for $C$, lower $b_*$ for $D_1$. Each final comparison uses the strict positivity of a lower bound for $16+D_1^2-(C_+)^2$. The absence of any unresolved box proves both exclusions (3), hence (1) and (5).
