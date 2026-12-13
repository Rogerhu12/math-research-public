# Exact reciprocity for a resonant frequency and its double

**Proved.** On a rotational reference in the variables of the [second embedding jet](./R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md) write $p=f'$, $B=f''/f$, $G=1+p^2$, $D=fp$. Suppose $j\ge2$ and $2j$ are both planar-waist resonances. Let
$$
      y'=ju,\quad u'=jBy,\qquad z'=2jv,\quad v'=2jBz ,
$$
where $y,z$ have value one and zero derivative at the waist $x=0$, and both decay on the final constant positive tail. Use the two integrals
$$
 \begin{split}
 I_j&=\int_0^\infty (-jG y+D u)(B y z+u v)\,dx,\\
 I_{2j}&=\int_0^\infty (-jG z+D v/2)(B y^2-u^2)\,dx .
 \end{split}                                                            \tag{1}
$$
Then
$$
                   (4j^2-1)I_j=(j^2-1)I_{2j}.                           \tag{2}
$$
This includes profiles with any finite number of positive or negative intervals. It holds in particular for the block limits with continuous $f,p,y,u,z,v$. The cross integral includes the entire positive tail even though the second integral vanishes there.

## Divergence identity

Set $r=(4j^2-1)/(j^2-1)$, $c=-3/(2(j^2-1))$. A primitive for $r$ times the first integrand minus the second integrand is
$$
 \begin{split}
 H={}&G[-yuz+(1-r/2)y^2 v]\\
     &+c[p^2(yuz-y^2v/2)-jD(u^2z+yuv)+f^2u^2v/2].
 \end{split}                                                            \tag{3}
$$
Indeed differentiation of the first line, when $G$ is held fixed, gives precisely all terms with $G$ in that difference. After including $G'=2DB$ the remaining coefficients of $D(Byuz,By^2v,u^2v)$ are $r+2,r-5/2,r+1/2$. In differentiating the bracket in the second line use $D'=p^2+Bf^2$. All terms with $p^2$ and $Bf^2$ cancel and the three coefficients before multiplication by $c$ are $2-4j^2,-1-j^2,1-3j^2$, as required. At the waist $u=v=0$. At the constant positive tail with $B=q^2$, every term in $H$ is $O(e^{-(4j-2)qx})$. This proves (2) by integration.

## Physical Fourier coefficients and detuning

For use at a mixed resonance write $a,b$ for complex amplitudes, with real fields
$$
 U_1=\Re(a y e^{ij\theta}+b z e^{2ij\theta}),\qquad
 V_1=\Re(-ia u e^{ij\theta}-ib v e^{2ij\theta}).
$$
Here $U,V$ denote the physical fields called $u,v$ in the cited jet proof. With $W=(B U^2+V^2)/(1+GU)$ their equations are
$U_x=V_\theta-DW,\ V_x=-B U_\theta+G W_\theta$.
Use an auxiliary term $\Re(-i\lambda_l S_l e^{il\theta})$ in the second equation for $l=j,2j$ and normalize $\int y S_j=\int z S_{2j}=1$. For each mode let $P_l,Q_l$ be complex amplitudes of $U,V$ with the same respective conventions, and $W_l$ use the convention of $U$. In a changed profile $\widetilde B$ take the Wronskian against the original solution $Y_l$ equal to $y$ or $z$. It obeys
$$
 (Y_l Q_l-Y_l'P_l/l)'= l(\widetilde B-B)Y_lP_l+
       (-l\widetilde GY_l+\widetilde D Y_l'/l)W_l+\lambda_l Y_l S_l .
                                                                         \tag{4}
$$
In the quadratic part of $W$ from the given first-order fields the two components are $\bar a b(Byz+uv)$ and $a^2(By^2-u^2)/2$. The product at the difference frequency is conjugated in the smaller mode. Therefore the two quadratic forcing conditions at first-order profile change $h$ are
$$
       j a\int h y^2+I_j\bar a b,\qquad
       2j b\int h z^2+I_{2j} a^2.                                       \tag{5}
$$
This is the negative of the forcing coefficients at that order. Indeed both endpoint Wronskians vanish by the planar and regular conditions. The differentiation at the tail is justified for regular variations with fixed tail rate since the fields there are $O(f^{-2})$, $W=O(f^{-4})$ and $D,G=O(f^2)$. It suffices also to read (5) as identities of second-order jets.

For $j=2$ the second integral coincides with the fourth-frequency projection using $z$ normalized at the waist. Its ratio to the cross integral is precisely five. Nonvanishing of either projection proves both. Thus when $a,b$ are nonzero real amplitudes and (5) vanishes, the differential of (5) at **fixed** $h$ is given on real and imaginary increments respectively by
$$
          \begin{pmatrix}
            0&I_j a\\2I_{2j}a&-I_{2j}a^2/b
          \end{pmatrix},\qquad
          \begin{pmatrix}
            -2I_j b&I_j a\\2I_{2j}a&-I_{2j}a^2/b
          \end{pmatrix}.
$$
If $I_{2j}\ne0$ the real matrix has full rank and the imaginary matrix has kernel exactly the angular phase direction $(a,2b)$. This calculation precedes the separate optical row and the two pole conditions.
