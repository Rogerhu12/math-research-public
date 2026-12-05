# R43. The two original fixed Jacobi sources are signed squares of integral one-variable Taylor sequences

Use the integral lemniscatic $U$, $F(Z)=U(Z_1)U(Z_2)$ of [R42](R42-one-integral-theta-vector-for-both-original-ordinary-periods.md), and **all** original $v_d,W_d,\gamma_y$ of [R40's joint-source supplement](R40-supplement-one-unmarked-cm-vector-for-both-fixed-rows.md). Write $g_y=g(\gamma_y)$, $\xi_y=v_d(y)W_d(y)$ and form the fixed two-variable functions
$$
 J_d(Z)=\sum_{y\in X_d}\xi_y F(g_y^tZ),\qquad
 J_d[u,v]=\partial_1^u\partial_2^v J_d(0,0).
$$
These are the original fixed old weighted sums. In particular $J_d[m,m]={\cal U}_{2m}(G_{d,m})$, without any factorial or scaling of a Fourier root.

**Theorem.** Write $(e_{137},b_{137})=(1,32640)$, $(e_{219},b_{219})=(-1,23040)$. Then $J_d[4,4]=e_db_d^2$, and
$$
 P_d(z)=b_d^{-1}\partial_2^4J_d(z,0),\qquad
 J_d(z,w)=e_d P_d(z)P_d(w),\qquad P_d^{(m)}(0)\in\mathbf Z\quad(m\ge0).    \tag{1}
$$
The functions are real, fixed independently of the study prime, and are invariant under $z\mapsto iz$. In R40's range let $m=p-1,\ a=a_p(E_1)$. Then
$$
 p\mid P_d^{(m)}(0),\qquad
 2a\bar\pi\,s_d\equiv-e_d\left(P_d^{(m)}(0)/p\right)^2\pmod p .             \tag{2}
$$
This identifies a single integral derivative per original row at the actual scale. Infinitude of primes at which either of these derivatives has valuation 1 remains open.

## 1. Separation at the old split prime

Here are details including the inert 3 in the 219 row. Put $\ell=137$ or 73 respectively. At a split place the two CM coordinates diagonalize $i$ as in R38. Write $L=\mathbf Z_\ell^2$. Choose the factor of $K\otimes\mathbf Q_\ell$ having $i=I$, the root used for the old image lines $(u:1)$. Its two-dimensional position space is dual to the conjugate factor. For a matrix $g_y^t$ the inverse-image lattice of $L$ is the intermediate lattice $M_y$ between $L,\ell^{-1}L$ with line $(\operatorname{im}g_y)^\perp$ in $\ell^{-1}L/L$; dot-perpendicular here is for the ordinary two matrix coordinates. Since $-1$ is square modulo $\ell$, the quadratic character of slope $u$ equals the product of the two quadratic coordinate characters on that punctured perpendicular line, with both axes weighted zero. Therefore
$$
 \sum_{y_\ell\in\mathbf P^1(\mathbf F_\ell)}
      v_\ell(y_\ell)1_{M_y}(x_1,x_2)=\phi_\ell(x_1)\phi_\ell(x_2),\quad
 \phi_\ell(t)=1_{\ell^{-1}\mathbf Z_\ell}(t)
                    \left(\frac{\ell t\bmod\ell}{\ell}\right).             \tag{3}
$$
At $L$ the left side is zero because the weights sum to zero. Formula (3) has no factor $\ell$, no tame average and no residual-prime restriction.

We identify (3) inside the original analytic section. Use the real/imaginary rational polarization of $K^2$ and the symplectic similitude $r_d:(x,y)\mapsto(x,dy)$, with $x,y\in\mathbf Q^2$. On the Heisenberg center multiply by $d$. Its pullback in the Schrödinger representation with central character $\psi$ is the standard representation with $\psi_d(t)=\psi(dt)$: translations stay unchanged and every modulation and central phase acquires $d$. For each $g=g_y^t$, $b_g=g r_d^{-1}\in Sp_4(\mathbf Q)$. Use the rational Weil theta transformation to transfer the section $F(gZ)$ to the theta sum at character $\psi_d$ with finite vector $\omega(b_g)^{-1}\prod_v1_{\mathbf Z_v^2}$. To fix the phases, choose one reference $g_0$ and factor $b_g=(g g_0^{-1}) b_{g_0}$. Use the genuine adelic $SU(2)$ splitting from the preceding theta result on the first factor. Its rational product is 1, so this gives precisely the original analytic sections with a common constant. At infinity $g/\sqrt d$ belongs to $SU(2)$; it transports the coherent vector without a determinant-dependent relative factor. The remaining real diagonal squeeze is common in both coordinates and replaces $k_Z(t)$ by the product kernel
$$
 k_Z^{(d)}(t)=\exp(-\pi d|t|^2+2\pi i d\,t\cdot Z+\pi d(Z\cdot Z)/2)
$$
in period units. These formulas follow directly from the Schrödinger translations/modulations, or by factoring $b_g=(g/\sqrt d)\operatorname{diag}(\sqrt d I,1/\sqrt d I)$ at infinity. Thus all finite tensor assertions below pertain to the output variables of $J_d$.

At $\ell$ change separately in each of the two CM coordinates to the split polarization, on both sides of the intertwiner, with the respective central characters. In these coordinates a similitude $g$ acts by $B$ on the position space and $d B^{-t}$ on the dual space. The inverse pullback of the characteristic function is exactly the indicator of $B^{-1}L=M_y$ up to a scalar common to all $y$: the intertwiner is linear change of position, and the ratios have determinant one in $SL_2(\mathbf Q_\ell)$, whose genuine action has no scalar character. This also follows by checking the intertwiners on translations and modulations. There is no quadratic phase in the split polarization. The conversion back to the rational real/imaginary polarization is a tensor product of the two one-coordinate intertwiners. Hence (3) is still a pure tensor there.

At every other odd place away from $3$ in the 219 row and from $\ell$, $g,g_0,r_d$ are integral units. The output is a scalar times the lattice characteristic, independent of $y$, as in the preceding theta proof. At 3 in the 219 row, fix $y_3$. Two generators with the same $y_3$ generate the same local right ideal, so $(\gamma_0^{-1}\gamma)^t$, in the matrix notation, is an integral special unitary change of input between these generators (use a reference with this $y_3$). It fixes the input spherical vector, precisely as for the other odd unit places. Thus the output local vector at 3 depends only on $y_3$. Since $g$ carries the integral Heisenberg lattice into itself, this output vector for character $\psi_d$ is invariant under all integral translations and modulations. The half-pairing is integral at 3. It belongs to
$$
  V_3\otimes V_3,\qquad
  V_3=\{\text{functions supported on }3^{-1}\mathbf Z_3
                                  \text{ and periodic by }\mathbf Z_3\}.
$$
In particular $\dim V_3=3$. We have kept the full sum of the four $y_3$ terms with the actual $v_3(y_3)$; no norm-3 Gaussian element is used.

At 2, $\gamma_y^{-1}=r^{-1}j_y$, $j_y\in J_2$, $\sigma(j_y)=W_d(y)$, with $r=1$ or $1+i+j$ as in R40. Conjugation by $r$ preserves $\sigma$; transposition sends the third quaternion coordinate to its negative, preserving $\sigma$ on these odd-real/even-imaginary ratios. Hence the $SU(2)$ scalar for the ratio $g_y^t(g_{y_0}^t)^{-1}$ is $W_d(y)/W_d(y_0)$, by the preceding calibration. In this displayed ratio only, $g_y$ denotes the untransposed matrix of the definition. Allowing a negative reference representative causes no extra scalar: at $-1\in SU(2)(\mathbf Q)$ the odd spherical factors and the even real Gaussian vacuum are fixed, so rational theta invariance gives scalar 1 on the dyadic line. The relative scalar cancels $W_d(y)$ in the old weight. The surviving common dyadic vector is a product of two one-coordinate functions. Indeed $b_{g_0}$ is integral and symplectic at 2. Its transform of the standard theta characteristic replaces the refinement $\sum x_i y_i\bmod2$ by one with the same polar form; their difference is a linear form. The resulting integral-translation/modulation eigenline is generated by a translate and modulation of $1_{\mathbf Z_2^2}$ with half-integral shifts. It factors coordinate by coordinate. The change from $\psi$ to $\psi_d$ has $d$ odd and preserves this statement.

All dependence on the old marks is now accounted for. For 137 the resulting finite vector is a product by coordinates at every place. For 219 the only possible non-product is the single vector in $V_3\otimes V_3$ from the four weighted old directions. In both cases all scalars common to an entire row will be fixed by one actual integral coefficient below.

## 2. Independent rotations and the inert factor

For $D=\operatorname{diag}(i,1)$, conjugating $g(\gamma)$ by $D$ is quaternion conjugation by $1+i$. The tensor $F$ is invariant under $D$ and under the matrices of all the Lipschitz units. Consequently $F(g(\gamma)^t DZ)=F(g(\gamma')^t Z)$, where $\gamma'=(1+i)\gamma(1+i)^{-1}$, followed if necessary by a right Lipschitz unit to restore the required parity representative. The latter has no effect on the function. The old image lines change by left multiplication by $1+i$. On $v_\ell$ the slope multiplier is $i$, up to the choice between $i,-i$; its quadratic symbol is $+1$ for both $137,73\equiv1\bmod8$. At 3 the factor for $v_3$ is $(N(1+i)/3)=-1$. On $W_d$ the change is precisely the $1+i$ eigenvalue of the fixed unmarked dyadic vector: remove the global left $1+i$ in $\Phi((1+i)\gamma^{-1}(1+i)^{-1})$; it is spherical at odd places. R38 gives $+1$ for 137, $-1$ for 219. Thus $\xi_y$ is preserved in both rows. This proves $J_d(DZ)=J_d(Z)$. The invariance under $iI$ is immediate from $F$, so $J_d$ is invariant under the separate rotations of both variables.

For 219 apply each of these rational unitary rotations in the theta sum at $\psi_d$. The theta map from finite Schwartz vectors to these entire functions is injective: on real $Z$ it is, after a nonzero Gaussian factor, the Fourier transform of the comb with Gaussian-decaying coefficients $\Phi(t)e^{-\pi d|t|^2}$ for $t\in\mathbf Q^2$; any finite Schwartz support has bounded denominators, and $\mathbf Q^2$ is dense in the finite adeles. Therefore the finite vector must be an eigenvector for each rotation. Since its factors at all places except 3 already form one pure tensor, its factor in $V_3\otimes V_3$ lies in an eigenspace of the Fourier transform on the first $V_3$ and an eigenspace on the second. In fact $i$ interchanges the two pure symplectic directions in a single coordinate and gives the three-point Fourier matrix, up to scalar and kernel sign, for the primitive character $e^{2\pi i (d/3)ab/3}$. The matrix squared is reflection after normalization. On even vectors its two eigenvalues are opposite since the delta at zero maps to an all-ones vector independent of that delta and the square is the identity. On the one-dimensional odd space the eigenvalue squares to $-1$. All eigenspaces are lines. The factor at 3 is therefore pure as well.

In particular each $J_d$ is a product of two one-variable holomorphic functions, since the rational sum and real kernel factor by coordinates. They are symmetric in the two variables. Indeed left multiplication by $j$ permutes the complete old image directions and preserves $\xi$: the exact R40 reality supplement checks the old $j$-ratios for $v,W$ are both $+1$ for 137 and both $-1$ for 219. On the variables its matrix interchanges the two coordinates up to sign, and the separate $i$-invariance already gives evenness. The sections have real Taylor coefficients: entrywise conjugation of the quaternionic matrix is conjugation by $g_j$, and the left $j$ permutes the same original weights while the right $j^{-1}$ fixes $F$. Consequently each $J_d[u,v]$ is a rational integer; it was a Gaussian integer already by the integral $u_k$'s.

## 3. Removing the scalar

For $\gamma=(x,y,z,w)$, $A=x+iy,\ B=z+iw,\ s=|A|^2,t=|B|^2$, the exact mixed derivative $(4,4)$ of $F(g_\gamma^t Z)$ is
$$
       -8\Re((A\bar B)^4)+4\sum_{h=0}^4\binom4h^2s^h(-t)^{4-h}.
$$
This follows from $u_0=1,u_4=2,u_8=-4$. To reproduce the fixed integer certificates from the formulas of R38, the following code uses one representative per old image direction (positive real residue modulo 4 and the specified coordinate parities). The sign is $\sigma(r\bar\gamma/d)$ computed in $\mathbf Z_2$; since $d$ is odd its denominator does not change the parity in the half-imaginary sum.
~~~python
from itertools import product
from math import isqrt, comb
def leg(x,q):
    return 0 if x%q==0 else (1 if pow(x,(q-1)//2,q)==1 else -1)
def fixed(d):
    r=(1,0,0,0) if d==137 else (1,1,1,0)
    total=count=0
    R=range(-isqrt(d),isqrt(d)+1)
    for x,y,z,w in product(R,repeat=4):
        if (x%4!=1 or any((a-b)%2 for a,b in zip((x,y,z,w),r))
                or x*x+y*y+z*z+w*w!=d):
            continue
        weight=1
        for q in ([137] if d==137 else [3,73]):
            if q==3:
                A,B,C,D=x+z-w,-y+z+w,y+z+w,x-z+w
            else:
                I=next(i for i in range(q) if i*i%q==q-1)
                A,B,C,D=x+y*I,z+w*I,-z+w*I,x-y*I
            n,h=(A,C) if A%q or C%q else (B,D)
            if h%q:
                u=n*pow(h,-1,q)%q
                weight*=leg(1+u*u,3) if q==3 else leg(u,q)
            else:
                weight*=1 if q==3 else 0
        a,b,c,e=r
        z0=-a*z+b*w+c*x-e*y
        w0=-a*w-b*z+c*y+e*x
        weight*=1 if (z0+w0)%4==0 else -1
        s,t=x*x+y*y,z*z+w*w
        re,im=x*z+y*w,y*z-x*w
        h4=re**4-6*re*re*im*im+im**4
        value=-8*h4+4*sum(comb(4,k)**2*s**k*(-t)**(4-k) for k in range(5))
        total+=weight*value
        count+=bool(weight)
    return count,total
assert fixed(137)==(136,32640**2)
assert fixed(219)==(288,-23040**2)
~~~
This gives the signs and constants in (1) from the complete original sections. A symmetric product of rank one satisfies $J_d[m,4]^2=J_d[4,4]J_d[m,m]$, and the same rank-one identity holds with two arbitrary arguments. Since $J_d[4,4]=e_db_d^2$, the rational number $J_d[m,4]/b_d$ has integral square $e_dJ_d[m,m]$ and hence is an integer. This proves (1) for all derivatives and all arguments. Moreover $J_d[0,0]=\sum_y v_d(y)W_d(y)=0$ by R38. Hence $P_d(0)=0$, and separate $i$-invariance and $P_d^{(4)}(0)=e_db_d\ne0$ give exact vanishing order four. The preceding integral vector result gives (2) directly. In particular the fixed low derivative $P_d^{(4)}(0)=e_d b_d$ proves both functions nonzero in characteristic zero; the moving coefficient at $m=p-1$ in (2) retains the horizontal nonvanishing problem.
