# The large-coefficient Airy system has only a finite obstruction off one shifted arithmetic set

**Proved.** This removes the smallness of the two lower order coefficients in the [coupled geometric inverse](./R940-the-coupled-Airy-inverse-including-the-mean-resonance-and-elliptic-side-terms.md) on the entire negative strip and across the turn. It also allows a bounded, possibly large, returned trace in outgoing coordinates. It applies to both angular parities at once. The conclusion is a Fredholm reduction with index zero. Thus at a large background there is a finite-dimensional kernel test left. No uniform invertibility over arbitrary backgrounds is asserted.

The leading shift below depends on two means. Oscillatory terms at fixed nonzero angular differences can be large, but give a compact operator after the reduced iteration is squared. The arithmetic requirement for recovering the material angles is retained.

## Problem and test

Use $l=-A<0<T$, $\gamma=2A^{3/2}/3$ and suppose $x=\gamma/\pi$ is a quadratic irrational with integral quadratic $f(x)=0$. In particular $|\sin(j\gamma)|\ge c/|j|$ for $j\ne0$, since $j^2f(k/j)$ is a nonzero integer for the nearest $k$ and $f'$ is bounded near $x$. Take the system on $[l,T]$ with $\pi$-periodic angle $z$
$$
 \begin{split}
 p_t&=q_z+a p+b q+F,\\
 q_t&=-t p_z+t b p-a q+H+J,\\
 J&=\partial_z(Ep+Iq)+c p+d q .                                      \tag{1}
 \end{split}
$$
Use smooth real $a,b$ with no size restriction. Initially $E,I,c,d=0$. The result persists for sufficiently small such changes on the positive side as specified below. Denote the angular mean by a subscript zero. Form
$$
 V=a_t+a^2+t b_z+t b^2,\qquad W=b_t-a_z,\qquad
 \Lambda=\frac{a_0(l)}{\sqrt A}+\frac12\int_l^0\frac{V_0(t)}{\sqrt{-t}}\,dt .
$$
Our explicit sufficient condition is
$$
          \Lambda\notin
          \left\{\frac7{72\gamma}-\frac{\pi n}{16 f'(x)}:
                                      n\in\mathbb Z\right\}.            \tag{2}
$$
One can restrict $n$ here to the integers $16m^2 f((4k+1)/(4m))$ occurring for arbitrarily large positive even $m$ with $|(4k+1)/(4m)-x|=O(m^{-2})$.

Use signed even Fourier indices and $m=|j|$ on a nonzero mode. Put $Q_j=i\,\mathrm{sgn}(j)q_j$. Take the boundary conditions
$$
 q(l)=0,\qquad
 (p_0,Q+\sqrt T\,p_{\ne0})(T)
    =g+\mathcal B\big(p_0,q_0,Q-\sqrt T\,p_{\ne0}\big)(T).                \tag{3}
$$
Here $\mathcal B$ acts on the indicated traces at $T$. On nonzero cosine $p$ and sine $q$ the $Q$ convention just uses the sine amplitudes as cosine amplitudes. The spaces can be restricted to a reflection sector if the data and operators preserve it.

Fix an integer $r\ge0$. Use the sum of absolute Fourier coefficients with weights $(1+|j|)^r$ on the boundary. Assume $\mathcal B$ is bounded in that norm. In the interior take continuous coefficient functions and use
$$
  [u]_r=\sum_j(1+|j|)^r\sup_{l\le t\le T}|u_j(t)|/w_{|j|}(t),\qquad
  w_m=(|t|+m^{-2/3})^{-1/4},\quad w_0=1 .
$$
We give an equivalent bounded integral equation of the form identity minus a Fredholm perturbation, more precisely $I-K$ with **$K^2$ compact** for $J=0$. Its unknowns have these interior norms. It has index zero. For $J\ne0$ the same index conclusion holds if $E,I,c,d$ vanish on $t\le0$ and their quotients by $t^3$ are sufficiently small in $C^{r+4}$ on the positive side. Smooth prescribed data give bounded right sides, with a bound by
$$
    C_r\big(\|F,H\|_{C^{r+4}}+|g|_r\big).
$$
If the homogeneous problem is injective in this space there is a unique solution with $[p]_r+[q]_r$ bounded by the same expression with a possibly larger constant. The integral construction is valid distributionally with the indicated traces and gives classical solutions at sufficiently high $r$. In particular at $r\ge2$ angular first derivatives are continuous and (1) gives the time derivatives. Finite-dimensional additions with the same number of unknowns and scalar conditions preserve the index. These assertions refer to the bounded integral formulation, with homogeneous solutions of the differential equations in the corresponding regularity class.

## Shifted scalar inverse

Write $s=\sqrt A\,\Lambda$. For all sufficiently large $m$ use the scalar left condition $P'(l)-sP(l)=u$ and the right condition $P'(T)+m\sqrt T P(T)=v$ for $P''-m^2 t P=D$. In the notation of the [Green calculation](./R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md) write
$$
 R_m(t)=\sqrt\pi\,m^{1/6}\{\operatorname{Ai}(m^{2/3}t)+\eta_m D_*(m^{2/3}t)\}.
$$
Here $D_*$ is the Airy solution with initial pair $(0,1)$ at zero and $\eta_m$ gives the homogeneous right condition. The estimates of that calculation before the arithmetic specialization apply for any fixed $A,T>0$. In particular for $J_m=m\gamma+\pi/4$,
$$
 \begin{aligned}
 R_m(l)&=A^{-1/4}\sin J_m+o(1),\\
 h_m:=R_m'(l)-s R_m(l)&=-A^{1/4}
 \{m\cos J_m+(\Lambda-7/(72\gamma))\sin J_m\}+o(1).                     \tag{4}
 \end{aligned}
$$
We have $|h_m|\ge c(1+m|\cos J_m|)$. Indeed otherwise along a subsequence $m|\cos J_m|$ is bounded and $h_m\to0$. Write $\Delta=m x-k-1/4=O(1/m)$. Then
$$
 m\cot J_m=-\pi m\Delta+o(1),\qquad
 n=16m^2 f((4k+1)/(4m))=-16 f'(x)m\Delta+O(\Delta^2).
$$
The integer $n$ is bounded and hence constant on a further subsequence, contradicting (2). For each remaining positive $m$ choose a real $s_m$ in place of $s$ avoiding a zero determinant, possible since the right solution cannot have both Cauchy data zero. Use $s_m=s$ at high indices.

Let $\Phi(t)=2(t_+)^{3/2}/3$. The Green kernel splits into a direct term and a product
$$
       G_m(t,u)=G_m^d(t,u)+\rho_m R_m(t)R_m(u),\qquad
       |\rho_m|\le C/(1+m|\cos J_m|).                                   \tag{5}
$$
For zero or one derivative per variable, dividing each derivative by $m$, the direct term is bounded off the diagonal by
$$
          (C/m)w_m(t)w_m(u)e^{-m|\Phi(t)-\Phi(u)|}.
$$
With the same derivative convention $R_m$ is bounded by $C w_m e^{-m\Phi}$. To see (5), use the left solution $D_m-(D_m'(l)-s_mD_m(l))R_m/h_m$, with $D_m=m^{1/6}D_*(m^{2/3}t)$ and the modified $h_m$ for small $m$. The Wronskian has absolute value a fixed positive multiple of $m$. The numerator is $O(m)$ by the same Airy estimates. Taking $D_m$ at the smaller argument gives exactly the direct term. With the signed Wronskian giving derivative jump $+1$, the solution is
$$
     P(t)=\int_l^T G_m(t,u)D(u)\,du+G_m(t,l)u_{\rm left}-G_m(t,T)v .
                                                                         \tag{6}
$$
Indeed integrating $G P''-G'' P$ gives $G(t,T)v-G(t,l)u_{\rm left}$ at the boundary. The sign of the left term relative to the integral matters below.

## Independent continuous unknowns and recovery of the equations

Take as unknowns $p,r_*,q_0$, with $(r_*)_0=0$. The desired interpretation is $(r_*)_j=p_j'/m$ for $j\ne0$. At each trial recover $q$ algebraically by
$$
 i j q_j+(b q)_j=m(r_*)_j-(a p+F)_j\quad (j\ne0),                        \tag{7}
$$
with prescribed mean $q_0$. This is a bounded solve. For details at fixed $t$, division by $ij$ on the nonzero modes makes the perturbation of the identity compact in the unweighted absolute Fourier norm, by truncation of the output. A real element of the nullspace has zero mean and satisfies $u_z+bu=\mathrm{constant}$. It vanishes somewhere. Integrating from a zero over a full period with a positive integrating factor forces the constant and then $u$ to vanish. The complex assertion follows by taking parts. The inverse exists by compact Fredholm theory, with uniform unweighted bound in $t$ by continuity. Its matrix on individual inputs has entries bounded uniformly, and away from the input frequency those entries decrease faster than any fixed power of the difference. Indeed translate the coefficient $b$ in angle. Its multiplication operator has derivatives of all orders in the unweighted operator norm and so does the inverse by differentiating the inverse identity. Conjugation by angle translation multiplies each matrix entry by $e^{i(j-k)v}$, proving the claim by taking derivatives. This argument includes restriction to the mean-free projection. Since $w_{|k|}/w_{|j|}\le C(1+|k-j|)^{1/6}$, summing the resulting majorant proves boundedness even with the time supremum taken before summing. In particular
$$
              Q_j=(r_*)_j-(a p+bq+F)_j/m .                              \tag{8}
$$
This use of (7) avoids treating multiplication by a time-dependent coefficient on a single continuous mode as compact.

Form the new means by integration of the mean equations in (1), with $p_0(T)$ from (3) and $q_0(l)=0$, evaluating every right side at the trial. For $j\ne0$ compute (6) with
$$
 \begin{aligned}
 D_j&=(Vp+Wq+F_t+aF+(\partial_z+b)(H+J))_j,\\
 (u_{\rm left})_j&=(a p+F)_j(l)-s_m p_j(l),\\
 v_j&=(a p+bq+F)_j(T)+m\{g+\mathcal B(p_0,q_0,Q-\sqrt T\,p_{\ne0})(T)\}_j .
 \end{aligned}                                                           \tag{9}
$$
The new nonzero components are $P_j,P_j'/m$. This is an affine bounded map with linear part $K$, by (5), (7) and $\int w_m^2\le C$. The $m$ factor at the right endpoint is harmless by (5) since $\Phi(T)>0$. Products use the weight ratio above. For the positive-side change of (1), (9) also contains terms with up to two angular derivatives of products of $t_+^3$ and a bounded field. The same bounds hold by
$$
 \begin{split}
 m^2\int_0^T u^3 w_m^2(u)e^{-m\Phi(u)}du&\le C m^{-1/3},\\
 m\int_0^T u^3 w_m^2(u)e^{-m|\Phi(t)-\Phi(u)|}du&\le C .
 \end{split}
$$
These follow by $y=\Phi(u)$, and the angular multiplier estimates by summing convolution with the weight ratio, including differentiated smooth coefficients. In particular the perturbation is small in bounded operator norm under the smallness stated above. The prescribed right sides obey the claimed bound by Fourier summation.

At a fixed point (7) and the mean equation give the first equation of (1). The left condition for $P$ gives $q(l)=0$ by the same periodic integrating-factor argument. The right condition gives (3). Differentiating the first equation, using the scalar equation on nonzero modes, gives
$$
        \Pi_{\ne0}(\partial_z+b)\mathcal E=0,\qquad
        \mathcal E=q_t+t p_z-t b p+a q-H-J .
$$
The mean equation gives $\mathcal E_0=0$. Thus (7)'s uniqueness argument gives $\mathcal E=0$. In low norms one can use this step in distributions. For example write $q_{\ne0}$ via (7), differentiate in $t$ and substitute the scalar equations and the mean equations. The result is continuous in $t$ in angular distributions of finite negative order, since the inverse matrices above act on every polynomially weighted space and derivatives in $t$ obey the same estimates. The first-order equation in $z$ for $\mathcal E$ gives ordinary smoothness there by integration at each fixed time. Conversely every corresponding solution satisfies the integral equations by elimination and scalar uniqueness.

## Compactness after two steps

Work now with $J=0$, with all prescribed data zero. Mean integration is compact by uniform boundedness of the integrands and the finite trace components. Contributions of bounded bulk sources and the left trace through the direct term are compact. Indeed the high output tail has operator norm $O(1/N)$ above mode $N$ by (5), while each finite output has equicontinuous $P,P'/m$ by the scalar equation or by integration of its continuous piecewise kernels. The same argument handles the term $(a p+bq)(T)$ in the right derivative condition using the exponential bound for $R_m(T)$. Formula (8) allows replacing $Q$ by $r_*$ in the right trace, modulo a compact operator, since division by $m$ on **boundary sequences** is compact. In the reflected bulk term we may similarly replace $q_j$ by $-i\,\mathrm{sgn}(j)(r_*)_j$, dropping the mean. For this last statement the tail in (8) has norm $O(1/N)$ and finitely many input modes multiplied by smooth $W$ have small high angular tail uniformly. Finitely many **output** modes of the reflected term have finite rank. The same truncation handles contributions from mean inputs in products.

It follows that modulo compact operators $K=S+U$, with the following two operators. $S$ is the reflected product in (5) applied to the bulk and left boundary in (9), with the indicated leading substitution for $q$. Its outputs on $j\ne0$ have the form
$$
             (R_m,R_m'/m)c_j
$$
where the amplitudes are obtained by multiplying by $\rho_m$ the sequence of functionals
$$
 L_j=\int_l^T R_m(t)(Vp+Wq)_j\,dt+
               R_m(l)((ap)_j(l)-s_m p_j(l)).                             \tag{10}
$$
The sequence map $L$ is bounded to the trace norm by the previous estimates. The second operator $U$ uses the reflected boundary data $\mathcal B$ on $r_*-\sqrt T p_{\ne0}$ only, propagated by the exact scalar solution $Z_m$ with homogeneous shifted left condition and right datum $m$. Thus its output is $(Z_m,Z_m'/m)d_j$ for a bounded trace map $d$. All mean outputs in these two operators are zero.

First $US$ is compact since both components of the $S$ output trace at $T$ have exponentially small high tail. For $U^2$ we have
$$
 |Z_m|+|Z_m'|/m\le C w_m(t)\big(e^{-m(\Phi(T)-\Phi(t))}
                  +m e^{-m(\Phi(T)+\Phi(t))}\big),
 \qquad Z_m'(T)/m-\sqrt T Z_m(T)\longrightarrow0.                        \tag{11}
$$
The bound is (5) and (6). For the limit, rescale $t=T-y/m$ on each bounded positive $y$ interval. The equation and the bound give subsequential convergence with first derivatives, by compactness and a diagonal choice. The limit solves $Z_{yy}=T Z$ and is bounded on $[0,\infty)$, so $-Z_y(0)=\sqrt T Z(0)$. This proves the limit without a separate growing Airy expansion. The limit makes the outgoing composition compact even if $\mathcal B$ is merely bounded. Also $SU$ is compact. To see this, first truncate the angular coefficients of $a,V,W$ to a fixed bandwidth, at arbitrarily small cost in operator norm by the convolution estimates. Each large input mode $k$ then feeds (10) only at bounded differences $j-k$. Its left trace tends to zero exponentially and the product of its bounds (11) with $R_m$ in the bulk has integral tending to zero by (5). The resulting band matrix from $d$ to $L$ is compact by finite truncation.

It remains to show $S^2$ compact. On a single angular mode $j$ the diagonal entry of (10) on $(R_m,R_m'/m)$ is
$$
  \int_l^T R_m^2 V_0\,dt
   -\frac{i\,\mathrm{sgn}(j)}m\int_l^T W_0 R_m R_m'\,dt
                +R_m(l)^2(a_0(l)-s_m).                                  \tag{12}
$$
On any sequence with $m|\cos J_m|$ bounded the last squared factor tends to $A^{-1/2}$. The second term tends to zero by integration by parts and $\int R_m^2\le C$. The first tends to
$$
                      \frac12\int_l^0 V_0(t)(-t)^{-1/2}\,dt .
$$
Indeed away from zero on the negative interval the Airy formula gives $R_m=(-t)^{-1/4}\sin(2m(-t)^{3/2}/3+\pi/4)+o(1)$ uniformly on closed subintervals. The doubled phase integrates to zero in the limit by parts. The positive side away from zero decays exponentially and the bound $C|t|^{-1/2}$ for the square controls the remaining integral. Thus **(12) tends to zero** by the choice of $s$. After multiplication by $\rho_m^2$ the diagonal tends to zero on the whole sequence by (5).

For the off-diagonal entries truncate to fixed angular bandwidth as before, preserving the means. Between $k$ and $j=k+h$ for fixed $h\ne0$ the matrix between the bounded outer maps of $S^2$ contains the factor $\rho_{|k|}\rho_{|j|}$. It tends to zero. Otherwise along a subsequence both phases approach zeros of cosine, forcing $h\gamma\in\pi\mathbb Z$ by subtraction, impossible. The middle entries without those factors are uniformly bounded by (5), the bounded traces at $l$ and Cauchy-Schwarz. Thus each of the finitely many diagonals tends to zero. The opposite signs at equal absolute frequencies have difference tending to infinity and are covered by the bandwidth approximation. This proves compactness, including the full signed Fourier space.

Consequently $K^2$ is compact. For $0\le u\le1$ both products of $I-uK$ with $I+uK$ are identity modulo compacts. By the Fredholm criterion and local constancy of index the index is zero along this homotopy. Equivalently split off the finite spectral subspaces of $K^2$ at nonzero spectral values of modulus at least one and invert on the complement. Openness of the Fredholm set proves the small positive-side extension. Bounded inversion in the injective case follows. Equal finite borders preserve the index by finite-rank perturbation of a direct sum.

This result concerns the differential equation in a fixed Airy chart. To transfer the [exact image-changing construction](./R940-an-exact-image-changing-continuous-isometric-motion-of-one-thick-Airy-sphere.md) to a macroscopic background one still needs the actual closed background with the correct material change and normal tube, a suitable chart and polar response, the finite kernel and control tests, and estimates uniform in the nonlinear iteration. None of those numerical or geometric hypotheses is inferred from (2).
