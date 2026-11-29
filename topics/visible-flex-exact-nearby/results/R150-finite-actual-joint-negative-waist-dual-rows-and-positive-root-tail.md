# R150 finite. The true low-waist tests act on the entire selected positive root with an explicit tail bound

**Proved.** For the actual selected $Q_b$ let $\mathcal U(r,s)$ denote the homogeneous original negative Cauchy map in moving angle, and let $h(a)$ be the complete root trace of the selected regular positive solution. If $\ell$ is an arbitrary reflected raw $H^1$ waist test (including either independent row or the even mean), then its true pullback to the root
$$ \Psi(a)=\mathcal U(0,a)^*\ell\in H^{2/3}_{\rm odd}\oplus H^1_{\rm even} $$
exists on *all* angular frequencies. For the ninety-six-dimensional family with finite even root input $c$ and independently fixed zero infinite stable input, one has
$$ \big|\ell(h(0))-\langle P_{\le K}\Psi(a),P_{\le K}h(a)\rangle\big|
 <1.41\,10^6 K^{-5/6}\|\ell\|_{H^1}\|c\|_2,\qquad K\ge384,                 \tag{1} $$
for nonzero norms, where $K$ is **physical frequency** and $P_{\le K}$ includes the nonlinear chart's linearly independent moving even mean. This is an actual same-positive-root/negative-waist return bound, uniform over every real combination $c$ and including selected nonmean height. For example for all 96 normalized raw odd waist test modes simultaneously as a Euclidean output, $\|\ell\|_{H^1}\le\langle384\rangle$ per unit vector; at $K=2^{52}$ this gives an operator tail below $.000050$. It involves no summation over input columns or independent choice of a positive root above $K$. The cutoff is for a proved tail estimate, not a proposal to compute a matrix of this dimension.

### A bound at every negative radial insertion

Set $M_*^-=H^{-2/3}\oplus H^{-1}$ in the original raw physical components, including the mean. For homogeneous negative data at the true $a$, the [original full Airy estimate](R133-supplement-actual-full-real-large-root-Cauchy-energies.md) at radius $1/200$ gives $\sup_{c_*\le r\le a}\|h(r)\|_{H^{-1}\oplus H^{-1}}\le10.936120\|h(a)\|_{M_*^-}$ for $c_*=2333968743003/10^{13}$. For $r\le c_*$ use the [actual SP complete primitive and mean evolution](R133-supplement-actual-complete-primitive-and-mean-strict-propagation-to-the-waist.md) and its [SP.31–34](R133-supplement-complete-primitive-and-mean-strict-propagation-to-the-waist.md), which bound each strict subinterval by the same $173.872$ operator norm. In its notation $\sqrt q\,T$ is an orthogonal change after $\operatorname{diag}(1,q)$, and $(Y,Z)$ keep $IT h,\Pi T h$ with the factor $\sqrt q$. On a nonconstant mode $1/\langle M\rangle\le1/M$ and the mean is read exactly. Consequently the inverse conversion to raw $H^{-1}$ costs at most $\max(1,1/q(r))$, and the other direction at $c_*$ costs at most $(\sqrt{17}/4)\max(1,q(c_*))$. The [strict bounds](R149-supplement-ordinary-negative-response-from-the-strong-positive-root.md) are $.5338<q<1.03$. Thus
$$ \|h(r)\|_{H^{-1}\oplus H^{-1}}\le C(r)\|h(a)\|_{M_*^-},\qquad
 C(r)=\begin{cases}3782,&0\le r<c_*,\\10.936120,&c_*\le r\le a.\end{cases}       \tag{2} $$
Indeed $173.872(1.03)(\sqrt{17}/4)(10.936120)/.5338<3782$. This uses the full physical characteristic pair and both of its mean slots. Duality at $r=0$ gives $\|\Psi(a)\|_{(M_*^-)^*}\le3782\|\ell\|_{H^1}$.

### Genuine positive finite inputs with their entire high response

Use the [complete positive root charts, (3)–(4)](R150-finite-actual-two-full-root-Cauchy-charts-and-signed-positive-response.md) at zero affine positive data and original stable input zero. Write $E$ for that same solution's full weighted bulk energy norm,
$R_H^2=\sum_{j\ge97}M_j^{-1/3}|v_j(a)|^2$ and $k=337/\sqrt{.83}$. The proof of (4) bounds the **whole** finite root $P_{\le384}h(a)$, including its mean, by $kE$: the complete low193 generator bound $501$ on the whole input and the average-point argument apply to the joint low projection unchanged. The signed energy therefore gives
$$ .999E^2+2R_H^2\le2\langle-u_{1:96}(a),c\rangle\le2kE\|c\|_2. $$
Completing its scalar square and bounding $E$ give
$$ R_H<262\|c\|_2,\qquad E<741\|c\|_2,\qquad
 \|P_{\le384}h(a)\|_2<274100\|c\|_2.                              \tag{3} $$
The last follows directly from $2k^2/.999<274100$. On the same solution $u_j=M_j^{-1/3}v_j$ for every $j\ge97$, before and after returning the selected height. Hence
$$ \|P_{>K}h(a)\|_{M_*^-}\le\sqrt2 K^{-5/6}R_H.                   \tag{4} $$
Equations (2)–(4) prove (1); duality on the finite test space gives its simultaneous output form, without a $\sqrt{96}$ loss. For a general independent high stable input the direct stable component in the root formula must also be retained; (3)–(4) do not suppress it.

### A complete signed-row error with no angular sampling on the primal input

Take a continuous finite trial test $\psi(r)$, piecewise differentiable on the original negative cells, with the actual value $\ell$ at the waist. Write $d_\psi=\psi'+A_b^*\psi$. Integration of the exact homogeneous primal/dual pairing and (2) give
$$ \|\mathcal U(0,a)^*\ell-\psi(a)\|_{(M_*^-)^*}
 \le 3782\!\int_0^{c_*}\!\|d_\psi\|_{H^1}dr+
 10.936120\!\int_{c_*}^{a}\!\|d_\psi\|_{H^1}dr.                   \tag{5} $$
This follows first for smooth primal data and by density for the complete weak root including its mean. The corresponding bound in the **strong** root dual $(H^{1/3}\oplus L^2)^*$ has raw $L^2$ defect integrands with coefficients $8.22(6.531704)$ and $6.531704$ respectively by the same whole-point NRO theorem. Both enclosures refer to a single signed functional. For the finite strong family (3), a dual trial of degree $N\ge96$ thus bounds the full missing row by (5) times at most
$[274100^2+2\cdot388^{-5/3}\,262^2]^{1/2}\|c\|_2$, or the strong-dual error times the **actual** strong root norm if paid. In taking a high-tail bound for a low-degree dual trial one can more sharply multiply (5) only by $\sqrt2 K^{-5/6}(262)\|c\|_2$ beyond its last supported mode. Its finite signed part remains paired with the complete same positive solution.

For clarity the needed differential is explicit. In the original DG notation $A_b h=d\,h_\phi+S h_\phi+Lh+p I(w\cdot h)+m_c\Pi h_2$, with $S$ angularly constant off-diagonal, retained signed drift $d$, real local $L$, full two independent nonlocal coefficient vectors $p,w$, and actual mean-rank column $m_c$. On the normalized original circle its true adjoint evolution is
$$ -A_b^*\psi=\partial_\phi(d\psi+S^t\psi)-L^t\psi
              + w I(p\cdot\psi)-e_2\Pi(m_c\cdot\psi).               \tag{6} $$
The primitive is skew-adjoint and the last projection is into the independent constant, including the mean contribution of every Fourier product. Range error of a finite primal input and norm error of a complete dual row are different operands. This proof gives the actual uniform high-bound and joint receive space, while a useful signed finite matrix needs actual evaluations of (6) and the positive boundary graph. The negative-waist inverse and nonlinear closed family remain open.
