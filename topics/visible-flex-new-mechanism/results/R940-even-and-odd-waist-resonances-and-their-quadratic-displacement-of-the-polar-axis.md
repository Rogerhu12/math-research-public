# Even and odd waist resonances and their quadratic displacement of the polar axis

**Proved.** There is a smooth closed rotational reference sphere with diameter below $5.926$ and reach above $.987$, equatorial geodesic of length $2\pi$, and two saddle intervals separated by a positive interval on each hemisphere. Its Neumann resonances among positive integer frequencies are precisely **two and three**. Their scalar equations have independent controls on a positive interval.

For every $A_2 A_3\ne0$ there is a formal branch through all orders on which the waist speed in normal angle is
$$
          W(\eta)=1+e(A_2\cos(2\eta)+A_3\cos(3\eta))+O(e^2).
$$
The metrics on the branch are rotational and may vary with $e$, with first change of order at least two. For a fixed order $m\ge2$ and fixed small $e$, taking the degree-$m$ embedding and moving its material angle through any interval of phases gives a family of smooth embeddings with relative metric error $O(|e|^{m+1})$ against **one** metric independent of phase. The two strict geometric inequalities persist for sufficiently small $|e|$.

The only mirrors imposed on the branch are the $xz$ plane and the equatorial plane. Take the midpoint of the two pole positions and subtract the mean position on the equator in material angle. This vector is
$$
             e^2 A_2 A_3\,\mathcal L\,e_x+O(e^3),\qquad
                             .0408<\mathcal L<.0417.                       \tag{1}
$$
It detects an actual transverse shift of the polar axis relative to the waist, forbidden by half-turn symmetry. It is a small effect in this example. At phase $\pi$ the marked displacement is at least $|e A_3|/4-O(e^2)$. The images under the phase operation are constant. Neither convergence at fixed nonzero $e$ nor a large change of marks nor a change of unmarked image follows from this formal construction.

## The double resonance

Use $f''=Bf$, $f(0)=1$, $p=f'$, $p(0)=0$, radius $1/f$ and height $z=\int_0^x f^{-2}\,dx$, with $x$ increasing from the waist. Reflect the reference to the lower hemisphere. A Neumann resonance at $j$ means that the solution
$$
             Y_j''=j^2 B Y_j,\qquad Y_j(0)=1,\quad Y_j'(0)=0
$$
decays at infinity. Write $U_j=Y_j'/j$. On the terminal interval $B=q^2>0$ this condition is exactly $U_j+qY_j=0$ at the join.

As a block limit take the successive values $-1,a^2,-1,q^2$, with $a=1.15$. Give the first three blocks respective lengths
$$
       \arctan(.34),\qquad \log(1.83)/a,\qquad \arctan d .
$$
After the first two blocks let $(Y,U)$ and $(Z,V)$ be the pairs $(Y_j,U_j)$ at two and three respectively. Define
$$
                         d=\frac{YV-ZU}{YZ+UV} .
$$
This quantity is positive. For a negative unit block of length $\beta$, $Y_j+iU_j$ is multiplied by $\exp(-ij\beta)$. Thus the two ratios $U_j/Y_j$ coincide at the third exit. Take $q=-U_2/Y_2$ there. The derivative of the two terminal equations with respect to the third length and $q$ has rows $Y_j(-j(1+q^2),1)$ for $j=2,3$, so it is nonsingular.

The [integer interval calculation](../scripts/r940_bound_the_axis_drift_generated_by_the_second_and_third_harmonics_of_one_thick_sphere.js), run by Node with no dependencies, gives
$$
 \begin{gathered}
           .73517<d<.73519,\qquad 1.15126<q<1.15127,\\
           2.96207<z(\infty)<2.96208,\\
 \begin{array}{c|c|c|c|c|c|c}
 f&p&z&Y_2&U_2&Y_3&U_3\\ \hline
 .94677&-.32190&.34000&.79276&-.60954&.55435&-.83228\\
 .94534& .31627&.96353&.63742& .27879&-.41474&-.71678\\
 .94899&-.30514&1.62379&.45623&-.52524&-.54305&.62519
 \end{array}
 \end{gathered}
$$
Each table entry has error less than $.00001$. In a block with $B=\sigma b^2$, $\sigma=\pm1$, use $u=\tan(bx_{\rm loc})$ on a negative block or $\tanh(bx_{\rm loc})$ on a positive one. Thus $c=1/\sqrt{1-\sigma u^2},s=cu$. Form $c_j,s_j$ by taking the $j$th power of $c+\iota s$ with $\iota^2=\sigma$. The transfer on $(Y_j,U_j)$ has rows $(c_j,s_j/b),(\sigma b s_j,c_j)$. At $j=1$ this is the transfer for $f,p$. The height increment is $s/(b f_{\rm start} f)$, and the final infinite increment is $1/[f(p+qf)]$ at the join. The entire endpoint calculation therefore uses only arithmetic and square roots.

On the positive blocks $1+p^2-B f^2<0$. The angular rate $n=f/\sqrt{1+p^2}$ is maximized at $p=0$, with values $\sqrt{f^2-p^2/B}$ below $.905$ and $.912$ respectively. The two negative blocks have $n\le f\le1$ by the same constants. This bounds $n$ and $|B|n^3$ by $1.007$. In the finite part $f>.90$, $z<1.624$. The last block has $z-p/f$ decreasing to $z(\infty)-q>0$, so the largest norm occurs at the pole. The normal layers are ordered up to slightly beyond $.987$ by the monotone height argument of the [amplitude jet construction](R940-changing-the-real-waist-amplitude-on-a-fixed-thick-sphere-through-fourth-order.md).

Smooth each jump by a short monotone transition flat at either end. Choose the third length and the last rate to preserve the two resonances. The transfers and their derivatives converge as the interpolation lengths tend to zero, by using unit-interval coordinates for the transitions. Thus the preceding nonsingular derivative gives the choices by the implicit function theorem. The geometric bounds persist by their strict margins, using the adjacent range of $B$ at each transition.

### Removing all unwanted integer resonances

In a subinterval of the terminal positive block add three smooth translates of one nonnegative compactly supported nonzero bump to $B$, with independent small real coefficients. The translates are equally spaced with disjoint supports. Fix $x_d$ beyond them, leaving $B=q^2$ from $x_d$ on. At any resonant $j$ the derivative of $U_j+qY_j$ at $x_d$ is
$$
                    \frac{j}{Y_j(x_d)}\int_0^{x_d} \delta B\,Y_j^2\,dx    \tag{2}
$$
by the Wronskian. On the supports at zero bump coefficients $Y_j$ is an exponential, so any three such rows with distinct $j$ are independent by the Vandermonde determinant. Keep two and three resonant by solving for the first two bump coefficients as analytic functions of the third near zero. For each other positive integer $j$ the determinant function along this curve either starts nonzero or has nonzero derivative at zero by (2). Each is analytic on the common parameter interval by the linear ordinary differential equations. Avoid their countably many zero sets. This permits an arbitrarily small adjustment with all unwanted resonances removed, while retaining the independent controls for two and three. The geometric bounds persist and the adjustment can be taken after the strict inequalities in (1) have been imposed by continuity as below.

## Integration to every formal order with only two mirrors

Use the [finite-order pole and matching rules](R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md), now with all positive angular frequencies. In the orthonormal meridian and angular frame put
$$
   g_0=1+p^2,\qquad n=f(1+g_0u)/\sqrt{g_0},\qquad m=f^2v,\qquad
   H=\frac{Bu^2+v^2}{1+g_0u} .
$$
Here $n$ is the angular rate, $m$ the mixed rate, and Gauss sets the remaining entry of $dN$. Equation (1) of that construction is unchanged. Use full cosine and sine series for $u$ and $v$ respectively. At order one use
$$
             u=-\sum_{j=2,3} A_jY_j\cos(j\theta),\qquad
             v=-\sum_{j=2,3} A_jU_j\sin(j\theta)
$$
as coefficients of $e$.

One extra frequency needs care at the pole. In $y=\exp(-q(x-x_d))$ the variables $Q=(u+i v/q)/y^2$, $D=y^2g_0$, $T=|Q|^2/(1+D\operatorname{Re}Q)$ and $P=Q-DT/2$ obey the same polynomial induction with $y$ powers of the parity of the angular frequency. For all $j\ge2$ the bounds are
$$
       P_{-j}=O(y^{j-2}),\qquad P_j=O(y^{j+2}).
$$
At $j=1$ use $P_{-1}=O(y)$ and $P_1=O(y^3)$, with the same mean bound $P_0=O(y^2)$. In the proof that $T_j=O(y^{|j|})$ from $T=|P|^2-D^2T^2/4$, a pair of negative indices of smaller absolute frequency one is now allowed since $P_{-1}=O(y)$ gains two powers over the nominal exponent $-1$. Every other product satisfies the same inequalities as before. In the radial equation for $Q_{-1}$ the source is $(q f p y^2-D)T_1=O(y^3)$, and the homogeneous exponent is $-1$. Exclude that singular solution. In the positive-frequency equation for $Q_1$ the leading $y$ coefficient equals that of $DT_1/2$, as for higher $j$. This gives the claimed bounds and smoothness of the unwound tensor, with **no** free pole coefficient at frequency one.

For $j\ge2$ the regular pole still has one free coefficient per frequency. Integrate downward from the pole, imposing at the waist zero mixed coefficients at every $j\ge2$. At each order choose the nonresonant coefficients by linear transfer, with only finitely many modes involved. The two resonant rows at order $d\ge2$ use the two positive-block bump coefficients at degree $d-1$ as controls. They enter through the first-order solutions with nonzero factors $A_2,A_3$. Their coefficient matrix is invertible. Indeed the mixed waist row for a linear solution continued back from the pole is a nonzero multiple of $U_j(x_d)+qY_j(x_d)$ by pairing against the Neumann solution, so at resonance its derivative is the same nonzero multiple of (2). Fix the remaining homogeneous choices at two and three arbitrarily, for example by keeping their initial $u$ coefficients fixed through each new order. At degree two the quadratic sources have only frequencies $0,1,4,5,6$. Thus the controls of degree one vanish. This is a formal construction with no denominators estimated uniformly in the order.

The missing mixed coefficient at $j=1$ vanishes automatically. The pole solution gives a single-valued frame on the northern disk by integration of the flat connection. Write $T_s$ for the unit tangent toward the pole at the waist. Since the reference waist is geodesic, its frame satisfies $\partial_\theta T_s=-mN$ there, also for every controlled profile. Suppose a first nonzero mixed waist term occurred in degree $d$ as $m=\lambda\sin\theta$ at that degree. All lower mixed terms vanish and all other modes in that degree have already been removed. Integrating the frame equation in that degree gives $0=-\lambda\pi e_y$ because the initial normal is $(\cos\theta,\sin\theta,0)$. This proves the claim. Reflect at the waist to close the sphere. Turning and translation closure of the waist give mean one and no first harmonic in $W=d\theta/d\eta$, by integrating $W(-\sin\eta,\cos\eta)$ around the waist. These arguments hold coefficientwise. The finite reflection group can be normalized to the two stated mirrors by the orthogonal character projectors. Any common translation along the first axis cancels in (1).

The implicit controls describe rotational metrics as formal functions of $e$. For a fixed truncation evaluate their polynomials and use the actual rotational metric of that profile. The finite truncation of the embedding then has metric error of the next order by Taylor multiplication, and angular shifts do not change this estimate. All coefficients are smooth at the poles as proved above. The strict diameter and reach margins persist by $C^2$ openness.

## Physical horizontal displacement

Write the rotation reference as $X=f^{-1}e_r+ze_z$ in the moving cylindrical frame. At unit coefficient in the $j$th input, $j=2,3$, the first displacement is
$$
     a_j\cos(j\theta)e_r+c_j\sin(j\theta)e_\theta+h_j\cos(j\theta)e_z,
 \qquad
 a_j=-\frac{Y_j}{(j^2-1)f},\quad c_j=-\frac{a_j}{j},\quad
 h_j=p a_j+\frac{U_j}{j(j^2-1)} .
$$
Direct differentiation gives $h_j'=p a_j'$, $a_j'=(pY_j/f-jU_j)/[(j^2-1)f]$, and all three linear metric variations vanish. These fields have the required first waist normal-angle data and zero mixed rate there by the reflection. Uniqueness of the linear Cauchy equations and frame integration fixes the displacement up to a discarded common rigid motion.

The only quadratic source for frequency one is the product of these two modes. The profile change at order two has rotational metric and contributes no such forcing. Divide by $A_2 A_3$ and let $a\cos\theta,c\sin\theta,h\cos\theta$ denote the cylindrical components at frequency one and degree two. Write $l_j=j a_j+c_j$. Define
$$
 \begin{aligned}
 D&=-f(l_2l_3+6h_2 h_3)/2,\\
 A&=-f^2(a_2'a_3'+c_2'c_3'+h_2'h_3')/2,\\
 E&=(a_2' l_3+3h_2'h_3-a_3'l_2-2h_3'h_2)/2 .
 \end{aligned}
$$
The angle-angle, meridian-meridian and mixed metric coefficients at that frequency give respectively
$$
            a+c=D,\qquad h'-p a'=A,\qquad h=pD+fc'-f^2E.
$$
For example the mixed first-order products have sine-one coefficient $-E$ by the signs of $\cos(2\theta)\sin(3\theta)$ and $\cos(3\theta)\sin(2\theta)$. Put $G=f(h-pD)$, so by differentiation
$$
       G'=fA-f^2 p E-B f^2D,\qquad c'=fE+G/f^2 .
$$
At the waist $G=0$ by reflection. The horizontal mean coefficient is $(a-c)/2=D/2-c$. Since $D(0)=-1/12$ and $D(\infty)=0$, integrating twice gives precisely
$$
              \mathcal L=\frac1{24}
                  -\int_0^\infty\left[fE+(z(\infty)-z)
                            (fA-f^2p E-Bf^2D)\right]\,dx .                 \tag{3}
$$
On the end $Y_j=Y_j(x_d)y^j$, $U_j=-qY_j$. This gives absolute convergence, also justifying the order of integration. Formula (3) involves only linear fields and the reference profile.

The same script encloses $\mathcal L$ at the block limit in $(.0408539,.0415886)$. Use 4096 equal subintervals in each of the three local variables $u$ above and in $y$ on the end. The finite Jacobian is $dx/du=1/[b(1-\sigma u^2)]$. On the end the factors $a_j,c_j,a_j',c_j'$ carry $y^{j+1}$, and $h_j,h_j'$ carry $y^j$. Remove these powers before interval evaluation. The quantities $D,A,E,G'$ carry respectively $y^4,y^3,y^5,y^2$. Use $z(\infty)-z=1/[f(p+qf)]$ and $|dx|=dy/(qy)$, so the final integrand carries $y^3$ with no pole. The script bounds the integral by enclosing values on each whole subinterval and multiplying by its length. All integer interval operations round outwards in units of $10^{-32}$. The strict bounds (1) persist under the two small profile adjustments by continuous dependence, using the explicit final powers.

Finally take the three waist angles $0,2\pi/3,4\pi/3$ and shift by $\pi$. Counterrotate the image by $\pi$ about the vertical axis. The second harmonic cancels from the difference on these marks and the third contributes the common signed radial change $e A_3/4$ to leading order. Any optimal further alignment has orthogonal part $O=I+O(|e|)$, since four affinely independent reference points already stay within $O(|e|)$ under the counterrotation. Average the three radial projections of the marked differences. A translation cancels by the zero sum of the three radial directions. Orthogonality gives $v\cdot(O-I)v=-|(O-I)v|^2/2$ for each initial unit radial direction, so the extra linear part costs only $O(e^2)$. This proves the stated lower bound for the marked displacement.
