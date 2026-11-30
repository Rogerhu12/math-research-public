# An intrinsic three-piece shortcut between the two prescribed diameter labels

For the [translating complete turn](R938-a-translating-complete-turn-with-two-rigid-caps-and-exact-longitudinal-length.md), put $r=.14$, $R=.07$, $e=.008$, $b=(\pi r+e)/2$, $a=1/2-b$ and $R_c=\sqrt{R^2-\sigma^2/28}$, where $\sigma=2^{-30}$. The well-defined outermost transverse material point on the positive $y$ side is $(y,h)=(w+\sigma/2+R_c,0)$. Take this same point at axial labels $u_P=-1/2$ and $u_Q=.27$. No realization whose induced metric obeys $g_1\le(1+2\cdot10^{-6})g_0$ can keep the two terminal positions assigned to $P,Q$ by the analytic translating turn. The conclusion also excludes the measured separation of the two corresponding canonical labels in the first finite computation, subject to the stated conversion between its finite reference and this analytic metric.

Use the transverse circle arc $(y,h)=(w+\sigma/2+R_c\cos v,-R_c\sin v)$, $0\le v\le\pi/3$. This is entirely in the quadratic portion of the smoothed rounding, since $R_c\cos v>\sigma/2$. Its arclength is $R_cv$. With $p$ denoting positive arclength along this arc, the fixed metric on $|u|\le1/2$ is
$$
(1+h\alpha'(u))^2du^2+dp^2 .
$$
To reach $Q$ from $P$, first cross the left straight tail diagonally in the material $(u,p)$ coordinates, ending at $(-b,p_*)$, where $p_*=R_c\pi/3$. Next keep $p=p_*$ through the entire turn, and finally cross the right straight tail diagonally back to $(.27,0)$. Both diagonals lie on flat strips where $\alpha'=0$. The middle length is $2b+\pi h_*$, where $h_*=-\sqrt3R_c/2$. The metric coefficient stays positive throughout since $R_c<r$. Hence
$$
d_{g_0}(P,Q)\le\sqrt{a^2+p_*^2}+2b+\pi h_*+\sqrt{(.27-b)^2+p_*^2}<.636 .
$$
Indeed $.223<b<.224$, $a<.277$, $.27-b<.047$, $p_*<.074$, and $h_*<-.060$. Squaring gives the two diagonal bounds $.287$ and $.088$, and $2b+\pi h_*<.448-.060(3.14)<.260$. These strict rational comparisons also leave room for either radial endpoint to vary by $10^{-5}$ in this material chart.

The analytic prescribed terminal chord is longer than $.686$ as shown in the diameter comparison of the translating-turn paper. A Euclidean image chord cannot exceed the length of any connecting material path. In particular $\sqrt{1+2\cdot10^{-6}}\,(.636)<.637$, which contradicts that prescription. The argument only needs the pointwise metric upper bound, with no condition on the normal or on curvature.

The first numerical solve kept both of these diameter points at their original terminal positions. Its working and held meshes returned the same terminal chord, greater than $.704$, as follows directly from the saved diameter comparison $.02457399771723806$ using $(\ell-.655)/2$. The proof above applies directly to the analytic reference. For the common floating position primitive the first-form comparison on meshes is only a sampled measurement. An all-domain bound on its first derivative, or the elementary polynomial comparison below, is needed to transfer the continuous inequality to that particular reference.

For the implemented reference centerline, the velocity polynomial is the Taylor polynomial of $\exp(-i\pi z)$ through degree 40, plus $z$ times its endpoint defect, for $0\le z\le1$. The ordinary real-variable integral remainder in the complex norm is at most $\pi^{41}/41!$, uniformly in $z$. Thus in exact arithmetic with the prescribed coefficients the speed vector error is at most $2\pi^{41}/41!<10^{-20}$. The correction to the induced tangent of any material direction is bounded by this quantity times $|du|$. Along the three stated paths $u$ increases monotonically through a total width $.77$, so their total length changes by less than $10^{-19}$. This compares the ideal polynomial field, with the exact integral of that polynomial, to the analytic source; no binary interval enclosure is asserted for a corrected full shell.

For later shapes one may preserve the two separate marked labels at $u=\pm1/2,y=0,h=-R$ which supply the rigid-registered material amplitude. Allow the diameter pair to change its actual chord. For any $u_l<-b<u_r$ with $u_r>b$ in the same two tails, and any transverse circle angles $v_l,v_r\in[-\pi/2,\pi/2]$ on a common side in the quadratic region, every intermediate angle $v$ between $-\pi/2$ and $\pi/2$ whose whole subarcs remain in that region gives
$$
\sqrt{(-b-u_l)^2+R_c^2(v-v_l)^2}+2b-\pi R_c\sin v+
\sqrt{(u_r-b)^2+R_c^2(v-v_r)^2}
$$
as an upper bound on the true chord. The next finite calculation uses the minimum of several such explicit upper bounds and measures image diameter separately. Keeping the terminal $P,Q$ distance above $.600$ would give a positive image-distance witness because the original initial diameter is strictly below $.600$. This leaves a nonempty numerical target interval for that chord; no global completion is inferred from the interval.
