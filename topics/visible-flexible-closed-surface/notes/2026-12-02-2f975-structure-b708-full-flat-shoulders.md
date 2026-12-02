# Exact rotational immersions of both complete flat shoulders for the b708 free mean

For the [512-span b708 physical waist](2026-12-02-2f975-structure-nested-seven-grid-steps.md), set $w=(r-1.02)/0.1$, $0\le w\le1$, on either fitted flat collar. Write its own genuine angular mean as $E(w)\,dw^2+G(w)\,du^2$ and define $W=1-G'^2/(4EG)$. Then
\[
 W>0 \quad(0<w\le1),\qquad W=w^4 A(w)\quad(0\le w\le 1/128),
 \qquad A(0)>0.
\]
The exact circular isometric immersion of either complete collar is
\[
 X_{\rm rev}=(\sqrt G\cos u,\sqrt G\sin u,z_0\pm
 \int_0^w\sqrt{E(t)W(t)}\,dt).
\]
Its two-jet matches the existing stationary planar inner rim. This constructs an optional local isometric input extending to $w=1$. The full physical b708 field itself has nonrotational shoulders. Extending a rotational Cauchy input through its curved outer neighbor and producing a nonrotational global isometry require separate arguments.

| Sheet | Closed boxes | $W/w^4$ on $[0,1/128]$ | $W$ on $[1/128,1]$ | $W(1)$ |
|---|---:|---:|---:|---:|
| Lower | 137 | $[3.9632592,294.450536]$ | $[5.1516402\,10^{-9},0.0007266720]$ | $[0.0001564138537,0.0001564138728]$ |
| Upper | 138 | $[7.7539057,517.766078]$ | $[7.4281577\,10^{-9},0.0004561438]$ | $[0.0001492819530,0.0001492819692]$ |

## Exact cancellation at the planar rim

Let $p=(\cos u,\sin u,0)$ and write the true physical chart as $\rho(w)p+z_0e_z+Y(w,u)$, with $\langle Y,p\rangle=0$. Brackets below are normalized full-circle integrals with Cartesian dot products. Integration by parts gives $\langle p_u,Y_u\rangle=0$. Put $P=\|Y_w\|_2^2$, $T=\|Y_u\|_2^2$, $C=\langle Y_u,Y_{uw}\rangle$. Then
\[
 E=\rho'^2+P,\quad G=\rho^2+T,\quad
 EG-G'^2/4=\rho^2P+\rho'^2T-2\rho\rho' C+PT-C^2.
\]
On the first radial spline span the clamped zero two-jet and the native quintic imply $Y=w^3 B$ exactly. Write $H=3B+wB'$. Dividing the last expression by $w^4$ before interval evaluation gives
\[
 \rho^2\|H\|_2^2+w^2\rho'^2\|B_u\|_2^2-
 2w\rho\rho'\langle B_u,H_u\rangle+
 w^6(\|H\|_2^2\|B_u\|_2^2-\langle B_u,H_u\rangle^2).
\]
In this expression the norms are exact finite Parseval sums of Cartesian coefficients. Removing the radial projection from the cosine-1 $x$ and sine-1 $y$ coefficients handles the arbitrary radial gauge. The first three clamped controls vanish, so each remaining degree-five Bernstein term has an exact $w^3$ factor. Its polynomial quotient and derivative enclose $B,H$ even at $w=0$. On the other spans the script encloses the undivided formula using actual spline coefficients. Adaptive bisection stops only at a positive lower bound and checks rational covered mass one for each shoulder.

At $w=0$, $\sqrt{G}=1.02+0.1w+O(w^3)$. The height derivative is $\pm w^2\sqrt{EA}$ near the rim. Therefore both the radius and the height have their required first and second derivatives at the common static circle. On $(0,1]$, $\sqrt{EW}$ is regular, and $f'^2+z'^2=E$ for $f=\sqrt G$. The full isometry on each collar follows, including its mixed component.

The [interval computation](../scripts/2f975-structure-positive-flat-shoulders.py) uses the b708 archive named in the nested computation. Run `python 2f975-structure-positive-flat-shoulders.py "$b708" --arc 8192`. Its SHA-256 is `59b647c0869af3ccba274b7d521f65aefbdcb2332fc91d5dbdd84a6bdbe984de`. The complete JSONL receipt SHA-256 is `8ab62bfe40a5f7eced7d5bb27d3cd029be03cd746ed9dcb6e2a262f29a093b53`.
