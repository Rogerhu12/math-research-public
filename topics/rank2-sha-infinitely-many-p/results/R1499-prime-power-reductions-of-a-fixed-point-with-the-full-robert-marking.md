# R1499 — 固定Mordell–Weil点在正密度研究素数上的精确幂阶约化及完整Robert标记

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-prime-power-reductions-of-a-fixed-mordell-weil-point-with-its-full-conductor-ninety-marking.md)。以下保留全部证明正文。

# Prime-power reductions of a fixed Mordell–Weil point with its full conductor-90 marking

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, with the CM action on the differential $dx/(2y)$. Fix a nontorsion $P\in E(\mathbf Q)$ and set $P'=[\delta]P$, so $cP'=-P'$. For every fixed $D\ge1$ we construct a positive-density set of inert primes $p$ for which there are $D$ distinct good inert primes $\ell_j$, $1\le j\le D$, such that
$$
             90p^j\mid\ell_j+1,\qquad
             \operatorname{ord}(\widetilde P')=90p^j .
$$
At a marked place above each $\ell_j$, $\widetilde P'+\widetilde A$ has exact order $p^j$ for an actual primitive conductor-$90$ marking $A$ of this CM curve. At $j=1,2$ we identify the resulting evaluations in the entire first-layer Miller and Vélu products of [the inert reduction of the first Robert derivative](../notes/2026-12-09-a-marked-inert-reduction-of-the-first-robert-derivative-on-the-original-coefficient-225-curve.md). Divisibility of $\ell_j+1$ can exceed the depth $j$.

## The finite orbit and its real factors

Write $\mathcal O_K=\mathbf Z[\omega]$, $\omega=(-1+\delta)/2$. The CM conductor is $(90)=(2)(\delta)^4(5)$. The exponents at $2,\delta$ are those in [the primitive conductor calculation](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). At $5$ the good $E_1$ character is twisted by the cubic Kummer character of $15$, which has valuation one at $5$ and hence nontrivial tame inertia. There are no other bad places. Write the period lattice as $\Omega\mathcal O_K$ with $\bar\Omega=-\Omega$. Indeed if $\bar\Omega=v\Omega$, $v\in\mu_6$, the rationality of $E[\delta]=\{O,(0,\pm15)\}$ gives $-v=1\bmod\delta$ on $\Omega/\delta$. Thus $v\in-\mu_3$ and changing the generator by a sixth root of unity arranges $v=-1$. Put $A=\Omega/90$ modulo the lattice, so that $cA=-A$.

Write $\psi((a))=\epsilon(a)a$ for the central Grossencharacter, with $\epsilon$ a character of $(\mathcal O_K/90)^\times$ and $\epsilon(u)=u^{-1}$ for $u\in\mu_6$. By CM reciprocity and $h_K=1$, the distinct $K$-conjugates of $A$ are $A_u=[u]A$ for $u\in\Delta=\ker\epsilon$: the image $a\mapsto\epsilon(a)a$ is precisely this kernel. Its size is $3\cdot54\cdot24/6=648$. For odd positive integers $k$ define
$$
          Q_k=\prod_{u\in\Delta}\psi_k(P'+A_u),\qquad Q_1=1,
$$
where $\psi_k$ here denotes the usual odd division polynomial of $E$, with leading coefficient $k$. All factors are nonzero. Complex conjugation sends $P'+A_u$ to $-(P'+A_{\bar u})$; $\Delta$ is stable under conjugation and $\psi_k$ is even in its point argument. Hence $Q_k\in\mathbf Q^\times$. The non-real pairs contribute positive real products. Write $u=x+y\omega$; $\bar u=u\bmod90$ implies $90\mid\delta y$ in $\mathcal O_K$, or $90\mid y$ in $\mathbf Z$ (at $\delta$ use $1+2v_3(y)\ge4$). Among the rational residues, $\epsilon(u)=\chi_K(u)$ by the central restriction of $\psi$. There are exactly twelve fixed labels $u\in(\mathbf Z/90)^\times$ with $u=1\bmod3$.

These twelve points are real points of the quadratic twist after the isomorphism $(x,y)\mapsto(\delta^2x,\delta^3y)$. The twist has negative discriminant and its real group is one circle. This change of variables multiplies an odd division polynomial by $\delta^{k^2-1}>0$, leaving its sign unchanged. Let $\beta$ represent the image of $P'$ in that real circle, coordinatized by the additive real logarithm divided by its smallest positive real period. It is irrational. Let $\theta_u$ be the corresponding coordinate of $A_u$ for the twelve fixed labels. Choose the sign of $\Omega$ so that $\Omega/\delta>0$. The twisted lattice is $(\Omega/\delta)\mathcal O_K$ by the scaling of the differential. Since $\mathcal O_K\cap\mathbf R=\mathbf Z$, its smallest positive real period is $\Omega/\delta$ and $\theta_u=u/90\bmod1$. These twelve fractions are distinct.

For a real point of coordinate $b\notin\mathbf Q$, the sign of the odd division polynomial is $(-1)^{\lfloor kb\rfloor-k\lfloor b\rfloor}$. In fact $\psi_k=\sigma(kz)/\sigma(z)^{k^2}$ for odd $k$ with the indicated differential, and the real normalized sigma has one simple zero per real period and changes sign there. This also gives the sign for nonintegral rational $b$ if $kb$ is not integral. See [Silverman–Stephens, The Sign of an Elliptic Divisibility Sequence](https://arxiv.org/pdf/math/0402415). For $k=p^j$ and $p$ in a fixed class modulo $180$, the sign of $Q_k$ is therefore a function $s_j(p^j\beta)$ on $\mathbf R/\mathbf Z$: the contribution from $k\lfloor\beta+\theta_u\rfloor$ is fixed modulo two, and $\lfloor k\beta+k\theta_u\rfloor$ uses only $k\theta_u$ modulo two. The sum has twelve terms, hence period one in $k\beta$. It flips sign at each of the twelve distinct points $-k\theta_u\bmod1$, because $k$ is prime to $90$. Each of its two signs occurs on an open interval.

## The integral primitive quotient and its sign

Away from a fixed finite set of rational primes containing the bad primes and denominators of the $648$ points, those points are finite on a good model. At any exceptional prime $v$ there is a rational $c_v$, independent of $p$ and $j$, such that
$$
                      v(Q_{p^j})=(p^{2j}-1)c_v
$$
for all sufficiently large $p$. To verify this, pass at $v$ to a fixed local extension containing all points and a good Weierstrass model, which exists since $j(E)=0$. An admissible change of model for an odd division polynomial contributes $(k^2-1)$ times the valuation of its fixed scaling parameter; translations do not change this covariant. A point reducing away from $O$ has unit value for all $k=p^j$ with $p$ prime to its fixed reduction order and to the residue characteristic. For a point in the formal group the valuation is $-(k^2-1)v(t)$: in the formal expansion $\psi_k t^{k^2-1}$ has unit constant $\pm k$. Dividing by the ramification index and adding the finite list of contributions gives the formula. Enlarge the fixed exceptions in $p$ as needed. Choose a fixed modulus $M$ divisible by $360$ and the reduced denominators of all $c_v$, and restrict to primes $p=-1\bmod M$. The modulus may be further enlarged by any fixed integer.

For $1\le j\le D$ form
$$
       C_{p,j}=\frac{Q_{p^j}}{Q_{p^{j-1}}}
          \prod_{v\ {\rm exceptional}}v^{-(p^{2j}-p^{2j-2})c_v},
$$
where $v$ in an exponentiated rational number denotes the underlying positive rational prime. The correction at every exceptional prime is one modulo $p$, since $p+1$ clears all denominators of the $c_v$. Each $C_{p,j}$ is a nonzero integer. Indeed at a remaining $\ell\ne p$ each factor has nonnegative valuation and contributes positively exactly if its marked point reduces to exact order $p^j$. If the order already divides $p^{j-1}$, then the quotient is $\psi_p([p^{j-1}](P'+A_u))$ times $\psi_{p^{j-1}}(P'+A_u)^{p^2-1}$ by the multiplication identity. At a nonzero point reducing into the formal group the pole of the first factor cancels these powers exactly: for the initial finite point, the valuation of $\psi_k$ is the intersection multiplicity of $[k](P'+A_u)$ with $O$ when $\ell\nmid k$, and the next multiplication by $p$ has unit linear term. Equivalently the two étale kernel divisors agree in a neighborhood of that residue section. For $j=1$ no remaining marked point reduces to $O$.

At $p$ the good supersingular division polynomial $\psi_{p^j}$ is a nonzero constant modulo $p$. The only geometric point of $p^j$-torsion is $O$, so it has no geometric zero on the affine curve once nonzero; the usual division polynomial zero criterion follows also by specializing the division morphism, which has no base point away from $O$. One can exclude the zero polynomial by evaluating at $T=(0,15)$ of order three. For any positive odd $k$ prime to three,
$$
           |\psi_k(T)|=30^{(k^2-1)/3},\qquad
           \operatorname{sgn}\psi_k(T)=(-1)^{\lfloor k/3\rfloor}.
$$
Indeed a real coordinate of $T$ is $1/3$ or $2/3$, which have the same sign formula for these odd $k$. The absolute value formula follows by writing the absolute sigma on the real axis times its Gaussian factor so as to be periodic and even. Its values at $kT$ and $T$ agree. Thus $|\psi_k(T)|$ is a fixed positive constant to the power $k^2-1$, and the value $|\psi_2(T)|=30$ determines that constant. For $p=-1\bmod 6$ the sign at $k=p^j$ is $(-1)^j$, and $(p^{2j}-1)/3$ is divisible by $p-1$. At every good remaining $p$, every individual quotient therefore reduces to $-1\bmod p$; there are 648 of them. We obtain $C_{p,j}=1\bmod p$.

The vector $(p\beta,p^2\beta,\ldots,p^D\beta)\bmod1$ is equidistributed on the $D$-torus on this progression. For every nonzero integral frequency, the polynomial in $p$ has an irrational nonconstant coefficient. Inserting the fixed progression indicator by finite additive Fourier expansion only adds a rational linear term, so polynomial equidistribution along the primes and the prime number theorem in progressions give the claim by Weyl's criterion. See [Rhin, Sur la répartition modulo 1 des suites $f(p)$](https://doi.org/10.4064/aa-23-3-217-248) and the polynomial statement in [his seminar paper, §1](https://www.numdam.org/item/SDPP_1972-1973__14_2_A4_0.pdf). Choose an interval in each coordinate with $s_j=(-1)^j$. Their product has positive volume. The progression has positive density among all rational primes, so the resulting simultaneous sign conditions hold on a set of positive natural density among all rational primes. In particular $|C_{p,j}|=-1\bmod p$.

## Frobenius and the simultaneous marked evaluations

At a good prime $\ell\ne p$ dividing $C_{p,j}$, fix a prime over $\ell$ at which a factor is hit. The point $P'+A_u$ has exact order $p^j$ in reduction. Thus $\widetilde P'$ has exact order $90p^j$, by its decomposition into a point of order $p^j$ and $-A_u$ of order $90$. If $\ell$ splits in $K$, arithmetic Frobenius at the prime of $K$ acts by a CM scalar $\alpha_\ell$ and fixes $P'$. It fixes $A_u$ because it fixes $[p^j]A_u=-[p^j]P'$ and $p$ is prime to $90$. Hence $\alpha_\ell=1\bmod90$ since $A_u$ is primitive. It then fixes the point of exact order $p^j$. As $p$ is inert, every such point generates $E[p^j]$ as an $\mathcal O_K/p^j$-module. Thus $\alpha_\ell=1\bmod90p^j$ and $\ell=1\bmod90p^j$. If $\ell$ is inert, the square of rational Frobenius is $[-\ell]$ and fixes $\widetilde P'$, so $\ell=-1\bmod90p^j$. In fact Frobenius sends $A_u$ to $-A_u$, since it sends $P'$ to $-P'$. The positive integer $|C_{p,j}|$ is $-1\bmod p$, so at least one inert prime occurs to odd valuation in it. The chosen primes at different $j$ are distinct by the exact orders of the same $P'$ (independent of the place above a rational prime since $cP'=-P'$).

Here is the precise match with the first layer of the Robert formula. Write $T=A_*+R$ for its marking of conductor $90p^2$. The initial $A_*$ is $A$ since $p^{-2}=1\bmod90$. Old Galois transport or the choice of the place identifies it with the $A_u$ hit above. Over $K(E[90])$ the action on $E[p^2]$ is the full CM Cartan: by CRT a principal ideal generator $a=1\bmod90$ can realize any unit modulo $p^2$, and its CM scalar is $a$. Thus at $j=1$ choose $R$ with $[p]\widetilde R=\widetilde P'+\widetilde A_*$; at $j=2$ choose $\widetilde R=\widetilde P'+\widetilde A_*$. These are changes of the prime marking on the same ray, possible because the displayed torsion point is primitive of the indicated order and reduction on prime-to-$\ell$ torsion is faithful. The old and $p$ labels may be chosen jointly as just described. This formulates the evaluations under a chosen ray conjugate. It does not require that this conjugation simultaneously fix a prescribed reflection at every lifted $p^2$ label.

For each $g$ of the first-layer product choose a lift and a prime-to-$90p\ell$ ideal representing it, with actual CM scalar $r_g=\psi(\mathfrak a_g)$. Then $A_g=[r_g]A_*$, $R_g=[r_g]R$, $L_g=\mathbf F_p[p]R_g$, $B_g=\varphi_g A_g$, $S_g=\varphi_g R_g$ on $E/L_g$. At the $j=1$ primes all rows of (10) of the linked reduction satisfy
$$
                 \varphi_g([r_g]\widetilde P')=-\widetilde B_g .
$$
Indeed $[r_g](P'+A_*)$ reduces to the generator of the very kernel $L_g$. At the $j=2$ primes both inputs in every row of its (5) have the simultaneous evaluations
$$
 \widetilde S_g-\widetilde B_g=\varphi_g([r_g]\widetilde P'),\qquad
 \widetilde S_g+\widetilde B_g=\varphi_g([r_g](\widetilde P'+2\widetilde A_*)).
$$
For the denominator $B_g-S_g$ use that the odd division polynomial $\Psi_7$ is an even function of its point. Thus the entire product keeps its actual weights $k_g$ and markings; no replacement of a weighted sum by its unweighted trace or of a full sum by a single summand is involved. Changes in a lift by the last rational unit translate $R_g$ in $L_g$, which disappears under $\varphi_g$. The identities furnish marked prime-order and prime-square-order reductions for a positive-density set of study primes. They do not determine the multiplicative $p$th-power residue of the resulting full product. In particular the usual-primary finiteness assertion for infinitely many $p$ remains open.
