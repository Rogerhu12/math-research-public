# R1952 — The ramified anticyclotomic quadratic moment of the fixed curve of conductor 389

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-ramified-anticyclotomic-quadratic-moment-of-the-fixed-curve-of-conductor-389.md)。以下保留全部证明正文。

# The ramified anticyclotomic quadratic moment of the fixed curve of conductor 389

Let $E=389\mathrm a1$, with equation $y^2+y=x^3+x^2-2x$. This rational curve has rank two, positive sign, prime conductor $389$, and minimal discriminant $389$. Its integral quaternionic eigenfunction $\phi$ on the maximal-order Brandt set of discriminant $389$ will be normalized to have relatively prime values. The same function is used for all primes in this result.

Take sufficiently large $p\equiv3\bmod4$ with $(389/p)=-1$, good ordinary for $E$, $a_p^2\not\equiv1\bmod p$, and surjective residual representation. Set $F=\mathbf Q(\delta)$ with $\delta^2=-p$. The study prime ramifies in $F$. There is an explicit mod-$p$ sum of quadratic polynomials in the **additive parameters of the first $p$ neighbours**, defined below, whose nonvanishing implies finiteness of the entire usual $\Sha(E/\mathbf Q)[p^\infty]$. There are $h_F p$ summands, where $h_F\ll\sqrt p\log p$. The layer has conductor $p$ as an order conductor. There is also a criterion at every higher precision. We will identify precisely the polynomial section of the Brandt graph giving the first reading, including its globally nonzero component and the class-group averaging which remains to be controlled.

The anticyclotomic divisibility input for this ramified case is Theorem A and Corollary C(i) of the November 2026 preprint of [Lei and Neamti](https://arxiv.org/pdf/2611.03195). We use the divisibility in their stated direction. The local calculation, class-group labels and polynomial identity below are independent of that theorem. The earlier unramified comparison for the same curve is in [the primitive reflection types and the four ordinary moments](../notes/2026-12-11-the-reflection-types-of-every-primitive-selmer-divisor-and-the-four-ordinary-gross-moments-of-the-curve-of-conductor-389.md).

## Quadratic twisting returns the original curve over the ramified field

Put $\epsilon=(\cdot/p)$. Its quadratic field is exactly $F$. Take their $f$ to be the ordinary stabilization of the fixed weight-two newform of $E$, with unit root $\alpha$ of $X^2-a_p X+p$. Its nebentype is $\epsilon^2=1$. Their self-dual twist corresponds over $\mathbf Q$ to the additive potentially ordinary curve $E^\epsilon$ of conductor $389p^2$. Over $F$ the twist is isomorphic to $E$, including its integral Tate module, Kummer conditions and ordinary filtration. Conjugating the descent isomorphism multiplies it by $-1$, which exchanges the two rational reflection signs; taking their maximum preserves the original rational Selmer corank in the bounds below.

Here $(\mathrm{Heeg})$ holds with $N^+=1$ and $N^-=389$, because $(-p/389)=(389/p)=-1$. The quadratic branch of $(\mathrm{CR}\,1)$ applies since $p\ge7$ and $\alpha^2\ne1\bmod p$. Absolute irreducibility gives $(\mathrm{CR}\,2)$. At the multiplicative prime the valuation of the minimal discriminant is one, so the inertia contains a nontrivial residual transvection, giving $(\mathrm{CR}\,3)$; one may simply exclude the finite set dividing $389^2-1$. There are no plus-level conditions in $(\mathrm{CR}\,3),(\mathrm{CR}\,4)$. Their extra condition $(\mathrm{irr})$ applies only when $N^-=1$. These are Sections 3.2 and 4 of the preprint. Its Section 5.2.2, formula (5.8), constructs the integral theta element and projects the product with its inverse to the anticyclotomic group. Here $F_\epsilon=F$ so the auxiliary compositum with $F_\epsilon$ adds nothing and the factor $\epsilon(\sigma)$ in (5.8) is one for every $\sigma$ over $F$. In particular the group-ring sum uses the fixed ordinary stabilization of the original Brandt function, without any additional genus character. This last simplification is particular to this choice of field.

This family of primes has positive lower density. In the splitting field of $E[2]$ take Frobenius a transposition, and take $p$ inert in $\mathbf Q(i)$. The two fields have trivial intersection: the cubic $2$-division polynomial is irreducible (equivalently $4x^3+4x^2-8x+1$ has no rational root), and its discriminant has square class $389$. Thus its splitting field is $S_3$ with unique quadratic subfield $\mathbf Q(\sqrt{389})$. The transposition gives $(389/p)=-1$ and even trace. For sufficiently large $p$ even trace excludes $a_p\equiv\pm1\bmod p$ by Hasse. Serre's open-image theorem removes finitely many nonsurjective primes and his density-zero result removes trace zero, which for large $p$ is exactly the supersingular case. The indicated Frobenius conditions have density $1/4$ by Chebotarev. Finally the imaginary quadratic class-number formula and $L(1,\epsilon)\ll\log p$ give $h_F\ll\sqrt p\log p<p$ for sufficiently large $p$.

## The exact old labels and the ordinary edge

Write $H_n$ for the ring class field of the order of conductor $p^n$. Its prime-to-$p$ class factor is canonically identified with $\operatorname{Pic}O_F$, of order $h=h_F$. The kernel over this factor at level $n$ consists of the local units modulo $\mathbf Z_p^\times(1+p^nO_{F,p})$; the only global units are $\pm1$. Every unit class has a representative $1+t\delta$, $t\in\mathbf Z_p$. Multiplication on the parameter is $(t+s)/(1-pts)$. The class of $1+\delta$ generates the pro-$p$ group. Indeed its coordinate in the additive group $\mathbf Z_p$ is
$$
 \ell(1+t\delta)=
 \frac{\log((1+t\delta)/(1-t\delta))}
      {\log((1+\delta)/(1-\delta))}.
$$
The logarithm converges, with leading numerator $2t\delta$. More precisely $\operatorname{arctanh}(t\delta)/\delta$ is an integral power series equal to $t$ modulo $p$, with all higher terms divisible by $p$, since $j-v_p(2j+1)\ge1$ for $j\ge1$ and $p\ge7$. This map and its normalized version are isometries of $\mathbf Z_p$. They induce bijections modulo $p^n$. Thus the $p$-class factor at the first level is literally $\mathbf F_p^+$, the parameter reducing to $t$; the degree-$p^n$ anticyclotomic layer is the $p$-part of $H_n$.

For each class choose an integral representative $\mathfrak a$ prime to $p$, with adele $\widetilde a$ of ideal $\mathfrak a$ and $p$-component one. Choose $\mathfrak a^h=(u_a+v_a\delta)$, where $u_a$ is a $p$-adic unit. Modulo all old local units and global principal elements, $\widetilde a^h$ has sole remaining local component $(u_a+v_a\delta)^{-1}$ at $p$. Hence its unique prime-to-$p$ lift at level one is represented by
$$
 \widetilde a(1+k_a\delta),\qquad
 k_a=\frac{v_a}{h u_a}\pmod p.                                      \tag{1}
$$
The freedom of sign of the principal generator has no effect. At level $n$ use instead the local correction with logarithmic coordinate $\ell(u_a+v_a\delta)/h\bmod p^n$, where $\ell$ is trivial on the rational unit part. These prescriptions account for the torsion lift class by class.

Fix the optimal embedding and compatible ray of Lei–Neamti Lemma 5.1; at $p$ use the basis $(\delta,1)$ of $O_{F,p}$. Changing from their integral generator of $O_F$ to $\delta$ changes the basis by an integral $p$-adic unit matrix. The defining conjugate of $\mathrm{diag}(p^n,1)$ can thus be chosen with this basis. The base lattice is $O_{F,p}$ and the initial half of the ray has successive vertices represented by $\mathbf Z_p+\mathbf Z_p p^n\delta$. The ramified torus fixes the midpoint of the edge between $O_{F,p}$ and $\delta O_{F,p}$. Exactly one neighbour of the former has its line stable under the full local order, namely $\delta O_{F,p}$. Modulo $p$ the endomorphism $\delta$ is one nonzero nilpotent block with this unique eigenline. Its vertex projects to the same unmarked Brandt class as the parent since the ideal $(\delta)$ is principal and $\delta$ is a unit away from $p$. Each of the other $p$ outgoing lines has the form
$$
        L_{a,t}=\langle 1+t\delta\rangle\subset O_{F,p}/pO_{F,p}
$$
in the transported frame at the vertex $x_a$ corresponding to $\widetilde a$. Let $x_{a,t}$ be the target vertex along this line, retaining multiplicity as a neighbour even when two Brandt classes coincide. The ring class coordinate $k$ in the degree-$p$ quotient chooses precisely the line $t=k+k_a$. All these computations use the geometric Artin convention of Section 5.1, where $x_m(a)$ is represented by $\jmath(a)\varsigma_m$.

On an oriented edge from $x$ to $z$ the ordinary stabilization can be taken as $\phi_\alpha(x,z)=\phi(z)-\alpha^{-1}\phi(x)$. The forward sum over the $p$ nonbacktracking successors equals $(a_p-p/\alpha)\phi(z)-\phi(x)=\alpha\phi_\alpha(x,z)$. It is primitive whenever $\alpha^2\ne1\bmod p$: if all edge differences vanish mod $p$, reversing all edges gives $(1-\alpha^{-2})\phi(x)=0$ for every $x$, contrary to the primitive choice of $\phi$. This gives the old ordinary eigenvector of the preprint's formula (5.8). The convention for the upper Iwahori with $\varsigma_{m,p}=\gamma\mathrm{diag}(p^m,1)$ gives the ordered edge from the lattice at $m-1$ to that at $m$: the second endpoint of the base Iwahori edge, generated by the first basis vector and $p$ times the second, is carried to a homothety of the parent lattice at $m-1$. This also fixes which vertex is subtracted in $\phi_\alpha$.

## The quadratic test and its scope

Write $\Theta$ for the resulting square-root distribution on $\Gamma=\langle\sigma\rangle=\operatorname{Gal}(F_\infty/F)$ and put $Y=\sigma-1$. The normalization is up to a $p$-adic unit. At the first level its integral coefficient at $\sigma^k$ is
$$
   \alpha^{-1}\sum_{a\in\operatorname{Pic}O_F}
          \big(\phi(x_{a,k+k_a})-\alpha^{-1}\phi(x_a)\big).           \tag{2}
$$
The image of $(1+Y)^p-1$ has its degrees one and two divisible by $p$. Further $\sum_{k=0}^{p-1}\binom{k}{2}=\binom p3\equiv0\bmod p$. It follows that
$$
   \alpha [Y^2]\Theta =
       \sum_{a\in\operatorname{Pic}O_F}\ \sum_{t\in\mathbf F_p}
                 \binom{t-k_a}{2}\phi(x_{a,t})\pmod p .              \tag{3}
$$
There is no reduction to a single class or to the missing stable line in (3).

To justify what this one reading detects, write $r_\pm$ for the two rational usual Selmer coranks over $F$ under reflection, so one of them is the usual corank over $\mathbf Q$ of the fixed $E$. Then
$$
             \operatorname{ord}_{Y=0}\Theta\ge\max(r_+,r_-).           \tag{4}
$$
Here the assumed anticyclotomic theorem only supplies the one direction $\operatorname{char} X\mid\Theta\Theta^\iota$ and cotorsion, with $X$ the dual over $F_\infty$ (Lei–Neamti Theorem A). Over $F$, $E^\epsilon=E$ has good ordinary reduction at $p$ with unramified quotient unit eigenvalue $\alpha\not\equiv1\bmod p$. The ordinary condition at the unique prime agrees with the usual discrete condition. The formal and unramified dual vanishing at $p$ over the tower is also Lemma 4.5 of Lei–Neamti; alternatively the residue group has no $p$-torsion and the cyclotomic character on inertia of $F_p$ retains order $(p-1)/2>1$. At $389$ the residual cohomology over $F_v$ vanishes: Tate parameter valuation one gives the multiplicative inertia-invariant line, on which Frobenius acts by $389^2\ne1\bmod p$; self-duality and the local Euler characteristic give all three vanishings. The place splits completely in the anticyclotomic tower. At all other finite primes use unramified conditions.

For clarity one can now repeat the elementary first-Bockstein proof over $\mathbf Q_p$. The exact deformation with coefficients $\mathbf Q_p[Y]/Y^2$ reduces to $V_pE$, with kernel another copy on which reflection is multiplied by $-1$. The ordinary finite and unramified local complexes commute with this extension; at $p$ the invariants of the ordinary quotient and the dual invariants of the finite line vanish as above. Global degree zero vanishes. In the Selmer complex the obstruction to lifting from the bottom usual group is its image in the dual of the opposite reflection sign by Poitou–Tate. The kernel in the larger sign therefore has dimension at least $|r_+-r_-|$. The bottom classes inject into the second layer through $Y$. Specializing the ordinary Iwasawa complex in $\mathbf Q_p[Y]/Y^2$ gives this same second layer, or equivalently the dual of $X/Y^2X$ after tensoring with $\mathbf Q_p$. For the latter description one may also use control on the discrete coinduced representation and its two successive $Y$-kernels; global and ordinary local degree-zero errors vanish, and $389$ is acyclic. Consequently the length of $X$ at $(Y)$ is at least
$r_++r_-+|r_+-r_-|$. Reflection preserves order at $(Y)$, proving (4).

Thus if (3) is nonzero, $r_\pm\le2$ and the exact Mordell–Weil sequence shows that $\Sha(E/\mathbf Q)[p^\infty]$ is finite. This conclusion uses the whole rational corank and does not assert that the finite group has order one. More generally at conductor $p^n$, use the normalized logarithmic torsion corrections above and the sum $\sum_{k=0}^{p^n-1}\binom{k}{2}\alpha^{-n}\sum_a\phi_\alpha(e_{n,a,k})$, where $e_{n,a,k}$ is the corresponding translated ordered edge of the same ray. It gives $[Y^2]\Theta\bmod p^n$ since the linear and quadratic coefficients of $(1+Y)^{p^n}-1$ vanish at that precision. A nonzero reading at any depth suffices, even if (3) vanishes.

## A nonzero polynomial section and the remaining class trace

At a framed vertex $x$ of the level-$389$ Brandt graph let $z_L$ denote the neighbour in a line $L\subset\mathbf F_p^2$. Choose any vector $l_L$ spanning each line and form
$$
    P_x(X,Y)=\sum_{L\in\mathbf P^1(\mathbf F_p)}
                 \phi(z_L)\det\big((X,Y),l_L\big)^{p-1}
                     \in\mathbf F_p[X,Y]_{p-1}.                      \tag{5}
$$
This binary form has degree $p-1$. It is independent of the line vector. A change of framing acts by the associated change of variables because determinants of invertible $\mathbf F_p$-matrices have $(p-1)$st power one. Thus (5) is a section of the degree-$p-1$ polynomial coefficient system. Every prime-to-$389p$ Hecke operator commutes with the neighbour construction and frame transport, by the commutation of coprime isogenies. Hence it has the Hecke eigenvalues of the original $\phi$ away from $389p$. One also has for each nonzero vector $v$ on $L$
$$
                     P_x(v)=a_p\phi(x)-\phi(z_L).                    \tag{6}
$$
Indeed the determinant is nonzero exactly for the other $p$ lines. This section is nonzero for every study prime considered here. If it vanished identically, (6) and the reversed edge would give $(a_p^2-1)\phi(x)=0$ at every vertex. This contradicts the primitive normalization. At the ramified stable line at $x_a$, (6) reads $(a_p-1)\phi(x_a)$.

Take the transported $(\delta,1)$ frame, so that the finite lines are $(t,1)$ and the stable line is $(1,0)$. Write $P_{a,j}=[X^{p-1-j}Y^j]P_{x_a}$. For $0\le j\le2$,
$$
      P_{a,j}=\sum_{t\in\mathbf F_p}t^j\phi(x_{a,t}).
$$
The stable line contributes only in degree $Y^{p-1}$. The other summands are $(X-tY)^{p-1}$, whose coefficient in question is $t^j$ modulo $p$. Therefore the actual obstruction sum is the single class trace
$$
  \alpha [Y^2]\Theta=
     \frac12\sum_a\big(P_{a,2}-(2k_a+1)P_{a,1}
                       +(k_a^2+k_a)P_{a,0}\big)\pmod p .            \tag{7}
$$
This identifies the coefficient system and the correction terms of the genuine quadratic jet. The nonvanishing of (5) alone does not show that the class sum (7) survives. Nonvanishing of these specific class sums, or of their higher-precision versions, for an unbounded set of study primes remains open.
