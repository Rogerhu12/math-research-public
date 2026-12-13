# A tapered rigid saddle from angle 1.79 to 1.94

**Proved as a chord comparison.** For the [inward arm with a moving saddle](R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md) the following entire rigid piece works in the initial closed distance test,
$$
  1.79\le\phi\le1.94,\qquad |v|\le H+1.05(1.95-\phi).
$$
Here $v$ is transverse arclength from the inner equator and $\phi$ is initial axis angle. The extra arclength can reach $.168$, and is at least $.0525$ throughout $[1.84,1.90]$. The comparison is with both full transverse ends, the outer wall through $.10$, and inner wall marks at any height on the vertical side. Thus it applies with any such old set of hard marks whose own chord test is paid. For instance use the [four complete sides](R940-all-hard-labels-of-the-long-bar-U-with-inward-turn-1-95-pass-the-initial-closed-distance-test.md). The conclusion covers both signs of height, both arms, and all clocks. It is only a necessary test. The requirement that a short path have compatible endpoint tangents and turn under a curvature bound puts further restrictions on the roof.

The comparison uses genuine initial paths and every point of a two-dimensional region. In particular, the initially available bend before the terminal straight produces **extra cost** when a path tries to attain the flat product bound. At angle $1.90$ extending to $.10$ beyond $H$ instead actually fails, as shown at the end.

## Coordinates and reductions

Use the notation of the [short saddle comparison](R940-the-whole-inward-arm-boundary-distance-test-extends-to-the-moving-saddle-on-both-roofs.md). In one arm let
$$
 r=1.23,\quad b=1.01,\quad R=3.25,\quad H=1.30,\quad
 P=1.29,\quad L=2.20,\quad E=1.24,\quad T=1.95 .
$$
Set $d=T-\phi\in[.01,.16]$, $c=1.05$, $e=(|v|-H)_+\le cd$. Write
$$
 f(w)=b(1-\cos(w/b)),\qquad p=r+f(e)<1.244.
$$
The profile angle at the saddle is $e/b$, measured from the inner side. Its inner station is $x=P+r\phi$ and at clock displacement $h\in[0,L]$ its angle in the bend is $\psi=\phi-h/r$. In these coordinates the arm metric is
$$
                 dv^2+(1+f(bV_v)/r)^2dx^2
$$
in the bend, and is the flat product on the straights. Here $V_v$ is the angle folded from either half of the section, equal to $0$ or $\pi$ on the straight vertical sides. At displacement $h$ the bend occupies $[P+h,P+h+rT]$. Because $1.79>L/r$ and $1.94<T$, all the saddle marks and a neighborhood remain in it.

Two saddle marks in the same arm move rigidly. Toward the entrance or any inner mark with smaller station, clamp the longitudinal range of an initial path to the range of its endpoints. The metric coefficient cannot increase on that range under the change of clock. This supplies the chord. For the points ahead, write $a$ for the additional turning angle from the saddle, $\ell$ for the inner longitudinal travel and $D=\ell-ra$ for the remaining straight. The endpoint radial coordinate is $m=r+f(bV)$ with folded angle $V$. The squared plane chord is
$$
             (D+p\sin a)^2+(m-p\cos a)^2 .
$$
Its derivative in $a$ at fixed $\ell$ is $2D(p\cos a-r)+2p(m-r)\sin a$. Along the inner wall ahead, $m=r$. While $a$ is changing, $a\ge d$ and $p\cos d<r$ since
$$
 r-p\cos d\ge\left(\frac r2-\frac{c^2}{2b}\right)d^2>.069d^2.
$$
Indeed use $1-\cos d\ge d^2/2-d^4/24$, $\cos d\le 1-.49d^2$ and $f(e)\le c^2d^2/(2b)$. Thus the initial chord suffices independently of the height of the inner wall.

## Exit rim and the extra initial cost

Here $a\ge d$ increases, and $\ell=\ell_0+rd$ with $3.439\le\ell_0\le3.44$ allowing a small inward trim of the rim. If $V\le .61\sqrt d$, the initial chord suffices again. In fact
$$
                p(m-r)\le 1.244\,b\,(.61)^2d/2<3.439\cdot .069d .
$$
For $d\le a\le 1$, the function $F(a)=(r-p\cos a)/\sin a$ satisfies $aF'(a)\ge F(a)$ since $p-r\cos a\ge r-p\cos a>0$. Thus $DF(a)$ is nondecreasing there as $D\ge ra$. At $a=d$ its value is at least $3.439\cdot .069d$. For $1\le a\le T$, $D\ge 1.04$ and $r-p\cos a>.55$, more than sufficient. This proves nonpositivity of the derivative throughout.

Suppose now $V>.61\sqrt d$. In particular $bV>e$. Let $C$ denote the transverse chord in one section, including height, and define
$$
                       G(z)=b^2(z^2-2(1-\cos z)).
$$
We claim every initial path in the arm costs at least the square root of
$$
              \ell^2+C^2+G(V-e/b)+2\ell d f(e).                 \tag{1}
$$

If $e=0$, the longitudinal and transverse product bounds suffice. The shorter profile arc contains a circular part of angle at least $V$, and appending arcs cannot reduce the difference of squared length and squared chord. For $e>0$ first consider equal signs of height. Use the unsigned distance $u$ along the profile from the inner midpoint, so $u$ is 1-Lipschitz and $bV_v$ is its shift by $H$ clamped to $[0,\pi b]$. With $\Delta$ the increase in $u$ between the endpoints, $\Delta\ge bV-e$ and $\Delta^2-C^2\ge G(V-e/b)$. On the first initial crossing of the remaining bend, take $z\in[0,e]$ to be the minimum of $bV_v$ starting at the saddle through the first arrival at the terminal straight. Clamp longitudinal stations to the endpoint range before making this choice. The path then pays at least
$$
              (\ell+d f(z))^2+(\Delta+2(e-z))^2
$$
in squared length, by integrating the two absolute coordinate speeds with their metric factors. The bend has angle $d$ and during the crossing the folded transverse value has dropped to at most $H+z$. This proves (1) because
$$
  4\Delta\ge 4(.61b\sqrt d-cd)>2\ell d\,e/b,\qquad
                f(e)-f(z)\le(e-z)e/b.
$$
For the strict inequality divide by $d$ and use $d\le.16$, $\ell<3.637$.

For opposite signs the extra cost follows from the transverse variation alone. Along the inner route, with $u_0=e/b$, the profile arc length squared minus $C^2$ is at least
$$
             G(V+u_0)+4Hb\big(V-\sin V+u_0-\sin u_0\big).
$$
This is equality at a circular endpoint, and extends to the outer flat side by appending a segment. The first term is at least $G(V-u_0)$. The second exceeds $2\ell d f(e)$. Indeed lower bound $V$ by $.61\sqrt d$, then use $w-\sin w\ge .996w^3/6$ through $.244$. Writing $k=e/d\le c$, the required inequality after division by $d^3$ is implied by
$$
 \frac{4Hb\cdot .996}{6}
 \left(\frac{.61^3}{.16^{3/2}}+\frac{k^3}{b^3}\right)
                  > \frac{3.637 k^2}{b}.
$$
The difference decreases up to $c$, where it exceeds $.10$. Along the outer route the initial circular part has angle $\pi-u_0\ge V-u_0$, followed by at least $H$ vertically. The squared deficit thus exceeds $G(V-u_0)$ by at least $2Hb(\pi-u_0-\sin u_0)>2\ell d f(e)$. This proves (1) for both ways around.

## Finite exit and outer inequalities

Put $X(a)=1-\cos a$. The squared chord minus $\ell^2+C^2$ is
$$
        Q=2D(p\sin a-ra)+2pmX(a)-r^2a^2.
$$
We check $Q-2\ell d f(e)<G(V-e/b)$. For $a\le T$, $X(a)\le a\sin a$ by differentiating the difference and checking at $T$. Thus
$$
 \begin{aligned}
 Q-2\ell d f(e)\le{}&
      -2Dr(a-\sin a)-r^2(a^2-2X(a))\\
     &+2pb X(a)X(V)+\ell c^2 d^2(a-d)/b .
 \end{aligned}
$$
This uses $2f(e)[\ell(\sin a-d)+r(X(a)-a\sin a)]\le 2f(e)\ell(a-d)$. Split $d$ into the eight ranges $[j/50,(j+1)/50]$ intersected with $[.01,.16]$. For an $a,V$ rectangle with upper angle $A$, use the upper end $d_1$ for $p,\ell$ in the positive terms, the lower end $d_0$ in $D\ge3.439+rd_0-rA$, and $g^2(A-g)$ for $d^2(a-d)$ where $g=\min(d_1,2A/3)$. The argument of $G$ is bounded below by $(V_{\min}-c\min(A,d_1)/b)_+$. The remaining terms use monotonicity directly.

For the outer wall use its actual label $\sigma\in[0,P+L+E+RT]$. Put $\gamma=\operatorname{clip}((\sigma-P-h)/R,0,T)$ and $D_o=\sigma-P-h-R\gamma$. The plane vector to the outer mark and its initial longitudinal station are
$$
 \begin{aligned}
 Z&=R(\sin\gamma,-\cos\gamma)-p(\sin\psi,-\cos\psi)
                        +D_o(\cos\gamma,\sin\gamma),\\
 x_o&=\sigma-2b\operatorname{clip}((\sigma-P)/R,0,T).
 \end{aligned}
$$
Transverse travel is at least $\pi b+1.20-.168$ and the height difference is at most $1.568$, leaving a difference of squares above $15.2$. For $\sigma,h$ use 192 and 128 equal intervals and nearest grid points, with $\phi=1.865$ and $p=r$ at the samples. Errors in $Z$ and $x_o-x$ are below $.16$ and $.13$ respectively. Indeed use unit speed in $\sigma$, speed $1+p/r$ in $h$ after removing the common translation, and $.075p+(p-r)$ for the remaining cost in $Z$. For the longitudinal difference use only the rounding in $\sigma$ and $.075r$. With $z=(|(x_o-x)_{\rm grid}|-.13)_+^2+15.2-|Z_{\rm grid}|^2-.16^2$ the program verifies $z>0$ and $z^2>4\cdot.16^2|Z_{\rm grid}|^2$.

## A failed constant extension and replay

Take $\phi=1.90$, $e=.10$, $V=.345$, and clock $h=r(.108-.05)$. On the initial path increase the transverse excess linearly to $.10436$ across the remaining bend of angle $.05$, then to $bV$ across the straight $3.44$. The bend length is below $.06193$ by using its largest radius. The straight costs less than $3.44866$, for a total below $3.51059$. The target chord with the same sign of height is above $3.51065$. Thus the untapered extension to $.10$ at this angle fails even with the one-ppm allowance.

Run the [JavaScript check](../scripts/r940_check_a_tapered_saddle_at_every_straight_and_end_rim.js) with no arguments. One V8 run returned this line,

```
{"nodes":20054,"leaves":10031,"depth":19,"gap1e9":114,"visits":24897,"outer1e3":4514}
```

Its SHA-256 with one LF is `206a416b8c966b632501fe8e931f31fcb600af0cbae639dd261ec86ead9a1164`. The exit gap is reported in units $10^{-9}$ and the outer minimum of the two tested quantities in units $.001$, rounded down. The exit acceptance threshold is $10^{-7}$. For binary64 the trigonometric polynomials through degrees 24 and 25 on $[0,\pi]$ have remainder below $10^{-12}$ by the next term. The absolute series sum is below 24. With fewer than 100 rounded operations per series and at most 32 midpoint steps, $5\cdot10^{-12}$ covers each value including argument errors. In the exit bound the absolute coefficients of these errors are below 100 in sum. The sample uses the same range and coefficients, and its squared tests have slack above $10^{-8}$. Allow $3\cdot10^{-9}$ on these comparisons. In the outer tests, component errors below $10^{-9}$, $|Z_{\rm grid}|<20$ and $|z|<600$ give more than sufficient room with allowance $.001$.

## Realization and closed distances

The wider angle interval is compactly contained in $(L/r,T)$. Reserve a slightly larger such interval for the common constant curvature part in the linked rigid-saddle construction, and extend its inner registration through $|v|=1.48$. This still ends well before the outer passage. Inverse height stretch can be arbitrarily small after the other smoothings, so the propagation from the two ends of the slightly larger interval is excluded from the selected one. The same construction therefore places the whole region rigidly with the two moving roofs. The terminal and middle sections and the old exact walls are unchanged by extending the constant-curvature reservation in this way.

To compare initial paths on the closed carrier, split paths leaving an arm at the first and last such exits as needed. Segments between old marks use their own comparison and the terminal pieces from saddle marks have just been paid. Triangle inequalities give the required whole chord. For any prescribed positive relative loss the smooth realizations satisfy this necessary test by the same compactness argument as in the short saddle comparison. At coalescing pairs involving the new marks, both are in the same open rigid portion. This supplies no common metric on the rest of the roof.
