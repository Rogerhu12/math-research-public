# Free-orbit valuation patterns at an inert supersingular prime

Use the hypotheses and conclusion of the [positive-sign supersingular exclusion](R2119-no-positive-sign-supersingular-product-supports-a-swapped-free-ratio.md). Use the notation $P,Q,H$ below only for local valuations. Fix a geometric place giving a nonzero valuation on some swapped free ratio. Let $T$ act on the three nonzero elements of $V=E[2]$ by fixing $N$ and exchanging $B,C$, so $B+C=N$. The action on $V^3$ is $G_0=ST$, where $S$ is the last-two swap. For distinct nonzero $x,y$ denote by $R_{x,y}$ the marked evaluation at $(x,x,y)$ divided by that at $(x,y,x)$, and set
$$
          P=v(R_{N,B}),\qquad Q=v(R_{B,N}),\qquad H=v(R_{B,C}).
$$
These determine all six entries by $v(R_{Tx,Ty})=-v(R_{x,y})$.

**Theorem (proved).** For a product of an elliptic curve and an indecomposable surface exactly one of $P,Q$ is nonzero, and $H=0$. For a triple with all projections fixed by Frobenius, $P=H=0$. For a triple with two projections exchanged by Frobenius, $Q=0$, $P\ne0$, and $H\ne0$ if and only if $q\equiv1\pmod4$. In particular when $q\equiv3\pmod4$ the valuation matrix is supported on a single row or a single column.

## 1. The invariant planes

The fixed space of $G_0$ consists of the vectors $(sN,v,Tv)$ with $s\in\mathbf F_2$, $v\in V$, and is totally isotropic. On every invariant symplectic plane the involution is therefore a transvection. A basis of that plane has the form
$$
    z=(B,u,T(u+w)),\qquad d=G_0z+z=(N,w,Tw).
$$
Indeed a moved vector $z$ must have $\langle z,G_0z\rangle=1$, so its first entry is $B$ or $C$ by cancellation of the last two contributions. Addition of $d$ interchanges these cases.

Use the base refinement $Q_0(x)=\sum_i [x_i\ne0]$ and $Q_m=Q_0+\langle m,\cdot\rangle$. The mark $(B,B,C)$ cannot restrict oddly to any such plane, because $Q_0(d)=1$ and its pairing with $d$ is $\langle B,N\rangle+\langle B,w\rangle+\langle TB,Tw\rangle=1$. The same holds for $(B,C,B)$ by interchanging the two latter entries and replacing $w$ by $Tw$ in the pairing.

For $m=(N,N,B)$ oddness requires $\langle m,d\rangle=\langle B,w\rangle=0$, so $w=0$ or $B$. If $w=B$, then
$$
 Q_0(z)=1+[u\ne0]+[u+B\ne0]=\langle B,u\rangle=\langle m,z\rangle ,
$$
a contradiction. Thus a free mark with repeated label $N$ requires $w=0$, using also invariance under $G_0$ and the same calculation for the exchanged last entries. Conversely when $w=0$, oddness forces the first label to be $N$ by evaluation on $d$. This proves the asserted support on a single row or a single column for $1+2$.

In the all-fixed triple no plane may have $w=0$, since then $d=(N,0,0)$ would pair nontrivially with the moved basis vector of another invariant plane. Any vanishing even mark must be odd on two planes. This proves $P=H=0$.

## 2. A triple with two factors exchanged

The characteristic vector $(N,0,0)$ of $G_0$ lies in the fixed plane, so $w=0$ in its basis above. The unique mark $\xi$ odd on all three planes lies in $\operatorname{Fix}(G_0)$. The base $Q_0$ is odd on the fixed plane since $Q_0(z)=Q_0(d)=1$. Its orthogonality condition on $\xi$ gives $\xi=(0,v,Tv)$ since $\langle v,u\rangle+\langle Tv,Tu\rangle=0$.

As in the [supersingular bound, §3](R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md), all six zeros odd on the fixed plane have equal valuation. They can contribute only to the $P$ pair. Evaluation on $z$ shows that exactly one of $(N,N,B),(N,B,N)$ is odd on this plane if and only if $u+Tu\ne0$. In fact the difference of the two values on $z$ is $\langle C,u+Tu\rangle$. The extra three zeros are
$$
      (N,v,Tv),\quad (B,u+v,T(u+v)),\quad(C,u+v,T(u+v)).
$$
The first is never a free mark. The last two contribute exactly one of $(B,B,C),(B,C,B)$ if and only if $u+v$ is not $T$-fixed. Thus $Q=0$ and
$$
          P\ne0\iff u+Tu\ne0,\qquad
          H\ne0\iff u+Tu\ne v+Tv .                               \tag{1}
$$

## 3. The binary degrees modulo four

Use the original basis, with $M=\left(\begin{smallmatrix}a&nb\\nb&nc\end{smallmatrix}\right)$ and $n=2p$. Write $f=(f_1,f_2,h)$ for the row to the first factor and $F=(f_1,f_2)$, $m=\deg h$. Write $C_i$ for the three matrices obtained as the row adjoint times the row, so that their sum is $\operatorname{diag}(M,n)$. Put $\gamma=F^*h$ and $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. Frobenius conjugates the first two coordinates by $\Pi$ and the last coordinate by $-\Pi$. Consequently $F^*F$ has entries commuting with $\Pi$, whereas the entries of $\gamma$ anticommute.

Let $B_2$ and $c_2$ denote the upper left block and joining column of $C_2$. Since Frobenius exchanges the two mates, their binary blocks have identical diagonal entries and the difference of their off-diagonal entries anticommutes with $\Pi$. Hence
$$
             2B_2=M-F^*F+J\theta
$$
for an integral quaternion $\theta$ anticommuting with $\Pi$. Its norm is $m$. Indeed the two summands in the mixed entry are orthogonal for the quaternionic norm pairing, and the norm of the mixed entry of $B_2$ is the product of its diagonal entries. The determinant of the Hermitian matrix $M-F^*F$, computed as diagonal product minus mixed norm, equals $n-F\operatorname{adj}(M)F^*=m$ by the projection equation. This proves the claim.

Orthogonality gives
$$
         c_2=-B_2\operatorname{adj}(M)\gamma/m
             =-\big(\gamma-J\operatorname{adj}(M)U\big)/2,
       \qquad U=-\theta\gamma/m .                                \tag{2}
$$
Here $F\operatorname{adj}(M)F^*=n-m$ was used again. Both entries of $U$ commute with $\Pi$. We need their integrality only at two. In fact $v'=\operatorname{adj}(M)U$ is integral by (2) and $Jv'\equiv\gamma\bmod2$. Since $m$ is even and $f_2|_{E[2]}=h|_{E[2]}$, one has $\gamma_2\equiv0\bmod2$. Thus $v'_1$ is even and $nU=Mv'$ is even, proving integrality at two.

The degree-one quasi-isogeny $X=h\theta^*/m$ from $E$ to the fixed target satisfies
$$
               X^*h=\theta,\qquad X^*f_i=U_i,
$$
since $h^* f_i=-\gamma_i$ by anticommutation. In particular $F^*F=(\bar U_i U_j)_{i,j}$ and $\gamma_i=\bar U_i\theta$. The centralizer order of $\Pi$ at two is $\mathbf Z_2[\Pi]$ by the nontrivial action $T$, as in the supersingular bound.

The map $f_1$ is invertible on two-torsion. Indeed the first original multiplicity vector in the adjusted dot basis has the form $(1,z',z')$, since it is swap-fixed of norm one. Its copy of $N$ pairs to one with $(B,u,Tu)$, since $u+Tu$ is a multiple of $N$. Thus its image under projection is nonzero. A map between the two transvection planes with nonzero image on the fixed line is invertible, by equivariance. It follows also that $X$ is invertible at two since $X^*f_1$ is integral there of odd degree. Write $D=1+T$, a nonzero square-zero operator. On $E[2]$ we have
$$
               U_1=1+sD,\qquad U_2=\theta=\delta D,
                              \qquad s,\delta\in\mathbf F_2 .
$$
Indeed $U_2$ is singular with the same restriction as $\theta$. Evaluation against the basis $z,d$ of the fixed plane on the original second multiplicity vector $(0,1,1)$ shows $\delta=1$ exactly when $u+Tu\ne0$.

To determine $s$, use the graph condition at two on the second projector matrix. Its upper two entries in the sum of columns two and three are even. Using (2) and putting $Y=(U_2+\theta)/2$, integral at two, this says modulo two
$$
   b(1+U_1)+\frac{1-a}{2}U_2=(1+\bar U_1)Y,
                 \qquad 1+U_1+bU_2=\bar U_2Y.                    \tag{3}
$$
Indeed before dividing by two the two upper entries of twice this sum are
$$
  nb(1+U_1)+(1-a)U_2-(1+\bar U_1)(U_2+\theta),\quad
  nc(1+U_1)-nbU_2-\bar U_2(U_2+\theta).
$$
Conjugation is trivial on the centralizer ring modulo two. If $\delta=0$ the second congruence forces $s=0$. Otherwise it gives $DY=(s+b)D$, and the first yields $bs+(1-a)/2=s(s+b)$ modulo two. In both cases
$$
                 s=\delta\big((c+1)/2+b+1\big)\pmod2
$$
by $ac-2pb^2=1$.

## 4. Reading the diagonal axis

Recall that the adjusted diagonal axis lifts to the original binary column $(1,z_0,0)$ with $z_0\equiv(c+1)/2+b\pmod2$ and total degree $3\bmod4$. By (3) the centralizer element $U_1+z_0 U_2$ reduces to $1+\delta D$. Its degree is the degree of the fixed projection of this column and is $1\bmod4$ for $\delta=0$, $q\bmod4$ for $\delta=1$, by the norm $x^2+qy^2$ on $\mathbf Z_2[\Pi]$. Thus the equal degrees of the exchanged projections on this axis are even exactly if $\delta=1$ and $q\equiv3\bmod4$.

If these two degrees are odd then $Q_\xi$ restricts to the odd form on the diagonal, so $v+Tv=0$. If they are even, neither projection kills the diagonal point $(N,N,N)$. Otherwise both kill it by Frobenius, forcing that fixed vector into the fixed plane, whose only nonzero invariant is $(N,0,0)$. Thus both maps have rank one and their kernels are distinct conjugate lines. The pullbacks of the two odd forms are then distinct nonzero linear forms on the diagonal, with nonzero sum. The fixed projection is invertible, so $Q_\xi$ restricts to a form different from the base odd one. This gives $v+Tv\ne0$. Substitution in (1) proves the theorem, using the assumed nonzero valuation to exclude the case $\delta=0$.
