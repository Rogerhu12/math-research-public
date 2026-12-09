# The new central two-mode rigid port has strictly positive whole-line tilt and shift coefficients

## Exact conclusion and its scope

For the central A=7/5, a²=18/5, alpha=8/5 input of [the two-mode port construction](R940-two-resonant-angular-heights-and-the-quadratic-rigid-pose-of-an-inner-flat-port.md), choose its specified positive increasing radius and normalized modes
\[
r=e^{aX-X^2/2}\int_0^\infty t^{\alpha-1}e^{-t^2/2+\sqrt2Xt}\,dt,\quad
P=e^{-2aX},\quad w(r(X))=\lambda P r_X,\quad
f=e^{aX-X^2},\quad g=Xe^{aX-3X^2/2}.
\]
Here a>0 and lambda>0. With the outer rigid normalization and the mixed-variation convention in the linked result, the complete central mixed-port functionals satisfy the strict outward bounds
\[
\frac{0.10654745669360881}{\lambda}
 \le \tau(\lambda)\le
\frac{0.10654745669361185}{\lambda},\qquad
0.23368534106579242\le c(\lambda)\le0.23368534106579247.
\]
In particular both are nonzero, with the displayed sign. Every integral here is on the whole X line, with both tails included.

This is a central operator and port-functional result. Its radial ends are 0 and infinity. It is not itself an actual finite flat-ended donor, a nonlinear isometric branch, a closed surface, or the required macroscopic thick family. The finite-tail matching and a usable amplitude must preserve the effect on their own actual profiles. For example the certified radii at X=-6 and X=6 are approximately 4.9181e-15 and 5.2114e13, which are not an acceptable geometric installation merely because the central functionals are positive.

## Removing the horizontal products exactly

The earlier result gives an exact primitive for the horizontal first-order products. Write its A2,A3 as b2,b3, and set q=r_X/r. Since
\[
b_2=P r(f_X-4qf)/3,\quad
b_3=P r(g_X-9qg)/8,\quad
b_2'=-Pf_X,\quad b_3'=-Pg_X
\]
at lambda=1, its primitive simplifies to
\[
S_h=\frac{e^{-5X^2/2}}r
\left(\frac23-\frac{19aX}{12}+\frac52X^2+3qX\right).
\]
The prime on b is a derivative in r. Substitution into the previously proved primitive is an algebraic identity. The radius bounds below imply S_h tends to zero at both ends and u(X)S_h(X) tends to zero at positive infinity. Thus the horizontal contributions are exactly zero. At arbitrary lambda they would respectively be proportional to lambda and lambda², so their vanishing is preserved. We do not round small floating horizontal boundary contributions to zero.

It remains to integrate the vertical products. Put V=r_X, f_r=f_X/V, g_r=g_X/V and
\[
P_v=-f_rg_r/2,\quad
Q_v=(3f_rg-2g_rf)/(4r),\quad
T_v=-3fg/r^2,\quad
S_v=P_v+2Q_v-r(T_v)_r.
\]
At lambda=1 the true X integrands are
\[
U_X=PV^2,\quad \tau_X=-S_v/(rP),\quad
c_X=(2Q_v+T_v)V+U\tau_X,\qquad U(-\infty)=0.
\]
They are precisely the port integrals from the three mixed metric equations, not a proxy from endpoint heights.

## Directed central ODE and quadrature

The radius satisfies r_{XX}=2ar_X+(X²-A)r. At X=0 its exact jets are
\[
r(0)=\Gamma(\alpha)2^{-\alpha/2}\sqrt\pi/
 \Gamma((\alpha+1)/2),
\]
\[
r_X(0)=a r(0)+
 \Gamma(\alpha)2^{1-\alpha/2}\sqrt\pi/\Gamma(\alpha/2).
\]
They follow by integrating the two Gaussian moments and the gamma duplication formula.

The native source uses Arb at 384 bits. It first transports these exact jets backwards to -6 through 768 cells, then transports r,V,U,tau,c forward through 1536 cells to 6. Every cell has exact rational length 1/128. For a Taylor series r(x+s)=sum c_n s^n the recurrence is
\[
(n+2)(n+1)c_{n+2}
=2a(n+1)c_{n+1}+(x^2-A)c_n+2x c_{n-1}+c_{n-2},
\]
with absent negative indices zero.

Each cell first obtains a whole-cell enclosure of r,V. If X contains its whole x interval, take gamma=|X|_max+3 and
\[
K=\max\{\gamma,\,|X^2-A|_{\max}/\gamma+2a\},\qquad
M=\max\{|r|_{\max},|V/\gamma|_{\max}\}.
\]
The integral inequality for the vector (r,V/gamma) bounds its change by M(exp(K|h|)-1). This supplies the cell tube. All resulting r and V intervals were strictly positive. The same recurrence evaluated on that whole tube encloses every derivative needed for the order-30 Taylor remainder. Algebraic operations, exponentials, divisions by the positive r,V and integration of their interval Taylor series then give the three integral remainders. The U enclosure used for c includes its complete cell variation. Hence no sampled-error estimate is used as an integration bound.

The central integrals computed with the temporary normalization U(-6)=0 are enclosed by
\[
0.10654745669361032\le\tau_{[-6,6]}
 \le0.10654745669361035,
\]
\[
0.23368534106579242\le c_{[-6,6]}
 \le0.23368534106579247.
\]
The last displayed shift endpoints are also valid after the very small tail and primitive-origin errors below; the source carries the full-precision balls until its final outward conversion.

## Both infinite tails

The following explicit bounds justify every omitted endpoint. They are deliberately loose and are used only at z>=L=6. Put
\[
C_+=\Gamma(\alpha)2^{-\alpha/2},\qquad
C_-=C_+\left(1-\frac{\alpha(\alpha+1)}{4L^2}\right)>0.
\]
On the negative side X=-z, integrating the inequalities 1-t²/2<=exp(-t²/2)<=1 against the positive Laplace kernel gives
\[
C_-z^{-\alpha}e^{-az-z^2/2}
 \le r(-z)\le C_+z^{-\alpha}e^{-az-z^2/2},
\quad
(a+z)r\le V\le2zr .
\]
For the upper derivative bound, the ratio of the two moments is at most alpha/[z(1-alpha(alpha+1)/(4z²))]; this plus a+z is below 2z on z>=6.

On the positive side, substitute t=sqrt(2)z+v in the radius integral and restrict to 0<=v<=1:
\[
r(z)\ge e^{az+z^2/2-1/2}(\sqrt2z)^{\alpha-1},
\qquad V(z)\ge(a+z)r(z).
\]
The second inequality follows by integration by parts of t^{alpha-1}exp(-(t-sqrt(2)z)²/2); alpha>1 makes its remaining moment positive. For an upper bound, use t^{alpha-1}<=1+t and t^alpha<=1+t², extend the Gaussian moments to the whole line, and drop the negative (a-z) term. This gives the convenient bound
\[
V(z)\le54z^2e^{az+z^2/2}.
\]
Consequently
\[
U(-z)\le2C_+^2 z^{1-2\alpha}e^{-z^2},
\qquad U(z)\le3000z^3 e^{z^2}.
\]
For the second bound the actual central proof checks U(6)+U(-6)<1500·6³ exp(36). The derivative of 1500z³exp(z²) dominates (PV²)(z)<=2916z⁴exp(z²). This even proves the stronger coefficient 1500 on the positive tail.

For clarity the exact scalar integrands simplify, with q=V/r, to
\[
\tau_X=\frac{e^{4aX-5X^2/2}}{r^3}
\left[
 \frac{(a-2X)(1+aX-3X^2)}{2q^2}
 -\frac{2+(13a/2)X-15X^2}{q}+6X
\right],
\]
\[
(2Q_v+T_v)V=
 \frac{e^{2aX-5X^2/2}}r(aX/2-1-3Xq).
\]
The preceding radius bounds, a<2 and z>=6 give
\[
|\tau_X(-z)|\le
 28 C_-^{-3}z^{3\alpha+1}e^{-z^2-az},\qquad
|\tau_X(z)|\le
 28e^{3/2}z^{4-3\alpha}e^{az-4z^2},
\]
\[
|c_X(-z)|\le
(16/C_-+56C_+^2/C_-^3)z^{\alpha+2}e^{-2z^2-az},
\qquad
|c_X(z)|\le379000z^3e^{az-3z^2}.
\]
For the last estimate, the base term is bounded by 443z³exp(az-3z²); the U tau term is bounded by 84000 exp(3/2) z³exp(az-3z²), whose sum is smaller than 379000 times that weight. These inequalities also give absolute integrability. They show the horizontal boundary limits above because S_h is a polynomial factor divided by r times exp(-5X²/2), with q at most polynomial on both ends.

Each Gaussian-power majorant F has decreasing logarithmic derivative on [L,infinity). Therefore its integral is at most F(L)/[-(log F)'(L)]. The native Arb evaluation obtained the following strict upper bounds:

| Omitted quantity | Upper bound |
| --- | ---: |
| Negative tilt tail | 1.5047904007800725e-15 |
| Positive tilt tail | 1.647359839364358e-58 |
| Negative shift tail | 2.3157330262069468e-33 |
| Positive shift tail | 2.673072011509068e-36 |
| U(-6) | 2.3716573199180936e-18 |
| Shift change from the primitive origin | 2.5269405558605702e-19 |

The last row is U(-6) times the absolute enclosed central tilt integral. Adding it is necessary because the actual central integration started U at zero at -6. The first displayed full-line intervals contain every one of these errors.

## Reproduction and actual receipt

- Actual native run [48289742128](https://github.com/Rogerhu12/math-research-public/actions/runs/48289742128), job 148253753123, completed successfully at 2026-12-09 11:17:04 UTC.
- Trigger 24632ab32303d79fa3e283abc7d085fdbb60dfb5.
- Source scripts/r940_enclose_the_whole_central_two_mode_port_with_arb_taylor_cells_and_both_infinite_tails.py, blob 42b85f565c64e155f9d46b7ac3b148d921a746fd.
- Config computations/20261209-directed-whole-central-two-mode-port-and-infinite-tails.json, blob 49d11d36eec6dbbc95df12b0773c5f04f72cf46c; SHA256 ffc376db0b1c432844942a60cb44b83f71ba9f9dde3dc13cd049b56588830ed8.
- Python 3.12.14, python-flint 0.8.0, 384 bits, exact rational cells, Taylor order 30.
- Artifact 16275193379, 1552 bytes, SHA256 3488c2b38211d874da695e2153377734926d36e27d4d12c97446acf30d8a4076.
- Output directed-new-central-double-resonance-port.json SHA256 6e12c6be2a0876c56dc1a43b9a549dfd08693b9a5b1f8dd00e11b4c77dd84231.
- Actual scientific runtime 1.735442719 seconds. The source checked all positive ODE tubes and both strict nonzero gates before returning success.

The complete closed fixed-g family and its geometry remain the active task. A smaller-radius central choice must be priced as its own new input; these numbers cannot be copied to that choice.
