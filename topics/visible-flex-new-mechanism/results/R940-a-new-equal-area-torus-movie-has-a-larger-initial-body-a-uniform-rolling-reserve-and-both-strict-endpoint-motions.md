# A new equal-area torus movie with a larger initial body and uniform rolling reserve

Let $X_t$ be the original certified 208-piece torus with exactly constant area $A$. Write $N_t$ for its parameter normal, which points inward, and $M_t=\int H_{N_t}\,dA$. Its true outward and inward cut radii $U_t,V_t$ both satisfy $U_t,V_t\ge r=0.263241983$. [The original geometry proof](R940-the-complete-two-foot-tree-and-covariant-focal-tree-on-the-208-positive-rational-torus-pieces-have-small-explicit-remainders.md) concerns this input. Its initial directed bounds have since been improved to $U_0>0.28620599$, $V_0>0.26339299$. Set $d_0=0.0114$, $d_m=0.0006$ and $A_*=A+2d_0 M_0$. The new initial surface is $X_0-d_0N_0$. Its true diameter belongs to $(2.65521980616203,2.65521983]$ and its reach exceeds $0.27479299$.

## An explicit material movie

During $0\le t\le1/16$, set $u=0$ and $d=d_m+(d_0-d_m)(1-3v^2+2v^3)$ with $v=16t$. During $1/16\le t\le1$, take $u=(16t-1)/15$ and $d=d_m$. Use the same material points throughout and set
$$
F_t=s_t(X_u-dN_u),\qquad s_t=\sqrt{\frac{A_*}{A+2dM_u}}.
$$
The [parallel-area and directed cut formulas](R940-the-midpoint-of-the-two-directed-cut-radii-maximizes-thickness-at-prescribed-area-on-every-parallel-torus.md) give $|F_t|_{\rm area}=A_*$ and cut radii $s_t(U_u-d),s_t(V_u+d)$. The actual input has a spatially $C^2$ Gauss lift on its glued pieces, so the indicated registration is $C^2$ in space and continuous in that topology. All offsets above lie inside the original two-sided tube.

Put $b=\sqrt{A_*/A}$. Positivity of the torus parallel area out to both sides of $r$ implies $|M_u/A|\le 1/(2r)$ and hence $s_t\ge b/\sqrt{1+d/r}$. Along the moving original torus $d=d_m$. On the initial segment $U_0\ge r+2(d-d_m)$ since $r+2(d_0-d_m)=0.284841983<0.28620599$. Consequently,
$$
s_t(U_u-d)\ge b\frac{r-2d_m+d}{\sqrt{1+d/r}},\qquad
s_t(V_u+d)\ge b\frac{r+d}{\sqrt{1+d/r}}.
$$
Both right-hand sides increase for $d\ge d_m$. The interval computation gives
$$
\operatorname{reach}(F_t)\ge b\frac{r-d_m}{\sqrt{1+d_m/r}}>0.2670418922
>\frac{2.65521983}{10}+0.0015199092
$$
at every real time. Alternatively one can keep $u=t$ for the whole movie and take $d=d_m+(1-t)^2\min\{d_0-d_m,(U_t-r)/2\}$. Continuity of the directed cut radius follows from the compact blown-up secant quotient. The same estimates and endpoint witnesses hold. The first definition only requires the old six-jet movie and its physical integrals.

## Directed endpoint computation

Two endpoint quadratures used 16,493 and 14,233 subdivision visits, accepted 11,762 and 10,632 leaves, and had zero unresolved accuracy leaves. The target area lies in $[15.305435,15.306565]$, $b$ lies in $[1.0178604,1.0179396]$, and the true terminal factor lies in $[1.016951,1.017049]$. The initial and terminal offset marker locations were evaluated with 224-bit interval arithmetic using their respective Gauss maps and actual scale factors. The two weighted orthogonal Procrustes branches give
$$
\delta_{\rm mat}>0.3065979790D_0,\qquad
\text{other branch}>0.4717844755D_0.
$$
A terminal chord exceeding the entire initial diameter gives the independent absolute bound $\delta_E>0.0835356647$ at the same time. This movie has a new first fundamental form throughout the initial segment and on every original section. Its complete common material metric and its fixed-target refinement remain open. The previous $1519$ ppm lower bound used a different pair of endpoint surfaces.

The source is [the released area and marked-motion driver](../scripts/r940_certify_the_larger_common_area_of_the_thick_released_initial_torus_and_both_actual_terminal_motion_branches.py), blob `3211ab0357c824aae919327c68b7deaa13438261`. Run 48292075064 exited during module import before either integral. Restoring the signed-point module led to commit `97695e868ed41ecf82c52e0df015395651f70ff4`, run 48292271109, job 148262537113, artifact 16279236652 (852 bytes), SHA-256 `d4def9c2b83a557f4ceda53644be8ee886039f713ba60c44383f47b2125bb565`.
