# The original registered shoulder and spindle miss the ten-percent reach condition even at metric error one part per million

**Proved for one fixed two-ended input.** Retain both reflected true relief shoulders through meridian distance $0.24$, the registered north spindle at radius $P_R=0.5455024611671766$, and the two original pole positions at distance $2H$, where $H=5494313615541555/4503599627370496$. Use the annular metric $g=ds^2+p(s)^2du^2$ with radius-definition SHA-256 `9f79e60c27050cf138780bf637ee4030d308d5d69f56183250cf30c714e8e930`. There is no closed embedded $C^2$ surface with these material registrations, reach at least one tenth of its diameter, and
$$
 (1-10^{-6})g\preceq h\preceq(1+10^{-6})g
$$
throughout the annulus, where $h$ is its induced metric. The other free regions may have arbitrary induced metric. This upgrades the exact result for the original clock. The later clock with meridian length $0.9278522512$ changes the length and both end tangents of the test ray.

### Turning data already certified

Write $B=5/H$, so $4<B<4.1$. The claimed reach implies reach at least $1/B$ and absolute principal curvatures at most $B$. Use material indices $260\to340$ in the positive angular direction, $\omega=5\pi/16$, and write $c$ for the positive Clairaut constant and $L$ for the length on $g$. Existing directed enclosures give $0<c<0.45651$ and $1.156<L<1.158$. At the two ends the arcsin of $c/p_i$ is the inclination of the reference tangent in the true physical orthonormal frame, using the nominal reference end radius $p_i$. The earlier interval comparison applies to this frame expression directly. We account for the difference between nominal and true radii below. [Original material geodesic](https://github.com/Rogerhu12/math-research-public/actions/runs/47275218336) and [certified original direction and split](R938-the-two-hard-spindle-rims-exceed-the-turning-budget-of-two-registered-diagonal-geodesics.md).

For the specified support vector $w$ and split $\sigma=0.5437032215029443$, the original finite trace gave a lower excess $>0.01174175$, using two angular lower bounds $\alpha_0\in(0.7921,0.793)$ and $\alpha_1\in(0.3777,0.378)$. Each loss was saturated, equal to $D(\alpha)=(\alpha-\sin\alpha)/B$ up to outward rounding. The true end positions change the projected chord by less than $0.000657$. The true tilted directions in their nominal radial and angular factors differ from the finite frames by angles less than $0.001181$ and $0.000001$, respectively. These are the certified comparisons at the two original indices. [True shoulder and spindle transfer, including the hard-data bounds](R938-the-exact-registered-relief-shoulder-and-spindle-cannot-be-joined-thickly-on-the-admitted-rational-metric.md).

### A distance calibration on the entire induced surface

Put $a=\sqrt{1-10^{-6}}$ and $b=\sqrt{1+10^{-6}}$. Take a continuous periodic function $\phi(u)$ of slope $+1$ on the traversed angular arc extended by $0.002$ at either end. Return linearly to its initial value on the complementary arc. Its Lipschitz constant is one and its oscillation is $\omega'=\omega+0.004<1$. With $\mu=\sqrt{1-c^2/p^2}$ use
$$
 F=a\left(\int^s\mu\,ds+c\phi(u)\right).
$$
On the tested annulus this is one-Lipschitz for $h$ as a length density. Along the registered reference ray $F(E)-F(A)=aL$ and its $h$-length is at most $bL$. Continue the formula by meridian arclength for $0.001$ into each true hard donor, using that donor's own radius in $\mu$ and the original material angle. This matches the value at each seam even when the nominal reference radius differs. The induced norm on each true collar is at most $a$.

Here $F$ has a one-Lipschitz extension across both remaining components. Let $z$ measure inward distance in a hard component from the new collar boundary. The map $(z,u)\mapsto(b_i-z)_+(\cos u,\sin u)$ is one-Lipschitz wherever the true radius is at least $(b_i-z)_+$. On the shoulder side take $b_i=0.478$. Through the two true shoulders the available distance after the collar is $0.479$ and the radius is at least $2.56/\pi>0.81$. Beyond that mapped region use the constant zero in every free region. On the spindle side take $b_i=0.54$. The exact positive cap, its taper and its ruled segment satisfy $|p_z|\le1$ all the way to the pole. After the collar the radius is at least $P_R-0.001>0.54$, which gives the claimed bound and enough radial length before the pole. The intrinsic distance within each complementary component between two rim points of angular separation $\Delta\in[0,\pi]$ is therefore at least $2b_i\sin(\Delta/2)$. Since $\phi$ has both Lipschitz constant one and oscillation $\omega'$, its boundary data satisfy
$$
 ac\min(\Delta,\omega')\le 2b_i\sin(\Delta/2).
$$
Indeed $\sin(\omega'/2)/(\omega'/2)>23/24$ and $0.478(23/24)>0.45651$. [McShane extension on each component](R938-a-cap-extension-calibrates-whole-carrier-distances-and-end-directions-on-a-rotational-sphere.md) followed by gluing gives a global one-Lipschitz $F$ in the induced metric. This prevents shorter competing paths through either pole, through the opposite free annulus, and around the periodic angle. [True shoulder with its length and radius](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md) and [true ruled extension of the positive cap](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md).

### The end tangent of an actual shortest path

Choose any shortest induced geodesic between $A$ and $E$. Its length $\ell$ lies in $[aL,bL]$. At $A$ let $T$ point forward. At $E$ apply the same argument to the reversed path and to $-F$. At either starting end let $e$ denote the angular unit vector oriented in that path's sense and $I$ the meridian unit vector pointing into the annulus. Thus the reference direction is $\sqrt{1-(c/p_i)^2}I+(c/p_i)e$.

For a neighboring donor point $P$ use $D=P-A$, $n=D\cdot N_A$, $v=D-nN_A$ and $\beta=1-B\max(|n|,B|v|^2/2)$, with endpoints exchanged in the reversed case. The projection estimate for a true shortest path gives, for $t=1/4$,
$$
 T\cdot D\le
 \beta\big[(b-a)L+F(P)-F(A)\big]+(1-\beta)t+|n|
       +\tfrac12|v|^2(1/t+B^2t/3).
 \tag{1}
$$
It follows by parallel-transporting $v$ along the first $t$ units of that path, adding $(1-s/t)v(s)$, projecting back inside the reach tube, and comparing lengths. The distance lower bound for the competing route is $F(E)-F(P)$. No derivative control of $h-g$ is used. [Full projection inequality](R938-finite-metric-error-and-a-positive-tube-constrain-the-end-tangents-of-a-true-shortest-curve-between-registered-points.md).

Use the two true rim neighbors at signed true arclength $\pm d$, $d=0.0004$. For each neighbor $|D|,|v|\le d$, $|n|\le Bd^2/2$ by the two tangent balls, and $1-\beta\le B^2d^2/2$. Its chord differs from $\pm de$ by at most $4.6d^2/2$. Indeed the true latitude's geodesic curvature is $|p_s|/P_i$, its absolute normal curvature is bounded by $B$, and both donor radii $P_i>0.54$ have $|p_s|\le1$ here. The calibration gives $F(P)-F(A)=\pm acd/P_i$ exactly, including after reversal. Applying (1) twice gives
$$
 \left|T\cdot e-a c/P_i\right|
 \le (b-a)L/d
 +d\left(2B^2t/3+B/2+1/(2t)+4.6/2\right)+B^2d^2/2
 <0.0067 .
$$
The boundary hypothesis implies $ap_i\le P_i\le bp_i$. Replacing $ac/P_i$ by $c/p_i$ costs at most $1-a/b<0.0000011$ since $c/p_i<1$. The true hard pieces, rather than the truncated rim array, give these neighbor chords.

The remaining sign is determined by the point at true meridian distance $d$ into each hard donor. Its chord differs from $-dI$ by at most $Bd^2/2$. Along this short donor path $p>0.54$ and $F(P)-F(A)=-a\int_0^d\mu\,ds<-0.53ad$. Substitution in (1), with the same bounds as above, yields $T\cdot I>0.52$. Both angular components lie in $(-0.86,0.86)$ because $P_i>0.54$, $p_i\ge P_i/b$, and $c<0.45651$. Thus the actual endpoint angle from the nominal tilted direction is less than
$$
 \frac{0.0067+0.0000011}{\sqrt{1-0.86^2}}<0.014 .
$$

### The strict remaining excess

On the physical minimizing geodesic the two lengths $a\sigma L$ and $a(1-\sigma)L$ are disjoint. Each exceeds $0.5$, enough to saturate both turning losses. Test the previously paid angle bounds decreased by $0.014+0.001181$ and $0.014+0.000001$, respectively. These are valid lower bounds on the two actual angles even if either actual angle is larger. On both intervals used to decrease the old bounds, $0\le D'(\alpha)=(1-\cos\alpha)/B<0.08$ since $\alpha<0.8$ and $B>4$. The available excess on this actual shortest geodesic is strictly greater than
$$
 0.01174175-0.000657-(b-1)1.158
         -0.08(0.014+0.001181+0.014+0.000001)>0.0087 .
$$
The two end turning inequalities require that excess to be nonpositive. This proves the claim at the finite tolerance using the existing three directed receipts. The contradiction is specific to these registrations and the original fixed annular metric. It does not transfer to the longer released lapse or certify a whole surface for that input.
