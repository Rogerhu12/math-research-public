# Principal idèles evaluated at their own shallow poles of the original curve

**Status and scope.** Proven for every actual original nonsplit-normalizer quotient field, with no class-number-one or CM-companion assumption in §§1–2. Sections 3–5 construct the stated rational-invariant families with all mod-$\ell$ representations surjective for $\ell>37$; §5 needs just one added deep pole and preserves prescribed original local data. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC. The 14127-character mother source bd380a1894d3351bb33e6fcf8cdb1d371752e2c2 and its complete 23459-character extension 0c8b62d1f3530fa4cc5f7c376edbde8301e950fb were read by root and independently checked by height and kummer. Root checked the full odd-inertia/sign argument of R1318 §1 used to list all original candidate fields. The 44181-character extension 9af208902359596423e1ac63afa64ca0999ebfde, including all of §§4–5, was read in full by root, height and kummer; each checked the simultaneous trace conditions, principal idèles, exact pole orders and local approximation.

Let $E/\mathbf Q$ be non-CM. Suppose that at $P=p^h$, $p>37$, $h\ge1$, its actual image is in the normalizer of a nonsplit Cartan, with imaginary quadratic quotient field $k$. The prime $p$ is unramified and inert in $k$. Use the local orientation of [the doubled-character theorem](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md), write $O=\mathcal O_{k,p}$, and choose a trace-zero unit $\eta$ in this unramified quadratic order. Let $J=j(E)$, let $n_s=-v_s(J)>0$ be the true pole orders and write
$$
 b_s=v_p(n_s),\qquad S=\{s:h\le b_s<2h\},\qquad e_s=2h-b_s .
$$
Every pole has $b_s\ge h$, differs from $p$, and is unramified in $k$. At split poles $s\equiv1\bmod P$, and at inert poles $s\equiv-1\bmod P$. These last statements follow from the true Tate line: in the split case the Frobenius is in the Cartan and acts on a primitive vector by a rational scalar, forcing scalar multiplication and hence $s=1\bmod P$; in the inert case the outer trace vanishes, forcing $s=-1\bmod P$. Quadratic twists multiply the entire Frobenius matrix by a common sign. Let
$$
 U_s=\ker\big((\mathcal O_k/s)^\times\xrightarrow{x\mapsto x\bar x}
                            \mathbf F_s^\times\big),\qquad
 L_s:U_s\twoheadrightarrow \mathbf Z/p^{e_s}
$$
be a fixed choice of cyclic residue logarithm at each $s\in S$, using a fixed first prime over each split $s$. Under this ordering the element with first coordinate $y$ is $(y,y^{-1})$.

We give a test on norm-one principal idèles involving the leading unit of $J$ at the primes at which the element is *not* a unit. In particular the following characterization holds for every field $k$ as above. Suppose that the only shallow pole is split, is called $r$, satisfies $r\equiv1\bmod P^2$, and has $b_r=h$. If $\mathfrak r=(\pi)$ is the chosen prime over $r$, put $x=\pi/\bar\pi$ at the first completion $k_{\mathfrak r}=\mathbf Q_r$. The residue unit
$$
                 B=\overline{J^{-1}x^{-n_r}}\ \in\mathbf F_r^\times
                                                                               \tag{1}
$$
is a $P$th power. For each $0\le j\le h$ one has
$$
       B\in(\mathbf F_r^\times)^{p^{h+j}}
          \quad\Longleftrightarrow\quad
                         \pi^{12}\equiv1\bmod p^{h+j}O .                       \tag{2}
$$
Here $\pi$ is viewed at the unique place over $p$ on the right. Additional poles satisfying $p^{2h}\mid n_s$ impose no conditions, regardless of their number or size. The criterion with a generator of a genuine ideal power works in every ideal class and is stated below. It does not assert that the generator of that power is primitive modulo $p^2$.

## 1. The principal identity with several ramified uniformizers

Let $I$ be a subset of the split poles $r\in S$ such that $r\equiv1\bmod P^2$ and $b_r=h$. For each $r\in I$, prescribe a first prime $\mathfrak r$ as above. Let $\alpha\in k^\times$ have norm one and principal fractional ideal
$$
                    (\alpha)=\prod_{r\in I}
                              (\mathfrak r/\bar{\mathfrak r})^{m_r},
                  \qquad m_r\in\mathbf Z.                                      \tag{3}
$$
In particular $\alpha$ is a unit at $p$ and at every nonlisted finite prime. We neither allow valuations at $p$ nor drop their terms from an arbitrary principal idèle. If $I$ is a singleton and $\mathfrak r^m=(\pi)$, one may take $\alpha=\pi/\bar\pi$, $m_r=m$, including when $p\mid m$. At the first completion above $r$ put $x_r=\alpha_{\mathfrak r}$ and
$$
            B_r=\overline{J^{-m_r}/x_r^{n_r}}\ \in\mathbf F_r^\times .
$$
The bar on this expression means reduction of an $r$-adic unit; it is distinct from field conjugation. There is a solution $y_r\in\mathbf F_r^\times$ to
$$
           B_r y_r^{n_r}\ \in(\mathbf F_r^\times)^{P^2},                       \tag{4}
$$
and $L_r(y_r,y_r^{-1})\bmod P$ is independent of this choice. Write
$$
  v_s=(y_s,y_s^{-1})\quad(s\in I),\qquad v_s=\alpha\bmod s\quad(s\in S\setminus I).
$$
One has $\alpha^{12}\equiv1\bmod P$ in the oriented $p$-adic embedding, and there are units $c_s\in(\mathbf Z/p^{e_s})^\times$ independent of $\alpha,I$ such that
$$
  \boxed{\ \sum_{s\in S}p^{h-e_s}c_s L_s(v_s)=
                 -\,\frac{\alpha^{12}-1}{P\eta}\pmod P.\ }                    \tag{5}
$$
Norm one makes the right side rational modulo $P$: conjugation of $(\alpha^{12}-1)/P$ is its negative modulo $P$. All coefficients in (5) refer to the same curve, level and fixed local orientations. In the five fields with the actual CM companion, they are exactly those of [the ordinary contact computation](R2119-one-doubled-ray-character-on-all-ordinary-contacts-and-actual-shallow-poles.md), source 82aa369a1f041a6e2958b982b1894d8c362f66c4, once its signs for principal units are used. The reference CM character has unramified unit action away from $p$ after its twelfth power, so division by it makes no change to these coefficients.

Here are the local details. For a prime $r\in I$, the original $p$-adic representation at the pole is a quadratic sign times the Tate representation with period $t_r$ satisfying $v_r(t_r)=n_r$ and $t_r J\equiv1\bmod r$. The last fact follows from $j(t)=t^{-1}+744+\cdots$. The period is in $\mathbf Q_r^\times$, since the split Tate curve is an at most quadratic twist with the same invariant and the inverse $j$-series is defined over $\mathbf Q$. The sign will disappear in twelfth powers. On $E[P]$ the decomposition group at a split $r$ lies in the nonsplit Cartan. After stripping the Tate sign it still does. The roots-of-unity Tate line is fixed pointwise since $r=1\bmod P$. A primitive vector of this line is a unit of $O/P$ under the Cartan marking. Thus multiplication by any such local Cartan element fixes the full rank-two module. This gives $t_r\in(\mathbf Q_r^\times)^P$: in the Tate uniformization a lift of the second generator is a $P$th root of $t_r$, and $\mu_P$ is already local. This proves that $B_r$ is a $P$th power in $\mathbf F_r^\times$, for any positive, zero or negative $m_r$, using $P\mid n_r$. The cyclic quotient $\mathbf F_r^\times/(\mathbf F_r^\times)^{P^2}$ has order $P^2$ exactly, since $P^2\mid r-1$. Exponentiation by $n_r$ has kernel of order $P$ there because $v_p(n_r)=h$. It maps onto the $P$th powers there, and the solutions of (4) consequently define a unique class of $y_r$ modulo $P$th powers. This proves existence and the asserted independence.

For $y_r$ lifted to a local unit, the local Artin element at $x_r/y_r$ fixes the $P^2$th root of $t_r$. We recall the exact tame calculation to cover arbitrary $m_r$. For a local field with residue size $r$, containing $\mu_D$ for $D=P^2$ coprime to $r$, write $t=\varpi^n u$ and $z=\varpi^m v$ with units $u,v$. With arithmetic normalization the Kummer character of $t$ on $\mathrm{Art}(z)$ is, up to simultaneous inverse convention, the residue symbol of $(-1)^{mn}u^m/v^n$ of order $D$. Indeed two units give trivial pairing because roots of a unit give an unramified extension; uniformizer against a unit gives its Frobenius residue power $(r-1)/D$, and the reversed pair is its inverse by alternation. For odd $D$ the uniformizer paired with itself gives one, also because it is the norm of its $D$th root. These properties give the displayed formula by bimultiplicativity and $-1$ is a $D$th power. Only the kernel is used here, so the reciprocity convention does not change the test. Taking $t=t_r,z=x_r/y_r$ reduces $t_r^{m_r}/z^{n_r}$ to $B_r y_r^{n_r}$, hence gives one by (4). Also $\mu_{P^2}$ itself is fixed locally since $P^2\mid r-1$. The indicated local element therefore acts by a common sign on the full $E[P^2]$. This is a statement about the Tate action at the very prime ramifying in the doubled character.

Use the genuine diagonal character $a_E:G_k\to(O/P^2)^\times$ of R2118 (1)–(3), and set $b=a_E^{12}$. Its local value on $\mathrm{Art}_{\mathfrak r}(x_r/y_r)$ is one by the preceding calculation. Its values at conjugate local Artin elements are conjugate in $O/P^2$. On local units at each non-$p$ prime its norm is one, since the cyclotomic character is unramified there. On $\mathrm{Art}_{\mathfrak r}(x_r)$ the norm is also one modulo $P^2$ since its determinant before taking the twelfth power is $r^{m_r}=1\bmod P^2$. Thus the two places of $r$ in (3) give equal, not inverse, contributions: replacing a place conjugates its local character, and at the same time the local argument is inverted. The combined value is exactly the product on the two paired units $(y_r,y_r^{-1})$. All other places away from $p$ outside $S$ have unit argument and give one. At $p$, the restriction of $a_E$ to inertia over a tame index-$12$ extension is the Lubin–Tate character in its fixed orientation, at the *doubled* modulus, by the finite-flat comparison in R2118. R2118's arithmetic Artin normalization therefore gives $b(\mathrm{Art}_p(\alpha))=\alpha^{-12}$. The imaginary place contributes nothing.

Explicitly normalize $c_s$ by requiring $p^{h-e_s}c_sL_s(v_s)$ to be the negative sum of $\log b/(P\eta)$ on the local units comprising $v_s$. R2118 gives order $p^{e_s}$ on each residue inertia and no wild part. At split primes the two terms on $(y,y^{-1})$ reinforce each other by a factor two; at inert primes $p\nmid s-1$ and the norm-one subgroup contains the whole $p$-Sylow. This proves that the defining $c_s$ are units. The finite-unit factors all lie in $1+PO$, including the paired units substituting for $x_r$; their product is $\alpha^{12}\bmod P^2$ by the principal idèle identity. This first proves $\alpha^{12}\equiv1\bmod P$ without any initial logarithm at $\alpha$. Taking the logarithm of this last product in $1+PO$ proves (5), including its sign. No class number or CM lift is required for (3)–(5).

## 2. Tests at a single pole and in a matrix of split poles

If $I=S=\{r\}$ and $\mathfrak r^m=(\pi)$, choose $\alpha=\pi/\bar\pi$ and its first local value $x$. For $0\le j\le h$, (4) and cyclicity of the residue multiplicative group give
$$
 \overline{J^{-m}x^{-n_r}}\in(\mathbf F_r^\times)^{p^{h+j}}
     \quad\Longleftrightarrow\quad
              L_r(y_r,y_r^{-1})\equiv0\bmod p^j.
$$
By the unit coefficient in (5), the right side is equivalent to $\alpha^{12}\equiv1\bmod p^{h+j}O$. Here $\pi\bar\pi=r^m\equiv1\bmod P^2$, thus $\alpha^{12}\equiv\pi^{24}\bmod P^2$. Moreover $\pi^{12}\equiv1\bmod P$. To verify this additional normalization without taking a square root of a congruence, use the single principal element $\pi$ at the *original* modulus $P$. At any non-$p$ place the unit inertia of $a_E^{12}$ vanishes modulo $P$. At its only nonunit place, the original Tate representation after removing the common sign is trivial at level $P$ as proved above, so here also $a_E^{12}$ gives one modulo $P$. At $p$ its value on this unit is $\pi^{-12}$. The principal product gives the assertion. Consequently $\pi^{12}+1$ is a unit at $p$, making the conditions on $\pi^{24}$ and $\pi^{12}$ equivalent. This proves (2) and its analogue for any ideal power as specified. If there are further shallow poles and their $L_s(\alpha\bmod s)$ vanish then the argument is identical.

More generally select any number of elements satisfying (3), even several with different $I$. Compute for each its row of residue values $L_s(v_s)$ and the forced right side in (5). One single vector of unit coefficients must solve the whole system, with the indicated powers of $p$ attached to its entries. A failure of consistency or a forced nonunit coefficient excludes the original level. In the five-field case this can be stacked with all the ordinary-contact equations for the same marking and the same residue orientations. For example at $h=1$, if there is a unique shallow pole and its diagonal entry $L_r(y_r,y_r^{-1})$ is nonzero, its coefficient is determined uniquely by (5). The special-fibre entry $\mathrm N(b_q)/\delta$ at every split ordinary contact with $v_p(\pi_q-\bar\pi_q)=1$ can then be calculated from arithmetic residue data by (2) of the companion. The assertion concerns this norm ratio, not a choice of either of its square roots or an individual torsion isomorphism.

Here is a direct forcing consequence over an arbitrary fixed imaginary quadratic $k$ in which $p>37$ is inert, without a class-number assumption. Fix a list of other permitted shallow primes, all unramified in $k$ and prime to $p$. There are infinitely many principal split primes $r$ with $r\equiv1\bmod P^2$ and a generator $\pi$ such that
$$
  \pi^{12}\equiv1\bmod P,\quad \pi^{12}\not\equiv1\bmod p^{h+1},
       \qquad \pi/\bar\pi\equiv1\bmod s\quad\text{at every listed }s .
$$
Indeed in $k$ prescribe $\pi\equiv1+P\eta\bmod P^2$ at $p$, and $\pi\equiv1$ at every listed rational prime, taking for $\eta$ the residue of an integral trace-zero $p$-unit. Its norm is $1\bmod P^2$. Prime ideals in that principal ray class have such generators and infinitely many have degree one (the degree-two count up to norm $X$ is $O(\sqrt X)$). When an arbitrary generator replaces the prescribed one it differs by a unit in $\mu_6$ or $\mu_4$ or by a sign, whose twelfth power is one and whose norm-one residue has trivial $p$-power logarithms. Fix a positive $n$ with $v_p(n)=h$ and let $x=\pi/\bar\pi$ in the first completion at $r$. Impose the ordinary rational local condition $v_r(J)=-n$ and $\overline{J^{-1}/x^n}=1$. It is a nonempty open subset of $\mathbf Q_r$ since $v_r(x)=1$; weak approximation also permits independent rational conditions away from $r$. For any true original curve of this quotient field and level in this open set, at least one further shallow pole outside the listed set must occur and must have $L_s((\pi/\bar\pi)\bmod s)\ne0$. Otherwise all terms on the left of (5) vanish, while its right side is nonzero from the prescribed generator. Other genuine poles of arbitrarily high $p$-depth do not help. This conclusion is conditional on the actual quotient field and level; no existence of an exceptional elliptic curve in those opens has been assumed.

## 3. A simultaneous application with the original candidate fields varying

Fix a nonzero squarefree integer $D$ (allow $D=1$) and a nonempty finite set $\mathcal P$ of primes $p>37$. Put $L=\prod_{p\in\mathcal P}p$. There is an effective choice of distinct odd primes $r_i\nmid6DL$ and nonzero residues at these primes with the following property. Write $R=\prod_i r_i$. For **every** positive integer $b$ coprime to $6DLR$, put $C=R^L b^{L^2}$. For all integers $a$ coprime to $C$ in the residue classes specified below (their dependence on $b$ is explicit), every elliptic curve over $\mathbf Q$ with
$$
                           J=1728+D(a/C)^2                              \tag{6}
$$
has full mod-$\ell$ image for every $\ell>37$. The points in (6) have nonintegral rational invariant and thus cannot be CM. The numerator may have arbitrary further prime factors, and $b$ may have arbitrarily many distinct prime factors. Both $D$ and $\mathcal P$ are allowed to be chosen anew in the construction. When $\mathcal P$ is a singleton the marks have pole order $2p$, and all unmarked poles have order divisible by $2p^2$. The proof eliminates each possible quotient field using its own marked pole.

We first specify the finite list. The two-division discriminant character of any elliptic curve with this nonspecial invariant is the square class of $J-1728$, hence is $D$: the identity $c_6^2=(J-1728)\Delta$ is valid over $\mathbf Q$. [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) gives that all odd primes ramifying in any original imaginary Cartan field ramify in this two-division sign field. The ramification at two can be left unrestricted. Consequently it suffices, for each $p\in\mathcal P$, to list all imaginary quadratic $k$ unramified outside the primes dividing $2D$ and in which $p$ is inert (in particular unramified). The count is finite, for such $k$ is determined by a signed squarefree radicand supported there. For $D=1$ the list allowing only possible odd ramification dividing $D$ is understood in the same way. The necessity of inertness comes from the actual original local classification. The usual large-prime reduction to the nonsplit normalizer for a non-CM rational elliptic curve is exactly the one used by R1318. We do not need to realize every field allowed by this preliminary list.

Order the resulting pairs as $(k_i,p_i)$, retaining separate pairs for the same prime or same field. Let $F$ be the multiquadratic compositum of these fields and $\mathbf Q(\sqrt D)$ (with the latter trivial when $D=1$). For each pair we will find a distinct rational prime $r_i$ split completely in $F$, with $r_i=1\bmod L^2$, and a chosen generator $\pi_i$ in $k_i$ of one prime above $r_i$, satisfying
$$
\begin{split}
 &\pi_i^{12}\equiv1\bmod p_i,\qquad \pi_i^{12}\not\equiv1\bmod p_i^2,\\
 &\alpha_i:=\pi_i/\bar\pi_i\text{ is a }p_i\text{th power modulo every prime of }
                       k_i\text{ above } r_j,\quad j\ne i .                      \tag{7}
\end{split}
$$
If the entire list is empty, use one arbitrary prime $r_1\nmid6DL$ as a denominator mark, with no condition on a local unit, and go directly to the last paragraph. At least one pole of exact order $2L$ is needed in that case as well.

Here are the field and modulus compatibilities for (7). Suppose the earlier pairs have been served. Set
$$
  F'=F(\mu_{L^2}),\qquad
  K=F'\big(\alpha_j^{1/p_j}:j<i\big).
$$
Then $K/F$ is Galois. It is even normal over $\mathbf Q$: each conjugate of an earlier $\alpha_j$ is itself or its inverse, and all the roots of unity are in $F'$. Its largest abelian intermediate extension over $F$ is $F'$. To prove this, the kernel over $F'$ embeds in a product of groups of $p_j$th roots by taking the ratio of a chosen root and its translate. On the part for any one prime $p$, conjugation by a lift from $\operatorname{Gal}(F'/F)$ acts by that cyclotomic scalar, since all the radicands lie in $F$. There is an element whose scalar differs from one modulo $p$: $F$ is multiquadratic, so its intersection with the cyclic field $\mathbf Q(\mu_p)$ has degree at most two. Thus the commutator contains the entire $p$-part of the kernel, independently for each $p$. The quotient $F'/F$ is abelian, proving the claim.

In $F$ prescribe a ray modulo $L^2$ and all earlier rational primes $r_j$. At every $r_j$ prescribe a generator $\beta\equiv1$ modulo every prime above $r_j$. Over $p=p_i$ choose one place $w$, and require $\beta\equiv1+p\eta_i\bmod p^2\mathcal O_{F_w}$ there, with $\eta_i$ an integral trace-zero $p$-unit of $(k_i)_p$. At every other $w'$ over $p$ prescribe $1\bmod p^2$. At every prime above every other $\ell\mid L$ prescribe $1\bmod\ell^2$. These are ordinary integral congruences after taking an integral representative of $\eta_i$ modulo $p$. If necessary a representative $\beta$ can be chosen totally positive at all real places without changing the prescribed residues. Let $R_F$ be the corresponding ray class field, using also the real places if present, and choose the ray automorphism given by the principal ideal of such a $\beta$. On $F'$ its action must be trivial wherever the restriction is defined: $R_F$ contains $F'$ because the cyclotomic character of an ideal prime to $L$ is its absolute norm modulo $L^2$, trivial on the prescribed principal congruence kernel. Our element has absolute norm $1\bmod L^2$. Indeed at $p$ its first-order contribution is $\operatorname{Tr}_{F_w/\mathbf Q_p}(\eta_i)=0$, and the other specified local contributions are one; at other $\ell\mid L$ this is immediate. For the relative norm to $k_i$ the first order is instead $[F_w:(k_i)_p]\eta_i$, which is nonzero modulo $p$ since this degree is a power of two. These assertions remain valid if another square class entering $F$ ramifies over $p$; using modulus $p^2\mathcal O_{F_w}$ gives precisely the required rational precision.

Since $R_F\cap K=F'$, that ray automorphism and the identity of $K/F$ have a common lift to $R_F K$. Chebotarev over $F$ gives infinitely many primes for this pair of restrictions. We can choose a prime ideal $\mathfrak P$ of residue degree one, since the degree greater than one primes up to norm $x$ are $O_F(\sqrt x)$ and the desired Frobenius set has positive density among all prime ideals of $F$. Discard the finitely many ramified and previously used primes. Its rational prime $r_i$ splits completely in $F$, since $F/\mathbf Q$ is Galois. The ray condition gives a generator $\beta_i$ of $\mathfrak P$ with all the prescribed residues. Take $\pi_i=\mathrm N_{F/k_i}\beta_i$. This generates a prime of norm $r_i$ in $k_i$. The preceding norm calculation gives both the $p_i$-adic conditions in (7) (the multiplier 12 is a unit), and $r_i\equiv1\bmod L^2$. It also gives $\alpha_i\equiv1$ at the earlier primes. The identity on $K$ supplies the opposite round of conditions: every earlier $\alpha_j$ is a $p_j$th power at the new $r_i$. Normality over $\mathbf Q$ makes this true at all places above its rational prime. This proves the induction, with each field and character attached to its own actual local test. All choices are effective by search for prime ideals with prescribed ray and finite radical splitting, with Chebotarev giving termination; there is no claim of a practical bound for the modulus.

At $r_i$ use the completion of the *chosen* prime of $k_i$. Here $x_i=\alpha_i=r_i/\bar\pi_i^2$ has valuation one. Choose $t_i$ in the residue field with $t_i^2=D$, possible because $r_i$ splits in $\mathbf Q(\sqrt D)$. With $C_i=C/r_i^L$ require
$$
                 a\equiv C_i\,\bar\pi_i^{\,2L}/t_i\pmod{r_i}.                    \tag{8}
$$
This is a nonzero residue and makes $\overline{J^{-1}x_i^{-2L}}=1$, since the leading term of $J$ at $r_i$ is $D a^2/(r_i^{2L}C_i^2)$. One congruence per rational prime suffices, even when many fields are on the list. The Chinese remainder theorem supplies infinitely many $a$ obeying (8) and $(a,C)=1$, for instance imposing $a=1\bmod\ell$ also at the prime divisors $\ell$ of $b$. The pole orders are exactly $2L$ at each $r_i$, and multiples of $2L^2$ elsewhere in the denominator: $(D,C)=1$ and $(a,C)=1$ ensure that the denominator is precisely $C^2$. Thus any exceptional $\ell>37$ divides $2L$ by the Tate criterion and is one of the listed primes. Its quotient field occurs in its finite list by R1318, so there is an index $i$ with $(k_i,p_i)=(k,\ell)$. Apply §1 with $h=1$, $I=\{r_i\}$ and $\alpha=\pi_i/\bar\pi_i$. The shallow poles for this prime are exactly all the marked $r_j$. At the distinguished pole (8) makes $L_{r_i}(y_i)=0$, and (7) kills the other shallow entries. But $\alpha^{12}\not\equiv1\bmod p_i^2$, since $r_i=1\bmod p_i^2$ and $\pi_i^{12}\equiv1\bmod p_i$ is nontrivial at the next precision. This contradicts (5). In the empty-list case each candidate had already been ruled out by inertness and R1318, and the one marker still excludes primes outside $\mathcal P$.

This use of the polar row allows arbitrary new denominator support in $b$. Its costs are the prescribed self residues and the higher valuations at that new support. The general equation (5) also handles original curves for which other shallow primes remain present: those primes must be included as actual columns, whatever their number.


## 4. Shared shallow poles, including prescribed prime powers

The marker count in §3 can be reduced while retaining the original quadratic sign and every candidate Cartan field. It is possible to specify higher powers as well. For a finite nonempty set $\mathcal P$ of primes $p>37$, fix $h_p\ge1$, put $P_p=p^{h_p}$ and now put $L=\prod_{p\in\mathcal P}P_p$. Let $\mathcal K_p$ be the finite list in §3 for a chosen squarefree $D\ne0$. Take any integer $t\ge1$. The following effective construction gives $t$ rational primes, shared by *all* the pairs $(p,k)$, with a certificate that can be computed on every eligible choice of leading units. When
$$
                          P_p^{\,t}>\#\mathcal K_p
                       \qquad(p\in\mathcal P),                           \tag{9}
$$
some choices simultaneously exclude every listed level $P_p$. All primes $\ell>37$ outside $\mathcal P$ have full residual image on every member of the construction, independently of these choices. In particular if all $h_p=1$, (9) yields surjectivity at every prime $>37$, and $t=1$ suffices whenever $\#\mathcal K_p<p$ for all listed primes. If all the lists are empty we still take $t\ge1$.

In the compositum $F$ of $\mathbf Q(\sqrt D)$ and the candidate fields, choose in succession rational primes $r_i\nmid 6DL$ split completely in each of the following number fields: $F(\mu_{L^2})$, the normal closure over $\mathbf Q$ of the ray class field of $F$ modulo $L^2\prod_{j<i}r_j$, and the normal closure of
$$
         F(\mu_{L^2})\big(\alpha_{j,k}^{1/P_p}:
                    j<i,\ p\in\mathcal P,\ k\in\mathcal K_p\big).
$$
The last field is defined recursively below. The identity Frobenius of their finite Galois compositum imposes all these splitting conditions together. Chebotarev gives infinitely many choices and searching primes by splitting and ray principality terminates. If $F=\mathbf Q$, use a narrow or an ordinary ray and take a positive generator; either way $r_i=1\bmod L^2$ is imposed explicitly.

Choose a prime $\mathfrak R_i$ of $F$ above $r_i$. By ray principality there is an integral generator $\beta_i$ of this prime, congruent to one modulo $L^2\prod_{j<i}r_j$. For each candidate $k$ define $\pi_{i,k}=\mathrm N_{F/k}\beta_i$ and $\alpha_{i,k}=\pi_{i,k}/\bar\pi_{i,k}$. Then $\pi_{i,k}$ generates the single prime $\mathfrak r_{i,k}=\mathfrak R_i\cap k$ since the relative residue degree is one. Its absolute norm is $r_i$, and it is one at both the $p$-adic modulus $p^{2h_p}$ and every earlier residue modulus $r_j$. This assertion remains valid for ramified places of $F$ over primes dividing $L$: multiplication of all conjugates preserves the ideal $p^{2h_p}\mathcal O_F$, whose contraction is $p^{2h_p}\mathcal O_k$. For $j<i$, the local residue of $\alpha_{j,k}$ at all primes above $r_i$ is a $P_p$th power by splitting of the radical field. For $i<j$, the residue of $\alpha_{j,k}$ at all primes above $r_i$ is one by choice of the ray. These two statements assure that *both directions* of all off-diagonal entries in (5) vanish for every candidate. The argument only uses identity ray classes, even when $\mathcal K_p$ has many fields.

Set $R=\prod_{i=1}^t r_i$, let $b>0$ be any integer coprime to $6DLR$, and put $C=R^Lb^{L^2}$ and $C_i=C/r_i^L$. For $J=1728+D(a/C)^2$ with $\gcd(a,C)=1$, the marked pole orders are $2L$ and the other pole orders are multiples of $2L^2$. Define the actual local leading units
$$
 U_i=\overline{J^{-1}r_i^{-2L}}
       =\overline{C_i^2/(Da^2)}\in\mathbf F_{r_i}^{\times}.
$$
Restrict initially to $U_i\in(\mathbf F_{r_i}^{\times})^L$. The exact residue set being counted is
$$
          \mathcal U=\prod_i
          (\mathbf F_{r_i}^{\times})^L/(\mathbf F_{r_i}^{\times})^{L^2}.
$$
Each local factor is cyclic of order $L$. Under reduction modulo $P_p^2$ power classes its image is
$$
          G_{i,p}=(\mathbf F_{r_i}^{\times})^{P_p}
/(\mathbf F_{r_i}^{\times})^{P_p^2},
                 \qquad |G_{i,p}|=P_p ,
$$
and $\mathcal U\simeq\prod_{p\in\mathcal P}\prod_iG_{i,p}$ by the Chinese remainder theorem in each cyclic residue group. No choice of logarithms is needed for this isomorphism. Every element of $\mathcal U$ has a representative realized by an integer $a$ in (6). Indeed representatives of the form $u_i=s_i^{2L}$ map onto the whole local quotient since it has odd order. As $D$ is square in $\mathbf F_{r_i}^{\times}$, choose $a\equiv C_i/\sqrt{Du_i}\bmod r_i$. At primes dividing $b$ take $a$ a unit. Chinese remaindering gives infinitely many $a$ for each tuple and each permitted $b$.

For each $(p,k)$ record the single vector
$$
     v_{p,k}=\left(
       [\,\bar\pi_{i,k}^{-4L}\bmod\mathfrak r_{i,k}\,]_{G_{i,p}}
                         \right)_{1\le i\le t}.                         \tag{10}
$$
Its entries lie in the specified groups since $P_p\mid L$. A simultaneous change to the conjugate prime and conjugate generator gives the same rational residue, after transport of the residue field; multiplication of a generator by a unit is also immaterial since its order divides $6$ or $4$ and it is a $P_p^2$th power. If the original curve at $p$ admits a nonsplit Cartan normalizer at level $P_p$ with quadratic field $k$, take the principal element $\alpha_{i,k}$ separately for each $i$ in (5). At every other marked pole its entry is zero, and unmarked pole orders are all divisible by $P_p^2$. Its value on the right of (5) is zero since $\pi_{i,k}\equiv1\bmod P_p^2$. The coefficient $c_{r_i}$ is a unit, as $v_p(2L)=h_p$. Formula (4) with $m_{r_i}=1$ therefore requires the leading residue to be a $P_p^2$th power. At $\mathfrak r_{i,k}$ write $x=\pi_{i,k}/\bar\pi_{i,k}=r_i/\bar\pi_{i,k}^{\,2}$. The leading residue in (4) is exactly
$$
     \overline{J^{-1}x^{-2L}}
                 =U_i\,\bar\pi_{i,k}^{4L}\bmod\mathfrak r_{i,k}.
$$
Consequently the projection of the tuple of $U_i$ to $\prod_iG_{i,p}$ must equal (10). This argument does not presume a class number one field, or any independence of unknown coefficients for different curves: one nonzero coefficient remains in each separate principal equation.

Let $a_p$ denote the number of **distinct** vectors (10) as $k$ ranges over $\mathcal K_p$; it is zero for an empty list. The exact proportion of elements of $\mathcal U$ certified by this test to exclude *every* listed level equals
$$
                          \prod_{p\in\mathcal P}
                               (1-a_p/P_p^t).                          \tag{11}
$$
This counts rejection by the necessary vector condition (10); a tuple coinciding with such a vector does not assert the existence of a curve with that exceptional field. Formula (9) gives positivity, and even for larger lists the decidable condition $a_p<P_p^t$ suffices. At each mark the selected tuple already makes the marked leading unit a full $L$th power. Thus the freedom used by (11) occurs after imposing all the leading-unit first-layer power conditions; the normalized Tate parameter differs from $J^{-1}$ by a principal unit, on which the $L$th power map is bijective at $r_i\nmid L$. Any exceptional prime $\ell>37$ must divide the exact pole order $2L$ by the Tate condition, proving the residual assertion outside $\mathcal P$. For $h_p>1$, the test at $p$ excludes the prescribed depth and all greater depths. Lower nonsplit depths at that $p$ remain possible. The bound on the marker count, the proportion (11), and the CRT realization all allow arbitrarily many further actual poles of unbounded depth as specified above.


The depth condition on the unmarked poles can be removed entirely when their support is specified *before* choosing the marks. More precisely, start with an arbitrary rational parameter $a_0/b_0$ in lowest terms, $b_0>0$, and $J_0=1728+D(a_0/b_0)^2$. Prescribe open neighborhoods of this parameter at finitely many finite places and at the real place, if desired. With the same $t$ in (9), one can realize every vector of $\mathcal U$ by a new parameter $a/(b_0R^L)$ in these neighborhoods. Its invariant has exactly the original poles of $J_0$, with their original orders, together with the $t$ new poles of order $2L$. Every rejection in (11) still holds. Neither $b_0$ nor its prime divisors are restricted in advance. Additional arbitrary local congruences compatible with the indicated neighborhoods can be imposed in the same way.

Indeed carry out the construction of the $r_i$ with the additional rational factor $\operatorname{rad}(b_0)$ in every ray modulus, omitting the finitely many places of approximation from the choices of the new $r_i$. It follows that $\beta_i\equiv1$ and therefore $\alpha_{i,k}\equiv1$ at every prime over $b_0$, including when $F$ ramifies at that rational prime. At a non-$p$ old pole of shallow order for a candidate level, the local argument in (5) is a unit reducing to one. The corresponding term is zero, regardless of that pole's actual depth or splitting type. At an old pole of smaller depth than required for the alleged level, the pole order already contradicts the original Tate condition. If the alleged exceptional prime is itself an old pole, its required potential good reduction already fails. Thus in every remaining case the principal equations at all marks have exactly the same singleton entries as in (10). This reasoning places no condition on the old leading units. For instance the old poles may all have order $2L$ and their number may be arbitrarily large.

At each new $r_i$, use $C_i=b_0R^L/r_i^L$ in the preceding CRT prescription. Choose a fixed positive modulus $M$ supported at the primes of $b_0$ and of the prescribed finite neighborhoods, with sufficiently large exponents. Impose $a\equiv a_0 R^L\bmod M$. This preserves $\gcd(a,b_0)=1$ and makes the new parameter arbitrarily close at those places; it may preserve an arbitrarily chosen finite number of digits of each old leading unit. In particular the old poles retain their actual orders, even if they divide $6D$. Outside $b_0 R$ the new invariant is integral. The nonzero residues at $r_i$ preserve $\gcd(a,R)=1$. Chinese remaindering gives a whole progression with step $MR$ for $a$, so the parameter's real step is $M/(b_0 R^{L-1})$. The new split primes can be taken arbitrarily large, making this step smaller than any prescribed real interval. The same poles and local residue quotient are used for every vector. If only full residual images for all primes $>37$ are sought and the marked order may be chosen, take a single prime $p_*>37$ larger than the number of imaginary quadratic fields unramified outside $2D$, put $L=p_*$ and take $t=1$. One extra pole then suffices, while the test at this pole uses the residual unit *after* it has passed the $p_*$th power condition. The original curve with invariant $J_0$ was used only to specify its sign, pole orders, and neighborhoods.


## 5. One deep pole for all fields while preserving the original local data

For any finite nonempty set $\mathcal P$ of primes $p>37$ and **any prescribed integers** $e_p\ge2$, put $B=\prod_{p\in\mathcal P}p^{e_p}$. Let $D$ be any signed squarefree nonzero integer and let $a_0/b_0$ be any rational number in lowest terms, $b_0>0$. Starting from $J_0=1728+D(a_0/b_0)^2$, one can add just **one** pole of order $2B$ and preserve every other pole and its order. All elliptic curves with the resulting invariants have full residual image at every prime $\ell>37$. At the new prime $r$ the full action on $E[p^{e_p}]$ is scalar, up to the common quadratic Tate sign, for **every** $p\in\mathcal P$. The denominator $b_0$, its number of prime factors, the orders at the old poles and the size of the lists of candidate quadratic fields are unrestricted. One can in addition prescribe arbitrarily close approximation of $a_0/b_0$ at any finite set of places, including the real place. Infinitely many different $r$ and infinitely many rational invariants occur. These assertions are effective by search. They do not require assumptions on class numbers or on the uniformity problem.

Use the same list $\mathcal K_p$ and the same multiquadratic field $F$ as in §4. For each $k\in\mathcal K_p$, choose an algebraic integer $\eta_k\in k$ of trace zero which is a unit above $p$. For instance take the square root of the signed squarefree radicand of $k$. This is a unit at $p$ because $p$ is unramified and inert in this candidate. Put
$$
         z_p=\sum_{k\in\mathcal K_p}\eta_k,\qquad
         w_p=(1+p z_p)/(1-p z_p)\in
                    (\mathcal O_F\otimes\mathbf Z_p)^\times.
$$
The empty sum is zero. Complex conjugation sends $z_p$ to $-z_p$, so $w_p$ has absolute norm one. In the trivial field with all lists empty this is also true. For each $k\in\mathcal K_p$, the relative trace $\operatorname{Tr}_{F/k}(z_p)$ equals $[F:k]\eta_k$. Indeed a different quadratic character is nontrivial on $\operatorname{Gal}(F/k)$, and summing its values there gives zero. The two-power degree $[F:k]$ is a unit at $p$. In particular this trace remains nonzero modulo $p$ for *each* candidate, regardless of how many occur. The sum and all congruences take place in the original $\mathcal O_F\otimes\mathbf Z_p$, including when some other quadratic subfield ramifies at $p$. The calculation at $p^2$ is
$$
       \mathrm N_{F/k}(w_p)
              \equiv 1+2p[F:k]\eta_k\bmod p^2
                        (\mathcal O_k\otimes\mathbf Z_p).                \tag{12}
$$
This follows by multiplication over the relative conjugates. Absolute norm one at the *higher* modulus $p^{e_p}$ is the reason for using the fraction defining $w_p$.

Choose a ray of principal ideals of $F$ as follows. Specify a generator congruent to $w_p$ modulo $p^{e_p}\mathcal O_F$ for all $p\in\mathcal P$ and congruent to one modulo every prime over each rational prime $s\mid b_0$ outside $\mathcal P$. Integral representatives and a single generator in these residues exist by CRT. Include positivity at the real places if needed. In the ray class of its ideal there are infinitely many prime ideals of rational residue degree one. In fact ray class Chebotarev gives positive density among prime ideals of $F$, whereas the primes of residue degree greater than one of norm at most $X$ number $O_F(\sqrt X)$. Avoid the places of approximation and the finitely many primes dividing $6Db_0B$ or the discriminant of $F$. Choose such a prime ideal with an integral generator $\beta$ in the specified residues and rational norm $r$. Since $F$ is Galois, $r$ splits completely in $F$. Positivity ensures $\mathrm N_{F/\mathbf Q}\beta=r$ if $F$ has real places. For all $p\mid B$, the absolute norm of the prescribed residue is one modulo $p^{e_p}$, so $r\equiv1\bmod B$. For each candidate $k$ of $p$ the generator
$\pi_k=\mathrm N_{F/k}\beta$ has ideal a single prime of $k$ over $r$, and satisfies by (12)
$$
              \pi_k\equiv1\bmod p,\qquad
              \pi_k^{12}\not\equiv1\bmod p^2.                          \tag{13}
$$
At every prime over $b_0$ outside $\mathcal P$ it is one modulo that prime. At an old pole of residue characteristic $s\in\mathcal P$, the chosen residue $w_s$ is one modulo $s$, yielding the same assertion. The opposite $p$-adic CM orientation conjugates (13) and still has the strict failure there.

Let $C=b_0 r^B$. Choose integers $a$ prime to $C$ and put $J=1728+D(a/C)^2$. In addition to the prescribed local approximations choose $a\bmod r$ so that
$$
     U=\overline{J^{-1}r^{-2B}}
        =\overline{b_0^2/(Da^2)}
                     \in(\mathbf F_r^\times)^B .                       \tag{14}
$$
For example take $a=b_0/\sqrt D\bmod r$, which gives $U=1$. Here $r$ splits in $\mathbf Q(\sqrt D)$. More generally any square $B$th power may be selected. As in §4, at the old fixed primes impose $a\equiv a_0r^B\bmod M$ with $M$ a sufficiently divisible integer supported there and at the prime divisors of $b_0$. The CRT gives a progression of real step $M/(b_0r^{B-1})$ for the parameter, which gives the prescribed archimedean approximation by taking $r$ large. Then the old poles and their orders coincide with those of $J_0$. The only additional pole is $r$, with order $2B$. Even if no real neighborhood was requested the construction gives infinitely many parameters. The Tate parameter $t_r\in\mathbf Q_r^\times$ with invariant $J$ satisfies $t_r/J^{-1}\in1+r\mathbf Z_r$ by inversion of the integral $j$ series. By (14), its valuation and unit residue are both compatible with a $B$th root in $\mathbf Q_r$; principal units are $B$-divisible because $r\nmid B$. Also $\mu_B\subset\mathbf Q_r^\times$. Thus the split Tate curve has all of $E[B]$ rational over $\mathbf Q_r$. For the actual curve with this invariant, the action on $E[B]$ at the entire decomposition group is by its quadratic twisting sign. In particular every asserted level at each marked prime passes this local scalar test to the prescribed, arbitrarily large precision.

We now exclude the residual prime globally, using the decomposition group at this *deep* pole rather than ramification there. Any potential exception $\ell>37$ divides the true pole order $2B$, hence is a prime $p\in\mathcal P$. Its normalizer field $k$ occurs in $\mathcal K_p$. Apply the genuine doubled diagonal character $a_E^{12}:G_k\longrightarrow(\mathcal O_k/p^2)^\times$ from R2118 at the **residual** level, after identifying the unramified quadratic coefficient rings in the actual orientation. This character only requires the original level $p$. If $p$ were an old pole, potential good reduction at $p$ already gives a contradiction. Otherwise the principal idèle attached to $\pi_k$ has the following values under the character.

- At $p$ it is the unit $\pi_k$. The finite-flat doubled local comparison, followed by the twelfth power killing its bounded tame ambiguity, gives $\pi_k^{-12}$ in the arithmetic Artin convention of §§1–2. This is different from one by (13).
- At the two places over $r$, the complete decomposition group acts on $E[p^2]$ by the quadratic Tate sign just verified. The linear diagonal coefficient of a scalar matrix is that scalar, and its twelfth power is one. This applies both to the nonunit argument at the distinguished place and to the unit argument at its conjugate. There is no shallow inertia coefficient at $r$ in this argument.
- At any actual old shallow pole $s\ne p$, the argument is congruent to one modulo the local prime over $s$. The inertia values of the doubled twelfth power have $p$-power order at that place, by the exact shallow conductor theorem. Their restriction to the pro-$s$ principal units is trivial. At every other finite place outside $p,r$ the argument is a unit and the doubled twelfth power is unramified. There is no nontrivial archimedean factor for the imaginary quadratic field $k$.

Their product contradicts global reciprocity for the principal idèle. If $\mathcal K_p$ is empty, the exception is already excluded by the original field classification. This proves the claimed uniform full residual image for the constructed invariants. In particular all poles, old as well as new, may have orders divisible by $B$ and pass the local scalar test at these prime powers when the inputs at the old poles were initially chosen that way. The proof does not pass from local scalar action to a global decomposition of $E[p^2]$; the character used is only its diagonal coefficient, whose multiplicativity follows at double depth from the original nonsplit Cartan level.

For a nonspecial initial $J_0$ this approximation can also preserve the Galois modules of an actual specified curve $E_0$ at finitely many specified places, to any fixed finite torsion level $m$. Indeed use a fixed rational quadratic twist of the family $y^2=x^3-3t x-2t$, $t=J/(J-1728)$, which specializes at $J_0$ to a model of $E_0$. Locally at any finite place the $m$-torsion of this smooth characteristic-zero family is finite étale. Over the finite Galois local splitting field of the initial torsion, its finitely many simple points have disjoint neighborhoods in which they lift uniquely for every sufficiently close value of $J$, by the implicit function theorem. Their coordinates are permuted in the same way by Galois, since their neighborhoods can be chosen equivariantly. Continuity of the group law and uniqueness in disjoint neighborhoods show that their sums lift the original sums. The same conclusion for the Weil pairing follows by continuity into the fixed finite group of roots of unity. Thus the symplectic local $G$-modules agree, including when the local residue characteristic divides $m$. No approximation is asserted at the new prime by the initial curve. Its scalar action instead comes from the explicit split Tate calculation at (14).


## Inputs and original-curve quantifiers

The only local representation input is the actual doubled-character and tame-conductor theorem [R2118](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). The field list in §3 uses the actual order-four inertia argument in [R1318 §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md): at an odd prime ramifying in the Cartan quotient, an order-four geometric inertia element acts as a transposition on the nonzero two-torsion, so that prime ramifies in the two-division sign field. The Kummer and ray-class compatibility needed in the construction is proved explicitly in §3; its remaining existence input is the prime-ideal theorem in ray classes and Chebotarev, as presented in [Lenstra–Stevenhagen, *Primes of degree one and algebraic cases of Čebotarev’s theorem*, Theorem 2 and the following discussion](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1991d/art.pdf). The resulting families impose real local unit conditions on the original rational invariant. Their surjectivity does not assert the absolute uniformity conclusion for all non-CM rational invariants.
