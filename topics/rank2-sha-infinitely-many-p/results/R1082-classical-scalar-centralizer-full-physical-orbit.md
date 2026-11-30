# R1082：标量Frobenius与经典Heegner全物理轨的驯下降

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本节给原完整轨的条件检测公式；**没有证明这些受限Frobenius处的原值非零**。几何代理给出全分点域构造，根核Schur–Zassenhaus真lift、所有实际点的Kummer值及全q−1条线的整计数后发表。

Let $E=389\mathrm{a}1$, $K=\mathbf Q(\sqrt{-7})$. Retain the ordinary research prime $p\ge5$, the regular split conductor $q$, $v_p(q-1)=1$, and the original classical modular parametrization of commit 98a500d7. Set $M=H_q$ for the **full** ring class field of conductor $q$. Then $G=\operatorname{Gal}(M/K)=\mathbf F_q^\times$, $|G|=mp$ with $p\nmid m$. Let $H\subset G$ have order $m$ and $L=M^H$. Fix $s\in G$ of order $p$ whose image generates $\operatorname{Gal}(L/K)$. Denote by $x_g=g x$ the $q-1$ actual descending CM points with their oriented $389$ subgroups. Set $Y_g=\phi(x_g)$ and $P=\sum_{h\in H}Y_h$. The two actual horizontal CM isogenies of degree $q$ return respectively to the two Artin translates of the conductor-one point. Class number one and the exact vanishing of its image give $N_{L/K}P=O$.

### Choice of Frobenius on the Kummer extensions

Let $T=T_pE$. Choose an arithmetic Frobenius of degree one over $K$ with
$$
 F|_{T/p^4}=(1+p)I,\qquad F|_M=s.
\tag{1}
$$
These are compatible: for all sufficiently large $p$ the image over $K$ on $T/p^4$ is full, while the inertia of either prime over $q$ maps onto $G$ and $K(E[p^4])/K$ is unramified there. Equivalently, the latter field and $M$ intersect in $K$. Condition (1) includes $\det F=(1+p)^2\bmod p^4$; it does not ask for $\det F=1$. One could relax the matrix precision for the local computation.

There is an additional legitimate choice of the lift of (1). Adjoin to $M K(E[p^4])$ all $[p^2]$-division points of the finite set of $Y_g$. Denote the resulting finite extension by $D/K$. It is Galois over $K$. The relative group $B$ embeds in a product of $E[p^2]$ via the translations on chosen division points; in particular it is a $p$-group. Let $\widetilde H$ be a complement to $B$ in the preimage of $\{1\}\times H$. Such a complement exists by Schur--Zassenhaus. In the quotient outside $B$ the element $(F,s)$ centralizes $\{1\}\times H$. If $f_0$ is any lift, then $f_0\widetilde H f_0^{-1}$ and $\widetilde H$ are two complements to $B$ in this same preimage. They are conjugate by $B$ (in this instance $H$ is cyclic and $B$ is abelian). After adjusting $f_0$ by that element we obtain $f$ normalizing $\widetilde H$. It centralizes $\widetilde H$ pointwise, because it acts trivially on the quotient $H$ and $\widetilde H\to H$ is an isomorphism.

Chebotarev realizes this $f$ at degree-one places above rational primes $r$ split in $K$. For example extend $f$ to the normal closure over $\mathbf Q$, apply Chebotarev and choose the prime giving this representative. Exclude places of bad reduction of the fixed curves or dividing $p,q,389,7$. If the Kummer value of an additional fixed point over $K$ is to be prescribed, include its $p$-division field, which is unramified at $q$, before adjoining the divisions of the $Y_g$. For $P_-$ of the preceding criterion, large image, primitivity and Sah's $-I$ imply surjectivity onto $E[p]$ on the torsion-field kernel. In this enlarged quotient the factor $\{1\}\times H$ is still centralized, and the final adjustment takes place only in the kernel of this enlarged quotient.

### All the individual reductions

Fix such $r$ and reduce at a compatible place. Put $k=\mathbf F_{r^p}$. All $Y_g$ reduce to points of $E(k)$ since $s^p=1$ on the full field $M$. The matrix $F$ on the actual lattice satisfies
$$
 F=1+pI\bmod p^4,\quad F^p-1=p^2 U,\quad
 N_r=1+F+\cdots+F^{p-1}=pV,\qquad \bar U=\bar V=1 .
\tag{2}
$$
In particular $E(k)_p=E[p^2]$ and $E(\mathbf F_r)_p=E[p]$. For $Y\in E(k)$ its unramified $p^2$-Kummer value on arithmetic Frobenius $F^p$ is exactly $U Y_p\in E[p^2]$. To see this, divide its prime-to-$p$ component rationally in $k$ and use a lift $Y_p/p^2$ in $T\otimes\mathbf Q_p/\mathbf Z_p$ for its remaining component. Since $F^p$ is the identity on $E[p^2]$, this value is independent of the lift, with no residual quotient by $F^p-1$.

For $\tilde h\in\widetilde H$ over $h$, take any $[p^2]$-division $W_g$ of $Y_g$. Then $\tilde h W_g$ is a division of $Y_{hg}$. The equality $f^p\tilde h=\tilde h f^p$ on the actual finite extension and the trivial action of $\tilde h$ on $E[p^2]$ imply
$$
 (f^p-1)\tilde h W_g=(f^p-1)W_g .
$$
After reduction, (2) identifies the two sides with $U(Y_{hg})_p$ and $U(Y_g)_p$. Thus $(Y_{hg})_p=(Y_g)_p$ for every $h,g$. This argument uses divisions of each physical point. Prescribing only a commuting element on $M$ would not yield the equality.

As $N_{L/K}P=O$, (2) yields $P_p\in E[p]$ in the residue field. The equality $P_p=m(Y_1)_p$ then implies $(Y_1)_p=m^{-1}P_p\in E[p]$. For the other $p$ cosets the corresponding point is transported by $F^j$, which fixes this $E[p]$ point. Consequently
$$
 (Y_g)_p=m^{-1}P_p\quad\text{for all }g\in G .
\tag{3}
$$

### A complete sum on the actual $q$-lines

There are exactly $m$ Frobenius orbits of length $p$ on the descending $q$-lines, one for each $h\in H$. For each orbit take any starting line $g$ and choose one $Z_g$ with $p Z_g=(Y_g)_p$. By (3) one can choose $Z_g$ in $E[p^2](k)$, and *every* such division belongs to the same group. Use the actual $p$ conjugates $F^jZ_g$ on the $p$ successive lines. Their sum is
$$
 N_r Z_g=V(Y_g)_p=(Y_g)_p .
$$
It is independent of the choice of division and of starting line: $N_r$ kills $E[p]$ and (3) is constant along the orbit. Therefore the sum over all $q-1$ lines with these compatible divisions is **exactly $P_p$**. The sum of the undivided points over these same lines is zero. No division of that zero, and no averaging of a $p$-torsion value by $p$, gives the displayed equality.

If the original first derivative is zero, $P=(s-1)Z$ with $N Z=0$ in the actual $p$-adic Mordell--Weil lattice. Its reduction $Z_p$ belongs to $E[p]$ by (2), whence $P_p=0$. Thus nonzero reduction of even the single specified physical image in (3), at one of the Frobenius places constructed above, implies nonzero first derivative and hence finiteness for that $p$ under the classical theorem. The unconstrained indivisibility of $Y_1$ over $M$ does not supply this value: the centralization in the division field is essential to (3).

## Relation to the registered classical criterion

The points, exact split trace and implication from the original first derivative are those in [the classical minus-seven criterion](R1082-classical-minus-seven-split-heegner-single-test.md). The complete \([p^2]\)-division construction here is separate from the [complete Miller product](R1082-classical-minus-seven-complete-miller-p2-product.md); neither construction asserts a new nonvanishing theorem.

In particular the use of a single \(Y_1\) is after imposing centralization on its entire physical Kummer packet. Unrestricted indivisibility of this point does not imply nonvanishing in that constrained Frobenius family.
