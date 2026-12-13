# Convex center potentials localize pressure even for accumulating double feet

**Proved.** Use the [actual and focal contact functionals](./R940-only-antipodal-contact-mass-can-load-the-strict-curvature-part-of-a-limit-image.md) on a compact embedded $C^{1,1}$ surface $S$ with unit lower reach. Write $F_\sigma$ for each sign's finite nonnegative measure of records. A record has base $p$ and either a unit tangent $u$ (focal) or a distinct foot $q$ with $C_\sigma(p)=C_\sigma(q)$ (actual). Write $C_\sigma(p)=p+\sigma N_p$, $\mu_\sigma$ for the base marginals, and suppose
$$
                     \int L_V\,dF+\int_S h N\cdot V\,dA=0              \tag{1}
$$
for all smooth ambient fields, with $h$ bounded. The following estimates require no lower bound on the lengths of the actual chords and no bound on their number.

Set $a=C_+(p)$ and $b=C_-(p)$. For any smooth function $f(a,b)$ of two ambient vectors the [joint center equation](./R940-the-two-rolling-centers-and-a-fourth-order-comparison-of-opposite-pressures.md) remains valid with jump terms:
$$
 \int f(a,b)\,dm=\int L_b f\,dF_+ -\int L_a f\,dF_- ,
             \qquad m=-\mu_++\mu_-+h\,dA .                            \tag{2}
$$
On the focal records use
$$
     L_b f=4D^2_{bb} f[u,u]+2N_p\cdot D_b f,\qquad
     L_a f=4D^2_{aa} f[u,u]-2N_p\cdot D_a f .
$$
On an actual record put $v=q-p$, $P_p=I-N_p\otimes N_p$, and use the appropriate one of
$$
 \begin{aligned}
 L_b f&=\frac{2}{|v|^2}
           [f(a,b+2v)-f(a,b)-2D_b f(a,b)\cdot P_p v],\\
 L_a f&=\frac{2}{|v|^2}
           [f(a+2v,b)-f(a,b)-2D_a f(a,b)\cdot P_p v].
 \end{aligned}                                                        \tag{3}
$$
The jumps leave the matching center fixed. The function $g(p)=f(a,b)$ is evaluated on the original sites, without any choice of inverse to either center map. Either operator is uniformly bounded for a fixed smooth test because the normal component of $v$ is $\sigma|v|^2/2$. In particular (2) can be used on arbitrarily crowded center fibers. We also prove a pure-sign consequence below.

## A scalar equation before introducing the centers

Write $d$ for signed distance, positive outside, $d_\eta$ for smoothing by the fixed smooth radial probability kernel of the [rolling-center proof](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md), and $W_\eta=\nabla d_\eta$. All tests are cut off in a fixed small tube away from the surface. For a smooth scalar $g$ on ambient space put
$$
 B_\sigma g=
 \begin{cases}
 D_N g + \sigma D^2g[u,u] & \text{on focal records},\\
 \dfrac{2\sigma}{|v|^2}
       [g(q)-g(p)-Dg(p)\cdot P_p v] & \text{on actual records}.
 \end{cases}
$$
Initially there is a finite signed measure $m$ such that
$$
                              \int B_\sigma g\,dF=\int g\,dm .         \tag{4}
$$
To verify this use $V=g W_\epsilon$ in (1). The functions $L_{W_\epsilon}$ are uniformly bounded. For the focal terms this follows from the rolling-center estimates. For actual records of small length use formula (2) of the actual contact proof and integrate the second derivative along the straight chord. If $y$ lies on that chord, $D^2 W_\epsilon$ may be large, but contracting it with $N_p$ is not uniformly controlled there by the near-site estimate alone. Instead use the exact endpoint formula
$$
 L_{W_\epsilon}=\frac{2\sigma}{|v|^2}
          \big[N_p\cdot DW_\epsilon(p)P_pv
                       -N_q\cdot(W_\epsilon(q)-W_\epsilon(p))\big].
$$
For $|v|\ge\epsilon$ the first term in brackets is $O(\epsilon |v|)$ by $N_p\cdot DW_\epsilon(p)=O(\epsilon)$. The second is $O(|v|^2)$ since $N\cdot W_\epsilon=1+O(\epsilon^2)$ and
$|(N_q-N_p)\cdot W_\epsilon(p)|\le |v|^2/2+C\epsilon |v|$. For $|v|<\epsilon$ use the straight-chord formula just mentioned: the crossed kernel sites are within $2\epsilon$ of $p$, so $N_p\cdot D^2 W_\epsilon=O(1)$ there by moving one derivative to the kernel in $D^2d\,\nabla d=0$.

In the product test the differentiated scalar terms on a fixed actual pair tend to $-B_\sigma g$. This passage is dominated even for short chords. The two coefficients of $Dg(p)\cdot P_p v$ and $g(q)-g(p)$ are $N_p\cdot W_\epsilon(p)$ and $N_q\cdot W_\epsilon(q)$, both approaching one and differing by $O(|v|)$ by the uniform Lipschitz bounds. The focal terms behave as in (5) of the rolling-center proof. Thus (4) follows by weak-star compactness of the undifferentiated terms independently of $g$. We will identify $m$ after the next estimate.

## A nonnegative error on every record

Near $S$ put
$$
  G_\sigma(x)=|x|^2/2+\sigma d(x)-d(x)^2/2 .
$$
It has the global convex extension
$$
        \sup_{c\in C_\sigma(S)}
                 [x\cdot c-|c|^2/2+1/2].
$$
Indeed each such center has signed distance $\sigma$ and the signed distance is one-Lipschitz. Equality in the distance lower bound $|x-c|\ge1-\sigma d(x)$ is attained at the center of the nearest foot. In the tube $\nabla G_\sigma=C_\sigma(x)=x+(\sigma-d)\nabla d$.

For the smoothed potential set
$$
 A_{\sigma,\eta}=
 \begin{cases}
 u\cdot D^2 G_{\sigma,\eta}(p)u,&\text{focal},\\[2mm]
 \dfrac{2}{|v|^2}
  [G_{\sigma,\eta}(q)-G_{\sigma,\eta}(p)
                              -\nabla G_{\sigma,\eta}(p)\cdot v],
                                      &\text{actual}.
 \end{cases}
$$
Both values are nonnegative. We claim
$$
                      A_{\sigma,\eta}= B_\sigma d_\eta + O(\eta^2),
                  \qquad \int A_{\sigma,\eta}\,dF=O(\eta^2).          \tag{5}
$$
For a scalar $g$, $B_\sigma g$ equals $D_N g$ plus $\sigma$ times the focal second derivative or the normalized second difference with **full** chord $v$, since $N_p\cdot v=\sigma |v|^2/2$. Now $D_N d_\eta=1+O(\eta^2)$, and $|x|^2/2$ contributes exactly one to either second-order operator. It remains to bound that operator on $(d^2)_\eta$.

On the surface its full gradient is $O(\eta^2)$ by expanding $2d\nabla d$ about each site using the Lipschitz gradient and the even kernel. The tangential Hessian is $O(\eta^2)$ by the normal-fiber pairing (2) of the rolling-center proof. Hence its normalized full-chord differences are also $O(\eta^2)$. For short chords integrate along a path of length $O(|v|)$ on $S$ obtained by projecting the straight chord. Along the path the tangential gradient is Lipschitz with derivative bounded by $C\eta^2$, by differentiating the tangent projection and using the two bounds. Thus the value difference minus the initial tangential gradient paired with the path displacement costs $O(\eta^2 |v|^2)$. The omitted normal term has the same size. For long chords the uniform bound on values suffices together with the gradient estimate. This proves the first assertion in (5), and the second follows from (4) and $d_\eta|_S=O(\eta^2)$.

## Center multipliers on arbitrarily short pairs

By (5), the focal estimates on the matching center of the rolling-center proof still hold, including
$$
 \int_{\rm focal}|D_u C_{\sigma,\eta}|^2\,dF=O(\eta^2),\qquad
 \int_{\rm focal}|D^2 C_{\sigma,\eta}[u,u]|\,dF=O(\eta).
$$
In particular the identification of $L_{W_\eta}\to-\sigma$ in $L^1$ of focal records from the joint center proof applies without change. It uses $\nabla G_\sigma=x-\nabla(d^2/2)+\sigma\nabla d$ and the focal estimate (5) there. At every fixed actual contact $L_{W_\eta}\to-\sigma$ directly by the endpoint formula, since $N_p\cdot DW_\eta(p)=O(\eta)$ and $N_q\cdot(N_q-N_p)=|v|^2/2$. The uniform bound already proved gives convergence in $L^1$. Thus $m$ in (4) is the one in (2).

For actual records put
$$
    T(Z)=\frac{Z(q)-Z(p)}{|v|},\qquad
    R(Z)=\frac{2}{|v|^2}
                 [Z(q)-Z(p)-DZ(p)P_pv].
$$
We claim
$$
 \int_{\rm actual}|T(C_{\sigma,\eta})|^2\,dF=O(\eta^2),\qquad
 \int_{\rm actual}|R(C_{\sigma,\eta})|\,dF=O(\eta).                      \tag{6}
$$
For the first, the convex difference defining $A_{\sigma,\eta}$ controls the square of the gradient increment. For short chords in a fixed small tube the Hessian is uniformly bounded by $L$ on a ball containing both feet, with extra room for a step of length $|v|$. After subtracting the tangent affine function at $p$, step from $q$ by minus the new gradient divided by $L$. The value drops by at least the gradient square divided by $2L$ and remains nonnegative. For chords of length bounded below use the exact equality of the old centers and $O(\eta)$ error of their smoothings.

For the second assertion first use the full $v$ in place of $P_pv$. The result is the spatial gradient of the convolution of the nonnegative function
$$
             z\longmapsto\frac{2}{|v|^2}
       [G_\sigma(z+v)-G_\sigma(z)-\nabla G_\sigma(z)\cdot v]
$$
at $p$. Only the tube near the two feet is used, even for long chords. A kernel derivative is bounded in magnitude by $C/\eta$ times the kernel at $2\eta$, so the integral is $O(\eta)$ by (5). The remaining correction uses $DC_{\sigma,\eta}(p)N_p=O(\eta)$ by constancy along normal fibers before smoothing. This proves (6).

For $Z_\eta=x-\nabla(d^2)_\eta/2$, the smoothed nearest projection, both $T(Z_\eta)$ and $R(Z_\eta)$ are uniformly bounded. For $|v|\ge\eta$ use $Z_\eta(p)=p+O(\eta^2)$ on $S$ and $DZ_\eta(p)=P_p+O(\eta)$ by the formula for the derivative of nearest projection. For $|v|<\eta$, $D^2Z_\eta$ is uniformly bounded along the chord: differentiate the kernel once against $dD^2d+\nabla d\otimes\nabla d$, using $|d|=O(\eta)$ there on the kernel support and Lipschitz continuity of $\nabla d$. The two quotients therefore converge in every finite $L^p(F|_{\rm actual})$ to $v/|v|$ and $\sigma N_p$, respectively. Use that $C_{-\sigma,\eta}=2Z_\eta-C_{\sigma,\eta}$.

In (4) now take $g=f(C_{+,\eta},C_{-,\eta})$. For actual contacts the first-order Taylor contribution to $R(g)$ is the sum of partial derivatives of $f$ at the two smoothed centers times their $R$ quotients. It converges in $L^1$ by (6) and the preceding paragraph. The nonlinear remainder is bounded by a fixed constant times the squared $T$ quotients, which are uniformly bounded by Lipschitz control on short chords and boundedness on longer ones. Thus it passes to the limit by pointwise convergence. The matching argument is now fixed. The other argument jumps by $2v$, and its $R$ quotient tends to $2\sigma N_p$. These are exactly the Taylor contributions in (3), using the overall sign in $B_\sigma$. For focal records the same passage uses the first and second directional derivative estimates as in the joint center proof. This proves (2).

## Pure pressure and the external load on unique fibers

For instance, suppose on a relatively open patch the negative records have no base **or endpoint** in that patch, up to their measure. Define
$$
             E=\{p\text{ in the patch}:
                      C_+^{-1}(C_+(p))\cap S=\{p\}\}.
$$
Then the base pressure and the exterior load $h\,dA$ both vanish on $E$. The statement with reversed signs is identical. To see it, take $f$ supported where $(a+b)/2$ lies in the patch, and multiply by any smooth $\chi(a)$. The negative part is zero. On the positive part the multiplier factors out exactly. Hence the resulting identity for fixed $f$ is an equality of finite measures pushed to $A=C_+(S)$, so arbitrary bounded Borel multipliers there can be used. The singleton centers form a Borel set by compactness and separation of two feet by at least $1/j$, and their inverse $p(a)$ is continuous in the relative topology.

Restrict to these centers with unique site in the patch. Only focal records remain. Use
$$
        f=\rho((a+b)/2)\,\tfrac12|(a+b)/2-p(a)|^2
$$
with $p(a)$ held fixed on differentiating. This means expanding in the ordinary compactly localized quadratic tests with bounded Borel coefficients of $a$. Its value and first derivatives vanish while $L_b f=\rho$ on the indicated records. Thus the position pressure vanishes, and the same pushed identities with tests of the position alone give the vanishing of the value load. These conclusions concern the singleton subset itself even if there are arbitrarily close multiple centers.

The proof does not exclude loads carried by actual opposite sheets or interactions in patches with both signs. In particular the antipodal terms in the strict-curvature formula cannot simply be discarded.
