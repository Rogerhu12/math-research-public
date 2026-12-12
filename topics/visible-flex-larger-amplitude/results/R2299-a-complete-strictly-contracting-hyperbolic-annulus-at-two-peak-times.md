# R2299. A complete strictly contracting hyperbolic annulus at two early test times

**Computer-assisted theorem.** On the actual R2151 fine sphere at both $t=5/256$ and $t=0.015225383132953851$ (the exact stored binary64 time), all longitudes of the native shoulder rows $60\le j<167$ have
$$K<-.03,\qquad dx(v)\,dz(v)>.02736$$
for either asymptotic tangent of physical unit length. The closed interval has endpoints $x_{60}=0.2861955669272921$ and $x_{167}=1.4709311296944048$ (displayed as binary64 round trips). Rows $59\le j<168$, from $0.2796727744335041$ to $1.485234123137752$, give $K<-.006$ and the common gap $.02626$.

| Physical time | Strong-ring lower bound | Wider-ring lower bound | Cells proved $K<-.03$ of 67,584 |
|---|---:|---:|---:|
| $5/256$ | .02793452 | .02682196 | 29,119 |
| .015225383132953851 | .02736927 | .02626171 | 29,093 |

**Exact finite displacement.** Let $\chi$ be constant on each side of the strong annulus with $0\le\chi'\le.001$ supported in its interior. For the actual new position $P-\chi(x)e_z$ the change of both squared unit asymptotic lengths is
$$-2\chi' dx(v)dz(v)+(\chi')^2dx(v)^2\le-.0354\chi'.$$
Indeed R2151 gives $dx(v)^2<1/.05187<19.28$. Each outer component undergoes a rigid translation. The inequality allows arbitrary smooth changes of the cutoff within the stated rate. On the wider annulus the same argument gives $-.0332\chi'$. These numerical margins concern the two tested times. By compactness and spatial $C^2$ continuity the strict transverse sign and strict negative curvature on the strong annulus persist on an open time neighborhood of each. The six-jet repaired positions have uniformly Lipschitz second derivatives there by their finite smooth pieces and $C^2$ matching. Thus [R2250](R2250-signed-physical-metric-correction-on-a-closed-saddle-annulus.md) applies to actual signed variations supported inside the ring with time cutoffs in those neighborhoods, preserving the initial metric.

**Proof of the interval test.** On every closed native radial cell and each of 192 quarter-longitude arcs form $n=P_x\times P_q$, $d=n\cdot n$, $(A,B,C)=n\cdot(P_{xx},P_{xq},P_{qq})$ and $D=B^2-AC$. With $d>0$, $K=-D/d^2$. When $D>0$ and $C\ne0$, representatives of the two null tangents in coordinates are $(1,s_\pm)$, $s_\pm=(-B\pm\sqrt D)/C$. The product of the two vertical speeds is $H/C$, and their mean is $T/C$, where $H=Cz_x^2-2Bz_xz_q+Az_q^2$, $T=Cz_x-Bz_q$. Positive tests $CH>0$, $CT>0$ therefore settle the sign for both. Define $b=(|T|+|z_q|\sqrt D)/|C|$ and $e=(\|P_x\|+(|B|+\sqrt D)\|P_q\|/|C|)^2$. The lower bound for each unit product is $|H/C|/(be)$. All reported signs and margins include the complete rectangles, and horizontal material mirrors extend the quarter to the whole longitude. On the reflected shoulder the corresponding signed shoulder coordinate gives the same statement.

The program uses 256-bit Arb, the exact rational cardinal times and repaired R2151 bases, quintic Hermite data including the disk-side seam, Chebyshev derivatives and interval trigonometric sums. Both times also share the certified negative-curvature box $[x_{54},x_{163}]\times[19\pi/384,128\pi/384]$ in their large connected verified component, which contains an intrinsic ball of radius $>.10121$. The lower singular-value bound for the material differential also bounds the length of any path reaching this box's boundary.

[Native curvature program](https://github.com/Rogerhu12/math-research-public/blob/d3a41894d0dd6063b23f63cb29c1bc65e5806664/.github/workflows/larger-6b811939-directed-negative-curvature-components.yml) · [Curvature run](https://github.com/Rogerhu12/math-research-public/actions/runs/48914721491) · [Both-root program](https://github.com/Rogerhu12/math-research-public/blob/75debbdf12af43786a7de62c3fe6a2b017812bf8/.github/workflows/larger-6b811939-directed-transversality-of-saddle-rings.yml) · [Ring run](https://github.com/Rogerhu12/math-research-public/actions/runs/48915050765). SHA-256 of the ring JSON and cell mask, respectively:

```
5/256       5fc5ccbe381dd875912f2203ff39bdea94aefc082d3a795b0d142c3b37aba5df be2587a2784b092701720c232bdf175fe050341bf38ca0483d7ec0c253117140
.015225...  fe52ac901108f59034c14d863908c1bf148580b993def9b9b622b6689241891d 77661ad91e91df5a464cea0d8fd8c349ba503100f8d2286e878515f47fd0f838
```
