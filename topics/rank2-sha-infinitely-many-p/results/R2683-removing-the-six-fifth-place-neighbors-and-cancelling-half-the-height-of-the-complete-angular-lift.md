# R2683 — Removing the six fifth-place neighbors and cancelling half the height of the complete angular lift

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-removing-the-six-fifth-place-neighbors-and-cancelling-half-the-height-of-the-complete-angular-lift.md)。以下保留全部证明正文。

# Removing the six fifth-place neighbors and cancelling half the height of the complete angular lift

Let $K=\mathbf Q(\delta)$, $\delta=\sqrt{-3}$, $\mathcal O=\mathbf Z[\mu_3]$, and take a good split rational prime $q=\pi\bar\pi$. There are two applications. One is the coefficient-nine cubic table with old character $\Omega$ of $K(\sqrt[3]{5})/K$, as in [its fixed toric square](../notes/2026-12-12-one-bounded-coefficient-nine-table-is-a-rationally-calibrated-square-root-of-the-actual-mixed-robert-spectrum.md), used here at an auxiliary prime $q$. The other is the original integer product $Z_q$ of [the split direction table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). We take the full angular label in $\mathbf F_q^\times/\mu_6$, which retains every primary component of order prime to six. The construction below gives an element $W_q\in K^1$ whose reduction is the square of the full product in that quotient.

Write $B_q=\sum_z |w_q(z)|$ for the sum of the absolute integer weights of the table after the fifth-place reduction below, or of the original table in the second application. The sum includes the two removed lines with their bounded weights; they can equally be omitted in this definition. For the absolute logarithmic height one has
$$
                        h(W_q)\le \tfrac12 B_q\log q+O(q).          \tag{1}
$$
The elementary bound before cancellation is $B_q\log q+O(q)$. At each split exterior prime $\ell$, each separate depth-$k$ contribution to the valuation at $\mathfrak l\mid\ell$ is $O(\sqrt q)$, with a common constant for all $\ell,k$. The absolute values of the individual factors instead have a main term governed by $|\mathbf P^1(\mathbf Z/\ell^k)|^{-1}$. Inert and ramified prime valuations of $W_q$ vanish identically. All implied constants depend only on the old data.

## A single neighbor at five

Use the definite quaternion algebra $K+Kj$, $j^2=-1$, $jz=\bar z j$. We verify its applicability to the coefficient-nine construction. Away from $2,3,5$ the good spherical representation is on the split algebra, and $5$ is also spherical for $D:y^2=x^3+9$. At $2$ the cubic character is trivial, as $5$ is a cube in $\mathbf Q_2^\times$. The unitary local CM character $\theta$ on the unramified quadratic $K_2$ restricts to the unramified quadratic character on $\mathbf Q_2^\times$. The base change is $\theta\oplus\theta^{-1}$, with epsilon product $\theta(-1)=1$, and the quadratic discriminant character at $-1$ is also one. Thus local toric distinction chooses the split algebra at $2$. Definiteness forces discriminant $3$. These are the epsilon conventions of [Cai, Shu and Tian, §3](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf). The order $R=\mathcal O+\mathcal O j$ has reduced discriminant $3$ and is maximal. Its norm is $N(a)+N(b)$ on $a+bj$. Rounding both Eisenstein coordinates gives a division remainder of relative norm at most $2/3$, so its right ideals are principal. Its twelve units are $\mu_6\cup\mu_6j$.

We may use a spherical rational test vector at $5$, translated to a single neighbor of the spherical vertex. Indeed the residue quotient of the inert torus is $\mathbf F_{25}^\times/\mathbf F_5^\times$ of order six, transitive and free on the six neighbors. Its nontrivial cubic eigenspace in the orbit of a spherical unit vector at a neighbor has positive norm: the spherical matrix coefficient is one on the diagonal and $-1/5$ at distinct neighbors, since $a_5(D)=0$ and their distance is two. This makes a nonzero old test for both cubic characters. At the remaining old places the test and its rational normalizer projection may be chosen as in the fixed toric square. The sign projection can be made on the other old components if necessary: the cubic character is nontrivial there on global units by the product formula, so the two opposing local tensor functionals are independent. Alternatively the angular product below uses just a rational test and the integer coordinate $(z-\bar z)/\delta$. Fix the neighbor $g=1+2j$ of norm five.

Take the old conductor $5c_0$ with $c_0$ supported at $2,3$. In the class number one unit presentation at $5c_0q$, each of the six torus-unit classes at $5$ has a global lift $\kappa$ from the units and $\delta$ times the units. Indeed $\kappa/\bar\kappa$ runs through $\mu_6$ in the residue norm-one group. Left multiplication by $\kappa^{-1}$ moves this class off the fifth component and multiplies the $q$-slope by an element of $\mu_6$. Hence it preserves its label in the stated quotient. At the $c_0$-places it puts $\kappa^{-1}$ in the old argument. For the three classes represented by units, reindexing the old unit sum multiplies its value by $\Omega_{c_0}(\kappa)$, canceling the initial $\Omega_5(\kappa)$ by global triviality. The three $\delta$-classes give the same three terms with the one extra old translate by $\delta^{-1}$, and $\Omega_5(\delta)=1$ because its residue class has order two. The threefold multiplicity cancels the diagonal-unit index three. Thus one retains just the original old sum and its $\delta^{-1}$-translate, both with the same fifth neighbor.

Now left multiplication by $g^{-1}$ removes that neighbor entirely. At $2,3$ it changes only the fixed old table. At all other primes away from $q,5$ it is a spherical unit. In split coordinates with
$$
         j=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
         \qquad m(z)=g\cdot z=(z+2)/(1-2z),
$$
the label read on a resulting $q$-line $z$ is $m(z)$. We denote the integer coordinate of its new fixed old table by $w_q(z)$. It is defined on all $q+1$ lines; the angular product uses just those for which $m(z)$ is finite and nonzero. The same description for the original split direction table takes $g=1$, $m(z)=z$, with consistent row and slope coordinates (interchanging the axes merely inverts the label). Its finitely many possibilities for the old function depend on $\pi$ modulo its fixed modulus. These choices may be frozen throughout the bounds.

## A norm-one lift with no exceptional exterior divisor

For each $q$-line let $\lambda=a+bj$ be a generator of the corresponding right ideal of norm $q$. Its matrix at a split place is
$$
       \lambda=\begin{pmatrix}a&b\\-\bar b&\bar a\end{pmatrix},
       \qquad
       g\lambda=\begin{pmatrix}A&-\bar B\\ B&\bar A\end{pmatrix}.
$$
For $g=1+2j$ this gives $A=a-2\bar b$, $B=-2a-\bar b$, and $N(A)+N(B)=5q$. For $g=1$ the sum is $q$. At a retained line the image of $g\lambda$ modulo $(\pi)$ is nonaxial. Its two columns may include a zero column, as treated below.

For $g=1+2j$ neither $A$ nor $B$ is zero in $K$, since either equality would imply $5\mid q$. Set $r=A/B$. Multiplying $\lambda$ on the right by a global unit in $K$ leaves $r$ unchanged; right multiplication by $j$ replaces it with $-1/\bar r$. Thus $s=r/\bar r$ is independent of the choice of generator. If a column vanishes modulo $\pi$, then $\pi$ divides both of its entries. In the class-number-one norm-$q$ parametrization, the first column of $\lambda$ vanishes precisely when $\lambda$ has right factor $\pi$ in $R$, since both $a$ and $\bar b$ are divisible by $\pi$. Then $\lambda$ is a global unit times $\pi$. The second-column case similarly gives a unit times $\bar\pi$. These are the two *old* axial lines $z=0,\infty$. Since $g$ is invertible mod $\pi$, the list of zero columns does not change after multiplying by $g$. At those lines the projective slope $m(z)$ is still defined, and is one of the fixed rational numbers $2,-1/2$. The canonical value $s$ equals $1$ there, since an available nonzero column over $K$ before reduction has that fixed rational ratio. Thus at these two lines $s$ need not reduce to $-m(z)^2$; we restore their labels separately.

For the other retained lines both columns are nonzero modulo $\pi$, so $A,B,\bar A,\bar B$ are all $\pi$-units and
$$
                           s\bmod\pi=-m(z)^2.                         \tag{2}
$$
At the two lines where $m(z)=0,\infty$, both $N(A),N(B)$ are multiples of $q$ (from the vanishing of one matrix row). Neither number is zero. Their sum is $5q$ and $2$ is not an Eisenstein norm, so the pair is $q,4q$ in some order. Removing them has no effect at any split exterior prime away from $q$. In the case $g=1$ remove the old axes at the outset; there are no further exceptions and (2) holds everywhere retained.

For $g=1+2j$ put
$$
      e_q=\frac{\pi+2\bar\pi}{\bar\pi+2\pi},\qquad
      d_q=e_q^{\,2(w_q(0)-w_q(\infty))}.
$$
Here $e_q\in K^1$, it is a unit at both places above $q$, and its reduction at $(\pi)$ is $2$. Its height is $O(\log q)$, because $N(\pi+2\bar\pi)\le9q$. The two restored labels $2,-1/2$ are therefore accounted for exactly after squaring in the quotient. For $g=1$ put $d_q=1$. With either table the actual norm-one lift is
$$
          W_q=d_q W'_q,\qquad
          W'_q=\prod_{\text{nonexceptional retained }z}
                            (r/\bar r)^{w_q(z)}\ \in K^1.           \tag{3}
$$
Formula (2) proves the required reduction. The bounded number of correction factors contributes $O(1)$ to each individual valuation shell and $O(\log q)$ to the total height.

## Uniform counting of each valuation shell

Write $L_\mathrm{top},L_\mathrm{bot}$ for the two coordinate axes. Let $\ell$ split in $K$, away from $q$ and the fixed old support, and fix $\mathfrak l\mid\ell$. For $k\ge1$ put $P_k=\mathbf P^1(\mathbf Z/\ell^k)$, $d_k=(\ell+1)\ell^{k-1}$. In the chosen identification with matrices at $\ell$, the condition $v_\mathfrak l(A)\ge k$ means $\lambda L_\mathrm{top}=g^{-1} L_\mathrm{bot}$ in $P_k$. For $B$ replace the output axis by $g^{-1} L_\mathrm{top}$. The conjugate entries impose the corresponding two conditions on the other input column. All are honest line conditions because $g\lambda$ is invertible at $\ell$. Summing the two input columns makes the count invariant under the full right unit group. Equivalently one can average each separate indicator over the twelve choices of generator; this is the convention for separate counts below.

For any fixed bounded real old table $f$, write $B(f)=\sum_z f_q(z)$ on the whole sphere. For fixed input line $L$ and output $L'$ the weighted count of $\lambda L=L'$ just defined is
$$
                               B(f)/d_k+O_f(\sqrt q).                \tag{4}
$$
The constant is uniform in $\ell,k$ and in the two lines. Indeed at $\ell$ refine the old compact open level by the stabilizer of a line modulo $\ell^k$. Since $R$ has class number one, the resulting definite Shimura set is the quotient of the fixed finite old marking set times $P_k$ by the twelve global units. Use the usual counting inner product weighted by inverse stabilizer. Start the $q$-correspondence at the original old marking with flag $L'$. For each neighbor its new flag is $\lambda^{-1}L'$. Its target function is the old table times the indicator of the unit orbit of $L$, averaged over the units (or average the joint old marking and the flag). As a function on the quotient it has counting norm $O_f(1)$, uniformly in $k,\ell$, since only a bounded number of flags occur. The source point-evaluation norm is also bounded by a fixed constant.

Subtract the old target inflated to the new level divided by $d_k$. This gives conditional mean zero on each old fiber: the average of the unit-averaged line indicator over $P_k$ is exactly $1/d_k$. Its counting norm remains $O_f(1)$. Every reduced-norm character at the refined level factors through the old reduced norm, since the local flag stabilizer has determinant $\mathbf Z_\ell^\times$. Hence this difference is orthogonal to the one-dimensional automorphic spectrum. On the remaining weight-two definite spectrum Jacquet–Langlands and Deligne bound the operator norm of the unnormalized $T_q$ by $2\sqrt q$, also at old multiplicities (see [Voight, *Quaternion Algebras*, §§41.3–41.4](https://jvoight.github.io/quat-book.pdf)). This proves (4); evaluating the subtracted old correspondence gives exactly $B(f)/d_k$. The use of a counting norm on a target supported on boundedly many flags is essential for the uniform constant.

Apply (4) with the signed table $w$. In the depth-$k$ contribution to $v_\mathfrak l(W'_q)$, for each input flag the difference of the two output flags cancels the main terms. In the case $g=1$ the deleted axes change any count by $O(1)$ per shell; take shells only through $\lfloor\log(5q)/\log\ell\rfloor$, which cover all retained nonzero entries. The same bound trivially covers any exceptional lines in the first application. We obtain
$$
        |v_\mathfrak l(W'_q)|\ll
                         \sqrt q\,\frac{\log(5q)}{\log\ell}.        \tag{5}
$$

## Height saved at small split primes

Term by term the gross height budget is at most
$$
         \frac12\sum_z |w_q(z)|\bigl(\log N(A)+\log N(B)\bigr)
                    \le B_q\log q+O(q),                             \tag{6}
$$
using nonexceptional retained lines; this follows from $r/\bar r=A\bar B/(\bar A B)$. For any $Y\le\sqrt q$ the part of this gross budget from split primes $\ell\le Y$, counting only their first divisibility shells, is at least
$$
        2 B_q\sum_{\substack{\ell\le Y\\\ell\ {\rm split}}}
                            \frac{\log\ell}{\ell+1}
                  - O\left(\sqrt q\sum_{\ell\le Y}\log\ell\right).
$$
Indeed the four entries $A,B,\bar A,\bar B$ each contribute $B_q/(\ell+1)+O(\sqrt q)$ by (4) with the fixed table $|w|$. Omitting boundedly many exceptional lines does not change the error. The fixed-modulus prime number theorem gives $\sum_{\ell\le Y,\ {\rm split}}\log\ell/(\ell+1)=\frac12\log Y+O(1)$. At $Y=\sqrt q$ this removes $\frac12 B_q\log q+O(q)$ from (6). The *actual* height at all those primes is at most $O(q)$ by (5), since $K^1$ has opposite valuations above $\ell$ and $\sqrt q\,\pi(\sqrt q)\log q=O(q)$. Restoring $d_q$ costs $O(\log q)$. This proves (1).

The [shortest direction lift](../notes/2026-12-12-every-split-angular-product-from-periodic-directions-of-norm-at-most-the-square-root-of-three-halves-times-the-prime.md) bounds the support of a different representative. Estimate (1) instead cancels signed valuations of the full norm-$q$ representative and keeps the actual angular residue. It does not decide whether the orders of those residues involve infinitely many distinct primes.
