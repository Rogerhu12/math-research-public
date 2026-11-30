# R1081：57扭曲原θ的真自反与二度Hecke第二物理窗

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**原包的精确自反、加强二阶界、第二物理窗及全部二十局部分量已证明；主目标未完成。** 完整三边Hecke关系的乘子为p群环单位，故第二窗保留原信息，但尚未增加非零输入。以下各有限向量属于同一原表示，未舍去传输中存活的十六个order-20分量。

Let $K=\mathbf Q(\delta)$, $\delta^2=-7$, $a=(1+\delta)/2$, and let $D=K+Kj$, $j^2=-1$, $jz=\bar z j$. We use the class-number-one maximal order $\mathcal O_D=\mathcal O_K+\mathcal O_Kj$. Keep the actual definite representation of $A=X_0(49)^{(-19)}$ and the original integral usual-Selmer packet of $E=X_0(49)^{(57)}$. We work on the split auxiliary ray $q=\lambda\bar\lambda$, $\lambda\equiv-1\bmod 57\delta$, $\lambda_+\equiv d,\lambda_-\equiv d^{-1}\bmod h=p^b$, $d\not\equiv\pm1\bmod p$, from the single-conductor-three-neighbour calculation. Let $G=\mathbf F_q^\times/(\mathbf F_q^\times)^h$, with $p>5$ outside the previously fixed exceptional set. All finite vectors below are vectors of this same automorphic representation.

### J1. Exact symmetry of the single-neighbour packet

At $3$ first take the quadratic toric projection of one of the actual three-conductor neighbours. On the $p$-quotient at $q$ this gives the *same* packet by the previous four-character root-number calculation. Its finite vector in the nonconstant constituent of the four-line permutation representation at three is a nonzero multiple of $x\mapsto\chi_3(Nx)$, for $[x]\in\mathbf F_9^\times/\mathbf F_3^\times$ and the quadratic residue character $\chi_3$. At nineteen the original vector, after removing the fixed ramified quadratic determinant twist, is $x\mapsto\chi_{19}(Nx)$ on $\mathbf F_{361}^\times/\mathbf F_{19}^\times$. In the actual twisted representation this vector is invariant under the units of the nonsplit torus. At seven use the positive $\delta$ line of the depth-zero representation of $D_7^\times$; its two residue characters have order four and are trivial on $\mathbf F_7^\times$. All good finite places outside the displayed vectors are spherical. The weight at infinity is two.

Write $F(u)$ for the resulting complete automorphic value at the $q$-neighbour $[u:1]$, and include $F(0),F(\infty)$ when evaluating the whole sphere. In split coordinates take $j=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. The rational element $\delta$ sends $u$ to $-u$. It fixes the vector at $7$ by the specified sign, the vector at $19$ by toric invariance, and the vector at $3$ since $\chi_3(N\delta)=\chi_3(7)=1$. At every other fixed place the action is spherical or trivial at infinity. Hence $F(-u)=F(u)$.

Next the rational $j$ sends $u$ to $-1/u$. At each of $3$ and $19$ it acts as $x\mapsto r\bar x$ for some $r$ with $Nr=-1$. In the finite model the sign is respectively $\chi_3(-1)=-1$, $\chi_{19}(-1)=-1$; the determinant twist at nineteen contributes one since $\mathrm{Nrd}(j)=1$. At seven both residue characters take value one on $j$, as $j^{12}=1$. Thus these two minus signs cancel, giving
$$
 F(u)=F(-u)=F(-1/u)=F(u^{-1}).
$$
These are identities of the actual marked automorphic values of the purified vector, which agrees with the required raw neighbour after taking the original $q$ packet.

It follows that $\Theta=\sum_{u\ne0}F(u)[u]\in\mathcal O[G]$ satisfies $\Theta^\#=\Theta$ under group-ring inversion. Its augmentation is zero by the original central zero. As $|G|$ is odd, a symmetric Laurent representative is a polynomial in $Y=g+g^{-1}$ for a generator $g$ of $G$, by pairing exponents and using the recurrence for $g^k+g^{-k}$. Its value at $Y=2$ is zero. Therefore
$$
 \Theta=(g+g^{-1}-2)\Xi,\qquad \Xi^\#=\Xi .                         \tag{J1}
$$
The first raw moment vanishes modulo $h$ without any Sha assumption. Under the original bad usual-Sha hypothesis $\Theta^2\in I_G^6$ by the complete elliptic-unit comparison. Since $g+g^{-1}-2=(g-1)^2/g$, its fourth coefficient gives
$$
  (\operatorname{aug}\Xi)^2\equiv0\bmod p^b,\qquad
  v_p(\operatorname{aug}\Xi)\ge\lceil b/2\rceil .                  \tag{J2}
$$
Here all degrees through five are read modulo $p^b$, as in the square comparison; the value of $\operatorname{aug}\Xi\bmod p^b$ is the original second binomial coefficient. Ambiguity from the annihilator of $g+g^{-1}-2$ has augmentation divisible by $h$.

### J2. A true second window with an invertible multiplier

At the split good prime $2$ there are exactly three neighbours of the spherical point. Representatives in $\mathcal O_D$ of norm two are $a,\bar a,v=1+j$. For example the first two give the two eigenlines of the reduction of $\mathcal O_K$ at $2$ and $1+j$ the other line (locally the two split factors are interchanged by $j$, with nonzero off-diagonal entries). These three distinct lines exhaust $\mathbf P^1(\mathbf F_2)$. The weight-two Hecke action is the unweighted sum. The curve $E_0$ has $a_2(E_0)=1$ by its reduction $[1,-1,0,-2,-1]$, and $\chi_{-19}(2)=-1$, whence $a_2(A)=-1$.

After undoing the rational norm-two representatives outside $2$, the $a,\bar a$ terms each have sign $\chi_3(Na)=-1$ on the true $3$-vector, are unchanged at $19$ by actual twisted toric invariance, and unchanged at $7$ by reduction of $a,\bar a$ to $\mathbf F_7^\times$. At $q$ they rescale the slope by $r_q$ or its inverse, $r_q=(a/\bar a)\bmod\lambda$. For the third term keep the actual vectors transformed by $v^{-1}$ at the fixed places and denote their value on the $q$ sphere by $F'(z)$. Its variable is transformed by the same $v^{-1}$; in our coordinates $M(u)=(u+1)/(1-u)$. The exact equality is
$$
 \Theta'=\sum_{u\ne0}F'(M(u))[u]
     =\bigl(-1+[r_q]+[r_q]^{-1}\bigr)\Theta .                     \tag{J3}
$$
The fixed-place transform at $7$ is a scalar $-1$ on both residue characters since $(1+j)^{12}=-64=-1\bmod7$. It is included in $F'$, as is the true ramified determinant character at $19$. No axis in (J3) has been discarded: $u=-1,1$ map to $0,\infty$, both with trivial image in $G$. The two missing physical slopes after the change of variable are $1,-1$, the images of $0,\infty$ in the original variable. The multiplier in (J3) has augmentation one, hence is a unit in the local $p$-group ring. The second physical window has precisely the original integral strength.

### J3. All twenty transferred Cartan channels occur locally

There is a concrete change of the original Cartan at three: $v\delta v^{-1}=-\delta j$. In the projective action on the four lines at $3$ the fixed-point-free involution furnished by $-\delta j$ is distinct from the original one furnished by $\delta$. Thus the opposite-pair partition has changed genuinely.

The full local Fourier calculation at both old inert primes keeps track of the cost of this change. Let $k=3$ or $19$, write $t=\bar x/x\in\mu_{k+1}$, and take $r\in\mathbf F_{k^2}$ with $Nr=-1$ for the action of $j$. Up to a fixed sign, including the choice of inverse and the determinant character already included in (J3), the change of the quadratic norm vector is multiplication by
$$
 H_k(t)=\chi_k(\mathrm{Tr}(rt)).
$$
Indeed $N(x\pm r\bar x)/Nx=1+Nr\pm\mathrm{Tr}(rt)$; scalar rescaling does not change its quadratic character. The trace is always nonzero, since a trace-zero element of norm $-1$ would have square one and hence be rational, impossible for odd $k$. The relation $H_k(-t)=-H_k(t)$ follows from $k=3\bmod4$.

Take a prime in a cyclotomic coefficient field above $k$ matching the Teichmüller labels. In its residue field the actual Fourier multiplier is represented by
$$
 H_k(t)=(rt-r^{-1}t^{-1})^{(k-1)/2}.
$$
At $3$ this gives the two distinct odd exponents modulo four with nonzero coefficients. At $19$ it gives the ten distinct exponents $\pm1,\pm3,\pm5,\pm7,\pm9\bmod20$. All ten binomial coefficients are nonzero modulo $19$. Character orthogonality has denominator $k+1$, a unit at $k$. Thus each listed characteristic-zero local Fourier coefficient is nonzero, and there are no even coefficients. Multiplication by the original character at $3$ shifts the exponents by two and preserves this support. At $19$ the original ramified determinant factor cancels the original norm weight on toric units. At all sufficiently large research primes every one of these finitely many nonzero local coefficients is a unit.

The complete transformed local type on the two old nonsplit tori therefore has $2\cdot10=20$ channels. Four use characters of order four at both places; their square is precisely $\chi_{-3}\chi_{-19}\circ N$ (with each Dirichlet factor applied to the norm). The other sixteen have order twenty at $19$. These last channels have nonzero local coefficients. In fact the global degree-one root-number check permits all of them: relative to the original $E_0$ of sign $+1$, each effective residue character at $3,19$ is odd on the nontrivial order-two class of $\delta$, including after the quadratic twist of $A$ at nineteen. The local change is $-\eta_k(\delta)=+1$ at each inert prime, by the trace-line Gauss sum. The $7$ unramified factor enters to even exponent and the complete split-$q$ even character does not change the sign. This does not assert nonvanishing of their individual global periods. In (J3) the original test weights are evaluated on $M^{-1}(z)$; replacing them by torus characters of $z$ changes the global functional. A nonzero contribution of one of the twenty local channels, or the existence of the transverse partition at three, alone does not establish a nonzero original second coefficient.


## Integral reading of the second coefficient

The group-ring relation \((1+X)^h-1\) has all coefficients of degrees \(1,\ldots,5\) divisible by \(h=p^b\) when \(p>5\). Thus the coefficient of \(X^4\) in \(\Theta^2\) is well defined modulo \(p^b\). From the actual symmetry,
\[
 \Theta=X^2(1+X)^{-1}\Xi,\qquad
 [X^4]\Theta^2=(\operatorname{aug}\Xi)^2 .
\]
The full integral square comparison therefore gives the bound \(\lceil b/2\rceil\) for the original second coefficient. The earlier general bound \(2b/5\) did not use this additional symmetry and is superseded here for this exact packet. The first coefficient vanishes by symmetry without a Sha hypothesis.

In the integral group ring the annihilator of \(g+g^{-1}-2\) is the line generated by the full norm, so the possible change in \(\operatorname{aug}\Xi\) is divisible by \(h\). This accounts for the ambiguity without choosing a nonintegral square root.

The source of the square comparison is [the fixed E57 single-neighbour construction](R1081-fixed-e57-single-three-neighbour-and-integral-square.md). The full \(2\)-Hecke calculation retains the images of \(u=\pm1\) and both missing original axes. The local nonzero Fourier coefficients in J3 only show that those channels cannot be omitted; they do not assert a nonzero global period or justify changing the weight \(\binom{\delta(M^{-1}(z))}{2}\) to a character of \(z\).
