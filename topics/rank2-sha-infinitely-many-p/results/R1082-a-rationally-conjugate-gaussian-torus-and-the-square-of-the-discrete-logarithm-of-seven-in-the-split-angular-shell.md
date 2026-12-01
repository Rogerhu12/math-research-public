# A rationally conjugate Gaussian torus and the square of the discrete logarithm of 7 in the split angular shell

**已证明。** 在原 $-7$ 的分裂环素数方案，取 $J=(3i+j)/4$ 作同一四元代数中的新高斯轴。对原固定层 $G_q$ 的全部邻点逐个换坐标后，其原权函数在新环面的四次特征部分有一阶群环系数 $-2d_q(7)^2$（采用文中定向）。这在原全部研究素和二进相位约束下可取为单位。所得特征来自真正的有理高斯四次扭曲。下式同时保留两个新轴和其余所有角；单个角的单位系数尚不能决定原上层 CM 投影。

Use the [split-ray fixed-level form](R1082-the-two-conjugate-split-rays-give-one-fixed-level-angular-form-through-the-entire-first-order.md). Write $K=\mathbf Q(\sqrt{-7}), I=\mathbf Q(i), F=\mathbf Q(s),s^2=7,\ D=(-1,-7)$, with $i^2=-1,\ j^2=-7,\ ji=-ij$. Let $q$ be an original split ring prime: it splits in $K$, is inert in $I$, has $\chi_{137}(q)=-1$, and $m=p^M\parallel q-1$. Here $p>137,\ p\equiv7\bmod8,\ p$ splits in $K$ and $\chi_{137}(p)=-1$. Write $k=\mathbf F_q,\ E=\mathbf F_{q^2},\ d:k^\times\to\mathbf Z/m$ for the chosen discrete logarithm and $D_x=d(N_{E/k} x)$ for $x\ne0$. Use $C_m=\langle Z\rangle$ and coefficients $A=\mathbf Z_p[i]/m$. Fix one of the order-four characters $\chi:E^\times/k^\times\to\mu_4$. The digit $d(7)$ below means reduction of the rational number $7$ on a **single split ray**, not evaluation of an anticyclotomic Hecke character on the rational ideal $(7)$.

## All neighbors in the same marked space

The rational element $J=(3i+j)/4$ squares to $-1$. If $g=7+ij$, then $gi=Jg$, $N(g)=56$; the conjugacy uses only $2,7$. The torus $F(J)$ is a different embedding of the original abstract biquadratic CM field $FI=FK$. Choose $\epsilon^2=-1$ in $E$ and use $i=\operatorname{diag}(\epsilon,-\epsilon)$, $j=\left(\begin{smallmatrix}0&-7\\1&0\end{smallmatrix}\right)$. The residue $s\in E$ satisfies $s^q=-s$, since $q$ splits in $K$ and is inert in $I$. In the rational Hermitian model $v=y+Xj/s$, the original isotropic line $(X,y_+,y_-)=(t,1,-Nt)$ is represented by
$
        \begin{pmatrix}1&-st\\ \bar t/s&-Nt\end{pmatrix}.
$
Its column in the affine chart $(z,1)^{\rm t}$ has $z=s/\bar t$, and therefore $d(Nt)=d(-7)-D_z=d(7)-D_z$. The two original omitted lines have $z=0,\infty$; their weight is zero. This uses exactly the line and weight in the original formula $G_q=(1/8)\sum_{t\ne0}d(Nt)\Theta(M_t)$. No finite test at $2,7,137$ is replaced or discarded.

The eigenline coordinates of $J$ are $A_0=7\epsilon,\ B_0=-\epsilon$. Use $w$ with
$
 z=\frac{A_0w+B_0}{w+1}=A_0\frac{w-a}{w-b}, \qquad
                 a=1/7,\quad b=-1 .
$
The old excluded lines have $w=a,b$. The new axes $w=0,\infty$ are actual old neighbors of respective weights $d(7),-d(7)$. In particular one must include these two terms if recovering $G_q$ by this parametrization. On the remaining $E^\times$, let $L(w)=d(7)-D_z$ for $w\ne a,b$, and $L(a)=L(b)=0$. Let $B_q(w)$ denote the **same** original $\Theta(M_t)$, evaluated on the line corresponding to $w$, with all its tame and archimedean marks. The identity of full forms is
$
  8G_q=d(7)\big(B_q(0)-B_q(\infty)\big)
                        +\sum_{w\in E^\times}L(w)B_q(w).
$
The torus units act by multiplication in the $w$ coordinate; a choice of ratio rather than its inverse fixes the character convention. A nontrivial Hall character on this angular orbit acts trivially on neither the character component nor its coefficient test, and gives zero projection on the two separate fixed axes.

## An exact Hall coefficient before any cyclotomic specialization

Set
$
    {\cal J}_\chi(Z)=
        \sum_{x\in E^\times,\ x\ne1}\chi(x)Z^{D_x}D_{x-1}\ \in A[C_m].
$
The complete, unnormalized contribution of the weight function to the chosen Hall component is
$
 \boxed{\ \sum_{w\in E^\times}\chi(w)Z^{D_w}L(w)
  =-\big(Z^{-2d(7)}-1\big)\big({\cal J}_\chi(Z)+6d(2)-d(7)\big).\ } \tag{1}
$
Indeed $\sum_{w\in E^\times}\chi(w)Z^{D_w}=0$. On each fiber of $D_w$ the character sum is zero because $\chi$ is already nontrivial on the norm-one subgroup (on that cyclic group its restriction has order two). Put $u=D_a,\ v=D_b,\ s_1=D_{a-b},\ C=D_{A_0}-d(7)$. Both $\chi(a),\chi(b)$ equal one. Summing $-L=C+D_{w-a}-D_{w-b}$ over $w\ne0,a,b$, weighted by $\chi(w)Z^{D_w}$, first gives $-C(Z^u+Z^v)$. Scaling $w=ax$ in the next term gives $Z^u({\cal J}_\chi-u)-Z^v s_1$. Scaling $w=bx$ in the last term gives $Z^v({\cal J}_\chi-v)-Z^u s_1$, which is subtracted. Here each subtraction at a missing point uses its true value; there is no logarithm of zero. Substitution of
$
 u=-2d(7),\quad v=0,\quad s_1=6d(2)-2d(7),\quad C=d(7)
$
gives (1).

Its second factor has explicit augmentation. The kernel of $\chi$ in $E^\times$ has size $n=(q^2-1)/4$; modulo $q$ this is $-1/4$. On its unit coset, $\prod_{x\ne1}(1-x)=n$ by the derivative of $T^n-1$. On the three other cosets, the products are $1-e,2,1+e$, where $e\in E$ is a primitive fourth root. Their norms are $2,4,2$. The coefficients of the first and third are opposite fourth roots, independently of the orientation of $\chi$, and the middle coefficient is $-1$. The equality $D_{x-1}=D_{1-x}$ holds at all included $x$. Consequently
$
 {\cal J}_\chi(1)=2d(n)-d(4)=-6d(2).
$
It follows directly in $A[C_m]/(Z-1)^2$ that the constant in (1) is zero and its first coefficient is $-2d(7)^2$. For every character of exact order $p$ in the $Z$-variable, if $d(7)$ is a unit the first factor has valuation $1/(p-1)$, and the second is a unit. This assertion is well-defined modulo $p^M$. For a primitive character of order $p^h$, $1\le h\le M$, the same valuation is $1/\varphi(p^h)$. No quotient by $q^2-1$ or by its $p$-part has entered (1).

## Genuine characters and simultaneous prime choice

We may impose $q\equiv-1\bmod16$. This fixes the action on $I$ correctly and is compatible with the original tame quadratic and $p$-cyclotomic prescriptions. We may also impose that $d(7)$ is a unit while keeping the original split-ray Kummer data. Indeed the unique $7$-place of $K$ gives $v(7)=2$, prime to $p$, whereas the study and dyadic generators have valuation zero there. In the Kummer problem over $K$ these disjoint valuations give an independent $\mu_{p^M}$-translation on the $p^M$-root of $7$, including after the cyclotomic adjunction: on a residual linear combination, a nontrivial $p$-root of a $K$-element cannot enter the abelian cyclotomic field by the nontrivial scalar action on $\mu_p$; one then inducts on the depth. The original fixed tame fields contribute only prime-to-$p$ ramification at $7$. Equivalently over the chosen cyclotomic and tame base the $7$-valuation still detects the extra full cyclic factor. Enlarge the original admissible-prime construction by this tame Kummer extension. On $\mu_{p^M}$ and $K$ the desired $q$-Frobenius is the identity; its Kummer coordinate at $7$ can therefore be prescribed to be a generator. This is equivalent to the asserted unit digit. It does not require a nonzero dyadic digit. The higher congruence $q\not\equiv1\bmod p^{M+1}$ can be retained, since over the $p^M$-cyclotomic base the extra cyclotomic layer is unramified at $7$.

At this prime the local $I$-character used in (1) is global. Choose the faithful Kummer character $\xi_q$ of $I(\sqrt[4]{-q})/I$ in the orientation giving $\chi$. At $q$ this is tame totally ramified of order four (the radicand has valuation one). The restriction to residue units factors through $E^\times/k^\times$ since $4\mid q+1$; these are exactly its two faithful orientations. At $2$, $-q\equiv1\bmod16$ is a fourth power in $\mathbf Q_2^\times$, by the isomorphism of $1+4\mathbf Z_2$ under the $2$-adic logarithm with $4\mathbf Z_2$. All other odd primes are unramified. The rational restriction is trivial: conjugation inverts the cyclic Kummer group, complex conjugation squares to one, and transfer of an element in the cyclic group is its product with its conjugate, whereas transfer of an element outside it is its square. Thus both are trivial. The resulting character is genuinely anticyclotomic. In particular the weight-two Gaussian form $\theta_I(\psi_I\xi_q)$ is the modular form of a rational quartic twist of $y^2=x^3-x$. For the two orientations these curves are $y^2=x^3+qx$ and $y^2=x^3+q^3x$, according to the CM convention. This follows by the change $(x,y)\mapsto(u^2x,u^3y)$ with $u^4=-q$, or $u^4=(-q)^3$.

For the other factor the split local extension of $K$ at $q$ permits the genuine anticyclotomic ring class character with unit value $\eta(t_+/t_-)$, where $\eta(t)=Z^{d(t)}$ or a specialization. The class number of $K$ is one and its units are rational. In the two factors of $F(J)$ at the place over $q$, the norms to $I,K$ are respectively $(h_1,h_2)\mapsto h_1\bar h_2$ and $(h_1,h_2)\mapsto(Nh_1,Nh_2)$, up to exchanging the orientations on all the tests. Hence the product of pullbacks has precisely the required **unit** character $\chi(h_1/h_2)\eta(N(h_1/h_2))$. At the equal compact real angles $1,1$ this identifies the algebraic weight-two candidate with the quartic twist above; it does not by itself equate its Heegner logarithms with $G_q$. The two fixed axes and every remaining Hall component of the displayed identity of full forms, together with the actual normalization of its global projection, remain in the original problem.