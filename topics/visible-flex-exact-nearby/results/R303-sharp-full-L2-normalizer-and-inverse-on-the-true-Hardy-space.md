# R303. Sharp two-sided L2 bounds for the genuine Hardy normalizer

For the very same selected member and the full nonmean physical circle used in [DBRA.1–3](R149-supplement-actual-direct-target-w-and-complete-B-inverse-rows.md), the true operator and its true inverse satisfy
$$
 \|\mathcal B\|_{L^2_0\to L^2_0}<1.180704,\qquad
 \|\mathcal B^{-1}\|_{L^2_0\to L^2_0}<1.180704.                 \tag{1}
$$
These bounds include both entire Hardy sign spaces and all frequencies. They restrict to the actual reflected real subspace without moving its phase or changing its target. For the original complete receiver of [R242](R242-normalized-low-waist-lift-and-true-full-input-chart.md),
$$
 V=b\mathcal B^{-1}U_{\mathcal H}^{-1},
 \qquad \boxed{\ \|V\|<.876\ }.                              \tag{2}
$$
The previous .990 remains a valid upper. Equation (2) can receive an already certified whole raw error on the identical input without rerunning its source calculation. It supplies no missing physical forcing or matching block.

## 1. An optimal abstract Hilbert-space inequality

Let K and D be bounded operators on a real or complex Hilbert space with
$$
 K^*=-K,\qquad 0\le D\le a\,Id,\qquad \|K\|\le c .
$$
Put d=ac and
$$
 h(d)=\sqrt{1+d^2/4}+d/2,\qquad
 m(d)=\sqrt{1+d^2/4}-d/2=h(d)^{-1}.
$$
Then B=Id+KD is onto and one-to-one and
$$
 m(d)\|x\|\le\|Bx\|\le h(d)\|x\|,\qquad
 \|B\|\le h(d),\quad \|B^{-1}\|\le h(d).                    \tag{3}
$$
No positive lower bound on D is assumed. In particular D may have a kernel or eigenvalues tending to zero. Nor is a smallness hypothesis d<1 needed.

For the upper estimate take $\|x\|=1$, set $\mu=\langle Dx,x\rangle$ and $\nu=\|Dx\|^2$, and take real parts of complex inner products. Positivity gives $0\le\mu\le a$ and $\nu\le a\mu$. Since the real part of $\langle Kx,x\rangle$ is zero,
$$
 \|x+KDx\|^2
 \le1+2c\sqrt{\nu-\mu^2}+c^2\nu
 \le1+2c\sqrt{a\mu-\mu^2}+c^2a\mu .
$$
With $t=\mu/a$, the last expression is
$$
 1+d^2t+2d\sqrt{t(1-t)} .
$$
It is the quadratic form of the real symmetric matrix
$$
 \begin{pmatrix}1+d^2&d\\ d&1\end{pmatrix}
$$
on the unit vector $(\sqrt t,\sqrt{1-t})$. Its largest eigenvalue is
$$
 1+d^2/2+d\sqrt{1+d^2/4}=h(d)^2 .
$$
The cases a=0 or c=0 give B=Id directly.

For the lower estimate, again let $\|x\|=1$, write $u=Dx$, $v=Ku$, $r=\|u\|$ and $s=\|v\|$. If $r=0$ then $Bx=x$. Otherwise $\mu=\langle u,x\rangle$ is real and satisfies $\mu\ge r^2/a$, while
$$
 \operatorname{Re}\langle u,v\rangle=0,\qquad s\le cr .
$$
The vector $z=x-(\mu/r^2)u$ has squared norm $1-\mu^2/r^2$. Consequently
$$
 \begin{aligned}
 \operatorname{Re}\langle x,v\rangle
 &=\operatorname{Re}\langle z,v\rangle\\
 &\ge-s\sqrt{1-\mu^2/r^2}
 \ge-s\sqrt{1-r^2/a^2}
 \ge-s\sqrt{1-s^2/d^2}.
 \end{aligned}
$$
Every square root is of a nonnegative real number; $s\le cr\le ca=d$. It follows that
$$
 \|Bx\|^2\ge1+s^2-2s\sqrt{1-s^2/d^2}.
$$
For t=s/d this is the quadratic form of
$$
 \begin{pmatrix}1+d^2&-d\\-d&1\end{pmatrix}
$$
on $(t,\sqrt{1-t^2})$. Its least eigenvalue is
$$
 1+d^2/2-d\sqrt{1+d^2/4}=m(d)^2 .
$$
This proves the lower estimate without discarding the square $\|KDx\|^2$.

For surjectivity put $L=D^{1/2}KD^{1/2}$. It is bounded and skew-adjoint. The identities
$$
 \|(Id\pm L)y\|^2=\|y\|^2+\|Ly\|^2
$$
show that Id+L has closed range and zero kernel; its adjoint Id-L has zero kernel, so that range is also dense and hence the whole space. The bounded Woodbury identity therefore gives
$$
 (Id+KD)^{-1}
 =Id-KD^{1/2}(Id+D^{1/2}KD^{1/2})^{-1}D^{1/2}.
$$
Combining existence with the proved lower bound yields the inverse estimate in (3). This construction never divides by D.

The universal constant is sharp for both B and B^{-1}. On a real two-dimensional space take
$$
 D=\begin{pmatrix}a&0\\0&0\end{pmatrix},\qquad
 K=\begin{pmatrix}0&-c\\c&0\end{pmatrix}.
$$
Then B is the shear with rows (1,0),(d,1), whose singular values are h(d) and m(d). This sharpness concerns the abstract class; no extremizing claim about the selected physical w is made.

## 2. Apply the lemma to the actual untruncated normalizer

The original [PO.12](R147-supplement-observation-inverse-for-physical-parameter-tail.md) and DBRA.1 define exactly
$$
 \mathcal B=Id+\mathcal T_w I,\quad
 \mathcal T_w=\Pi_+M_w\Pi_++\Pi_-M_w\Pi_-,
 \quad I=\partial_\phi^{-1}P .
$$
The measure is normalized on the physical circle of period $\pi/2$ and the nonzero frequencies are $4n$. The field w is the real selected field, not its finite Fourier trial. Define
$$
 S e_n=\operatorname{sgn}(n)e_n,\qquad
 D e_n=(4|n|)^{-1}e_n,\qquad
 K=-i\mathcal T_w S .
$$
Then $I=-iSD$ and $0<D\le Id/4$. The full same-sign compression commutes with $S$. Since $w$ is real, $\mathcal T_w$ is self-adjoint on $L^2_0$ and its norm is at most $\|w\|_\infty$. Thus $K^*=-K$ and $\mathcal T_w I=KD$.

The whole true bound $\|w\|_\infty<1.335=267/200$ is the existing ABFP/BFP.16 bound quoted explicitly in R242's section on the true multiplier tail. It includes the entire field rather than the finite w carrier. We may therefore use a=1/4, c=267/200 and d=267/800 in (3). This argument uses the actual Hardy compression at every frequency. It does not replace uncompressed multiplication by a same-sign matrix, and it does not infer sign separation from a finite cutoff or the special high-97 chart.

For a completely rational check set q=125000 and p=147588, so p/q=1.180704. Since h is the positive root of t^2-dt-1=0 and p/q>0,
$$
 800p^2-267pq-800q^2=24695200>0
$$
proves h(267/800)<p/q. This establishes (1) without decimal-eigenvalue or floating-point evidence.

The original reflected real target is invariant: reflection exchanges $\Pi_+,\Pi_-$ and changes the signs of w and S, so it commutes with K, D and B; conjugation preserves B as a real operator. The bounded inverse commutes with the same symmetries by uniqueness. Moreover this L2 solution agrees with the already established DBRA inverse on $\dot H^{-1/2}_0$ whenever the datum is in L2, by that original inverse's uniqueness. This is a bound on the original inverse, not a new choice of inverse or a new domain constraint.

## 3. The full physical receiver on the same data

R242's true conjugacy has $.983<\mathcal H'<1.017$ and its original scalar has
$$
 .73524916<b<.73524954 .
$$
For the density action $U_{\mathcal H}f=\mathcal H'\,f\circ\mathcal H$, change of variables in the full L2 integral gives
$$
 \|U_{\mathcal H}^{-1}\|\le1/\sqrt{\inf\mathcal H'}
 <1/\sqrt{.983}.
$$
Hence, in precisely R242's order,
$$
 \|V\|
 <\frac{.73524954(1.180704)}{\sqrt{.983}}<.876 .
$$
The last comparison is exact rational arithmetic after squaring positive quantities. For example its cross-multiplied numerator is
$$
 219^2\,983\,(100000000\cdot125000)^2
 -250^2\,1000\,(73524954\cdot147588)^2
 =6953485611881535403356000000000>0 .
$$
There is no diagonal approximation to $U_{\mathcal H}$, and no reuse of a finite angular width on the true conjugacy outside its certified domain.

If a fully certified source operator $E_{\rm raw}$ on a fixed original input space satisfies $\|E_{\rm raw}\|<e$, its corresponding whole normalized correction $V E_{\rm raw}$ has norm $<.876e$. Several already proved raw components may be added in their original order, or combined by an independently proved signed estimate, before this single application of V. A normalized bound cannot in general be multiplied by .876/.990 unless its complete derivation first exposes this same raw factorization. A pre-existing terminal normalized allowance may safely be kept unchanged. The complete left-B row obeys $BV=bU_{\mathcal H}^{-1}$ and must use that exact cancellation, rather than receiving an extra fictitious improvement from (2).

Neither mean belongs to L2_0: both characteristic mean equations keep their original affine data and their full couplings. This result also leaves all true negative and positive source cells, the original input constraint, both ordered high/low feedbacks, the phase/metric/height and exterior ports, the finite Schur test, and the same-state nonlinear closure as in their complete contracts. The fixed-metric connected closed C2 family and its geometric gates are not consequences of this normalizer estimate alone.

This is an analytic result with exact integer comparisons. Its only numerical inputs are the already proved full w, b and true-conjugacy bounds cited above; none of their producers or successful targets was executed again.
