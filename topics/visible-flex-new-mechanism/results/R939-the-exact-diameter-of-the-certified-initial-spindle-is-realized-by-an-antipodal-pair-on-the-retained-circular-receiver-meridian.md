# A retained antipodal receiver pair realizes the diameter of the certified initial spindle

**已证明并已计算。** The [shared-jet initial spindle](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md) has
$$
 2.962798186489914\le D_0\le2.962798186489916.
$$
The two extremal points lie on its opposite retained polar receivers. Thus the required thickness $D_0/10$ lies between $.2962798186489914$ and $.2962798186489916$. The proved initial reach is at least $.2979$.

Let $c=\sqrt{1-n_x^2}$ on the receiver's Gauss sphere, $m=n_z$, $R_a(c)$ its parallel radius, $x(c)$ its positive axial coordinate and $O=H-Sh>0$. The squared norm of a point on the receiver is
$$
 x(c)^2+c^2R_a(c)^2+O^2+2O R_a(c)m.
$$
The largest value at fixed $c$ occurs at $m=c$ in the vertical meridian. The corresponding inner center height is $O+(R_a-r_0)c$, also maximal since $R_a>r_0$. This handles the cut $Z\ge Z_R$ for the whole circle, including all its angular directions.

On the added transition write $c=\cos\gamma$, $a(c)=cR_a(c)$, $b$ for the constant outer meridian radius on the following circular segment, $C$ for the initial transition value and $w$ for its width in $c$. With $B=C-w$, $t=(c-B)/w$ and the [exact analytic taper](R939-the-wide-true-spindle-disks-have-complete-moving-receivers-of-reach-greater-than-point-five-eight-eight-five-with-an-exact-round-terminal-sphere.md) $R_m=b+P(t)$, use
$$
 a(c)=bc+w\int_0^tP(v)\,dv,\qquad
 x(\gamma)=x_g+b(\sin\gamma-\sin\gamma_g)+
 \int_{\gamma_g}^{\gamma}P\!\left(\frac{\cos v-B}{w}\right)\cos v\,dv .
$$
The last integral is a finite combination of cosine-power primitives. Since $R_m>0$, $x$ increases and $a$ decreases as $\gamma$ increases along the transition. On each of 4,096 intervals this gives an upper bound for $x^2+(O+a)^2$ using the right endpoint of $x$ and left endpoint of $a$. The resulting outer radius is below $1.477025522929$. The preserved material meridian already has the independent directed bound $1.476164151820$. The initial free and hard shoulder radii are below $1.473357350924$ and $1.395656565$.

At the entrance $\gamma_b=\arccos B$ to the circular segment set $x_c=x(\gamma_b)-b\sin\gamma_b$. The vertical meridian there is $(x_c+b\sin\gamma,O+b\cos\gamma)$. Its largest norm is $b+\sqrt{x_c^2+O^2}$, attained when $\tan\gamma=x_c/O$ provided that point is retained. The maximizer at $\gamma\simeq.7032748647164554$ has $x\simeq.958048914887$, $z\simeq1.129905106702$ and true center height exceeding the required cut by $.060577775845$. Its norm exceeds $1.481399093244957$, larger than all other region bounds. The upper receiver has the reflection $x\mapsto-x$, and the lower receiver is its actual reflection in the plane $z=0$. The two opposite spatial points belong to the closed surface. Their distance gives the exact formula $D_0=2(b+\sqrt{x_c^2+O^2})$.

Workflow 47540574781, job 145737686268, used $.174$ scientific seconds and the saved bound on the original material cap. Archive 15941242965 has 1,092 bytes and SHA-256 `1b07fb832055b62436a4775d196b8deb44ffbdf0869ab7f2de58a2b791f90a49`. [Retained meridian verifier](../scripts/r939_bound_the_diameter_of_the_certified_initial_spindle_by_its_actual_retained_receiver_meridian_and_an_antipodal_witness.py) · [Configuration](../computations/resolve_the_actual_upper_receiver_meridian_of_the_clean_spindle_and_enclose_its_initial_diameter_from_both_sides_20261205.json)
