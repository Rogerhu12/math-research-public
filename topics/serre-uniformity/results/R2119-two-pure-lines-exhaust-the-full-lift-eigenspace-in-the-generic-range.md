# The two pure lines exhaust the genuine lifted eigenspaces in the Hu–Wang range

Keep the hypotheses for the last assertion of [the theorem on coincidences of all normalizer systems](R2119-all-normalizer-system-coincidences-and-the-two-possible-lift-degrees.md). Explicitly, let $p>37$, $h=(p-1)/2$. Use either

* a globally absolutely irreducible ordinary system from $A_d$ or $B_{d-1}$ with nonsplit local representation, or
* a nonordinary system, with the paired labels $A_d,B_d$.

Write $L$ for its unique pure eigenline in $P_{p-1}$, of degree $d$, and $\iota$ for the Frobenius permutation of the lifts in $\mathscr D$.

**Theorem (proved).** The entire simultaneous eigenspace for the system on functions on $\mathscr D$ is
$$
                              L\oplus\iota^*L .                   \tag{1}
$$
In particular there is just one line of either Frobenius sign. The system occurs in the common annihilator of the inert CM traces on Frobenius-invariant functions if and only if all those traces vanish on $L$. This is a necessary test for the system to occur on [the angular edge](R2119-the-unsmoothed-angular-edge-on-supersingular-lifts-and-the-normalizer-curve.md).

We use the published graded upper bound of Hu–Wang as in [the full lift theorem](R2119-hu-wang-rigidity-for-the-first-lift-systems-on-the-entire-lift-set.md). Our approach to the local commutators and the separation of the two families of powers is inspired by C. Tang (2026), [*On the self-extensions of the mod $p$ Jacquet–Langlands correspondence over $\mathbf Q_p$*](https://arxiv.org/abs/2611.24405), §§3–5. We give the needed arguments below, including the calculation of the two nonzero slopes. We need no identification of the definite global representation with a particular local Jacquet–Langlands representation, no duality assumption on it, and no theorem from that preprint.

By the preceding two-step bound we need only exclude a leading term of degree
$$
           D=\begin{cases}p+1-d&\text{ordinary},\\
                            p-d&\text{nonordinary}
               \end{cases}
$$
when $d+2<D\le p-1$. Thus $2\le d<h$ throughout the proof.

## 1. The maximal tame level representation

Take a sufficiently large finite coefficient field $F$ of characteristic $p$, containing $\mathbf F_{p^2}$ and the eigenvalues. We may extend scalars at the finite levels at the end. Put
$$
    U=U_D^1/Z_D^1,\qquad \Lambda=F[[U]],\qquad I=\ker(\Lambda\to F),
    \qquad H=\mathbf F_{p^2}^{\times}\subset\mathcal O_D^\times.
$$
Here the letter $D$ in the quaternion notation $U_D^i$ refers to the local division algebra as in the full lift theorem. Use $H$ embedded by Teichmüller lifts and let $\alpha(u)=u^{p-1}$ for one residue embedding. Let $\Pi$ be the genuine simultaneous eigenspace in the smooth definite automorphic functions at the original maximal tame level with trivial adelic central character, allowing all levels at $p$. It is a smooth admissible representation of the multiplicative group of the local division algebra. The functions giving the pure line embed into it by the torsor identification of the full lift theorem. Write $M=\Pi^\vee$ for the compact linear dual, with the usual contragredient action.

We first show directly that $M$ is infinite-dimensional. The compact dual $P$ of all the smooth functions in question before imposing the eigenvalues is finite free over $\Lambda$. In fact the adelic space at infinite $p$-level, modulo the center, is a finite union of compact $U$-orbits. It has finite quotient by $U$ by the finite class set. The stabilizers are trivial. To see this, a rational quaternion defining a stabilizer can be rescaled by a rational scalar to be integral and invertible locally at every finite place in the conjugate maximal order. Its norm then equals one by positivity. The unit group of this definite order is finite, and its elements have orders prime to $p$, since their eigenvalues have degree at most two over $\mathbf Q$. The projective image in the pro-$p$ group $U$ is therefore trivial. This proves the assertion on $P$ by dualizing the functions on each orbit.

Let $\mathbb T$ be the compact commutative algebra given by the closure of the good Hecke image on $P$ in its finite-level quotients. Equivalently take the inverse limit of the finite images, whose transition maps are surjective. The eigencharacter specifies a local factor $R$ of this algebra by the compatible idempotents cutting out that character. At any initial level where the system is absent take the zero idempotent. These idempotents are compatible by the Artinian decomposition and the quotient maps. The corresponding module $P_R$ is a nonzero direct summand over $\Lambda$, hence finite free over this local algebra $\Lambda$. With $\mathfrak m$ the maximal ideal of $R$, one has
$$
                   M=P_R/\overline{\mathfrak m P_R}.
$$
This follows by dualizing the simultaneous eigenvalue condition. All finite levels here may be taken normal at $p$ so that the local actions and projections are compatible.

If $M$ were finite-dimensional, lifts of a basis would generate $P_R$ over $R$. Indeed they generate all its finite-level quotients by the ordinary Nakayama lemma and their $R$-span is compact. If there are $t$ generators, $\operatorname{End}_R(P_R)$ satisfies the alternating polynomial identity of degree $t^2+1$. Each of its elements lifts to an endomorphism of $R^t$ preserving the presentation kernel, and alternating multilinearity on the free matrix module of rank $t^2$ proves that identity. The free $\Lambda$-action embeds $\Lambda$ in this endomorphism algebra.

Yet $\Lambda$ satisfies no such identity. For any finite length choose elements of $U$ such that all products in distinct permutation orders are distinct. For each two orders the condition of equality modulo center is a proper algebraic condition on representatives in the quaternion algebra. Indeed put two entries in opposite relative order equal to a pair of elements of $U_D^1$ which do not commute even modulo center, and put every other entry equal to one. Such a pair exists since $U_D^1$ is open in a noncommutative algebra and a commutator in its center would have norm one, hence would be one. Finitely many proper algebraic conditions cannot exhaust a nonempty $p$-adic open set. The chosen products remain distinct in some finite quotient of $U$, so their alternating sum is nonzero in its group algebra. This contradiction proves the infinite-dimensional assertion.

## 2. The initial graded bound with multiplicity one

The global and local hypotheses were checked in the theorem on all normalizer systems, §4. The auxiliary tame pullback and the identification of the residual ideal in §3 of the full lift theorem apply to all of $\Pi$ at once, since the pullback is injective at every $p$-level and compatible with the local action. We use [Y. Hu and H. Wang, *On some mod $p$ representations of quaternion algebra over $\mathbf Q_p$* (2024), Theorem 6.14, Definition 6.13, Proposition 6.1](https://arxiv.org/pdf/2201.01464). The graded module $\operatorname{gr}_I M$ is a quotient of sums of
$$
                     \chi^{-1} F[y,z]/\mathfrak a(\chi)
$$
as in the preceding theorem. Surjectivity passes from the compact dual of the auxiliary representation to this graded quotient since the augmentation powers map onto the corresponding powers. Here $y,z$ have characters $\alpha,\alpha^{-1}$. In the ordinary case the two $\chi$ are $\alpha^{\pm d}$ and the ideal is $(yz)$. In the nonordinary case the four are $\alpha^{\pm d}$ and $\alpha^{\pm(d+1)}$, and the adjacent-character rule removes one variable at each character.

Every $H$-character in $M/IM$ has multiplicity at most one. In fact we prove here that every $V_a$ of even weight $2\le a\le p-1$ has genuine good eigenspaces of dimension at most one for the raw action $A_a(\ell)$, including at ordinary split and reducible systems. The assertion about $M/IM$ follows because its dual occurs in $\Pi^{U_D^1}$, the genuine eigenfunctions on framed special curves by the torsor description. A central-trivial frame character corresponds to the special weight $(p-1)m$, with $m$ taken modulo $p+1$ and possibly replaced by $-m$ according to the embedding. As in §3 of the theorem on all normalizer systems, reduce to $1\le m\le h$ for the systems in question, then to $V_a$ for $a=p+1-2m$. The only change to the operators in this passage is a fixed cyclotomic twist.

At $a=p-1$ the assertion is the evaluation isomorphism with $S_{p-1}$ and the prime-to-$p$ expansion test. For $2\le a\le p-3$ there is an exact Hecke sequence
$$
  0\longrightarrow S_{a+2}\xrightarrow{\ \mathrm{Ha}\ } S_{a+p+1}
     \xrightarrow{\ g\mapsto g/\beta\ } V_a\longrightarrow0 ,
$$
where $\mathrm{Ha}$ denotes the Hasse invariant to distinguish it from the group $H$. Indeed $\beta_C=\ell\beta$ converts the raw quotient action to $T_\ell$ on the middle term, and multiplication by $\mathrm{Ha}$ commutes with all good $T_\ell$ by expansions. The kernel follows from simplicity of the supersingular zeros and the fact that $\mathrm{Ha}$ is a unit at the cusp. Surjectivity follows by dimension as in [the pure-powers theorem](R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts.md), or by the evaluation sequence there with complementary weight $2-(a+2)=-a$. At the supersingular elliptic points the allowed coefficients have exactly the same frame condition in weights $a+p+1$ and $a$ since $\beta$ is nonzero.

The possible systems of $V_a$ are the systems on $M_a$ with multiplier $\ell$ and on the transpose of $S_b$, $b=p+1-a$, with multiplier $\ell^a$, by the complementary evaluation theorem. At all ordinary systems of $V_a$ the two inertia characters are $\{\omega,\omega^a\}$, including the boundary cases. On the kernel of the displayed sequence the inertia characters are either $\{1,\omega^{a+1}\}$ or of strict niveau two. Thus the kernel is absent at any such ordinary system, and the localization of the middle term maps isomorphically to the one on $V_a$. The prime-to-$p$ expansion test applies to that middle term. Indeed its weight $a+p+1$ lies strictly between $p$ and $2p$, and theta vanishing forces division by $\mathrm{Ha}$, leaving weight $a+2\le p-1$ where a cusp form killed by theta is zero. This gives the ordinary assertion.

At a nonordinary system of $V_a$ the two alternatives from $M_a$ and $S_b$ are disjoint. In fact their respective niveau-two exponent pairs are $\{p+a,1+pa\}$ and $\{p(a+1),a+1\}$ modulo $p^2-1$, by the same inertia description as in the theorem on coincidences. If only the modular subspace contributes, the prime-to-$p$ expansion test gives multiplicity one for the common eigenline. If only the quotient contributes, pass to $V_b$ by the linear isomorphism
$$
              V_b\longrightarrow V_a,\qquad
                    g\longmapsto \beta^{a-1}g(x^\varphi)
$$
of [the complementary bracket theorem](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md), §4. It intertwines $A_a(\ell)$ with $\ell^{a-1}A_b(\ell)$. On that side only the modular subspace contributes, by the same two alternatives with their roles exchanged. This proves the multiplicity claim also in the quotient case.

Since the graded module is generated in degree zero, a single copy for each $\chi$ suffices in the Hu–Wang surjection. In positive degrees its source therefore consists of two sequences of powers of $y$ and two of $z$. For $y$ they start from generator characters
$$
                  \alpha^{-d},\quad \alpha^{d+\epsilon},
        \qquad \epsilon=0\text{ ordinary},\quad
               \epsilon=1\text{ nonordinary}.                      \tag{2}
$$
For $z$ the characters are their inverses. At each fixed degree the two $y$ characters are distinct, and likewise the two $z$ characters. If a nonzero linear relation holds among the four powers at any positive degree, multiplication by $y$ kills the $z$ terms and conversely. Thus every sequence involved with nonzero coefficient terminates at that degree or the next, by independence of the distinct characters on each side. A quaternionic uniformizer exchanges the two collections. By infinite dimensionality, at least one sequence of each variable continues indefinitely. Beyond some degree all surviving sequences are independent. We will show that both on each side continue indefinitely.

## 3. Two relations in the completed group algebra

Choose $H$-eigenvector lifts $Y,Z$ of $y,z$ in $I$. By [Hu–Wang, Proposition 2.5, (2.6), Theorem 2.6 and §2.3](https://arxiv.org/pdf/2201.01464), $\operatorname{gr}_I\Lambda$ is the enveloping algebra of the three-dimensional graded Heisenberg Lie algebra with generators $y,z$ in degree one and central bracket in degree two. Thus it is the free associative algebra on $y,z$ modulo their two double brackets. Consequently in the complete algebra
$$
         [Y,[Y,Z]]=R_1,\qquad [Z,[Y,Z]]=R_2                         \tag{3}
$$
where the $R_i$ can be chosen as series of words of length at least four, of respective $H$-characters $\alpha,\alpha^{-1}$. The commutators in (3) are associative-algebra commutators. To see the presentation, the symbols generate, so the free completed algebra on $Y,Z$ maps strictly onto $\Lambda$. Express each double bracket starting in degree four, projecting onto its character. The resulting two relations generate the closed kernel, by successively removing the lowest homogeneous part of a relation using the graded presentation.

In $R_2$ the coefficient $c$ of $Y^p$ is nonzero. Otherwise setting $Z=0$ produces a quotient $F[Y]/Y^{p+1}$ of $\Lambda$. Indeed the only pure $Y$ word allowed in $R_2$ up to degree $p$ is $Y^p$, and none is allowed in $R_1$ in degrees four through $p$. But the abelianization of $U$ has exponent $p$. For clarity write the local order as $\mathcal O_{\mathbf Q_{p^2}}+\Pi_D\mathcal O_{\mathbf Q_{p^2}}$ with $\Pi_D^2=p$ and conjugation by $\Pi_D$ acting by Frobenius. In the radical filtration of $U$, odd successive quotients are the additive residue field and even ones are the residue field modulo $\mathbf F_p$. Commuting layers one and $n-1$ surjects additively onto layer $n$ for every $n\ge2$. For even $n$ the leading differences are $a^p b-b^p a$, spanning the trace-zero line which maps onto the quotient. For odd $n$ they are $a(b-b^p)$, spanning the field. Completeness gives the assertion on the closed commutator subgroup, since the first quotient is elementary abelian. In any continuous commutative finite quotient of $\Lambda$ every augmentation element therefore has $p$th power zero. This contradiction proves $c\ne0$.

## 4. Separating the two sets of powers

We give a filtered argument for use both on a sufficiently deep power $I^n M$ and on $IM$. Suppose $N$ is such a power with its filtration indexed from zero and the graded module is a direct sum of copies of $F[y]$ and $F[z]$ with generator characters, all generators in degree zero. Choose eigenvector lifts $e_i$ and $v_j$ of the respective generators, so
$$
                     Y^k e_i,\quad Z^k v_j\qquad(k\ge0)
$$
are a filtered topological basis. The closed spans will be called the first and second spaces. We show that the generators can be chosen to make both spaces stable under $\Lambda$.

First arrange $Ze_i$ in the first space and $Yv_j$ in the second. Both start in filtration at least two by the graded description. Remove their components in the unwanted space in degree $m\ge2$ by changing the respective generators by combinations of $Z^{m-1}v_j$ and $Y^{m-1}e_i$. The corrections can respect the characters. The change of basis on the old images starting in degree two affects only degree at least $m+1$. Repeating and taking the limit gives the desired property.

If the splitting is still not stable, let $b\ge2$ be the minimum shift from an input basis vector of degree $k$ to a nonzero component in the opposite space in degree $k+b$, under $Z$ on the first space or $Y$ on the second. The main shifts, by $Y$ in the first space and $Z$ in the second, are exact by the basis choice. A word of length $t$ taking a vector to the opposite space increases its degree there by at least $b+t-1$, since a change of space is required at least once.

Consider a minimal shift for $Z Y^k e_i$. For $k=0$ the choice of generators excludes it. For $k\ge2$ apply the first relation in (3) to $Y^{k-2}e_i$ and solve for $Z Y^k e_i$. The other cubic terms have a $Y$ on the left of $Z$, so after changing spaces at $Z$ there is at least one shift of size at least two in place of one. Thus they cannot contribute in degree $k+b$ in the opposite space. Longer words cannot contribute there either. For $k=1$ solve the second relation in (3) for $Z^2Y e_i$. The opposite component of degree $b+1$ of $ZY e_i$ would contribute nontrivially in degree $b+2$ after $Z$. Its first-space portion has degree at least three, so cannot contribute there. In the other two cubic terms the rightmost $Z$ already maps $e_i$ into the first space in degree at least two. They too cannot change spaces in time to contribute in degree $b+2$. The longer words again do not contribute. This is a contradiction. Interchanging the variables excludes the other possibility and proves the splitting.

For sufficiently large $n$ the description of $I^nM$ at the start of this section holds by §2. If there is just one infinite $y$ sequence, its lifted first space has a single generator $e$. By characters, $Z$ sends $Y^k e$ to terms of degrees at least $k+p$ there. Indeed the increase is positive and congruent to $-1$ modulo $p+1$. Now the left side of the second relation in (3) on $e$ has degree greater than $p$, and the right side has the nonzero leading term $cY^p e$. Thus both $y$ sequences are infinite, and both $z$ sequences as well. By §2 they are independent in every positive degree. We may now apply the splitting just proved to $N=IM$.

## 5. The two nonzero slopes and exclusion of the higher degree

In the first space of $IM$ label the two generators $e_0,e_1$ so that their characters are those of (2) multiplied by $\alpha$. Their filtration degree in $M$ is one. Work for a moment in the indexing of $IM$ where they have degree zero. Define
$$
             a_0=p-2d-\epsilon,\qquad a_1=2d+\epsilon-1 .
$$
Here $a_0+a_1=p-1$ and both lie between $2$ and $p-3$ under the current restriction $d+2<D\le p-1$. The $H$-characters imply
$$
        ZY^k e_i=C_i(k)Y^{k+a_i}e_{1-i}
                         +\text{terms of degrees at least } k+p .   \tag{4}
$$
Indeed the shift to the other generator is $a_i$ modulo $p+1$, and the shift on the same generator is $-1$ modulo $p+1$.

The coefficient at shift $a_i+2$ on $Y^k e_i$ in the first relation in (3) gives
$$
                     C_i(k)-2C_i(k+1)+C_i(k+2)=0.
$$
Any word of length at least four involving $Z$ pays at least the shift $a_i$ at its first $Z$ and at least one at every other letter. A pure $Y$ word there has length at least $p+2$. Thus $C_i(k)=t_i+b_i k$ and
$$
        [Y,Z]Y^k e_i=-b_iY^{k+a_i+1}e_{1-i}
                        +\text{terms of degrees at least } k+p+1 .
$$
In the second relation in (3) on $e_i$, take the coefficient of $Y^p e_i$. In $R_2$ only the pure word $cY^p$ can contribute. Indeed a single $Z$ would switch generators or cost at least $p$ in addition to the other letters, and two $Z$'s together already cost at least $p-1$ before the remaining letters. We obtain
$$
             -b_i C_{1-i}(a_i+1)+b_{1-i} C_i(0)=c .
$$
Summing over $i$ gives $-(p+1)b_0 b_1=2c$, so both slopes are nonzero.

Every function at the lifted level under consideration is fixed by $U_D^2$. Its functional on $M$ therefore kills the image of $[Y,Z]$ and all its left multiples, since $U_D^1/U_D^2$ is abelian. In the filtration of $M$ the vector
$$
                            Y^{d-1}[Y,Z]e_0
$$
has symbol $-b_0 y^{D-1}\bar e_1$ in degree $D$, since $1+d-1+a_0+1=D$. This is precisely the degree-$D$ trivial character contribution from the first space by (2). The conjugate argument kills the contribution from the second space. An eigenfunction of degree $D$ annihilates $I^{D+1}M$ and, if scalar, must detect a nonzero trivial-character symbol in degree $D$ by the finite-difference argument in the theorem on all normalizer systems. The two symbols just exhibited span that space. This contradiction excludes degree $D$.

By the two-step assertion and the pure-powers theorem the eigenspace is now exactly (1). The CM trace and edge statements follow by the same Hecke stability, passage to an eigenline in a nonzero localization, Frobenius invariance of the trace vectors and restoration of omitted primes as in §6 of the full lift theorem.
