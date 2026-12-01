# A closed R453 family with the original initial metric and exactly equal endpoint areas

Let $X_h$ be the actual complete torus from R453, physical identity `56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e` and coefficient SHA-256 `6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b`. Write $H$ for its original binary terminal phase, $\tau=h/H$, and $A_0,A_1$ for the areas of the complete initial and terminal images of $X$. Define a new physical position on all six charts at every material label by
$$
 k(\tau)=1+\tau(A_0/A_1-1),\qquad
 s(\tau)=\sqrt{k(\tau)},\qquad Y_h(p)=s(\tau)X_h(p).
$$
The fixed metric is precisely $g_*=I_{X_0}=I_{Y_0}$, identity `03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8`. Each of the six spatial position jets is multiplied by the same $s(\tau)$. This specifies the full spatial field, the four marks and all chart transitions. The two coefficients $A_0,A_1$ in this definition are the exact surface integrals for that field. For numerical evaluation they have the directed comparison below.

The resulting closed family satisfies
$$
 A(Y_H)=A(Y_0),\qquad
 \frac{\min_h\operatorname{reach}(Y_h)}{D_0}>.100040651629,
 \qquad\frac{\delta_{\rm mat}(Y)}{D_0}>.050913362708,\qquad
 \delta_E(Y)>0.
$$
Its complete Gram error for this same material registration and fixed $g_*$ is bounded on both sides by $.00388949302808$ and $.00484874275070$. This registration therefore still exceeds one ppm. At an intermediate time its exact area is $k(\tau)A(X_h)$. The stronger condition that this equals $A_0$ for the whole interval remains open for this family.

## Area and normal tube

The all-domain R456 endpoint calculation gives
$$
 1-.0000166264208359750\le A_1/A_0
 \le 1-.0000144890881329538 .
$$
Thus $1\le s(\tau)\le s(1)<1.000008314$ and
$$
 1.00001448929806967\le s(1)^2\le1.00001662669727845.
$$
Surface area is multiplied by $s^2$, hence $A(Y_H)=A_0$ exactly. In particular $Y_H$ and the former terminal image $X_H$ have different areas. Positive similarities preserve smooth chart matching and embeddedness. Distances and nearest-point uniqueness scale by $s$, so $\operatorname{reach}(Y_h)=s(\tau)\operatorname{reach}(X_h)\ge.367$. The initial images coincide and R453 gives $D_0\le3.6685086914405443$. The proof uses the complete true tube of $X$ at each time. [R453](../results/R453-three-step-corrected-complete-normal-tube.md) · [R456](../results/R456-area-obstruction-for-all-registrations-of-the-R453-images.md)

## Material labels and the endpoint images

Use the three outer-equator material labels $(0,2,4)$ from R453. For their centered RMS radii $r_0,r_1$, that result gives $|r_1-r_0|\ge .186793742596199075802507$. Centering and taking a Euclidean RMS commute with a positive spatial scaling. The reverse triangle inequality for centered triples therefore bounds the material distance under every orthogonal registration, including reflections, by $|s(1)r_1-r_0|$ from below. If $r_1\ge r_0$ the expansion increases the difference. If $r_1<r_0$, its possible loss is at most $(s(1)-1)r_0$. For any triple with initial diameter $D_0$,
$$
 r_0^2=\frac19\sum_{i<j}|p_i-p_j|^2
      \le \frac13D_0^2 < (.578 D_0)^2 .
$$
This gives $\delta_{\rm mat}(Y)>.186776113607$.

The same comparison applies to each distinguished endpoint chord of the four individually identified marks. If its terminal length exceeds its initial length, expansion increases that difference. Otherwise its possible loss is at most $(s(1)-1)D_0$. The original lower gap $.00007187$ leaves more than $.000041370018$ on every such chord. Multiplying a surface by a positive constant preserves the four distinct Hölder exponents identifying the endpoints of the chords. The changed lengths exclude congruence by any Euclidean motion. Compactness of the orthogonal group, with bounded translations along any convergent orbit of a compact image, gives $\delta_E(Y)>0$.

## The strain of the new physical position

In the original tangent units let $B_h=g_*^{-1/2}I_{X_h}g_*^{-1/2}-I$. The new tensor is
$$
 g_*^{-1/2}I_{Y_h}g_*^{-1/2}-I=k(\tau) B_h+(k(\tau)-1) I.
$$
The complete R453 comparison gives $L=.0039060547805734\le\sup\|B_h\|\le U=.0048320357126238$. Put $k_{\max}=1/(1-.0000166264208359750)$. The triangle inequality yields the upper bound $k_{\max}(1+U)-1$. At a point attaining the original supremum, the reverse triangle inequality yields the lower bound $1-k_{\max}(1-L)$. The directed results give
$$
 .00388949302808\le
 \max_{h,p}\|I_{Y_h}-g_*\|_{g_*}
 \le .00484874275070.
$$
These are bounds for the new field. They do not establish a strict strain decrease from the old field. The equality of endpoint areas removes the endpoint-area obstruction in R456 for these new images. Other necessary conditions for an improved registration, and convergence in increasing position spaces, remain to be checked.

The exact integer consumer is `scripts/3f95_r262_r453_endpoint_area_expansion.cjs`, commit `4c24e6756e66a3ef55e2ff91c8c940d496e9c139`, SHA-256 `b05bb87f9114a4f069871395a42dd88c757e5a3c0472ec2f6b077efa436fd2d6`. Run `node scripts/3f95_r262_r453_endpoint_area_expansion.cjs`. V8 and a separate Node invocation generated the same displayed bounds. The source enforces the endpoint area ordering, checks both square-root endpoints by exact squaring and uses outward decimal rounding. It consumes the established complete R453 and R456 bounds for the common field.
