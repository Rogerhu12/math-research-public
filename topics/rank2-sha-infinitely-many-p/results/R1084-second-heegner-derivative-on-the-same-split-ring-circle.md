# The second derivative on the same split ring-class circle and its complete finite–singular formula

**已证明（原 bad-prime 假设下）。** 同一分裂素数上，真实一次导数的全域 $p^b$ 整除使二次算子在原双块域上定义一个新的全域类。一次除后类在指定 Frobenius 的完整有限数组，精确给出这第二个类的完整奇异数组。两个伴随素位的取向均保留。

Use the hypotheses, the high class $\mathcal A$ and the unique divided class $\xi$ of [the rank-two split Frobenius integral-division theorem](R1084-integral-division-of-the-entire-rank-two-split-frobenius-class.md). The old full integrated array is $P$ on $P_R$; $P'$ is the array on $P_{Rr}$ with the same negative total old projection. Both arrays can be lifted by the original integral labels and $1/2$ in the completed point lattice. The genuine old field is $L=K[R]$, $C=K[r]$, and $r$ splits in $L$. Put $q_0=p^b$ and $h=r-1$, with $q_0^2\mid h$. At a chosen prime $\mathfrak r$ use the same arithmetic Frobenius lift $\Phi$ fixing the totally ramified ring circle $C$. The geometric reduction Frobenius $F$ acts on $E[q_0^2]$ as $1+q_0J$, with $J\in\mathfrak{sl}_2(\mathbf Z/q_0)$ invertible. For a class unramified on the coefficients its finite coordinate here means its value on this **specified** Frobenius lift, also for a ramified class. Its singular coordinate means its value on the fixed tame generator $\tau$ of the ring circle, with the original common normalization at the two split places.

Over $LC$ the restriction of $\mathcal A$ is the Kummer class of the full array $D_1P'$, $D_1=\sum_{i=0}^{h-1}i\tau^i$. Global reduction of $\mathcal A$ modulo $q_0$ is the zero class. Therefore there is a genuine coefficientwise point array
$$
 T=D_1P'/q_0\in M_{LC}
$$
with the group-ring labels retained. Here and below such a display is in the $p$-completed point lattice tensor the regular coefficients. The lattice has no $p$-torsion and this division is unique. Its Kummer class at $q_0$ over $LC$ equals the restriction of $\xi$, by functoriality of Kummer and the uniqueness of coefficient division also over $LC$ (the $p$-torsion invariants vanish there). The operation uses the actual points and the same $r$.

Define $D_2=\sum_{i=0}^{h-1}\binom{i}{2}\tau^i$. The exact integral circle identity is
$$
 (\tau-1)D_2=\binom h2-\tau D_1.
$$
Both terms on the right applied to $P'$ are $q_0$-divisible. The original old covariance still holds modulo $q_0$, because $D_2$ commutes with the old labels and with the old norm relations on the whole array. Thus $D_2P'$ is invariant modulo $q_0$ under the new circle and covariant under the old labels. Its Kummer class descends uniquely from the actual solvable extension to a class
$$
 \eta\in H^1(K,E[q_0]\otimes(\mathbf Z/q_0)[G])
       =H^1(U,E[q_0]).
$$
Complex conjugation changes $D_2$ to $D_2+D_1$ modulo $q_0$, since $\binom{-i}{2}=\binom i2+i$. The $D_1$ term vanishes on this array at that modulus, and $P'$ was projected to the old negative sign. Hence $\eta$ has negative total sign. The original transverse Frobenius-zero at old marks is still valid, by the unchanged full sum of $[i]_S$ over the old circle. At other good places away from $r$ it is unramified, with the usual finite descent at the study and fixed bad places.

Write $a=\binom h2/q_0\in q_0\mathbf Z_p$ and tildes for reduction at the chosen place. All vertical children reduce to $F^{-1}\widetilde P$. The actual Tate cocycle value on $\tau$ equals the negative reduction of $(\tau D_2P'-D_2P')/q_0$, since inertia fixes the reduction of any geometric $q_0$-division. Consequently
$$
 \partial_{\mathfrak r}\eta
   =\widetilde T-a F^{-1}\widetilde P=:T^\circ\in E[q_0]\otimes(\mathbf Z/q_0)[G].
$$
The identity $q_0\widetilde T=\binom h2 F^{-1}\widetilde P$ verifies its torsion order directly. At this place $F^{-1}\widetilde P$ is defined over the unchanged residue field, by complete old splitting. The Frobenius-lift value of $\xi$ is computed over $LC$ using the point $T$. The term $aF^{-1}\widetilde P$ is rationally $q_0$-divisible in the residue group, with zero finite Kummer. A geometric $q_0$-division of $T^\circ$ belongs to $E[q_0^2]$; on this actual division $F-1=q_0J$. Thus if $U_r=\xi(\Phi)$ is the entire finite coordinate polynomial, then
$$
 U_r=J T^\circ,\qquad \partial_{\mathfrak r}\eta=J^{-1}U_r .
$$
This uses the chosen $\Phi$ fixing $C$. Changing it by an arbitrary inertia lift would change the finite coordinate of $\xi$ and is not part of this formula.

Over $C$ the reduction of $D_2P'$ is $\binom h3F^{-1}\widetilde P$. It is $q_0$-divisible in the residue group since $p>3$ and $q_0^2\mid h$. The finite Kummer of the point over $C$ is therefore zero. Thus $\eta$ is purely transverse with finite coordinate zero for this $\Phi$. With $P_\lambda$ the original old finite coordinate polynomial, the three complete local rows, in their actual order, are
$$
  (P_\lambda,0),\qquad (U_r,J P_\lambda),\qquad(0,J^{-1}U_r)
$$
for the old source, the divided first derivative, and the second derivative, respectively. At the other prime transport by $c$, invert the group labels, multiply the finite coordinate of a negative class by $-1$, and multiply the singular coordinate by the further sign $-1$ from inversion of tame inertia. These rules give the two actual conjugate rows for each class.

The earlier formula $\operatorname{aug}(U_r)=C_0\omega(A,B)Jz$ has $C_0$ a unit, $A,B$ the two independent positive evaluations, and $z$ the negative point evaluation. Hence $\operatorname{aug}(\partial\eta)=C_0\omega(A,B)z$ is primitive. One coordinate of the entire singular polynomial is a group-ring unit. In particular the full regular orbit of $\eta$ is detected already by its singular evaluation on this one split fiber. The ordinary condition at $r$ is not satisfied by its core; this second class supplies the claimed ramified direction with its coefficientwise values, without a third derivative or a further division.
