# R2120. A characteristic value enclosure suffices to continue the actual waist

**Proved criterion.** On the original R2012 strip $0\le x\le27/16$, a uniform separated enclosure of two scalar characteristic values suffices to continue the actual smooth Cauchy solution from the framed waist. There is no independent blow-up of their first angular derivatives inside such an enclosure. The residual criterion below can establish this enclosure from a trial field and can then bound the error in the physical traction against the R2116 tests.

Use the original material metric, $\Delta=K\det g<0$, $H=\sqrt{-\Delta}$, and $n,m,h$ for the angular, mixed and radial covariant components of the shape tensor, with $h=(m^2-H^2)/n$. Write the R2000 equations as
$$
 n_x=m_q+A m+B n-C h,\qquad m_x=h_q+D m+E n-G h ,
$$
using the six fixed Christoffel combinations of that result. Put $s=(m+H)/n$, $r=(m-H)/n$ and $d=s-r$. The inverse is $n=2H/d$, $m=H(s+r)/d$. Define
$$
 U=A(s+r)/2+B-Csr,\qquad V=D(s+r)/2+E-Gsr,\qquad L=\log H .
$$
Direct substitution gives
$$
 s_x-rs_q=F_s=V-sU+\tfrac d2(L_x-sL_q),\qquad
 r_x-sr_q=F_r=V-rU-\tfrac d2(L_x-rL_q).
$$
For example, expanding $h_q$ cancels both unknown angular derivatives in $s_x-rs_q$ and leaves $(m_x-h_q-s(n_x-m_q)+H_x-sH_q)/n$. The displayed equations use only the known metric in their coefficients.

**Continuation from values.** Write $D_s=\partial_x-r\partial_q$, $D_r=\partial_x-s\partial_q$, $Y_s=d\,s_q$ and $Y_r=d\,r_q$. Along either family $D_i d=F_s-F_r-d\,\partial_q w_j$, with $w_s=s,w_r=r$ and $j$ the other family. Differentiation of the corresponding transport equation gives the opposite quadratic term. The two terms cancel exactly.
$$
 D_iY_i=d\,\partial_q^{\rm explicit}F_i+
 \sum_{k=s,r}(\partial_{w_k}F_i)Y_k+
 \frac{F_s-F_r}{d}\,Y_i .
$$
The first derivative on the right holds $s,r$ fixed. This is a linear system for the two $Y$ along the actual characteristics. If $s,r$ stay bounded and $|d|$ stays bounded away from zero, every coefficient and forcing above is bounded on the compact strictly negative metric strip. Integration along the two characteristic families and Gronwall bound both $Y$ and thus both angular derivatives. The inverse change of variables then bounds the physical tensor and its first angular derivatives in the regular negative-$n$ chart. The continuation theorem of R2000 extends the smooth solution past any earlier proposed stopping point. This argument applies to the original waist data and to smooth admissible changes of those data.

**A check on a trial.** For a given smooth periodic pair $\bar w=(\bar s,\bar r)$ define
$$
 R_i=(\partial_x-\bar w_j\partial_q)\bar w_i-F_i(x,q,\bar w).
$$
Take a scalar radius $b(x)>0$. In every box $|v_k-\bar w_k(x,q)|\le b(x)$ suppose
$$
 \partial_{v_i}F_i(x,q,v)+
 \left|\partial_{v_j}F_i(x,q,v)+\partial_q\bar w_i(x,q)\right|\le M(x),
 \qquad |R_i|\le e(x).
$$
If the initial errors are strictly below $b(0)$, $b'>Mb+e$, and $|\bar s-\bar r|>2b$ throughout, the true solution exists on the entire strip and satisfies $|w_i-\bar w_i|\le b$. Indeed the difference equation along the **true** $i$-characteristic has source $F_i(w)-F_i(\bar w)+(w_j-\bar w_j)\bar w_{i,q}-R_i$. At a first contact with either signed face, the integral mean-value formula bounds the outward derivative by $Mb+e$. Local existence, this strict first-exit inequality and the preceding continuation argument prove the assertion.

At the final latitude put $d_0=\bar s-\bar r$ and $\bar n=2H/d_0$. Writing $\bar m=H(\bar s+\bar r)/d_0$, exact subtraction yields
$$
 |n-\bar n|\le |\bar n|\frac{2b}{|d_0|-2b},\qquad
 |m-\bar m|\le\frac{2H(|\bar s|+|\bar r|)b}
 {|d_0|(|d_0|-2b)}.
$$
The R2108 weights apply directly to these two components. One can evaluate a trial residual before transforming variables. If $R_n,R_m$ are its residuals in the two original conservative equations and the trial enforces Gauss algebraically, then $R_s=(R_m-sR_n)/n$ and $R_r=(R_m-rR_n)/n$. This avoids differentiating a small square root in the residual at the last latitude.

A preliminary [characteristic diagnostic](https://github.com/Rogerhu12/math-research-public/actions/runs/48900213416) at 768 angles and 257 radii gave sampled minimum separations .0116772 and .0128078, and sampled integrated logarithmic growth estimates 5.4260 and 5.2625. These values do not verify the required residual and tube inequalities. Thus the R2016 trace and an exact propagated solution still have separate status. The [workflow](https://github.com/Rogerhu12/math-research-public/blob/d833be6671a9531214ff8894ff1e905c7b29d210/.github/workflows/larger-6b811939-osc-frozen-metric.yml) specifies both physical clocks and the original coefficient recovery.
