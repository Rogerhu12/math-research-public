# A genuine compression decreases the certified initial diameter while preserving a complete thickness bound

**已证明。** Consider the [closed shared-jet initial spindle](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md). Write $r_*=.2979$, its proved lower bound on reach. For $0\le d\le .0007$ define
$$\Phi_d(x,y,z)=(x,y,f_d(z)),\quad f_d(z)=z-d\,\chi((z-.116)/.807)\quad(z\ge0),$$
and extend $f_d$ oddly. The function $\chi$ is zero to the left of 0, equals $10t^3-15t^4+6t^5$ on $[0,1]$, and is one to the right of 1. Every image $\Sigma_d$ is an embedded $C^2$ sphere. Both original native openings and the material markings on the waist stay fixed. Each retained spherical cap and its open collar are translated rigidly toward the equator by $d$.

The complete signed tube of every $\Sigma_d$ has radius at least **.2963624**. At $d=.0007$ the actual diameter satisfies **$D_d<2.961915$**, strictly below the [exact original diameter](R939-the-exact-diameter-of-the-certified-initial-spindle-is-realized-by-an-antipodal-pair-on-the-retained-circular-receiver-meridian.md). In particular the tube bound exceeds $D_d/10$ throughout this deformation, including $d=0$. Distinct initial and final diameters imply that the endpoint images are not congruent. The displacement is small and these are new initial geometries. This result by itself supplies no macroscopic family for a fixed metric.

## All ordered pairs on the same transformed surface

On the whole space $\Phi_d$ is 1-Lipschitz, is lower Lipschitz with constant $1-\eta$, and the Lipschitz constant of its derivative is at most $L$, where
$$
 \eta=\frac{15(.0007)}{8(.807)},\qquad L=\frac{6(.0007)}{(.807)^2}.
$$
Indeed $\chi'=30t^2(1-t)^2\le15/8$ and $\max|\chi''|=10/\sqrt3<6$. For any original surface points $p,q$ and unit normal $N_p$, set $J=D\Phi_d(p)$ and $n'=J^{-T}N_p/|J^{-T}N_p|$. The original full tube gives $2|N_p\cdot(q-p)|\le |q-p|^2/r_*$. The chord Taylor remainder has length at most $L|q-p|^2/2$, and $|J^{-T}N_p|\ge1$. Thus
$$
 2|n'\cdot(\Phi_d(q)-\Phi_d(p))|
 \le (r_*^{-1}+L)|q-p|^2
 \le \frac{r_*^{-1}+L}{(1-\eta)^2}
          |\Phi_d(q)-\Phi_d(p)|^2 .
$$
For $r=(1-\eta)^2/(r_*^{-1}+L)>.2963624$ this proves both ordered tangent-ball inequalities on the full closed surface, including all cross-region pairs and poles. If a point at distance $s<r$ had two distinct nearest feet $P,Q$, expanding its two squared distances would give $2s|n'_P\cdot(Q-P)|=|Q-P|^2$, contradicting the strict inequality from $s<r$. This proves the reach bound directly. All numerical constants in this comparison are terminating rationals.

## The diameter comparison uses the retained circular receiver

The original material, transition, free bridge and native shoulder have origin-radius upper bounds $1.476165,1.477026,1.473358,1.395657$ respectively, as proved in the diameter calculation linked above. Their origin radii cannot grow under $\Phi_d$. On the only remaining part, the retained circular receiver, write $O=H-Sh$, $b$ for the positive circular radius, $m$ for the vertical normal component on the upper half, and $Z_R$ for the retained inner cut. The original calculation gives $.6809<O<.6811$, $Z_R>.84050$, and $b<.801$ since $b+O\le b+\sqrt{x_c^2+O^2}<1.481400$. The upper emitter condition $O+(b-r_0)m\ge Z_R$, with $.29999<r_0<.30001$ and $b>r_0$, forces $m>(.84050-.6811)/(.801-.29999)>.318$. Hence its true outer height $z=Z+r_0m$ exceeds $.935$. The lower receiver obeys the reflected inequality. All these points are consequently in the region of literal translation. With $R_*=1.481399093244958$ the resulting squared origin radius there is at most
$$R_*^2-2(.935)d+d^2.$$
At $d=.0007$ its square root is below $1.4809575$, still larger than the bounds used for the other pieces. This proves the stated diameter bound. At intermediate parameters, $\Phi_d$ is 1-Lipschitz and therefore $D_d\le D_0<2.962799$. The two endpoints of each previously certified material path correspond to their literal images under the same map, so every earlier path length upper bound also transfers without changing either label. The [larger contractions](R939-compressing-the-whole-certified-spindle-only-in-physical-height-reduces-its-actual-size-and-loses-the-required-bending-on-the-second-layout.md) need their own global curvature and tube estimates.
