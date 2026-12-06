# R485. The full elliptic-side correction at a regular scalar turning circle

Use a physical angular coordinate $\phi$ of period $2\pi$, or its $2\pi/M$ material sector, with normalized angular measure. On the strictly elliptic side write $t=-\xi\ge0$. The following estimate controls all angular interactions, including propagation through the low angular modes inside the correction. It is the base-Sobolev $H^{-1}\to H^1$ estimate in the incoming Airy normalization of [R480](R480-effective-two-derivative-control-of-the-full-angular-airy-interaction.md).

## Positive collar

Let $0\le t\le d$ and let $\mathcal E(y,z)=\int(y_t\overline{z_t}+t y_\phi\overline{z_\phi})$. Suppose the real symmetric correction $D$ to its principal matrix and the real scalar potential $q$ satisfy
$$
 |D_{tt}|\le Mt^3,\qquad |D_{t\phi}|\le Mt^{7/2},\qquad
 |D_{\phi\phi}|\le Mt^4,\qquad \|q\|_\infty\le B.
$$
Assume $\gamma=1-2Md^3-Bd^2/2>0$. Use zero Dirichlet data at $t=d$. The completion of the smooth zero-trace test functions in the energy seminorm is a Hilbert space. The Poincaré bound $\|z\|_2^2\le(d^2/2)\|z_t\|_2^2$ follows from the fundamental theorem of calculus at zero. Consequently the full form $\mathcal L=\mathcal E+\int D\nabla y\cdot\overline{\nabla z}+\int q y\bar z$ has zero-boundary inverse of norm at most $\gamma^{-1}$ in energy. All angular modes, including the mean, belong to this inverse.

For nonzero physical frequencies $n$, the incoming normalization sets
$$
 U_p(t,\phi)=\sqrt\pi\sum_{n\ne0}|n|^{-1/3}p_n
       \operatorname{Ai}(|n|^{2/3}t)e^{in\phi}.
$$
Let $\Lambda(p,r)$ be the full boundary form corresponding to the traces $U_p(0),U_r(0)$ at zero, using $\mathcal L$. Let $\chi$ be one on $[0,d/2]$, zero at $d$, and $|\chi'|\le4/d$. For instance on the remaining half one may take $1-10x^3+15x^4-6x^5$ with $x=2t/d-1$. Then
$$
 \Lambda(p,r)= -\pi\operatorname{Ai}(0)\operatorname{Ai}'(0)
      \langle p,r\rangle
   + \int_0^d\int q\,\chi^2 U_p\overline{U_r}\,d\phi\,dt
   +\langle Rp,r\rangle,\qquad
 R:H^{-1}\longrightarrow H^1
$$
with the explicit bound below. The first term is the flat decaying Airy response. The second term is the complete signed first interaction on this side. In the differential equation with $+\mathcal V y$, the positive energy uses $q=-\mathcal V$. That sign must also be used when combining both inward responses.

## Constants and proof

Write $u(x)=\operatorname{Ai}(x)$, $x\ge0$, and set
$$
 C_3^2=-\pi u(0)u'(0),\qquad C_6=\sqrt{15}\,C_3,\qquad
 C_*^2=\pi u'(0)^2+C_3^2 .
$$
For $j=3,6$ define $\|y\|_{E_j}^2=\int t^j(|y_t|^2+t|y_\phi|^2)$. The Airy equation, its positive-side exponential decay and integration by parts give
$$
 \int_0^\infty x^j(u'^2+xu^2)\,dx
    ={j(j-1)\over2}\int_0^\infty x^{j-2}u^2\,dx .
$$
The identity $3\int xu^2=-u(0)u'(0)$ follows from multiplying $u''=xu$ by $u$ and by $xu'$. Also $\int u^2=u'(0)^2$ follows from $(xu^2-u'^2)'=u^2$. In particular $\pi\int x^4u^2\le C_3^2$ and $\pi\int x^2u^2\le C_*^2$. Scaling and Parseval imply, with homogeneous norms on nonzero modes,
$$
 \|U_p\|_{E_j}\le C_j\|p\|_{\dot H^{-j/3}},\qquad
 \|t^2U_p\|_2\le C_3\|p\|_{\dot H^{-2}},\qquad
 \|tU_p\|_2\le C_*\|p\|_{\dot H^{-4/3}}.
$$
These are half-line estimates. If the incoming data have $|n|\ge N\ge1$, then
$$
 \|\chi U_p\|_{E_j}\le C_j L_N\|p\|_{\dot H^{-j/3}},\qquad
 L_N=1+4\sqrt2/(N d^{3/2}).
$$
Indeed $\chi'$ is supported where $t\ge d/2$ and angular Poincaré on $U_p$ gains $1/N$. The form with coefficient $D$ obeys both
$$
 |D(y,z)|\le2M\|y\|_{E_3}\|z\|_{E_3},\qquad
 |D(y,z)|\le2M\|y\|_{E_6}\|z\|_{\mathcal E}.
$$
Hardy's inequality $\|z/t\|_2\le2\|z_t\|_2$ for a zero trace follows by integration by parts on the half interval and Cauchy–Schwarz. Thus the dual energy norm of the forcing $q\chi U_p$ is bounded by $2BC_*\|p\|_{\dot H^{-4/3}}$.

Write $g_p=\mathcal L(\chi U_p,\cdot)$ on zero-boundary tests. Since $U_p$ is flat harmonic,
$$
 \mathcal E(\chi U_p,z)=\int \chi'(U_p\overline{z_t}-(U_p)_t\bar z).
$$
On the support of $\chi'$, one has $\|\chi'U_p\|_2\le16d^{-3}C_3\|p\|_{\dot H^{-2}}$ and $\|t\chi'(U_p)_t\|_2\le16d^{-3}C_6\|p\|_{\dot H^{-2}}$. The latter is paired against $z/t$. Hence
$$
 \|g_p\|_{\mathcal E'}\le
  [(16C_3+32C_6)d^{-3}+2MC_6L_N]\|p\|_{\dot H^{-2}}
       +2BC_*\|p\|_{\dot H^{-4/3}}.
$$
The exact solution is $\chi U_p-\mathcal L_D^{-1}g_p$. The complete Schur identity is
$$
 \Lambda(p,r)=\mathcal L(\chi U_p,\chi U_r)
                 -\langle g_r,\mathcal L_D^{-1}g_p\rangle .
$$
Integrating the flat equation against $\chi^2U_r$ shows that the flat energy of the cutoff extensions equals the flat decaying boundary response plus $\int|\chi'|^2U_p\overline{U_r}$. For the compression to input and output $|n|\ge N$ this proves
$$
 \|R\|_{\dot H^{-1}\to\dot H^1}\le
 2M C_3^2 L_N^2+
 (16C_3d^{-3}/N)^2+
 \gamma^{-1}
 \left[
 { (16C_3+32C_6)d^{-3}+2MC_6L_N\over N}
       +{2BC_*\over N^{1/3}}\right]^2 .
$$
Taking $N=1$ gives the entire nonzero-mode statement. No Fourier cutoff is imposed on $D$, $q$, or the intermediate Dirichlet solve. The cut terms can be evaluated using the actual Airy tail on $[d/2,d]$ in place of the polynomial majorants.

## Relation to the scalar Jacobi operator

Suppose the smooth corrected Jacobi form from [R476](R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md) has a simple turning circle, with its regular optical coordinates $\xi,\phi$ on the hyperbolic side and increasing initial angular label as in [R479](R479-the-complete-optical-rotation-row-and-both-regular-turning-derivatives.md). Here $\xi$ increases into the negative band. These coordinates admit a finite-order continuation sufficient for the estimate. With $s$ inward material distance from the root and $z=\sqrt s$, the two characteristic ODEs in $z$ have smooth right sides $2z c(z^2,\theta)\pm2z^2 e(z^2,\theta)$. Reflection $z\mapsto-z$ exchanges the two flows, with the same initial data. The half-sum of the two labels is even and the half-difference is odd, starting at third order with nonzero leading coefficient. Thus $\phi$ and $\sigma/s^{3/2}$ are smooth in $s$ up to zero, by Taylor's theorem for even smooth functions. The formula $\xi=s(3\sigma/(2s^{3/2}))^{2/3}$ has positive inward derivative. Its angular derivative at the root vanishes, while $\phi_\theta>0$.

Extend $\xi,\phi$ to the other side with their order-five Taylor polynomials in signed $s$, using their full angular coefficient functions. On a small collar the determinant stays nonzero. In the transformed symmetric principal form choose its common sign so its $\xi\xi$ coefficient $a$ is positive. Conjugate the field by $\sqrt a$ so the new $\xi\xi$ coefficient is exactly one. On the hyperbolic side the mixed coefficient vanishes identically and the $\phi\phi$ coefficient is $-\xi$. Smooth matching of the coordinate jets gives on the positive side $t=-\xi$ a mixed coefficient $O(t^4)$ and a $\phi\phi$ coefficient $t+O(t^4)$. These imply the stated bounds for some finite $M$ on a sufficiently short collar. The resulting scalar potential is bounded. Shrinking $d$ for this fixed smooth input gives positive $\gamma$.

Integration by parts in the half-density substitution also produces the exact boundary multiplier $-(\widehat A\nabla\log\sqrt a)\cdot\nu$, with $\widehat A$ the normalized principal coefficient. For a separated half-collar it must be carried in the physical flux conversion. It cancels between the two sides when the same gauge and continuous physical interface flux are used. The estimate concerns the gauged boundary form, after that explicit conversion.

This gives the full variable-coefficient positive-side remainder at the energy Sobolev index. To apply it to the entire sphere one must still evaluate the bounds for the actual smooth input, join the outside Dirichlet cut to the true regular cap, treat central propagation and both matching cuts, and solve the finite and resonant modes. The numerical frozen threefold scalar is only $C^2$ across its radial nodes.
