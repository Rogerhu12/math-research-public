# R1527 — Localized negative Gauss area excludes two original short-collar caps

**已证明，限于下述实际输入。** Keep the original $h=0$ R1524 Frenet curve, its specified oblique northern material cut, and either of the two prescribed signed collars of proper radial length $.009$. No $C^2$ embedded closed completion satisfying reach $\ge D_0/10$ can fill this side by that collar followed by a surface of nonnegative Gaussian curvature. Here the filling has one boundary component; it may be a disk or have handles. This excludes two fixed physical inputs. A different starting time, a different collar metric or a longer negative-curvature region changes the hypotheses.

## 1. The actual cut and metric

Use the R1524 world axes and
$$
\tau(q)=\frac85\cos2q+\frac{11}{20}\sin2q-\frac9{20}\cos6q,
\quad
P(q)=-\frac45\sin2q+\frac{11}{40}\cos2q+\frac3{40}\sin6q,
$$
so $P'=-\tau$. Put $q_* =39\pi/128$ and
$$
\ell(q)=\frac3{40}\{P(q)-P(q_*)\cos2(q-q_*)\}
        -\frac1{25}\sin2(q-q_*),\qquad
w(q)=\frac2{25}+\ell(q).
$$
The northern cut is the actual curve $F_0(w(q),q)$. It retains the four material marks because $\ell(q_*)=0$ and $\ell(q+\pi/2)=-\ell(q)$.

The two collar metrics have Fermi form $dx^2+r(x,q)^2dq^2$, with their true cut first jets and $r_{xx}=-Kr$. For $0\le x\le L_c=.009$ and $u=x/L_c$ their Gaussian curvature is
$$
K=(1-S(u))K_0(q)+.035S(u)
 +16u^2(1-u)^2[-2-2\sin2q+b\cos^{32}(q-1.36)],
$$
where $S$ is the specified smoothstep, $0\le S\le1$, $b=0$ or $b=.5$, and
$$
K_0(q)=-\frac{\tau(q)^2}{[1+w(q)^2\tau(q)^2]^2}.
$$
The literal original metric producer is blob
2a57c6c369844303e4523aca43a27f111c8ce769 (16818 bytes). This proposition uses these two metrics, not arbitrary signed collars.

Let $T_F,H_F,B_F$ be the true Frenet frame of the hard curve. Write
$$
f=\sqrt{1+w^2\tau^2},\quad
r_0=\sqrt{f^2+(w')^2},\quad a=w'/r_0,\quad b_0=f/r_0,
$$
$$
E_q=(T_F-w\tau H_F)/f,\quad
N=(H_F+w\tau T_F)/f,\quad
U=b_0B_F-aE_q,\quad T=aB_F+b_0E_q.
$$
Thus $U$ is the inward material conormal toward the proposed northern filling, $T$ is the increasing-$q$ tangent, and $(U,T,N)$ is its oriented orthonormal frame. The disk-induced boundary orientation is decreasing $q$.

## 2. Boundary framing determines the required negative multiplicity

Fix
$$
v=(941,182,-284)/\sqrt{941^2+182^2+284^2},\qquad e=-v,
$$
and choose the oriented orthonormal basis $(e_1,e_2,e)$ used by the retained kernel. Over the sphere minus $v$, use the tangent frame obtained by the shortest rotation from $e$ to $n$. The phase of $U$ in this frame has the same argument as
$$
\Phi=e_1\cdot U+e_2\cdot T
      +i(e_2\cdot U-e_1\cdot T).
$$
Indeed a unit spin lift $(a_0,a_1,a_2,a_3)$ of the change from
$(e_1,e_2,e)$ to $(U,T,N)$ gives
$\Phi=2(a_0+ia_3)^2$ and $|\Phi|=1+e\cdot N$.

The shortest-rotation spherical frame has index $+2$ at its omitted point. Extend the inward conormal over an oriented compact filling of genus $p$ and one boundary component, with isolated zeros of total index
$\chi=1-2p$. Pulling the spherical frame back by the Gauss map contributes $2d(v)$, where $d(v)$ is its signed degree at a boundary-avoiding regular value. The phase winding in the induced boundary orientation is $\chi-2d(v)$. Reversing to increasing $q$, its winding is therefore
$$
\operatorname{wind}_q\Phi=2d(v)-\chi.
$$
This argument can equivalently be applied to nearby regular values and then extended by local constancy. It does not assume that the cap is convex or that its Gauss map is injective.

The directed original calculation gives winding $-3$, and the complete true boundary normal curve avoids the spherical cap
$$
\Omega=\{n:\angle(n,v)<.03\}.
$$
Consequently, throughout this cap,
$$
d(n)=\frac{-3+(1-2p)}2=-1-p.
$$
The change-of-variables formula for the $C^1$ Gauss map now forces
$$
\int_{\{K<0,\ N\in\Omega\}} |K|\,dA
 \ \ge (1+p)\operatorname{area}(\Omega)
 \ \ge 2\pi(1-\cos .03)
 \ >.002827221337088319.
$$
A remainder having $K\ge0$ cannot contribute any of this required negative mass. Handles in a one-boundary filling increase the required mass.

## 3. The closed-body reach budget restricts which collar rays can contribute

Two successive original hard material marks have squared distance
$2\rho_0^2+4z_0^2$. The original directed bounds $\rho_0>.476$ and
$|z_0|>.586$ already make this greater than $(4/3)^2$. Any completion thus has actual initial diameter $D_0>4/3$. The requested reach entails
$$
\|S_{\rm shape}\|\le 10/D_0<7.5
$$
on the entire completed surface.

Each collar ray has unit physical speed. Its normal can move through angle at most
$7.5L_c=.0675$. Therefore a ray can reach $\Omega$ only if its initial normal comes within angular distance $.03+.0675$ of $v$. No numerical solution of the Gauss--Codazzi equations is used in this implication.

The intrinsic area budget is also explicit. The cut satisfies
$|w|<.127$, $|w'|<.45$, $|w''|<1.1$. For example, writing
$\ell=A_2\sin2q+B_2\cos2q+(9/1600)\sin6q$, the fixed-angle elementary bounds
$|A_2|<.016$ and $|B_2|<.036$ give $|\ell|<.047$ and even stronger derivative bounds than those just stated. For explicit coefficients, with $\alpha=39\pi/64$ and $P_*=P(q_*)$,
$
A_2=-.06-.075P_*\sin\alpha-.04\cos\alpha,\qquad
B_2=.020625-.075P_*\cos\alpha+.04\sin\alpha.
$
The rational enclosures $\sin\alpha\in(.9415,.9416)$, $\cos\alpha\in(-.3370,-.3368)$ and $\sin3\alpha\in(-.5143,-.5140)$ imply these coefficient bounds by interval substitution. For example, use $333/106<\pi<355/113$ and the sine/cosine Taylor polynomials through degree $25$ with the factorial remainder. The cut itself is independent of $h$.

We have $r_0<1.2$ and $|p_0|<4$, where $p_0=r_x(0,q)$ is the actual Fermi first jet. To see the latter directly, set
$\varphi=\arctan(w'/f)$. In the original metric $ds^2+f(s,q)^2dq^2$,
$$
p_0=f_s-\varphi_q,\qquad
f_s=w\tau^2/f,\qquad
\varphi_q=\frac{f w''-w'f_q}{f^2+(w')^2}.
$$
Use $|\tau|\le2.6$, $|\tau'|\le7$, $f\ge1$, and
$|f_q|\le |w\tau|(|w'\tau|+|w\tau'|)$ to obtain the stated conservative bound.

For both words, $|K|<12$. Twice integrating $r_{xx}=-Kr$ gives
$$
\sup|r|
 \le \frac{1.2+.009(4)}{1-12(.009)^2/2}<1.3.
$$
In particular any true metric realization of this collar obeys this bound. The negative part satisfies
$$
K_-(x,q)\le
\frac{\tau(q)^2}{[1+w(q)^2\tau(q)^2]^2}+2+2\sin2q.
$$
The nonnegative $b$ bump can only reduce the right side's required negative budget.

## 4. Complete directed enclosure

The retained original kernel uses Arb at 112-bit precision, $131072$ midpoint quaternion substeps per quarter, and $2048$ angular cells per quarter. The R1524 bound
$14(\pi/2)^3/N^2$ encloses the true quaternion flow. Its proved root derivative is greater than $1/25$; a fresh enclosed residual gives the original root-radius upper bound
$8.066526465\cdot10^{-8}$. The other quarters are propagated by the true improper quarter motion, with the required sign change of $B_F$.

The whole rim frame has angular speed less than $15$: the Frenet contribution is less than $6$, the rotation $\arctan(w\tau)$ contributes less than $2.1$, and $\varphi$ contributes less than $1.6$. On each angular Voronoi cell, the normal chord distance from $v$ is therefore bounded below by its directed node value minus $15$ times half the spacing. The original smallest node bound is greater than $.03753$, so the complete normal curve avoids $\Omega$. All logged decimal bounds in this paragraph are conservatively weakened from the original enclosure; floating display values are not used as equality certificates.

The spin formula gives phase speed at most $30/|N-v|$. The complete variation over a cell is less than $.8$. Each dyadic complex node is checked against its interval enclosure to relative error less than $.1$, adding less than $.23$ to the two-end phase uncertainty. Thus the exact integer ray crossings of the dyadic polygon compute the continuous winding, namely $-3$; no sampled winding alone is being assumed.

The kernel conservatively includes an entire angular cell whenever its lower chord-distance bound does not exclude the distance $.03+.0675$. Chord distance is no larger than angular distance, so this exclusion is valid. Exactly $116$ cells remain. Summing the full widths, the length $.009$, the area factor $1.3$ and the enclosed negative-curvature bound gives
$$
\int_{\text{eligible collar}} K_-\,dA
 <.000439372556959021.
$$
This is strictly below the required mass in Section 2. The proposed nonnegative remainder is therefore impossible, completing the proof.

## 5. Sources, original run and limitations

The complete original proof and literal kernel are retained in
[the source package](../scripts/r1527/original-local-gauss-charge.json);
the administrative restorer joins them to the already retained R1524 root package without running a solver.

- Source package: edd328c7c21bbb1f014b1e3ab964fbcc2ef2e532, 9928 bytes; parent 3cfc8486532e14e269a2ab4260d34d2a52c8ef6a, 9551 bytes.
- Original successful run 48425826381, job148739058570; actual rule read 2026-12-09T22:58:57.234327243Z at e28d4aa44a47d46d510d9a4b43f7200c16ae76d7, all three README differences empty.
- Original scalar stdout: 461 bytes, SHA-256 06245f4fa1ebfa69c7876da1bc563ea42ed79734bfe1ed623f513e9d9600b1de; Actions artifact16345266829.
- The preceding original run48425576438/job148738161196 failed its directed relative-phase enclosure. It produced no winding or area conclusion; the failure remains recorded.
- Publication executes no scientific computation. The genus extension in Section 2 is a direct topological consequence of the same certified boundary, not a new sampled input.

The result does not exclude a longer negative collar, additional negative curvature outside the prescribed collar, the actual new interval $h\in[1/8,1]$, or a complement joining both belt boundaries rather than filling one boundary at a time. It provides no complete common-metric closed movie.
