# R1826 — Linear independence of all fixed ring class fibers at every sufficiently deep primitive character

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-linear-independence-of-all-fixed-ring-class-fibers-at-every-sufficiently-deep-primitive-character.md)。以下保留全部证明正文。

# Linear independence of all fixed ring class fibers at every sufficiently deep primitive character

Take $E:y^2=x^3+225$, $N=24300$, a sufficiently large prime $p\equiv71\bmod120$ and $F=\mathbf Q(\sqrt{-p})$. Use the [even horizontal logarithm](../notes/2026-12-10-the-even-horizontal-logarithm-as-a-harmonic-ternary-theta-weight-and-its-full-affine-line-of-values.md) $\varepsilon$ with values in $k=\mathbf F_{p^2}$. Fix split primes $q,r$ as in [the common-path theorem](../notes/2026-12-10-arbitrary-consecutive-full-hilbert-class-sums-on-one-ray-with-prescribed-tame-weights.md), in particular
$$
              q\equiv1\bmod p,\qquad r\equiv1\bmod pq .
$$
Take $r>h_F$ and both primes away from $pN$. Write $\Gamma_m=\operatorname{Pic}(\mathcal O_m)$ and choose compatible marked base CM points $X_{r^n},X_{qr^n}$ obtained by descending paths. For $m\mid m'$ write $g|_m$ for projection from $\Gamma_{m'}$.

Fix **any** integer $d\ge0$ and **any** finite field $k_0\subset\overline{\mathbf F}_p$. Let $\chi:\Gamma_{r^n}\to\overline{\mathbf F}_p^\times$ be of exact conductor $r^n$. Consider the two families together
$$
 \begin{aligned}
  U_\alpha(\chi)
     &=\sum_{\substack{g\in\Gamma_{r^n}\\g|_{r^d}=\alpha}}
                  \chi(g)\,\varepsilon(gX_{r^n}),
                                       &&\alpha\in\Gamma_{r^d},\\
  V_\beta(\chi)
     &=\sum_{\substack{g\in\Gamma_{qr^n}\\g|_{qr^d}=\beta}}
                  \chi(g|_{r^n})\,\varepsilon(gX_{qr^n}),
                                       &&\beta\in\Gamma_{qr^d}.
 \end{aligned}                                                       \tag{1}
$$

**Theorem.** For all sufficiently large $n$, for **every** such primitive $\chi$, the entire list (1) is linearly independent over $k_0$. The lower bound on $n$ is allowed to depend on the fixed data, including $d,k_0$.

In particular these are whole fibers with no choice of section across Hilbert classes. Taking all the $\beta$ with a given additive tame value $s_q(\beta|_q)\in\mathbf F_p$ gives $p$ independent full label sums, independent also of the full old sum. The new sum with the linear weight $s_q$ is nonzero. Dividing it by the unweighted new sum gives elements whose degrees over $\mathbf F_p$ tend to infinity uniformly over the primitive characters, since those two weights are linearly independent over every fixed finite field.

## 1. The finite orientation data

Recall the local properties from the harmonic and common-path calculations. A supersingular marked vertex $x$ carries an orientation label $v\in\Lambda_x/p\Lambda_x$ with $Q(v)=1$, initially given by $\sqrt{-p}$. Isogenies away from $p$ transport this label by conjugation. Then $f(x,v)=\overline{P_x}(v)$ gives $\varepsilon$ at the endpoints in (1). The conductor scales the discriminant generator and its square denominator together. For a nonzero $t$ in the radical of $Q\bmod p$,
$$
              f(x,v+i t)=f(x,v)+i G(x,v,t),\qquad
              G=h_{1,x} A_x(t) C_x(v),\quad i\in\mathbf F_p .        \tag{2}
$$
At every unramified point of the fixed modular parametrization $G\ne0$. Such points exist for all large $p$.

A local norm-one conjugation at $p$ gives every shift $v\mapsto v+i t$ fixing $t$. A second family of norm-one conjugations fixes $t$ and multiplies $G$ by scalars $\lambda$ ranging over the squares in the norm-one subgroup of $k^\times$, including a scalar outside $\mathbf F_p$. The same scaling holds simultaneously at all prime-to-$p$ neighbors after transport, by the local action calculation of the common-path theorem.

A state $z=(x,v,\beta_0)$ also has a projective $q$-basis $\beta_0$ identifying the lines with $X=\mathbf P^1(\mathbf F_q)$. Write $f_L(z)$ for the value at the neighbor of line $L$ and $G_L$ for its slope with $t$ transported. We need the following assertion about a function on states with coefficients in $\overline{\mathbf F}_p$:
$$
             J(z)=a f(z)+a' f(z)^p+
                       \sum_{L\in X}\big\{w_L f_L(z)+w'_L f_L(z)^p\big\}.
                                                                         \tag{3}
$$
Suppose $w,w'$ both vanish at the two horizontal labels of the original basis. If $J$ is constant along even $r$-walks from a state, then **all** coefficients in (3) vanish.

Indeed such walks can independently change the $p$-labels by local norm-one conjugation and the basis by $\operatorname{PSL}_2(\mathbf F_q)$, at any vertex reached by even walks. This follows from strong approximation away from $r$ as in the common-path theorem. Constancy and (2) give
$$
          a G+\sum_L w_L G_L+a' G^p+\sum_L w'_L G_L^p=0 .
$$
A simultaneous rotation at $p$ multiplies the first two terms by $\lambda$ and the others by $\lambda^p$. Taking $\lambda\notin\mathbf F_p$ separates the two groups. Some state in the even component has a nonconstant vector $(G_L)_L$. Indeed after forgetting the basis the component is stable under $q$-walks by the norm-square condition $q\equiv1\bmod p$ and strong approximation. If all outgoing vectors were constant, $G$ would be constant along even $q$-walks. Reach an unramified vertex and use a norm-one rotation there by an even $q$-loop to contradict this.

Vary the projective basis at the state just found. The differences of the translates of a nonconstant vector on $X$ span the entire sum-zero space. In fact every nonzero invariant subspace of the sum-zero space contains a vector with nonzero coordinate at infinity after a translate. Averaging over all $q$ translations gives a nonzero multiple of $e_\infty-q^{-1}\sum_{x\in\mathbf F_q}e_x$, whose translates span by $p\nmid q+1$. Apply this to the span of the differences. Thus both $w,w'$ must be constant, and their two specified zeros force them to vanish. Finally $G\ne0$ at an unramified vertex forces $a=a'=0$. This argument treats the two sets of coefficients independently.

## 2. The bounded part of the tower

Write
$$
              \Gamma_\infty=\varprojlim_m\Gamma_{r^m}
                             =\mathcal T\times U_1,\qquad
                         U_i=1+r^i\mathbf Z_r \quad(i\ge1).
$$
Here $U_1$ uses the ratio of the split local components at $r$. Its image at level $n$ is $U_1/U_n$. The finite torsion group $\mathcal T\simeq\Gamma_r$ has order prime to $r$ since $r>h_F$, giving the splitting by primary decomposition. The class $\delta$ of the ramified prime over $p$ belongs to $\mathcal T$, has order two and is nontrivial. Its square is rational principal and its generator $\sqrt{-p}$ at conductor one has local ratio $-1$ at $r$. Use $\delta$ also for the compatible classes with $q$ present.

We apply [Cornut–Vatsal, *CM Points and Quaternion Algebras*, Definition 2.8, Theorem 2.9 and Corollary 2.10](https://webusers.imj-prg.fr/~christophe.cornut/papers/documenta05.pdf#page=10). An $r$-rational element in their terminology is represented by a finite idèle whose $r$-component belongs to $F^\times\mathbf Q_r^\times$. The only members of $\mathcal T$ that can be images of such elements are $1,\delta$. Remove the global field element and the central local scalar so the idèle has $r$-component one. Its away-from-$r$ fractional ideal $\mathfrak a$ has a fixed power principal at every conductor $r^m$, since its image in the tower is torsion. A generator of that power in the maximal order is unique up to sign and must be scalar at $r$ modulo every $r^m$. It therefore lies in $\mathbf Q^\times$. Consequently $\mathfrak a=\bar{\mathfrak a}$ by unique factorization of ideals, and it is a rational fractional ideal times a power of the unique ramified prime. Thus lifts of representatives of $\mathcal T/\langle\delta\rangle$ are pairwise distinct modulo $r$-rational elements.

At every conductor in (1), arithmetic Frobenius at the study prime represents $\delta$ over $F$. The fields are unramified over $F$ there. Even projection in the ramified quadratic local base followed by division by $p$ and reduction gives
$$
                             \varepsilon(\delta Y)=\varepsilon(Y)^p. \tag{4}
$$
Indeed extend the residue Frobenius to fix the ramified quadratic field. Its action commutes with even projection. The equality holds before summing any class weights.

## 3. Separating the long local coordinate

Enlarge $k_0$ to a finite field $k_1$ containing $k$ and all roots of unity of order the prime-to-$p$ part of $|\mathcal T|$. Fix $c\ge1$ such that the closed subgroup generated by $|k_1|$ in $\mathbf Z_r^\times$ contains $U_c$. This follows by taking a power congruent to one and applying the $r$-adic logarithm.

Suppose there is a zero linear combination of (1) over $k_0$ for a primitive $\chi$. For each $\tau\in\mathcal T$ and $u\in U_1/U_n$ its term is $\chi(\tau u)$ times a combination of the old $\varepsilon$ at $\tau u$ and the $q-1$ new $\varepsilon$ over that class, with this combination in $k_1$. Applying field Frobenius over $k_1$ preserves the coefficients and $\chi|_{\mathcal T}$ and gives every character $\chi^{1+r^c i}$ on $U_1/U_n$. Primitivity means that $\chi$ is faithful on this cyclic group. Hence the powers of $\chi^{r^c}$ are all characters on $U_1/U_{n-c}$. Orthogonality, valid since $p\ne r$, separates every coset of $U_{n-c}$ inside $U_1$.

Take $n>2c+d+1$. Write the elements of one such coset as $u(1+r^{n-c}j)$ with $j\bmod r^c$. Then $\psi(j)=\chi(1+r^{n-c}j)$ is a primitive additive character modulo $r^c$, the same for every coset. Divide out $\chi(u)$. The resulting relation holds for every $u\in U_1$. Fix an arbitrary residue of $u$ modulo $U_{\max(d,1)}$ to keep the old and new coefficient labels at the fixed conductor unchanged. For each representative $\tau$ modulo $\delta$, pair the terms for $\tau,\delta\tau$ by (4).

Choose an idèle lifting each $\tau$ and use its transported $q$-basis. The $q-1$ downward lines are in bijection with the classes at conductor $qr^n$ over the old class, by the local conductor kernel. The coefficient label of each transported line is fixed on the specified residue because the varying idèle is supported at $r$ and is trivial at the prescribed lower conductor. For the $\delta\tau$ terms use the $\delta$-translates of those points, recording the corresponding possibly permuted labels. Thus the separated relation has one function $J_\tau$ of the form (3) for each representative. Its unprimed coefficients are the original weights for $\tau$ multiplied by $\chi(\tau)$ and the primed ones the corresponding weights for $\delta\tau$ multiplied by $\chi(\delta\tau)$. Both vectors of weights vanish at the two original horizontal labels. The coefficients are independent of $j$ and $u$ in the specified residue.

## 4. Simultaneous finite-level input

In the cited result of Cornut–Vatsal take the totally real base $\mathbf Q$, CM field $F$, the **definite** quaternion algebra $B=B_{p,\infty}$, varying prime $r$ and the single set $S=\varnothing$. The algebra is split by $F$ since $p$ ramifies there, and is split at $r$. The parity condition on $S$ holds since $B$ has one finite ramified prime and the base has degree one. For this choice their reduction is just projection from the CM quotient by $F^\times$ to the definite quaternionic quotient by $B^\times$. Thus no inert reduction theorem at the ramified study prime is required.

Use the quaternionic description of the supersingular marked set with reference vertex the reduction of $X_1$ and its CM embedding. The functions (3) are finite-level functions on $B^\times\backslash\widehat B^\times$. Indeed one retains the Eichler marking, transports the reference orientation modulo $p\Lambda$ by the $p$-component and the projective basis by the $q$-component. These are finite data with open stabilizers. Locally the target order at $g$ is $g_v\mathcal R_v g_v^{-1}$, and at $p$ its corresponding label is $g_p\Pi g_p^{-1}$ modulo the local lattice multiple. Changing the representative on the left transports the order and label together. On the CM orbit this agrees with the description by prime-to-$p$ ideal isogenies. At $r$ the functions (3) use maximal level.

Choose the split $r$-basis so that the base path is represented by ratio one at every depth. This is possible by scaling an eigenvector. Put
$$
               A=\begin{pmatrix}r&0\\0&1\end{pmatrix},\qquad
               n(u)=\begin{pmatrix}1&u\\0&1\end{pmatrix}.
$$
The local lattice of ratio $u$ at depth $m$ is represented by $n(u)A^m$, with columns $(r^m,0)$ and $(u,1)$. This is the cyclic subgroup description using the preimage of its line modulo $r^m$, up to central scaling. Thus $x_m=n(1)A^m$ with fixed away-from-$r$ data gives a sequence in a single $r$-isogeny class escaping every finite subset at fixed open level since the underlying orders have conductors $r^m$. The split torus acts by $t(u)=\operatorname{diag}(u,1)$, and
$$
        t(u)n(1)A^{n-c} n(j) A^c
             = n\big(u(1+r^{n-c}j)\big) A^n t(u).
$$
The last factor belongs to the maximal level. If reciprocity inverts the ratio one uses the inverse character on this coordinate.

Define finite-level functions
$$
                  L_\tau(g)=\sum_{j\bmod r^c}
                             \psi(j)J_\tau(g n(j) A^c).             \tag{5}
$$
The extra level at $r$ is bounded in terms of $c$ by intersecting finitely many conjugate compact open subgroups. All other levels are fixed. Let $u_0$ be the chosen residue of $u$. Use the representatives $\tau$ multiplied by the common lift $t(u_0)$ for the simultaneous translations. Their pairwise distinctness modulo $r$-rational elements is unchanged. Take the compact open Galois subgroup given by the image of local units with ratio in $U_{\max(d,1)}$ at $r$ and sufficiently small unit groups at the finitely many other marked primes, full units elsewhere. It is open by finite ray class theory. The small groups away from $r$ stabilize the labels. The matrix identity shows that the separated relation of Section 3 gives
$$
                              \sum_{\tau} L_\tau(g_\tau)=0           \tag{6}
$$
on every simultaneous translate of $x_{n-c}$ by this subgroup and these representatives.

Corollary 2.10 of the cited paper gives the full product of the indicated norm fibers at this fixed level for all sufficiently large $n$. In particular we may vary each coordinate by right multiplication by norm-one elements independently, keeping the others fixed. This is surjectivity on finite sets, so no reduction of an asymptotic error modulo $p$ is used. The representatives, levels and subgroups are fixed up to the finitely many choices of $u_0$. The conclusion is uniform over the characters and coefficients in (6).

## 5. From a constant transform to the last edge

By (6) each $L_\tau$ is constant on the respective norm fiber. Right multiplication by $n(1)$ preserves the norm and multiplies (5) by $\psi(-1)\ne1$ by shifting the summation variable. Thus the constant is zero. For each $\lambda\in1+r\mathbf Z_r$, the matrix $t(\lambda)$ is a central unit times a norm-one element since $\lambda$ is a square. The central unit has no effect on the vertices. Applying this change gives the same vanishing with every weight $\psi(\lambda j)$. Averaging these over $\lambda\equiv1\bmod r$ modulo $r^c$ kills all $j$ except those divisible by $r^{c-1}$. This averaging has invertible denominator. We obtain
$$
                \sum_{i\bmod r}\psi(r^{c-1}i)
                      J_\tau\big(g A^{c-1}n(i)A\big)=0 .            \tag{7}
$$
The weight on these $r$ affine neighbors is a nontrivial additive character, with value zero assigned to the omitted neighbor. It has sum zero. Right norm-one changes at $r$ of the source $g A^{c-1}$ give every projective special linear change of the $r$-basis, since conjugation by $A^{c-1}$ preserves the local norm-one group. The sum-zero span argument of Section 1 with $r$ in place of $q$ shows that $J_\tau$ takes the same value at all $r+1$ neighbors.

This applies at every source obtained by right norm-one changes, so $J_\tau$ is constant along even $r$-walks from any one of its neighbors. Explicitly an even walk of length $2m$ is represented by a product of matrices of determinant $r$ at $r$, and central scaling by $r^{-m}$ gives determinant one without changing the vertex. The same argument allows passage from a target to any adjacent source of the original norm by using determinant $r^{-1}$ in the reverse direction. The $p$-labels and projective $q$-basis are transported unchanged as local level data. Section 1 forces all coefficients of every $J_\tau$ to be zero.

Varying the fixed residue of $u$ and finite representatives covers every coefficient in (1). This proves the theorem. It requires a primitive character at a growing $r$-power conductor. Such a character has nontrivial $r$-power order in characteristic $p$, and the proof does not give nonvanishing of the unweighted total or of the original ordinary-primary test.