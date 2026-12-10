# Split both physical face terms before pricing the complete directional return

**Proved for the full R607 directional operator.** On every mask of orders at least 36 its signed relative real part is greater than .01354868. On every mask above 354 it is greater than .45804325 (previously .145933439). This result gives estimates against other terms of the complete physical matching problem, without assigning them any unproved sign.

Keep the original true $B,R,D,H,J,U,\Delta$ and normalization of [the all-mask calculation](../notes/2026-12-10-e68bc6c3-R634-all-masks-of-the-true-directional-return.md). Write $W=I+R$, $t^r(u)=t(-u-\omega)$, and let $T_t$ be multiplication compressed to positive frequencies. The original lower-order pair in complex units is the linear map
$$
 {\cal A}(t)=i(-T_t+T_{t^r}R)/3 .
$$
Use the [same true-body comparison](../notes/2026-12-09-e68bc6c3-R617-complete-true-directional-gauge.md)
$$
 q=c_0+P+E+(N-S)/2,\quad
 P=Q-c_0,\quad E=P_e-Q,\quad
 N=C_N(u+\omega/2),\quad S=C_S(u).
$$
Here $Q$ is the degree-64 polynomial and $N^r=-N,\ S^r=-S\circ R$ by the true endpoint parity. In the notation $S\circ R$ the rotation acts on the circle. Since $T_{S\circ R}R=RT_S$ exactly, the entire face pair satisfies
$$
 {\cal A}((N-S)/2)=i(WT_S-T_NW)/6.
$$
Keeping the commutator of the southern face separate from the one-leg multiplication would charge the same term twice. The two faces are instead placed on opposite sides of the **same** phase factor $W$.

For the polynomial let $g_Q$ be its already bounded odd gauge, so $(P+P^r)/3=g_Q-g_Q\circ R$. Therefore
$$
 {\cal A}(P)=-iT_P W/3+i[T_{g_Q},R].
$$
Combining the two exact identities, with $L=S/6-g_Q$ and $K=N/6+P/3-g_Q$, gives
$$
 B=D W+{\cal A}(c_0)+{\cal A}(E)+i(WT_L-T_KW).
 \tag{1}
$$
Only products with rotations have been commuted. In particular no product of two Toeplitz operators has been replaced by the Toeplitz operator of the product. Equation (1) survives restriction to any coordinate mask, because each $W$ is diagonal.

Write $b=.348909128983$ and $\gamma=4.790431$. In the indicated real normalization,
$$
 \|{\cal A}(E)\|<2b/3,\quad
 \|L\|_\infty+\|K\|_\infty
 <(15.547262+8.161577)/6+.555510643386/3+2(.326893756314)<\gamma .
$$
The two factors involving $W$ thus cost at most $\gamma\|y\|\,\|Wy\|$ in the signed quadratic pairing of $y$ with $JUB y$. The unitary signing commutes with $W$ and $\|W^*y\|=\|Wy\|$. In the original **raw** variables, for every $\lambda>0$ on every such mask,
$$
 \Re\langle y,JUB y\rangle\ge
 \sum_j\left(p_j-2b/3-\frac{\gamma}2(\lambda+\xi_j^2/\lambda)\right)|y_j|^2,\quad
 p_j=|\Delta_j|,\quad \xi_j=|1+R_j|. \tag{2}
$$
This diagonal reserve is usable without taking its minimum. For example if a further pair of physical rows satisfies a joint one-sided bound $a\|y\|^2+c\|y\|\|Wy\|+h\|Wy\|^2$, the same test uses $2b/3+a,\gamma+c$ and one extra debit $h\xi_j^2$ on each coordinate. This permits the same $\lambda$ after addition, rather than adding independently optimized worst modes.

## Actual margins

For $j\ge8192$ use $p_j>.53568$: the [same phase argument](../notes/2026-12-09-e68bc6c3-R617-signed-directional-preconditioning-of-the-complete-finite-lists.md) gives $.5714555-.035771462202-2(2.20)^3/(3\cdot8192^2)$. For all orders used here $p_j>.528$. Put $u=2b/3+\gamma\lambda/2,\ h=\gamma/(2\lambda)$. At $j\ge8192$ the relative debit $(u+h\xi_j^2)/p_j$ is bounded from above by the maximum of
$$
 (u+h\min(4,(p+4.40)^2/8192^2))/p
$$
at $.53568$ and $2(8192)-4.40$, by convexity before the latter and monotonicity after it. At the remaining positive orders use the exact R607 reduced angles, keeping the full uncertainty in the polynomial mean. The following bounds for the two separate maxima are rounded up. The maximum column of the final criterion is the larger of the two debits, not their sum.

| First order | $\lambda$ | Worst order below 8192 | Finite debit | Infinite debit | Raw inverse |
|---:|---:|---:|---:|---:|---:|
|36|.1235|38|.986143834|.986451317|139.787694|
|39|.1144|41|.945644369|.945763031|34.919712|
|64|.0884|64|.828583045|.829511971|11.108929|
|128|.0516|136|.664588366|.664979198|5.653200|
|256|.0321|258|.577378056|.577806883|4.485956|
|355|.0240|368|.541956742|.541605972|4.134849|
|512|.0181|513|.515426684|.515247022|3.908469|
|1024|.0098|1026|.473399564|.478210725|3.629702|
|2048|.0051|2049|.455010421|.457347991|3.490155|

Indeed on inserting $y=Hx$ in (2), the real-part lower bound of the resulting normalized matrix is one minus the greater debit. This bounded operator and its adjoint have the same lower real-part bound, so it is invertible. Undo both factors $H$, each of norm at most $1/\sqrt{.528}$, and recover the maximal diagonal domain from the original equation since all lower terms are bounded. The Schur assertion on a subset follows by extending any vector by the unique solution of the complementary zero-output equation. Its squared norm can only increase, and all complementary output terms vanish in the pairing.

Thus at 355 it suffices to prove that the negative real part of the **joint** relative correction $HJU(A-B)H$ is less than .45804325 in quadratic form on unit vectors, where $A$ is the actual full matching row with original raw normalization. This conclusion uses neither a separate cap truncation nor a physical/optical low-space identification. It still requires the joint correction (including waveform changes and higher interactions), both low cross maps, controls, and the full nonlinear problem.

[Exact checker](../notes/r508_physical_material_integral/r634_separate_both_face_operators.py), Python without arguments, importing the original Q192 angle arithmetic. Local output SHA-256 b26b12a449d8a8a3b821b9c3a1f64690b3d7fc202b7ca0aefa037c9d1bff6694.
