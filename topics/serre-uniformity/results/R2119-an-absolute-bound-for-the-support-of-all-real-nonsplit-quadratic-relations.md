# A real quadratic relation cannot involve an arbitrarily large nonsplit prime

Suppose $E/\mathbf Q$ is non-CM. For an odd prime $s$ with actual image in a nonsplit normalizer let $\varepsilon_s$ be the outer sign, $\lambda_s=(\det\bar\rho_s/s)$, and set $R_s=\lambda_s\varepsilon_s$ for $s\equiv3\bmod4$, $R_s=\lambda_s$ for $s\equiv1\bmod4$. These are the real quadratic characters trivial on a vector stabilizer of the full normalizer.

**Theorem (proved).** There is an absolute constant $C$ such that every relation
$$
                      \prod_{s\in S}R_s=1
$$
on a nonempty finite set of distinct such primes has $\prod_{s\in S}s\le C$. No integrality or common sign field is assumed.

Here $\lambda_s$ is evaluated on the determinant, and $\varepsilon_s$ is taken for the chosen containing normalizer. Write $J=j(E)$. For $s>37$ we use the full normalizer theorem in [R1](R1-exact-remaining-image.md) and the inert own-prime property of [R2118](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). For the proof it suffices to consider a sequence with $p=\max S\to\infty$. The integral case follows from [simultaneous transitivity on primitive torsion at large integral height](R2119-simultaneous-transitivity-on-all-primitive-points-at-large-integral-height.md). Indeed the $R_s$-colour of $v\in\mathbf F_{s^2}^\times$ is $(N(v)/s)$ in a suitable basis. Multiplication by $a$ changes it by $(N(a)/s)$ and conjugation preserves it, just as $R_s$ does. The product of colours would be invariant and nonconstant. Bounded height gives only finitely many invariants and a bounded set of exceptional primes by Serre's open image theorem, since the projective condition is unchanged by twisting.

In the nonintegral case every true pole $\ell$ satisfies $\ell\ge2p-1$ and $\ell\equiv\pm1\bmod p$ by the Tate criterion. For every $s\in S$, $s\mid-v_\ell(J)$ since the normalizer has order prime to $s$. In particular $E$ has potential good reduction at all $s\in S$.

## 1. Reduction to the relevant prime set

If $s\equiv1\bmod4$ belongs to $S$, then $R_s$ ramifies at $s$. Some $t\in S$, $t\equiv3\bmod4$, must have $\varepsilon_t$ ramifying at $s$. Inertia at $s\ge5$ must have defect four, since this is the only possible prime-to-$s$ geometric inertia with a nontrivial projective quadratic quotient. The potential reduction has invariant $1728$ and is ordinary at $s$. This is possible only for small $s$ if the $s$-image is in a nonsplit normalizer. More directly, the ordinary local representation on $E[s]$ has an invariant canonical line, hence its local image in the normalizer consists of scalars and their multiples by one split reflection. If inertia acts by such elements, every determinant is a square because $s\equiv1\bmod4$. This contradicts the full cyclotomic inertia determinant. Thus every $s\in S$ is $3\bmod4$.

There are at least two members, since $R_p$ ramifies at $p$ (the large prime is inert and unramified in its Cartan field). First dispose of $S=\{3,p\}$. Then $R_p=R_3$ and $\varepsilon_3$ ramifies at $p$, so the defect there is four. For a pair $v,w\equiv3\bmod4$ with tame defect four at $v$ and outer inertia on $E[w]$, one has $(v/w)=1$. Indeed write an inertia generator as $u$ with $u^2=-I$, $\det u=1$. Frobenius $A$ anticommutes with $u$, and $A=a$ or $au$ with $a\in\mathbf F_{w^2}^\times$ and $a^w=-a$. Such an $a$ has square norm since $(w+1)/2$ is even. This proves the assertion. Hence $(p/3)=1$. The wild inertia at 3 is trivial on the good reduction field, since otherwise an element of order three would occur in the determinant-one subgroup of the normalizer at $p$, whose order is $2(p+1)$. We use here the faithful action of the good reduction inertia on prime-to-3 torsion at $p>37$. Consequently the defect at 3 is $1,2$ or $4$, as follows also from the prime-to-3 part of the geometric automorphism group. If $\varepsilon_p$ ramifies at 3, the reverse argument gives $(3/p)=1$, contrary to reciprocity. Thus $\varepsilon_3$ ramifies at 3.

The inertia image on $E[3]$ is tame cyclic and contains an outer generator of nonsquare determinant. This generator is a split reflection of order two. If the potential reduction is supersingular, the good model and all points of order 3 are defined over a tame extension of ramification index dividing $\operatorname{lcm}(4,2)=4$ over the maximal unramified field. The eight nonzero formal parameters have positive valuations summing to one by Weierstrass preparation, impossible. If the potential reduction is ordinary, its canonical line forces the local $3$-image to lie in scalars times a split reflection and thus $R_3$ is locally trivial. The defect is at most two, since the ordinary reduction has geometric automorphism group of order two at 3. Up to quadratic twist there is good ordinary reduction, giving a nonzero Frobenius trace of absolute value $\le2\sqrt3$ on $E[p]$ up to sign. Thus $\varepsilon_p$ is trivial at 3. Now $R_p(\mathrm{Frob}_3)=(-p/3)=-1$, again impossible.

Henceforth take $r$ to be one member of $S\setminus\{3,p\}$. Write
$$
                 M=\prod_{s\in S\setminus\{3,r\}}s,
             \qquad n=\prod_{s\in S}s .
$$
In particular $r\ge7$, $M\ge p$ and all primes dividing $M$ are at least 7.

## 2. Finite group coefficients in residue characteristic $\ell$

Let $s\mid n$, $G_s=\mathrm{PGL}_2(\mathbf F_s)$, $T_s=\mathbf F_{s^2}^\times/\mathbf F_s^\times$, $N_s=T_s\rtimes\langle c\rangle$ with $c$ conjugation in the basis $1,i$, $i^2=-1$. The character $R$ of $N_s$ is the Legendre symbol of the norm on $T_s$ and $R(c)=1$. We use the nonsplit torus in the standard frame at the cusp. An arbitrary nonsplit torus there is brought to this one by an upper triangular substitution: the upper triangular group acts transitively on the nonrational points of the projective line. Such a change only rescales a given nontrivial additive character $\psi$ of $U$ (the upper unipotent subgroup) and contributes units to a first-frequency functional. All arguments below apply to every $\psi$.

Work in an algebraically closed field of characteristic $\ell>p+1$ so group algebras are semisimple. Use the usual ordinary types and their reductions, which agree since $\ell\nmid |G_s|$. A local success means that the $R$-line of a type projects nontrivially to its $\psi$-line. The latter occurs once in each generic type used here.

For $s\mid M$, some *even* regular principal series $\pi_\alpha$, $\alpha^2\ne1$, succeeds. In the homogeneous model its $R$-line on $[x:1]$ is the function $\lambda(x^2+1)\alpha^{-1}(x^2+1)$, where $\lambda$ denotes the local Legendre symbol. Its unipotent coefficient is the sum of these values times $\psi(x)$. Write $F(u)=\sum_{x^2=u-1}\psi(x)$ for $u\in\mathbf F_s^\times$. If all the indicated principal coefficients vanished then
$$
                          F(u)-F(-u)=C\lambda(u).
$$
Indeed $\lambda\alpha^{-1}$ runs over the odd characters except $\lambda$. There are $u$ with $u-1$ a nonzero square and $-u-1$ a nonsquare. To see enough of these at once, if $s\ge11$ the number of pairs with $u-1$ and $-u-1$ both nonsquare is positive, as checked below. At such a pair $C=0$ and at a mixed pair $F(u)-F(-u)\ne0$. For $s=7$ one may use $u=1,3$ directly, which would require $\psi(x)+\psi(-x)=\pm1$ for $x\ne0$, impossible for order 7.

Here is a count valid uniformly. For $u\ne0,\pm1$, abbreviate $a=\lambda(u-1)$ and $b=\lambda(-u-1)$. One has $\sum a=\sum b=1-\lambda(-2)$ and $\sum ab=0$, since the full quadratic sum for $1-u^2$ is one. Thus the number of $a=b=-1$ is $(s-5+2\lambda(-2))/4$, and the number of $a=1,b=-1$ is $(s-3)/4$. Nonzero $\psi(x)+\psi(-x)$ follows from the odd order. At 3 the $R$-line in the Steinberg representation succeeds, since $\sum_x\lambda_3(x^2+1)\psi(x)=2$. We shall obtain this representation by using an old vector of a form unramified at 3.

At $s=r$ some finite cuspidal type $\pi_\theta$, $\theta:\mathbf F_{r^2}^\times/\mathbf F_r^\times\to\overline{\mathbf F}_\ell^\times$, $\theta^2\ne1$, $\theta(i)=1$, succeeds. Here are the details. For the finite models and character conventions see also P. Mercuri and R. Schoof, [*Modular forms invariant under non-split Cartan subgroups* (2020), §§2–5](https://reneschoof.github.io/mcom3503.pdf). By the character table, the restriction of a cuspidal type to $T_r$ is regular minus $\theta,\theta^{-1}$, so the quadratic torus weight occurs once. On that weight $c$ acts by $\theta(i)$. Indeed average the character at $ct$ against $\lambda(Nt)$ over $T_r$. It is zero when $Nt$ is square and $-2\theta(i)$ otherwise, which gives the assertion. The principal series contains $R$ exactly for even $\alpha$, the Steinberg representation contains it, and its quadratic twist does not. No one-dimensional character contains $R$. These facts follow also from the same homogeneous model, including the case $\alpha=1$.

To see that the cuspidal contribution cannot vanish, realize $I=\operatorname{Ind}_{N_r}^{G_r}R$ as sections on the conjugate pairs in the upper half-plane. Use representatives
$$
                     g_{x,y}=\begin{pmatrix}y&x\\0&1\end{pmatrix},
            \quad x\in\mathbf F_r,\quad y\in\mathbf F_r^\times/\{\pm1\}.
$$
Changing $y$ to $-y$ costs $R(c)=1$. The projection to the $\psi$-space of the delta section at the identity coset has radial support exactly $y=\pm1$. If no cuspidal $R$-line succeeded, this section after projection would be in the sum of the noncuspidal types by Frobenius reciprocity. More explicitly the map $I\to\pi$ takes the delta section to a generator of the $R$-line. All projections are semisimple here.

In the noncuspidal sum every radial function in this $\psi$-space is of the form
$$
             h(y)=\lambda(y)\sum_x\psi(x) f(y+x^2/y),\qquad y\ne0,
$$
for a function $f$ on $\mathbf F_r$. Indeed evaluate the translated homogeneous vector at $[0:1]$, obtaining up to character inversion $\alpha(y)^{-1}(\alpha\lambda)(x^2+y^2)$. Its unipotent Fourier projection realizes the corresponding coefficient. The same calculation applies to the dual model for matrix coefficients. For $\alpha=1$ the nontrivial frequency kills the trivial constituent. The vector obtained from the evaluation at $[0:1]$ after Fourier summation is a nonzero $\psi$-functional on each of these representations, and that functional has multiplicity one.

Expand $f(z)=\sum_t b_t\psi(tz)$. The constant vanishes after summing in $x$. Completing the square gives
$$
               h(y)=G(\lambda,\psi)\sum_{t\ne0}
                         b_t\lambda(t)\psi\big(y(t-1/(4t))\big).
$$
This provides an extension to $y=0$ whose additive spectrum is confined to $u$ with $u^2+1$ square. But a nonzero function supported on $y=\pm1$ away from zero has Fourier transform $A+B(\psi(u)+\psi(-u))$ with $B\ne0$, and this has at most two zeros. There are $(r+1)/2$ values with $u^2+1$ nonsquare, contradiction.

## 3. A central value for *each* prescribed cuspidal type

Take any regular even $\alpha_s$ at each $s\mid M$ with $\alpha_s^2\ne1$, and put $\alpha=\prod\alpha_s$, $\omega=\alpha^{-2}$. Fix **one** cuspidal type $\pi=\pi_\theta$ at $r$ with $\theta(i)=1$, represented unitarily in characteristic zero. For $M$ sufficiently large, independently of $r$, there is a newform $f$ of weight two, level $Mr^2$, character $\omega$ and finite $r$-type $\pi$, for which
$$
                        L(f\otimes\alpha,1)\ne0.                    \tag{1}
$$
Orders of local multiplicative characters in this section are prime to the pole $\ell$. We identify them with reductions via a fixed embedding, as in §2. We give details because a statement about an unspecified quadratic twist of $\pi$ would not suffice.

### 3.1. The vector valued Poincaré series

Use $\Gamma=\Gamma_0(M)$, and the finite unitary representation
$$
                \rho(\gamma)=\omega(d)\,\pi(\gamma\bmod r)
       \quad\left(\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\right).
$$
It is even at $-I$. On $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ the eigenvalues are $e(j/r)$, $j\in\mathbf F_r^\times$, all simple, $e(x)=\exp(2\pi i x)$. The full diagonal subgroup $D$ of $\mathrm{PGL}_2(\mathbf F_r)$ acts regularly on the labels of these lines. Fix a $D$-invariant vector $v$ of norm $\sqrt{r-1}$ and write it as $\sum_{j\ne0}v_j$ with $v_j$ unit vectors in the indicated lines. Denote by $P$ the weight-two Poincaré series with seed $e(z/r)v_1$:
$$
 P(z)=\lim_{u\downarrow0}\sum_{\gamma\in\Gamma_\infty\backslash\Gamma}
  (\mathrm{Im}\,\gamma z)^u(cz+d)^{-2} e(\gamma z/r)\rho(\gamma)^{-1}v_1,
 \qquad \Gamma_\infty=\langle -I,T\rangle .
$$
It transforms by $\rho$. With inner product linear in the first variable, write
$$
            \langle P(z),v\rangle=\sum_{\substack{m\ge1\\r\nmid m}}
                                     A_m e(mz/r).
$$
We claim
$$
         A_m=\mathbf1_{m=1}
                +O\left(\frac{2^{\nu(M)}m}{rM^{3/2}}\right)
                  \qquad ((m,Mr)=1),                              \tag{2}
$$
where $\nu(M)$ is the number of prime divisors.

For completeness, the off-diagonal terms are obtained by taking $c>0$, $M\mid c$, and $d$ running over units modulo $c$. Choose $ad-bc=1$ and form
$$
 K_c(m)=\sum_{d\bmod c}^{*}
 e\left(\frac{a+md}{rc}\right)\overline{\omega(d)}
       \left\langle \pi\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}v_1,
                     v_{m\bmod r}\right\rangle.
$$
Here $\pi$ is evaluated modulo $r$. The summand is unchanged by replacing the lift on either side by a translation, since the exponential cancels the two unipotent eigenvalues. In extracting the coefficient one may therefore unfold right translations of width one against the frequency $m/r$ after pairing with $v_{m\bmod r}$. The off-diagonal is
$$
             -2\pi\sqrt m\sum_{M\mid c,\ c>0}
                          \frac{K_c(m)}c J_1\left(\frac{4\pi\sqrt m}{rc}\right).
$$
Indeed $\gamma z=a/c-1/(c^2(z+d/c))$. Expanding the second exponential and integrating each $(z+d/c)^{-2-j}$ against the positive frequency gives the displayed Bessel series by the residue formula.

Write $c=r^b c_0$ with $(r,c_0)=1$. For $b=0$ choose $a,d\equiv0\bmod r$ by lifting the two inverse residues modulo $c$. The matrix coefficient becomes constant and the remaining twisted Kloosterman sum at $c_0$ has parameters $r^{-1}$ and $mr^{-1}$. If $b>0$, for each fixed choice of $d$ modulo $r^b$ take fixed lifts of $d$ and its inverse $a$ modulo $r^{b+1}$. The resulting matrix modulo $r$ depends only on this choice and on $c$, not on the unit modulo $c_0$. The exponential similarly separates by CRT and the parameters at $c_0$ are $r^{-b-1}$ and $mr^{-b-1}$. In either case, the estimate of [R2059 §1](R2059-uniform-independence-of-original-rotation-fields-and-intersections-of-division-towers.md) for $\omega$ of squarefree conductor $M$ gives
$$
                         |K_c(m)|\le r^b\tau(c_0)\sqrt{c_0}.
$$
Here the local multiplicative twist at a prime of $M$ has conductor one, both additive parameters there are units, and the matrix coefficients have modulus at most one. Using $|J_1(x)|\le x/2$, summing $\sum_b r^{-b}$ and $\sum_{M\mid c_0}\tau(c_0)c_0^{-3/2}\le 2^{\nu(M)}M^{-3/2}\zeta(3/2)^2$ proves (2). In particular the factor $1/r$ comes from the Bessel argument, with no loss from a sum over local types.

Here are details ensuring the weight-two limit. For $u>0$ the Poincaré series converges absolutely and can be unfolded. At any cusp, slash by an integral matrix taking infinity to that cusp. Use period $L=Mr$ on the right, which suffices since the inducing data and group conditions factor through reduction modulo $L$. For fixed $c>0$ the coefficients at frequency $a'/L$ involve lower units $d\bmod cL$. Before the common $c^{-2-2u}$ factor the finite sum is bounded by
$$
                    O_L\big(c_1\tau(c_2)\sqrt{c_2}\big),
$$
where $c=c_1c_2$, all primes in $c_1$ divide $L$, $(c_2,L)=1$. In fact fix $d$ modulo $Lc_1$ and make the top-left inverse lift modulo $Lc_1$ depend only on this choice. This fixes the matrix modulo $L$, all subgroup restrictions and the $L$-part of the phase. The remaining sum is classical Kloosterman at $c_2$ with first parameter a unit (the numerator of the seed frequency has no prime factors outside $L$). This bound is summable with $c^{-2}$. After translating the real variable, the common integral factor is the Fourier transform at $a'/L$ of
$$
       y^u z^{-2}|z|^{-2u} e(-1/(rc^2 z)),\qquad z=x+iy .
$$
For $y$ bounded away from zero, $0\le u\le1/2$, integration by parts twice bounds the integral by $O_L((1+|a'|)^{-2})$ uniformly on compact $y$-ranges. Thus passage to $u=0$ is legitimate, and the residue calculation gives only positive frequencies. The $c=0$ term if present is itself a positive seed. This proves holomorphy and cuspidality at every cusp, and also justifies using the width-one computation above.

### 3.2. Why contraction selects the stated type

A scalar contraction $h(z)=\langle P(z),v\rangle$ gives a form $h(rz)$ at $\Gamma_0(Mr^2)$ with character $\omega$. Indeed the subgroup of $\Gamma$ diagonal modulo $r$ is conjugate to this group under the change $z\mapsto z/r$. One must keep the full diagonal in the choice of $v$, even though only its determinant-one part acts on this connected analytic space.

Here is a precise verification. Write $\mathcal H=S_2(\Gamma_0(M)\cap\Gamma(r),\omega)$ with the finite $\mathrm{SL}_2(\mathbf F_r)$ action by slash and removal of $\omega(d)$. Equivalently use the left action by inverse slash. The map $\bar w\mapsto\langle P,w\rangle$ is an intertwining map from the conjugate type for the left action (or the corresponding right module for slash). Replace by a contragredient if using inverse action on both spaces. The types used are self-dual, and the $D$-invariant line corresponds to the $D$-invariant line under this identification. The target of this map on $\bar v$ lies in the subspace fixed by the diagonal part of $\mathrm{SL}_2$.

Use the standard newform decomposition of that fixed subspace after $z\mapsto rz$. It is generated by the old and new vectors of newforms of levels $Mr^j$, $j=0,1,2$, character $\omega$; at $M$ no old vector occurs by primitivity. Their $\mathrm{SL}_2$-span is an equivariant quotient of the direct sum of their local spaces $\Pi_{f,r}^{K(r)}$ for the principal congruence group $K(r)$. Indeed translate by $\operatorname{diag}(r,1)$ at $r$ and restrict to the determinant-one component, keeping the given newvectors at the other primes. This sends the full diagonal invariant vectors to precisely the classical old and new spaces: conjugating a matrix replaces $(b,c)$ by $(b/r,rc)$, so full diagonal invariance at $r$ is $K_0(r^2)$ invariance in the original model. Equivalently these are the translates $f(r^i z/r)$, $0\le i\le2-j$. These are the usual local newvector and full-level identifications, also used in R2059 §2. Project the original intertwiner onto that span by a finite equivariant splitting before lifting to the direct sum. Its value at $\bar v$ is unchanged, because the span contains every diagonal-fixed vector under consideration.

For $j<2$ the local space has only spherical or Steinberg finite constituents. At $j=2$ a cuspidal finite constituent can only come from the depth-zero supercuspidal representation with that type. Among the finite irreducibles of $\mathrm{PGL}_2(\mathbf F_r)$, restriction to $\mathrm{SL}_2(\mathbf F_r)$ can intertwine $\pi$ only with $\pi$ or its quadratic determinant twist. This follows by induction from the index-two subgroup $\mathrm{PSL}_2$ and Frobenius reciprocity. If the two are distinct, the restriction of $\pi$ is irreducible and the intertwiner to the other is scalar after identifying the two underlying spaces. It carries the full $D$-fixed line to the quadratic $D$-line of the other space, **not** to its fixed line. One may not drop this latter component solely by projecting to the determinant-one diagonal. On the analytic component it represents exactly the quadratic twist of the other newform. To verify this directly, the quadratic $D$-line is obtained from the invariant vector by the operator
$$
              \sum_{b\bmod r}\lambda(b)
                  \begin{pmatrix}1&b\\0&1\end{pmatrix}.
$$
The action of the full diagonal on this vector is quadratic by conjugating the sum, and it is nonzero on the Whittaker basis. The corresponding scalar series is a nonzero Gauss factor times $\sum_m\lambda(m)a_m(f)e(mz/r)$. This is the desired twist, with level and character unchanged and local type $\pi$. The same computation treats the case of a self-twist of the local type: all endomorphisms upon restriction are generated by the identity and a quadratic intertwiner, so the two possible vectors give a form and its twist, both of the prescribed type. This proves that $h(rz)$ is a linear combination of newforms of exactly the claimed type. In particular the argument does not claim that the two different full-group types have the same first coefficient on an $R$-line.

### 3.3. The central value

For each such newform, twisting by $\alpha$ gives trivial central character of conductor $(Mr)^2$. At $s\mid M$ the two inertial characters are $\alpha_s$ and its inverse and the local root number is $\alpha_s(-1)=1$. At $r$ the depth-zero cuspidal pair has root number $-\theta(i)=-1$. In the latter formula the inducing character on the unramified quadratic extension takes a uniformizer to $-1$ by the central character, and the finite Gauss sum on $\mathbf F_{r^2}$ with trace additive character is $r\theta(i)$: group by trace, using that the trace-zero line is $i\mathbf F_r$ and the other trace lines have equal sums. This gives the formula by the unramified quadratic induction rule for local epsilon factors. A quadratic determinant twist of the type also has this sign because $Ni=1$. All local Euler factors at $Mr$ are trivial. The archimedean sign is $-1$, so the global sign is positive.

The weight-two central Mellin formula now gives
$$
       L(h(r\,\cdot)\otimes\alpha,1)
             =2\sum_{(m,Mr)=1}\frac{A_m\alpha(m)}m e^{-2\pi m/(Mr)}
             =2e^{-2\pi/(Mr)}+O(2^{\nu(M)}/\sqrt M)
$$
by (2), since dividing its error by $m$ leaves a sum bounded by $O(2^{\nu(M)}(rM^{3/2})^{-1})$ times $\sum_{m\ge1}e^{-2\pi m/(Mr)}\ll Mr$. This tends uniformly to two since every prime factor of $M$ is at least seven. Thus (1) holds for at least one form of exactly the selected type.

## 4. Contradiction at the actual pole

First choose the local types of §2 successful at a fixed pole and cusp, and lift them to characteristic zero. For the resulting prescribed types let $f$ be as in §3 and put $g=f\otimes\alpha$. The [Kato rank-zero theorem (*p-adic Hodge theory and values of zeta functions of modular forms*, 2004, §14)](https://www.numdam.org/item/AST_2004__295__117_0/) gives $A_g(\mathbf Q)$ finite. We recall why the successful finite-type calculation gives a contradiction for this particular rational source.

Use the projective full $n$-marking with group $\mathcal G=\prod_{s\mid n}G_s$, retaining all determinant components. All right translations are over $\mathbf Q$. There is a rational degeneracy morphism to $X_0(n^2)$ from the two transverse cyclic directions, giving the cyclic isogeny between the two neighbours through the marked middle curve. After forgetting excess level in the target, choose the direction convention giving differential $g(z/n)\,dz/n$ at the standard cusp. If $3\in S$, the target form is taken at its original level $(Mr)^2$ by the old inclusion into level $n^2$. The $\mathcal G$-span on the full union of the pullback is the tensor of the given finite types at $Mr$ and, if present, $\operatorname{Ind}_B^{G_3}1=1\oplus\mathrm{St}$ at 3. This is the full-level newvector construction, using $\operatorname{diag}(s,1)$ at each place and the same matrix conjugation as in §3.2.

There is a $\mathcal G$-stable integral lattice obtained by spanning the translates of the indicated pullback over the local integers at $\ell$. To see integrality, its expansion at the standard cusp has integral coefficients with first coefficient one in $T=q^{1/n}$. On the other determinant components the same construction has such an expansion at a cusp on each, since the split diagonal fixes the vector and realizes all determinants. The $q$-expansion principle on the smooth full-level model, equivalently testing poles along every irreducible component of its smooth special fibre, gives integrality throughout. Every translate is therefore integral. Projection to the Steinberg component at 3 when present preserves integrality and the first coefficient, since the removed trivial component has no nontrivial unipotent frequency. The resulting lattice has irreducible generic fibre and irreducible reduction, by $\ell\nmid|\mathcal G|$ and the ordinary character theory in nonmodular characteristic. On this reduction the first Fourier functional at the standard cusp is nonzero and equivariant for a nontrivial unipotent frequency at each place. Its nonvanishing at any other full cusp follows by translation (the group is transitive on all full projective cusps on the union). These frequency spaces have multiplicity one, so the functional on the tensor of the $R_s$-lines is nonzero by the selected local successes. The choices in §2 are for that one actual cusp, where the relative position of the normalizer and the additive character is specified.

Let $\mathcal N=\prod N_s$ and $\mathcal N_0=\ker(\prod R_s:\mathcal N\to\{\pm1\})$. The actual projective Galois image in the chosen marking lies in $\mathcal N_0$. The tensor line above is fixed by this subgroup. The projector onto it has integral group-algebra coefficients (all denominators are units at $\ell$). It follows that a linear combination of pullbacks averaged over $\mathcal N_0$ has integral expansion with first coefficient a unit at the actual Tate cusp.

More explicitly, for each translated rational morphism to $X_0((Mr)^2)$ above take the sum over $\mathcal N_0$ of the Abel images based at the rational cusp infinity and project to $A_g$. The result at the actual marked point is rational and therefore torsion. Its result at the marked cusp is torsion by Manin–Drinfeld. Thus the abelian logarithm of their difference vanishes. Pairing with the differential and making linear combinations gives the zero integral for the averaged differential just constructed. This argument uses all determinant components and requires no descent of one individual marked cusp to $\mathbf Q$.

Finally $n\mid-v_\ell(J)$ and $\ell\nmid n$, so after an unramified extension the Tate parameter $T=q_E^{1/n}$ has valuation at least one and the roots of unity are present. A quadratic splitting twist does not affect the projective marking. The formal integral of a differential $(a_1+a_2T+\cdots)dT$ with integral coefficients and $a_1$ a unit is nonzero there: $m v_\ell(T)-v_\ell(m)>v_\ell(T)$ for $m\ge2$ and $\ell$ odd. This contradicts the vanishing. It closes the proof of the theorem.
