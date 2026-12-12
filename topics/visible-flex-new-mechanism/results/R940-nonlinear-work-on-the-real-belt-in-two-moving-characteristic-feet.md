# Nonlinear control work on the actual belt with ordered radial supports

**Proved.** Use the [exact pressure and control annulus](./R940-an-actual-full-width-augmented-annulus-and-a-pressure-potential-at-fixed-waist-time.md) with the same finite-regularity translated waist and time interval $I=[-1/2,1/2]$. One can write a single small **static** metric perturbation on it as a series of physical controls $H_n$, applied in increasing order of frequency. The work of the cofactor density against the $n$th control during that step is its prescribed linear trigonometric function of time plus an error bounded in $C^m(I)$ by
$$
               C_m(1+n)^{m+44}|c_n|^2 .                         \tag{1}
$$
Here $c_0$ is a constant and $c_n$ for $n>0$ is a pair of real sine and cosine amplitudes. The estimate holds, in particular, for $m=54$, even though the moving waist has only finitely many classical spatial derivatives. The point is to work with two characteristic feet in moving coordinates and a fixed integration domain. This bound includes the **changing** second form. It is local to the belt and independent of any pressure on the separated patch.

## Ordering and actual metric data

Write $N=1+n$ and $a=\cosh(.064r)$. Use $r>0$ on the control side and the angular partition $\psi$ supported in the negative $z$ interval of the separated construction. Give mode $n$ its own open radial interval
$$
             d_0/(N+1)^3<r<d_0/N^3.
$$
Use a nonnegative smooth bump $\rho_n$ of integral one, scaled from a single compactly supported interior bump there. Its $j$th derivative is bounded by $C_jN^{4+4j}$. Take $d_0$ sufficiently small. The [translated moments](./R940-one-static-tensor-can-prescribe-the-entire-stress-moment-on-an-exact-thick-hyperbolic-motion.md) have $p_n(r)\ge p_n(0)/2$ throughout this interval by the same $O(r^2 n^{-5})$ bound for $n>0$ and continuity at zero for $n=0$. Put $a_n=\int\rho_n p_n\,dr$. With $\omega=2\pi/l$ take
$$
 H_0=\frac{c_0\psi(z)\rho_0(r)}{l a_0}\,dr^2,\qquad
 H_n=\frac{2\psi(z)\rho_n(r)}{l a_n}
        (c_{n,1}\cos(n\omega z)+c_{n,2}\sin(n\omega z))\,dr^2 .
$$
The unperturbed responses are $c_0$ and $c_{n,1}\cos(nt)+c_{n,2}\sin(nt)$ by the partition identity. One may use just this single patch. These controls need not have the spatial mirrors.

Suppose $\sum N^{108}|c_n|^2$ is small. In $C^j$ the controls cost $C_j N^{14+4j}|c_n|$, giving absolute convergence through $j=8$, with all these jets zero on the waist. Every partial sum with a fraction of its final term satisfies the same smallness. Thus all the annular solutions exist with the original strict geometry, also for any sufficiently small separated pressure. The earlier proof of existence uses smallness in $C^6$ and the fixed waist, and so applies on these supports as well. There is a fixed gap between the angular supports, and the pressure can be placed in the positive $z$ interval at sufficiently small radii. By the uniform speed bound the two patches cannot send a signal to one another within their radial extents. In particular the pressure phase derivative is unchanged. Larger radii have no influence on smaller ones. During step $n$, on the support of $H_n$ the second form therefore equals that of the annulus for the metric $G_0+uH_n$ alone, $0\le u\le1$. This fact concerns the ordered work, not the final second form on all earlier supports.

## A fixed domain of characteristic feet

In the coordinates $x=z-t/\omega,r$, write $G=a^2dx^2+b^2dr^2$, with $b^2=1+u(H_n)_{rr}(x+t/\omega,r)$. Use the original $s,r$ orthonormal frame of the annular equations, with $s=s_0+x+t/\omega$. Let $k,h,L$ be the second form and $K<0$ the intrinsic curvature. Set
$$
 R=\frac{-h+\sqrt{-K}}{k},\qquad S=\frac{-h-\sqrt{-K}}{k},
 \qquad v_1=b S/a,\qquad v_2=b R/a .
$$
Here $S$ is a scalar, and we write $\mathcal S$ for the cofactor density. The equations of the cited annulus become
$$
         R_r+v_1 R_x=F,\qquad S_r+v_2 S_x=J .                    \tag{2}
$$
In fact the two row derivatives in $(k,h)$ are $(-R,-1)/k,(-S,-1)/k$, left eigenvectors of the transport matrix with the respective speeds, using $L=kRS$. Thus $F$ is that first row times the source $D$ there plus $(\partial_r+v_1\partial_x)\sqrt{-K}/k$ with the derivative acting only on the radical. For $J$ take the second row and the opposite radical sign with speed $v_2$. All sources are smooth functions of the state and metric jets through order three on the compact range. At $r=0$, $R,S$ depend on the characteristic foot alone, independently of $t,u$.

Let $\alpha$ be the initial label of the slower family, $\beta$ of the faster one. In a small fixed triangle strip $\alpha\ge\beta$ write $p=r_\alpha$, $q=r_\beta$, so $x_\alpha=v_2p$ and $x_\beta=v_1q$. Use the diagonal values $r=0,x=\alpha=\beta$ and $p=-q=1/(v_2-v_1)$ there. Commuting mixed derivatives gives
$$
 \begin{aligned}
  R_\beta&=q F,& S_\alpha&=p J,\\
  p_\beta=q_\alpha&=pq B,&
  B&=\frac{v_{1,r}+v_2 v_{1,x}+v_{1,S}J
                 -v_{2,r}-v_1 v_{2,x}-v_{2,R}F}{v_2-v_1}.
 \end{aligned}                                                   \tag{3}
$$
Subscripts on speeds in this formula are partials at fixed other arguments, in particular holding the state fixed in the $x,r$ derivatives. Crucially $v_1$ has no $R$ and $v_2$ no $S$. There is no differentiated state on the right of (3).

Integrate $r,x,R,p$ in $\beta$ from the diagonal and $S,q$ in $\alpha$. On a strip of sufficiently small width this is a contraction in supremum on a fixed neighborhood of the initial functions: derivatives of the sources there are uniformly bounded by the small $C^4$ perturbation bound. The material solutions of the annular result give just these integrals by their two characteristic flows, which are transverse with uniformly separated speeds. More explicitly, the maps to their two initial feet are $C^1$ with derivatives uniformly close on a short strip to the diagonal derivatives, by the linearized flow equations. For a fixed foot in one family the other foot varies strictly monotonically with radius with derivative bounded away from zero. This supplies a common strip in the foot coordinates. Take the feet restricted to a fixed interval within the translation region containing all the shifted supports in its interior, with the strip short enough for the initial data to apply. Shrink $d_0$ further to include the entire metric perturbation support in the image, for every time and amplitude under consideration. Equations (3) identify the unique continuous fixed point there. The change of variables has positive absolute Jacobian $|pq|(v_2-v_1)$.

## High derivatives in time, with no such differentiation of the waist

For fixed $m=54$ (or any other fixed finite order) use the norm
$$
   |f|_*=\sum_{j=0}^m \frac{N^{-j}}{j!}
              \|\partial_t^j f\|_\infty ,
$$
where the supremum includes the foot domain and $I$. This is an algebra norm by Leibniz. In fixed $x,r$ coordinates each metric perturbation jet of order at most three is bounded in this norm by $C_m D$, $D=N^{26}|c_n|$. Each further $x,r$ derivative costs at most $C_mN^4$ in this estimate. This follows directly from the displayed bumps and waves: the explicit time shift differentiates only the angular factors and costs at most $C_jN$ per derivative. The square root for $b$ is uniformly regular. The coefficients in (2) and (3) satisfy these perturbation bounds too by the product and chain rules, with state derivatives costing only constants.

Let $Z=(x,r,R,S,p,q)$ in the integral equations, and $Z_0$ the unperturbed solution, independent of $t$. Then
$$
                              |Z-Z_0|_*\le C_m D.               \tag{4}
$$
For detail, for each fixed $n$ the contraction is smooth in $t$ as a map on continuous functions of the feet: its coefficients are smooth, and the diagonal data, including possible nonsmooth functions of the feet, are independent of $t$. The derivative in the unknown has supremum norm less than one uniformly, so the implicit function theorem applies. At order zero (4) follows by the contraction estimate. For $N^{-j}\partial_t^j$ of the integral equation move the term linear in the highest derivative of $Z$ to the left, with the same bounded inverse. In the remaining terms involving the unperturbed coefficients at least one lower scaled derivative of $Z$ occurs for $j>0$, hence the bound is $C_j D$ by induction. Perturbed coefficients differentiated $i$ times in state or location and composed with lower scaled derivatives of $Z$ cost at most $C_j D(N^4D)^i$, including any remaining explicit scaled time derivatives. This gives (4) since $N^4D$ is uniformly small. All estimates are uniform in $u$.

We also need a Lipschitz version for $c_n$ in the small ball. Differentiation in direction $e$ of the amplitude gives $|Z'[e]|_*\le C_mN^{26}|e|$. Indeed at order zero differentiate the fixed point equation. At higher time order the same highest derivative is inverted. When the amplitude derivative falls on a lower derivative of $Z$, a term with $i\ge1$ differentiated arguments in a perturbed coefficient costs at most $C_j(N^4D)^i N^{26}|e|$ after inserting $i-1$ other factors $O(D)$, including when it differentiates a location in a coefficient carrying explicit time derivatives. The unperturbed coefficients have bounded derivatives. When the derivative instead hits an explicit perturbation, replace the leading $D$ in the previous paragraph by $N^{26}|e|$. This proves the assertion inductively.

In the new coordinates the moment at fraction $u$ is the integral over that **fixed** strip of
$$
   (H_n)_{rr}(x+t/\omega,r)\,
        \frac{ak}{b}\,|pq|(v_2-v_1),\qquad
                 k=\frac{2\sqrt{-K}}{R-S}.
$$
Here $ak/b$ is exactly the $rr$ density of $\mathcal S$. The smooth factor after the test differs from its value at $Z_0,b=1$ by $O_m(D)$ in the algebra norm by (4) and the same composition estimates. The pulled-back test itself is $O_m(N^{14}|c_n|)$. Its change from the unperturbed locations costs $C_m N^{18}|c_n|D$ by the integral mean value formula and the extra location derivative. In these bounds differentiating once in amplitude replaces one factor $|c_n|$ by $|e|$ or one $D$ by $N^{26}|e|$, by the preceding estimates. The area of the strip is fixed. Integration in the feet and in $u$ gives the linear term plus (1), after paying $N^m$ to return to the unscaled norm, and the remainder derivative bound
$$
                   C_m N^{m+44}|c_n|\,|e| .                    \tag{5}
$$

The ordered work is computed entirely from the actual belt solutions. This proves a nonlinear response estimate there without assuming a globally exact potential one-form on the allowed annular variations. To identify that work with differences of a closed-surface potential one must be able to attach the outside surface during the changes.
