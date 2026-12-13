# A sliding straight line drives a rigid helicoid from a fixed flat plate through an exact saddle strip

**Proved.** A strip with an exact common metric can have a fixed planar end and a rigidly moving helicoidal end, with an entire straight meridian passing through the intervening strictly negative curvature. Its angular position can slide. The output rigid motion is the product of translation along the fixed plate and a screw motion of the opposite parameter on the helicoid. In particular its rotation angle is exactly proportional to slider travel.

Here is one family. Fix an integer $\ell\ge2$. There are $c>0$ and $\epsilon_0>0$ such that for $0<\epsilon<\epsilon_0$ we can use a rectangle
$$
    -1\le s\le s_1+1,\qquad |x|\le c/\epsilon,\qquad
                       g=ds^2+R(s)^2 dx^2,\qquad s_1=1+O(\epsilon^2).
$$
The subscript on $s_1$ refers to the end of the transition. There are $C^2$ isometric embeddings $F_\alpha$ continuous in $C^2$ for $|\alpha|\le c/\epsilon$, with the following properties.

* On $s\le0$, $F_\alpha=s e_1+x e_2$ in the fixed standard frame.
* On $s\ge s_1$ the whole patch moves by one rigid motion relative to its initial position. This rotation has angle $\omega|\alpha|$ with $c_1\epsilon\le\omega\le c_2\epsilon$ for positive constants. In particular the available rotation does not tend to zero with $\epsilon$.
* On every station $x=\alpha$ the full line is straight, $F_\alpha(s,\alpha)=s e_1+\alpha e_2$. Between the two rigid ends $K<0$. The two seams are $C^2$ and the images for $0\le\alpha\le c/\epsilon$ are pairwise noncongruent.
* The entire family has a positive uniform normal tube. More precisely for any $0<d\le c$ we can take both half-width and travel bound $d/\epsilon$ and have reach at least $c_3/(d+\epsilon)$, including the edges. By restricting to a fixed observation window $|x|\le1$ while retaining travel up to $c/\epsilon$, the **same** family has reach at least a tenth of the initial diameter and a positive marked displacement fraction bounded away from zero as $\epsilon\to0$. The straight station can then leave the window.

The resulting lower bound on the displacement fraction is not claimed to be three tenths. Two sides of the strip remain free. The new feature compared with [straight moving stations](R940-a-transverse-rate-that-changes-sign-gives-exact-saddle-cells-with-moving-interior-straight-lines-and-fixed-outer-jets.md) is the complete rigid receiver across the **other end** of the same moving line.

## 1. The metric and its scalar adjustment

Use a new coordinate $t$ with $dt=R^{-2}ds$, $t(0)=0$. Primes in the proof denote $t$ derivatives except where a different variable is explicit. Write $r=1/R$, so $r'=-R_s$. On $0\le t\le1$ set
$$
  f(t)=\ell t+\lambda(t-t^2/2),\qquad
  b(t)=\epsilon t^\ell e^{-f(t)},\qquad
   r''=-b^2 r,\qquad r(0)=1,\quad r'(0)=0 .                                \tag{1}
$$
Use $ds=r^{-2}dt$ to recover $s$, and $s_1=s(1)$. Set
$$
             a=b'/(2b),\qquad Z=r r'=-R_s/R .
$$
We will arrange
$$
                 \int_0^1 Z a\,dt=0 .                                      \tag{2}
$$
Crucially $a(1)=0$ for every $\lambda$. Extend $b$ constantly at the right and by zero at the left, continuing the equation for $r$. On the stated finite $s$ interval $r=1+O(\epsilon^2)$ for bounded $\lambda$, and
$$
                        K=-R_{ss}/R=-b^2/R^4 .
$$

There is a solution of (2) with $\lambda$ in a fixed bounded interval $[0,\Lambda]$ for all sufficiently small $\epsilon$. At zero parameter $a>0$ on $(0,1)$ and $Z<0$. For any fixed parameter, set $B=t^\ell e^{-f}$. As $\epsilon\to0$ the integral in (2) divided by $\epsilon^2$ tends to
$$
          -\int_0^1 a(t)\int_0^t B(v)^2\,dv\,dt
             =\tfrac12\int_0^1 B(v)^2\log\frac{B(v)}{B(1)}\,dv.
$$
This is positive at a sufficiently large fixed $\Lambda$. Indeed $B(1)=\exp(-\ell-\lambda/2)$ and
$$
  \frac{\int_0^1 B^2|\log B|\,dt}{\int_0^1 B^2\,dt}
                           =O(1+\log\lambda)
$$
for $\lambda\ge2$. Use $y=\lambda t$, $y/2\le\lambda(t-t^2/2)\le y$, and $1\le y\le2$ for a lower bound on the rescaled denominator. The intermediate value theorem gives (2). We choose the parameter once for the whole motion at each $\epsilon$.

## 2. Fields and boundary conditions

Take $T=X_s,\ E=X_x/R,\ N=T\times E$, and denote by $k,m,n$ the meridian, mixed and transverse entries of $dN$. Put
$$
             P=Rn,\qquad M=R^2m,\qquad Q=R^3 k .
$$
In these coordinates the shape equations are
$$
      PQ=M^2-b^2,\qquad P'=M_x-ZQ,\qquad M'=Q_x .                            \tag{3}
$$
As in the [circular inlet calculation](R940-an-inward-saddle-annulus-can-change-image-under-a-fixed-flat-circular-rim-by-moving-straight-radial-lines.md), use two scalar functions, here without rescaling the angular variable,
$$
        P=-\frac{2b C}{1+AC},\qquad M=b\frac{1-AC}{1+AC},
           \qquad Q=\frac{2b A}{1+AC}.
$$
Direct substitution gives (3) from
$$
        A_x+C A'=a(1+AC)-Z A^2,\qquad
        C'-A C_x=-a C(1+AC)+Z A .                                          \tag{4}
$$
We prescribe $A(t,0)=C(t,0)=0$ and $C(1,x)=0$. Since $a(1)=0$ we also obtain $A(1,x)=0$. Thus on the last strip $t\ge1$ we can take $A=C=0$ with $b$ constant, so $P=Q=0,\ M=b(1)$ there.

Seek real odd series
$$
             A=\sum_{j\ge0}A_j(t)x^{2j+1},\qquad
             C=\sum_{j\ge0}C_j(t)x^{2j+1}.
$$
The first terms are
$$
                 A_0=a,\qquad C_0' = Za,\qquad C_0(1)=0.
$$
The adjustment (2) ensures $C_0(0)=0$. In particular $C_0=O(\epsilon^2 t^{2\ell+1})$ near the flat end. For $j\ge1$ compute successively
$$
 \begin{split}
 (2j+1)A_j&=\sum_{i+k=j-1}\big(a A_i C_k-Z A_i A_k-C_i A_k'\big),\\
 C_j'-2ja C_j&=S_j,\qquad C_j(1)=0,\\
 S_j&=ZA_j+\sum_{\substack{i+k=j\\i\ge1}}(2k+1) A_i C_k
                   -a\sum_{i+k+l=j-1}A_i C_k C_l .
 \end{split}                                                               \tag{5}
$$
Hence
$$
                   C_j(t)=-b(t)^j\int_t^1 b(v)^{-j} S_j(v)\,dv .             \tag{6}
$$
At $t=1$ the first line of (5) gives $A_j(1)=0$ inductively. The role of (2) is to kill the leading constant of $C_0$ at zero. All later homogeneous solutions in (6) already vanish at least to order $\ell$.

## 3. Convergence up to both ends

We prove a common positive radius in the variable $\epsilon x$, including all $0<t\le1$. Use $w=-\log t$ in
$$
       \mathcal D=\{\Re w>-1,\ |\Im w|<1\},\qquad
       \rho(w)=\min(1,1+\Re w,1-|\Im w|).
$$
For estimates use (1) analytically continued from inside the transition, irrespective of the separate real extensions across the seams. Since $|t|<e$ in this strip and $0\le\lambda\le\Lambda$,
$$
       |a|\le K/|t|,\quad |a'|\le K/|t|^2,\quad
              |Z|+|C_0|\le K\epsilon^2 |t|^{2\ell+1}.
$$
Here and below $K$ in an estimate denotes a finite constant, independent of the series index, the chosen parameter and small $\epsilon$. The estimates follow by integrating the analytic ordinary differential equation in (1) on a fixed disk and using $C_0(0)=0$. For example $r'=O(\epsilon^2 t^{2\ell+1})$ and $Za$ has a removable singularity at zero.

Use positive weights
$$
                  W(w)=\frac{\exp(2\ell\min(|w|,3)-\Re f(t))}{\rho(w)} .
$$
This weight is bounded below throughout and bounded above on $w\ge0$ real. We claim the bounds, with positive numbers $u_j,v_j$ of at most exponential growth,
$$
 \begin{split}
 |A_j|&\le u_j\epsilon^{2j}|t|^{\ell-2} W^j &&(j\ge1),\\
 |C_j|&\le v_j\epsilon^{2j+2}|t|^\ell W^j  &&(j\ge0).
 \end{split}                                                               \tag{7}
$$
For $A_0$ use $u_0/|t|$. For all indices the weaker $A_j$ estimate with $|t|^{-1}$ in place of $|t|^{\ell-2}$ is then available at a fixed factor. Cauchy's estimate in $w$ on the circle of radius $\rho(w)/(2(j+1))$ gives
$$
              |A_j'|\le K (j+1)u_j\epsilon^{2j}|t|^{-2} W^{j+1}.            \tag{8}
$$
Indeed $\rho$ is 1-Lipschitz and the logarithm of the numerator of $W$ is Lipschitz with a fixed constant. Thus changing centers within this radius costs at most a fixed factor for $W^j$. The extra $W$ handles $1/\rho$, and conversion from $w$ to $t$ costs $1/|t|$.

Induct first in the first line of (5). Using (8), the powers of $t$ in the three products are bounded by constants times $|t|^{\ell-2}, |t|^{2\ell-1}, |t|^{\ell-2}$, respectively. The derivative loss $k+1$ is paid by $2j+1$. Thus we may take
$$
          u_j=K_1\sum_{i+k=j-1}(u_i v_k+u_i u_k) .                         \tag{9}
$$
For the second equation the stronger $A_i$ estimate in (7) for $i\ge1$ is used. The source satisfies
$$
 \begin{split}
 |S_j|&\le K(j+1) L_j\,\epsilon^{2j+2}|t|^{2\ell-2} W^j,\\
 L_j&=u_j+\sum_{\substack{i+k=j\\i\ge1}}u_i v_k
                                +\sum_{i+k+l=j-1}u_i v_k v_l .
 \end{split}                                                               \tag{10}
$$
In particular the last product permits the worst factor $a A_0=O(|t|^{-2})$.

In (6) integrate in the $w$ plane on the segment from zero to $w$. For a point $z$ on this segment put $v=e^{-z}$. Then
$$
         \left|\frac{b(t)}{b(v)}\right|^j
                    \frac{W(z)^j}{W(w)^j}
                       \le e^{-c_0 j |w-z|}                               \tag{11}
$$
for a fixed $c_0>0$. The $f$ factors cancel exactly and $\rho(z)\ge\rho(w)$. For $|w|\le3$ the decrease given by $2\ell(|w|-|z|)$ dominates any loss from $-\ell\Re(w-z)$. For $|w|>3$ the strip geometry gives $\Re(w-z)\ge |w-z|/2$ and the other exponential factor can only help.

To extract $|t|^\ell$ in (7), retain one power of the left side of (11) before taking its bound. Multiplied by $|v|^{2\ell-1}/|t|^\ell$ from (10) and the integration element, that one power is bounded by $|v|^{\ell-1}$, again by cancellation of $f$. The remaining $j-1$ powers give the exponential in (11). We have
$$
      \int_{[0,w]} |v|^{\ell-1} e^{-c_0(j-1)|w-z|}\,|dz|
                              \le K/(j+1)
$$
for all $j\ge1$. For $j=1$ use $\ell\ge2$ and decay along long segments, and for $j\ge2$ integrate the exponential. Hence $v_j=K_2 L_j$ suffices.

For completeness (9),(10) have a convergent scalar majorant. The ordinary generating functions $U,V$ of $u_j,v_j$ solve
$$
         U=u_0+K_1 y(UV+U^2),\qquad
         V=v_0+K_2\big((U-u_0)(1+V)+y U V^2\big).
$$
The derivative of the residual in $(U,V)$ at $y=0$ is triangular with diagonal entries one. Analytic inversion yields the required exponential bounds. This proves (7). In particular the series and differentiated equations converge on compact inner strips up to $t=1$ for $|\epsilon x|\le 2c$ after choosing $c$ sufficiently small.

We obtain, for $0<t\le1$ throughout this range,
$$
         |A|\le K |x|/t,\qquad |C|\le K\epsilon^2 |x| t^\ell,\qquad
          |AC|\le K(\epsilon x)^2 t^{\ell-1}\le1/2.
$$
Consequently
$$
              |k|\le K|\epsilon x|t^{\ell-1},\quad
              |m|\le K\epsilon t^\ell,\quad
              |n|\le K\epsilon^3 |x| t^{2\ell}.                           \tag{12}
$$
All three rates vanish at the flat end. At the helicoidal end their values coincide with $k=n=0,\ m=b(1)/R^2$, as required.

## 4. Actual strip and end motion

Set the rates to zero on the planar extension, and use the stated constant-$b$ solution on the terminal extension. The fields are continuous, satisfy Gauss everywhere and satisfy the differentiated equations in (3) distributionally, since the fluxes have matching traces. With $p=R_s$ the frame equations are
$$
 \begin{array}{lll}
       T_s=-kN,&E_s=-mN,&N_s=kT+mE,\\
       T_x=pE-RmN,&E_x=-pT-RnN,&N_x=RmT+RnE .
 \end{array}
$$
Start with the standard frame at $s=0$ and integrate along $s$. Compatibility (3) gives the $x$ equations as well. One direct justification at continuous regularity is to mollify the connection matrices on inner rectangles. Their curvatures tend uniformly to zero since the differentiated sum is a continuous commutator in distributions. The residual of the $x$ equation satisfies a linear ordinary differential equation in $s$ with that error as forcing and initial residual tending to zero. Passing to the limit gives the asserted $x$ equations and then compatibility of $X_s=T,\ X_x=RE$. Use $X(0,x)=x e_2$, obtaining a $C^2$ immersion on the larger strip $|\epsilon x|\le 2c$ including closed edges by continuity.

At $x=0$ we have $k=n=0,\ m=b/R^2$. Thus $X(s,0)=s e_1$, and at the far seam
$$
   T=e_1,\quad E=e_2\cos\chi-e_3\sin\chi,\quad
   N=e_2\sin\chi+e_3\cos\chi,\qquad
                 \chi=\int_0^1 b(t)\,dt .
$$
On $s\ge s_1$ let $b_1=b(1)$ and set
$$
                \Omega=(b_1/R)E+pN,\qquad V=RE-\Omega\times X .
$$
Both are constant vectors by the frame equations, $p_s=b_1^2/R^3$, and the formulas for the rates. Let $H_x$ denote the rigid screw group generated by $y\mapsto\Omega\times y+V$. Then
$$
            X(s,x)=H_x(s e_1),\qquad
            \Omega\cdot V=b_1,\qquad
            \omega=|\Omega|=\sqrt{b_1^2/R^2+p^2}.
$$
The axis is parallel to $\Omega$ and meets the first coordinate axis at $(s-pR/\omega^2)e_1$, evaluated for instance at $s=s_1$. This follows from $\Omega\times V/\omega^2$ there. The stated bounds on $\omega$ follow from (1), the bounded parameter range and $p=O(\epsilon^2)$ on this patch. In particular this is a genuine helicoid with straight rulings perpendicular to its axis.

Two relative positions of this axis are useful. Uniformly as $\epsilon\to0$, let $B_1=B(1)$ and $I_j=\int_0^1 B^j\,dt$, with the chosen parameter. The axis coordinate on $e_1$ and its signed tilt from $e_2$ toward $e_3$ are
$
       1-I_2/B_1^2+O(\epsilon^2),\qquad
       \arctan(p R/b_1)-\chi
                    =\epsilon(I_2/B_1-I_1)+O(\epsilon^3),
$
where the middle expression uses the terminal seam. The limiting first coordinate lies strictly between zero and one along every convergent parameter subsequence, and the tilt is negative of order $\epsilon$. Indeed every limiting parameter satisfies $\int B^2\log(B/B_1)=0$ by (2). Under the probability weight $B^2/I_2$, strict Jensen for $B_1/B$ and $(B_1/B)^2$ gives $B_1 I_1>I_2$ and $B_1^2>I_2$. The strict margins are uniform by compactness.

Now take
$$
             F_\alpha(s,x)=X(s,x-\alpha)+\alpha e_2 .                       \tag{13}
$$
Translation in the material angular variable preserves $g$. The flat plate is pointwise fixed and at the output the pose is
$$
                        y\longmapsto H_{-\alpha}(y)+\alpha e_2.
$$
The straight station and the $C^2$ continuity in the parameter follow directly from (13).

Once embedded, these patches for distinct $|\alpha|$ are noncongruent. The open zero-curvature portion is precisely the initial plate interior. Its free upper edge is distinguished from the other three by incidence to the negative region. Thus a congruence preserves the midpoint of this upper edge and the inward unit meridian there. The unit meridian from that point is intrinsically determined, following $x=0$ by the metric. Equivalently, distances to the plate and its shortest paths are given by the $s$ coordinate and these meridians. At $s=s_1$ the angle of this tangent relative to the initial one is $\omega|\alpha|$, since the screw rotation axis is perpendicular to $e_1$. Decrease $c$ if necessary to keep this angle below $\pi$.

## 5. Whole-time reach, including the free sides

On the rectangle of half-width $d/\epsilon$ and for $|\alpha|\le d/\epsilon$ we use (12) on $|\epsilon(x-\alpha)|\le 2d$. On the terminal strip $k=n=0$ and $m=O(\epsilon)$. Because $|R-1|+|p|\le K\epsilon^2$, radial integration from the standard frame and the frame equations give
$$
       \|DF_\alpha-(e_1,e_2)\|\le K(d+\epsilon),\qquad
                  \|D^2 F_\alpha\|\le K(d+\epsilon).
$$
Choose the initial constants so the first bound is at most $1/2$. Integration along the material segment between any two labels $u,v$ gives
$$
           |F_\alpha(v)-F_\alpha(u)|\ge |v-u|/2 .
$$
Thus all are embeddings, and the endpoints of the parameter interval are included.

If a point $y$ has two nearest image points $F_\alpha(u),F_\alpha(v)$ at distance $l$, write $D=F_\alpha(v)-F_\alpha(u)$. The one-sided derivative toward $v$ at $u$ gives
$(y-F_\alpha(u))\cdot DF_\alpha(u)(v-u)\le0$ even at an edge or corner. Taylor's formula on that segment yields
$$
          |D|^2=2(y-F_\alpha(u))\cdot D
                             \le l K(d+\epsilon)|v-u|^2 .
$$
This proves the reach bound uniformly. The initial diameter is at most $K(1+d/\epsilon)$ by the first derivative estimate. For $d=c$ one can instead keep all the motion but restrict only the observed material labels to $|x|\le1$, taking $\epsilon_0\le c$. The same reach argument applies on this smaller convex domain. Its initial diameter is below $5$ after decreasing $c,\epsilon_0$, so the reach is at least a tenth of the diameter by another decrease if needed.

There is a direct displacement test on this fixed window at $\alpha=c/\epsilon$. Consider the two marked unit segments in the $s$ direction at $x=0$, one in each rigid portion. Both initial directions are $e_1$. Their final directions have mutual angle $\omega c/\epsilon\ge c_1 c$ by the screw formula. Under any single rigid comparison the initial directions still coincide, so one directional error is at least $2\sin(c_1 c/4)$. The endpoint errors thus include one of magnitude at least $\sin(c_1 c/4)$. Dividing by the initial diameter gives a uniform lower bound $\sin(c_1 c/4)/5$. Noncongruence on this window follows by the same intrinsic midpoint argument. This remains a local joint with two free sides.
