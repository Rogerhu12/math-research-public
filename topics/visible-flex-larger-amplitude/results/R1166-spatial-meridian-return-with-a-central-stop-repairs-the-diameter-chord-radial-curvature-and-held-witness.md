# R1166. The two R1164 meridian branches lose the tenth-diameter tube, and a spatial return with a central stop repairs the diameter chord, the radial curvature and the held witness

We keep the actual R1152 initial sphere. The two fixed-$x$ returns of R1164, although they connect the prescribed rotating caps with exactly the original meridian speeds, both fail the revised reach condition. The obstructions occur on *different branches*. They are consequences of the actual velocities and geometry at the crest, independent of any mesh.

The replacement uses a new pair of moving caps, a true stop of the angular clock on an open middle interval, and an even spatial rotation of the two odd components of velocity in a bisecting plane. All three Cartesian coordinates of the marked meridians are now free to change. The formulas solve the full vector cap return and the original meridian metric throughout the entire height. The top cap alone certifies the held distance against the whole original image. The upper and lower material halves lie strictly in their respective half-spaces away from the common middle plane. At the middle all material marks have actual meridian curvature below $.189$ and the former pinching diameter is greater than $2$ at terminal time. We also derive the exact two-component integral equation for obtaining the entire original metric on the middle open collar and prove a strict transverse arclength margin for its prescribed circle. These particular estimates do not give a global reach lower bound for the new spatial surface.

## 1. The two old physical failures

Use R1164 notation: $Z=3.127$, $b=3.06$, $\Theta=.575t^2$, $\delta=\phi-\Theta/2$, $R_a=\sqrt{1+P^2\sin^2a}$, $\Psi=\delta+\arctan(P\sin a)$. The old body had the same original $X(a,\zeta)$ as its $x$ coordinate. Its other velocity was $R_a(\sin\omega,\cos\omega)$, $\omega=\phi+\arctan(P\sin a)+xq$, where $q=\sin(\pi\zeta/b)$ on $|\zeta|\le b$ and has the R1164 short odd $C^1$ extension to zero. The true projection gap was
$$
 D(a)=\int (1.188+Y)k\cos\delta,\qquad
 M(x)=\int [A(1-\cos(xq))+B\sin(xq)],\quad
 A=\cos\delta-P\sin a\sin\delta,\quad B=\sin\delta+P\sin a\cos\delta .
$$
All integrals without limits in an endpoint equation are over $[-Z,Z]$. The two roots $x_-<0<x_+$ solve $M=D$.

We give useful bounds at $t=1$. There $k>.0927$ throughout $[-b,b]$ by the untapered R1155 middle rate and $k<.093$ everywhere. Also $|\delta|\le .2875$, $A>.946$. Put $a_+=\pi/2$, $a_-=-\pi/2$. Then $D(a_+)>2.359(.575)\cos(.2875)>1.300$, since $f\ge0$, and $D(a_-)<.017(.575)<.010$. The following signed sine bound is useful for both:
$$
 \int B\sin(xq)\ \ge\ .543\sin x-
 .040\left[\frac{x^3}{6}\int_{-b}^b |q|^3+.042x\int_{-b}^b|q|\right]
 -.0016 x,\qquad 0\le x\le1.11 .\tag{1}
$$
Indeed $\sin\delta$ has the sign of $q$ on the central interval. Integrating $|\sin\delta|\ge .986(.0927)|\zeta|$ there gives $\int\sin\delta\,q>.543$. Concavity gives $|\sin(xq)|\ge |q|\sin x$. The $P$ contribution uses the exact old identity $\int Pq=0$ and the cubic sine remainder. On the two outer collars $P=0$ and $\int |q|<.0052$, which costs less than $.0016 x$.

Using $A\le1.0008$ and the cosine Taylor bound through order six,
$$
 \int A(1-\cos(1.11q))
 \le1.0008\left[\tfrac{1.11^2}2(3.0603)
 -\tfrac{1.11^4}{24}(3b/4)+\tfrac{1.11^6}{720}(5b/8+.00001)\right]<1.748 .
$$
Equation (1) gives $\int B\sin(1.11q)>.452$. Thus $M(-1.11)<1.296$ and the negative root at $a_+$ is smaller than $-1.11$. At the true middle material circle $P=0$, $P'(0)=-6(.016)(\pi/2.04)^2/[1+.95(6)(.016)(\pi/2.04)^2]<-.186$. At $a_+$, the angular tangent is along $e_x$ by reflection (its nonzero $x$ derivative is $-H$). The meridian tangent is the unit vector $U_m=(\sin(\Theta/2),\cos(\Theta/2))$ in the $y,z$ plane. Thus the meridian curvature magnitude is the actual absolute normal curvature there. It equals
$$
            |k(0)+P'(0)+x_-(a_+)q'(0)|
            > .186-.093+1.11\pi/3.06>1.232 .
$$
Local reach is at most its reciprocal, below $.812<.1D_0$ because $D_0\ge8.17$.

For the positive branch, $x_+(a_+)>.70$ follows from
$M(.70)\le1.0008(.70^2/2)(3.0603)+.70(.715)<1.252$.
Equation (1) gives $M(1)>1.366$ and $M(.10)>.010$, so $x_+(a_+)<1$ and $x_+(a_-)<.10$. At $\zeta=0$ both marks lie at the same $U_m$ projection and have $x=0$. To see the former exactly, the longitudinal component of each velocity is even, hence the midpoint has the mean of its two cap projections. Those two cap marks have opposite $Y$ coefficients in their $U_m$ projection relative to the common axes, because $e_y\cdot U_m=\sin(\Theta/2)$ and $E_{\rm end}\cdot U_m=-\sin(\Theta/2)$. The mean is therefore independent of $a$. Both midmark normals are parallel to $E_m=(\cos(\Theta/2),-\sin(\Theta/2))$ by the same angle reflection as above.

Without the $xq$ term in the velocity angle, the signed middle $E_m$ span of the two marks is at most $2.342\cos(.2875)+.0361$. Indeed the sole additional term is $2\int_{-Z}^0 P\cos\delta$, bounded by $.032+2(.048)(.042)$. The signed loss for one mark carrying $x$ is $J=\int_0^Z[A\sin(xq)-B(1-\cos(xq))]$. For $a_+$ this exceeds
$.946\sin(.70)(2b/\pi)-.328(b/4)-.003>.932$.
For $a_-$ its absolute value is below $.200$, from $x<.10$, $A\le1.0008$, $|B|<.328$ and the same half-interval integrals. Thus the terminal ordered span is below $1.56$. If it is positive, it is a true double normal chord, bounding reach above by $.78$. This follows also from the elementary tangent-ball inequality $2r|(q-p)\cdot N(p)|\le |q-p|^2$ on an embedded surface of reach $r$. If it is zero or negative, the two distinct marks coincide at some phase by continuity and the identical longitudinal and $x$ coordinates. This independently excludes the old positive branch.

## 2. A genuine central condition on angular acceleration

Fix a longitudinal unit vector $U_m$ and its transverse plane, spanned by $e_x,E_m$. For the symmetric cap poses of (4) in R1164 the mean of the lower and upper longitudinal coordinates is independent of $a$, as just shown. Suppose the marked velocity has even $U_m$ component and odd transverse component at each angle. Its entire middle circle is in that plane, and if the transverse velocity vanishes there and the longitudinal velocity equals one, the middle $F_\zeta$ is the same vector $U_m$ at every angle. In particular the mixed second-form coefficient is zero there. At the original central crest the initial Gaussian curvature is $-P'(0)/H>0$. If an exact embedded completion has the original metric there on a neighborhood, its transverse planar middle curve is regular, simple, has speed $H$ and has nowhere zero curvature. Its signed curvature has constant sign and therefore total absolute turning exactly $2\pi$.

Write $W_1(a)$ for its transverse acceleration $F_{\zeta\zeta}(a,0)$. Gauss and the mixed-form identity imply
$$
             \int_0^{2\pi}\frac{|P'(0)|}{|W_1(a)|}\,da\ \le\ 2\pi .\tag{2}
$$
Also $W_1$ has nonzero scalar product of constant sign with the outward planar curve normal, and so has its winding number, of absolute value one. For instance merely replacing the old $q$ by a zero-slope middle clock and rotating the two odd velocity components cannot work with $k(0)>0$: in that case $|W_1|=|P'(0)n+k(0) E_m|$ in transverse coordinates. If $u=k(0)/|P'(0)|\in(0,1)$, the mean of its reciprocal normalized by $|P'(0)|$ is the mean of $|1-u e^{ia}|^{-1}$ after a harmless rotation. Multiplying the two absolutely convergent power series of $(1-u e^{ia})^{-1/2}$ and its conjugate shows that this mean is $\sum_{j\ge0}[\binom{2j}{j}/4^j]^2u^{2j}>1$. This violates (2). This argument depends on the actual global plane-circle return and the actual crest acceleration. It is not an obstruction to arbitrary spatial fields.

## 3. New cap, phase, and transverse wave clocks

Start from the real R1155 rate $k_{\rm old}(\zeta,t)$ in its physical exterior height, whose total turn is $.575t^2$. Let $c$ be an even smooth cutoff equal to one for $|\zeta|\le .0001$, zero for $|\zeta|\ge .0002$, with $0\le c\le1$. For definiteness a monotone quintic smootherstep on each transition gives more regularity than needed. Put
$$
  k=\frac{.75t^2(1-c)k_{\rm old}}
            {\int (1-c)k_{\rm old}},\qquad
  \phi(\zeta)=\int_{-Z}^{\zeta} k,\qquad \Theta=.75t^2 .
$$
Set $k=0$ at zero phase; cancelling $t^2$ in $k_{\rm old}$ proves the strong regular extension there. The old bound $k_{\rm old}<.093 t^2$ follows directly from the sine factor and the fixed positive polynomial norm in its rate formula. Removing mass at most $.0004(.093)t^2$ gives $0\le k<.122t^2$, and still $\phi(-\zeta)=\Theta-\phi(\zeta)$. On the untapered central section outside the notch, $k>.120 t^2$, since $k_{\rm old}>.0926t^2$ there by the polynomial rate bounds. The full core-end collars have $k=0$. Form the new cap maps using (4) of R1164 but with this new $U,E,\phi$ and $A_n'=U$. The ambient map for these caps still contracts every original Euclidean chord in the original slab, since $0<1-2.375(.122)\le1-(1.188+Y)k\le1$ at every original height.

A marked point on the true moved upper cap by itself now proves the held requirement for *any* interior with those caps. At final time symmetry gives
$$
 \int_{-3.125}^{3.125}\sin\phi
   =\sin(.375)\int_{-3.125}^{3.125}\cos(\phi-.375)
 \ge 6.25\sin(.375)[1-.122^2(3.125)^2/6]>2.230 .
$$
The horizontal shift of the transported zero-transverse axis at the upper cut of the turn is this number minus $1.188(1-\cos .75)$. The original upper core rim at normal $e_y$ contributes $.221\cos(.75)$ and positive remaining axial advance in that direction. The true convex end exterior parallel adds $.95$ to the support in world $+y$. To verify the cap restriction, the maximizing core point of the closed convex straight extension with this normal lies on its upper curved end or its entrance: the direction has strictly positive local axial component $\sin .75$ and positive transverse component $\cos .75$, so the lower truncation and the vertical side below the actual start cannot maximize it. The corresponding unique outward ray at the smooth upper end is exactly world $+y$. Thus new upper cap support exceeds $2.230-1.188(1-\cos .75)+.221\cos .75+.95$. The original **whole** support is at most $1.187$. Subtraction gives $\delta_{\rm hold}>1.83>.2D_0$. The whole lower cap keeps the original open fixed grip.

Use a different odd excursion $q$ on $|\zeta|\le b$. Write $s=\pi\zeta/b$, take a smooth even periodic mask $g(s)$, of period $\pi/3$, between zero and one, vanishing within $.5\cdot10^{-5}$ of each multiple of $\pi/3$ and one at distance at least $10^{-5}$. The quintic monotone transition suffices here too. Set $q=\int_0^s\cos v\, g(v)dv$, and extend by zero on the exterior collars. The integrand is even and has opposite signs under $v\mapsto\pi-v$, so $q$ vanishes on neighborhoods of both endpoints, has the sign of $s$ on the interior apart from its central zero interval, and obeys $|q-\sin s|\le .00006$, $|q'|\le\pi/b$. It vanishes on a full neighborhood of zero. The sum of its three shifts by $2\pi/3$ is constant: differentiate and use periodicity of $g$ and the three cosines. Its period mean is zero by oddness, so that constant is zero. Exactly as in R1164 the true identity $\int Pq=0$ remains valid. The literal middle open band where $k=q=0$ has strictly positive width at all phases.

Use the positive root $x=x(a,t)$ of the same R1164 time-scaled scalar equation $M(x)=D$ with these new clocks. We give finite constants. Now $A=\cos\delta-Pn_y\sin\delta>.915$, $|B|\le.122|\zeta|+.04$, $\delta=\phi-\Theta/2$. For $0\le x\le1.4$ the cosine Taylor lower bound in R1164, now with $1.4$, gives
$$
 M''(x)>.915b[1-(1.4^2/2)(3/4)+(1.4^4/24)(5/8)-(1.4^6/720)(35/64)]
     -.122 b^2/2-.040b-.004>.29 .
$$
The $.004$ pays the mask perturbation: for $|q-\sin s|\le .00006$ the mean-value bound on $q^2\cos(xq)$ is $(2.001+1.402)(.00006)$ and that on $q^2$ is $2.001(.00006)$, integrated over $2b$ with the above coefficients. There are no outer extra waves.

In fact $x<1.15$ throughout. Write $r=t^2$. On the main interval $q$ has the sign of $\delta$. Dropping their nonnegative sine product gives
$$
 M(1.15)>.915(1-\cos1.15)b-.040(1.15)(4b/\pi)-.002>1.47 .
$$
The small term covers the uniform mask difference using ordinary Lipschitz bounds on sine and cosine. This is greater than $D\le1.782r$ when $r\le.82$. For $r>.82$, the omitted product also exceeds $.50$: the notch has mass loss bounded by $.122r(.0002)$ on a half, so $|\delta|\ge .120r(|\zeta|-.0002)_+$ there, $|\sin\delta|\ge .976|\delta|$, and $\int|\zeta\sin(\pi\zeta/b)|=2b^2/\pi$. Use $\sin(1.15|q|)\ge |\sin(\pi\zeta/b)|\sin(1.15)-1.15(.00006)$. Consequently $M(1.15)>1.97>1.782$. Strict convexity yields the unique positive root for $t>0$. At zero, $\int Pq=0$ and the same normalized substitution $x=ty$ as in R1164 gives a strictly positive simple $y(a,0)$ over the full angular circle. Thus all required angular derivatives and the complete $C^2$ field will vary continuously from the true zero input. In particular
$$
 |\delta+\arctan(Pn_y)+xq|<.375+.040+1.15(1.00006)<\pi/2 .\tag{3}
$$

## 4. Three Cartesian components with an exact return, and their spatial consequences

In the fixed end-bisector frame $(e_x,E_m,U_m)$ the raw full velocity is $(w_1,w_2,h_s)$, where
$$
 w_1=P\cos a,\quad
 w_2=R_a\sin(\delta+\arctan(Pn_y)+xq),\quad
 h_s=R_a\cos(\delta+\arctan(Pn_y)+xq).
$$
The first two functions are odd in $s=\zeta$ for each mark. The last is even and, by (3), strictly positive. Let $O_\chi$ denote the planar rotation of $(e_x,E_m)$ through $\chi$. Integrate from the actual lower cap with
$$
                  F_\zeta=O_\chi(w_1,w_2)+h_s U_m .\tag{4}
$$
Every smooth periodic $\chi(a,\zeta,t)$ even in $\zeta$, zero in both true cap collars and zero at phase zero, is allowed. The total transverse integral is still zero for each marked meridian and the longitudinal projection is still its exact scalar shoot. Hence the whole upper cap, its real two-jet, the lower open grip and the exact meridian speed hold for (4). A rotation depending on $a$ is a real spatial change, not a relabeling. Its angular derivative contributes $(\partial_a\chi)J O_\chi w$, where $J$ is plane rotation through $\pi/2$; this term is present in both remaining metric equations.

For a finite concrete steering use a smooth even $c_1$ which is zero for $|\zeta|\le .020$ and $|\zeta|\ge 3.11$, and one for $.040\le|\zeta|\le b$, with monotone quintic transitions. Set $\chi=\pi t^2(1+\sin a)c_1/2$. At zero phase (4) has exactly the original full velocity, not a prepared nonzero oscillation. At every positive phase all material points of the upper half lie strictly above the common physical bisecting plane $h=h_m^0$, and all lower ones strictly below it: $\partial_\zeta h=h_s>0$, and $h(a,0)$ is the common mean of the cap endpoint projections as in §1. This separates two complete open material halves. Selfcontacts within a half are a different question.

On the middle open interval $k=q=\chi=0$ we have $\phi=\Theta/2$ and
$$
 F_\zeta=U_m+P n_m,\qquad n_m=\cos a\,e_x+\sin a\,E_m .
$$
At the crest in particular the acceleration is exactly $P'(0)n_m$ at all angles, its winding is one, the left side of (2) equals $2\pi$, and the meridian curvature is $|P'(0)|<.189$. This repairs both the tip curvature and the acceleration-turn defect throughout the circle. It gives the full curvature of these spatial meridians at the crest; other principal directions are not bounded by this figure.

The former opposing marks now have a large real transverse separation at terminal phase. Write $\beta=\delta+xq$ on the positive half. For both marked roots, $0\le\beta$ and $|\beta|<\pi/2$ by (3) even including the additional $.040$ reserve. Their raw positive-half transverse $E_m$ velocities are $e_\pm=\sin\beta_\pm\pm P\cos\beta_\pm$. Under $\chi$ the positive mark has $\cos\chi=-1$ throughout $.040\le s\le b$; the negative mark has $\chi=0$. At the two marks $w_1=0$. Thus the signed middle $E_m$ span equals
$$
 2(1.171)\cos(.375)-\int_0^Z e_+(s)\cos\chi_+(s)ds+\int_0^Z e_-(s)ds .
$$
The contribution from the two sine terms is nonnegative on $[.040,b]$. Elsewhere it is bounded below by $-(.040+Z-b)>-.107$ by dropping the nonnegative second sine. The two original transverse wave terms cost at most $2\int_0^Z|P|=.096$. It follows that the span exceeds $2.342\cos(.375)-.203>1.97$. A slightly stronger bound gives $>2$: on $[.040,b]$, $\beta_-\ge\delta$ and $\sin\beta_-\ge\sin\delta\ge .976(.120)(s-.0002)$, whose integral there exceeds $.54$. Including even $.04$ of this strictly positive contribution suffices. Therefore the actual Euclidean distance across these two marks exceeds $2$, wherever their $x$ coordinates have moved. This is not an inference of reach from a single chord.

## 5. The exact physical middle return still to be solved

Let $C(a)$ denote the actual transverse curve at $\zeta=0$ obtained by the lower-half integral (4). On the middle open interval the full position is
$$
 C(a)+[f(\zeta)-f(0)]n_m+(h_m^0+\zeta)U_m .
$$
Its full prescribed angular metric for an open interval of $f$ values holds if and only if $C'=H(a,0)T_m$, where $T_m=-\sin a\,e_x+\cos a\,E_m$. Indeed comparison of the constant and linear coefficients of its squared angular speed forces $|C'|=H(a,0)$ and $C'\cdot T_m=H(a,0)$. This identity also gives the correct mixed term. Thus the true return requirement on $\chi$ is the labelled transverse integral specifying that entire original center circle up to one common translation. A check of its available arclength follows.

Choose the common target translation so the fixed lower segment $[-Z,-b]$ contributes its actual transverse displacement unchanged. Keep the third lower wave interval $I_3=[-b/3,0]$ unsteered for this feasibility calculation. Write $I_1=[-b,-2b/3]$, $I_2=[-2b/3,-b/3]$, $Y_b=Y(a,-Z)$. Starting from the actual lower cap transverse point, the desired increment, aside from the common translation, is $(.016\cos a,.016\sin a+Y_b(1-\cos(\Theta/2)))$. On $I_3$, $\int P=.016$. Thus after its raw motion the vector to be supplied on $I_1\cup I_2$ has **only** its $E_m$ component
$$
 d_*=Y_b(1-\cos(.375r))+J_3+\int_{I_3}P n_y(1-\cos\beta),\qquad
 J_i=\int_{I_i}\sin\beta,\quad \beta=|\delta|+x|q| .
 \tag{5}
$$
Here (5) follows by writing the actual lower-half raw velocity as $(P\cos a,-\sin\beta+P n_y\cos\beta)$. Let $L_i=\int_{I_i}|w|$. The strict bound $|d_*|<L_1+L_2$ holds at all angles and times. We give the details since an unlabelled scalar cap distance would not check this two-dimensional return.

At $r=0$ the target in (5) is zero and $L_1+L_2=.032$. For $r>0$ use $|Y_b|\le1.171$, $\int_{I_3}|P|=.016$, $\beta\le .375r+1.00006x$. In the following $q$ absolute values on the three intervals have the same symmetries as the sine within $.00006$; in particular $|q|$ has the same value at points reflected between $I_1,I_3$, since $g$ is symmetric about $\pi/2$. If $n_y<0$, $P\ge0$ on $I_1,I_3$, so $L_1\ge J_1\ge J_3$ by monotonicity of $|\delta|$ and of sine on (3). Both nondominant terms in (5) are nonpositive. Their combined magnitude is at most
$$
 .083r^2+.016(1-\cos\beta_{\max})\le .088r+.0124x ,
$$
using $1-\cos s\le (s^2/2)\le .764s$ on this range. Meanwhile $L_1\ge J_1>.22r$, from $\sin|\delta|\ge .976(.120)r(|\zeta|-.0002)$ on $I_1$, and $L_1\ge J_1>.38x$ from concavity of sine, $x<1.15$, and $\int_{I_1}|q|>.486$. Thus even the combined subtracted terms amount to less than $.44L_1$, proving the required strict bound.

If $n_y\ge0$, $P\le0$ on $I_2$, so $L_2\ge J_2$. Here $d_*\ge0$. We have $J_3<.064r+.488x$. On $I_2$, $\int \sin|\delta|>.182r$ (use $\int_{b/3}^{2b/3}s\,ds=1.5606$, $.976(.120)$ and the notch loss; the product is greater than $.182$ after this subtraction), $\cos\delta>.968$, and $|q|>.865$. If $x\le.65$, $\cos(x|q|)>.795$ and $\sin(x|q|)>.930(.865)x$, so
$$
 J_2-J_3>.080r+.304x .
$$
On this sign sector $D\ge1.188(.75)r\cos(.375)>.828 r$. The upper estimate $M(x)\le 1.001(3.061)x^2/2+(.122(2b^2/\pi)+.04(4b/\pi)+.002)x$ and $x\le.65$ imply $x>.439 r$. Hence $J_2-J_3$ dominates $.083r^2+.016(1-\cos\beta_{\max})\le .088r+.0124x$. If $.65<x<1.15$, $\cos(x|q|)>.408$ and $\sin(x|q|)>.793(.865)x$. The same integral instead gives $J_2-J_3>.010r+.189x>.122$. The two other terms in (5) have sum below $.083+.016=.099$. This proves the strict arclength margin in this sector as well. Compactness gives a positive minimum gap for this particular target and family, without furnishing a curvature estimate for controls that realize it.

A planar integral of velocity with a prescribed magnitude can only lie in its length disk. The last calculation verifies the strict disk condition for the specific original central circle, with the true $a,t$ and the two complete actual caps retained. It does not prove that a family of transverse angles solving this moment equation also obeys the full two-dimensional angular metric and the global curvature/reach constraints. The explicit finite steering of §4 was used for its verified span and curvature properties, not claimed to solve (5) as a vector equality. The global angular derivatives of the actual map (4), all within-half contacts, and the whole signed normal radius remain material parts of the original problem.
