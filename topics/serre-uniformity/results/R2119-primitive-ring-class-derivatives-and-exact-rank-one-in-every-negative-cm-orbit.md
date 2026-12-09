# Primitive ring class derivatives and exact rank one in every negative CM coefficient orbit

**Status: proved.** Session Astra-serre-272e3495-20261206.

Let $M=\mathbf Q(\sqrt{-3})$, let $\mathcal O=\mathcal O_M$, and let $B/\mathbf Q$ be a rational sextic twist of $y^2=x^3+1$. Let $N=N_B$ and let $\phi$ be its algebraic Hecke character, of infinity type $(1,0)$, with its values in $M$. Let $p>37$ be inert in $M$, put

$$
 f=\tfrac12v_p(N)\in\{0,1\},\qquad N'=N/p^{2f},\qquad
 C=\sqrt{N'},\qquad D=1+\log\log(3N').

$$
Write $H=H_p(M)$ for the conductor-$p$ ring class field and $L$ for its subfield of index two. We treat either

$$
 \begin{array}{c|c|c}
 F&T=\operatorname{Gal}(F/M)&n=|T|\\ \hline
 L&C_{(p+1)/6}&(p+1)/6\\
 H&C_{(p+1)/3}&(p+1)/3.
 \end{array}                                                        \tag{1}

$$
Assume that the theta newforms belonging to the exact order-$n$ characters of $T$ have root number $-1$. All these characters have the same root number. More explicitly, the required sign is

$$
 \begin{cases}
 (-1)^{1-f}W(B)=-1,&F=L,\\
 (-1)^{f+v_3N}W(B)=-1,&F=H.
 \end{cases}                                                        \tag{2}

$$
The second line concerns primitive characters of the full even-order group, hence odd tame characters. The root-number calculation, including equal-conductor bad-p twists, is [the own-prime conductor theorem, §1](R2119-removing-the-own-prime-conductor-from-primitive-residual-averages.md), together with [the other half of the Eisenstein ring class field, §3](R2119-the-other-half-of-the-eisenstein-ring-class-field-and-cancellation-of-the-positive-quartic-conductor.md). The present proof uses the sign in (2); it does not rederive the local root numbers.

**Theorem.** For every fixed integer $k$ there is an effective constant $A_k$, independent of $B$ and $p$, with the following property. If

$$
 \omega(n)\le k,\qquad
 p(\log p)^2>A_k\sqrt{N'}\bigl(1+\log\log(3N')\bigr)^2,               \tag{3}

$$
then each orbit $\mathcal X$ of the exact order-$n$ characters under
$\operatorname{Gal}(\overline{\mathbf Q}/M)$ contains a character $\chi$ such that

$$
                         L'(1,\phi\chi)\ne0.                         \tag{4}

$$
The entire primitive part of $B(F)\otimes_{\mathbf Z}\mathbf Q$ has rational dimension

$$
                                  2\varphi(n).                      \tag{5}

$$
Equivalently, after extending the CM coefficient field to an algebraic closure, **each primitive character in either chosen CM type has multiplicity exactly one**. There are two coefficient orbits to check if $3\mid n$; the theorem checks both.

The analytic threshold saves $(\log p)^2$ compared with the central-value threshold in [the primitive central-value theorem](R2119-primitive-ring-class-central-values-on-each-coefficient-orbit-at-an-actual-eisenstein-prime.md). It includes $p\mid N_B$, with the original factor $p^2$ removed from the scale. The arithmetic conclusion is exact rank one per CM character, not vanishing. It is compatible with a single nonzero actual marked projection in that character. Section 6 states precisely what additional actual input would turn it into an exclusion.

## 1. The derivative weight and its conductor

Put

$$
 u=\frac{2\pi}{Cp},\qquad m=\operatorname{rad}(N'p),\qquad
 \delta=\chi_{-3},\qquad
 E_1(x)=\int_x^\infty\frac{e^{-v}}v\,dv \quad(x>0).

$$
For a primitive $\chi$ in (1), the conductor of the theta newform for $\phi\chi$ is $N'p^2$. Indeed the CM conductor exponent at $p$ of $\phi$ is at most one. Its tame character has order dividing six. The inertia character of a primitive ring class character has its full order $n>6$, since $M$ has class number one and the ring class group is the quotient of the local units. Thus there is no cancellation at $p$, whether $f=0$ or $f=1$. All other conductor factors remain unchanged.

For these primitive characters the root number is $-1$, so $L(1,\phi\chi)=0$. Splitting the Mellin integral at $1/(Cp)$ gives the exact, absolutely convergent identity

$$
 L'(1,\phi\chi)
   =2\sum_{\substack{\mathfrak a\subset\mathcal O\\
                       (N\mathfrak a,m)=1}}
       \frac{\phi(\mathfrak a)\chi(\mathfrak a)}{N\mathfrak a}
                              E_1(uN\mathfrak a).                    \tag{6}

$$
Here and below deletion at a rational prime means deletion at every prime above it. The CM conductor support away from $p$ is invariant under conjugation. The prime above three is always in it, as follows from the restriction of the unitary Hecke character to $\mathbf Q_3^\times$. Therefore this deletion is exactly the deletion in the Hecke $L$-series.

For clarity, if $g$ is the normalized theta form and $Q=N'p^2$, the completed Mellin transform is

$$
 \Lambda(g,s)=Q^{s/2}(2\pi)^{-s}\Gamma(s)L(g,s).

$$
Its negative sign implies

$$
 \Lambda'(g,1)=2\sqrt Q\int_{1/\sqrt Q}^{\infty}
                         g(iy)\log(y\sqrt Q)\,dy.

$$
Since $L(g,1)=0$, the left side is $\sqrt Q\,L'(g,1)/(2\pi)$. For each Fourier term,

$$
 \int_{1/\sqrt Q}^\infty e^{-2\pi a y}\log(y\sqrt Q)\,dy
                 =\frac{E_1(2\pi a/\sqrt Q)}{2\pi a}.

$$
This proves (6), including its factor two.

For any imprimitive character temporarily used in character orthogonality, define its **auxiliary score** to be the right side of (6) with exactly the same $u$ and exactly the same deleted ideals. No root-number or derivative identity for an imprimitive label is assumed. The primitive inclusion-exclusion will eliminate all such labels.

## 2. One residue line, including its rational multiples

The geometric lattice estimates needed here are the same actual congruence-lattice estimates as in the primitive central-value proof, but the derivative weight changes both the shortest-line bound and the main term. We give the changes and the counting proof.

A line in $\mathbf F_{p^2}$ over $\mathbf F_p$ defines an index-$p$ lattice $\Lambda\subset\mathcal O$. Let $a$ be a shortest nonzero vector and $\lambda=|a|$. Minkowski gives $\lambda<p$. Thus $a\bmod p\ne0$, and $a$ is primitive also in the ambient Eisenstein lattice: if $a=h a'$ with an integer $h>1$, then $p\nmid h$ and $a'$ lies in the same lattice, a contradiction.

The number of vectors off $\mathbf Q a$ with length at most $R$ is

$$
                               O(R^2/p).                            \tag{7}

$$
There are none for $R<\lambda$. For $R\ge\lambda$, extend $a$ to a basis of $\Lambda$. The noncentral rows have perpendicular spacing $p\sqrt3/(2\lambda)$. There are at most $2R\lambda/(p\sqrt3/2)$ such rows and at most $3R/\lambda$ points in each. This proves (7) with an absolute constant.

The function $w(R)=E_1(uR^2)/R$ is positive and decreasing. Integration of (7) against $-dw$ shows that

$$
 \sum_{\substack{z\in\Lambda\\ z\notin\mathbf Q a}}
                 \frac{E_1(u|z|^2)}{|z|}
             \ll\frac1{p\sqrt u}\ll\sqrt{C/p}.                       \tag{8}

$$
There is no logarithmic loss in this planar error: the integration by parts reduces it to a constant times

$$
 \frac1p\int_0^\infty E_1(uR^2)\,dR
       =\frac{\sqrt\pi}{p\sqrt u}.

$$
The identity $\int_0^\infty E_1(y^2)\,dy=\sqrt\pi$ follows by interchanging its two positive integrals.

If $(a)$ meets the deleted support, the entire shortest line contributes zero. Otherwise, for positive rational multiples of $a$, the common complex factor has absolute value $1/\lambda$ and the remaining sum is

$$
             \sum_{(b,m)=1}\frac{\delta(b)}b E_1(u\lambda^2b^2).

$$
The equality $\phi((b))=b\delta(b)$ holds because $b$ is prime to the conductor; ring class characters are trivial on rational principal ideals. Inclusion-exclusion at $h\mid m$, followed by partial summation of $\delta$, gives

$$
 \left|\sum_{(b,m)=1}\frac{\delta(b)}b E_1(vb^2)\right|
      \ll \prod_{q\mid m}(1+1/q)\,E_1(v).                            \tag{9}

$$
In fact the inner undeleted sum is bounded by a constant times its decreasing first weight $E_1(vh^2)$, and summing $1/h$ gives precisely the displayed product. Write

$$
                 M_1=\prod_{q\mid m}(1+1/q),\qquad
                 L_0=1+\log_+(1/u).

$$
Since $\lambda\ge1$, the shortest-line contribution is consequently

$$
                              O(M_1L_0/\lambda).                   \tag{10}

$$
Negative multiples and the six generators of each ideal change only absolute constants. Equation (10) uses the real-valued quadratic-character cancellation along the line; replacing it by an absolute sum over multiples would not give the needed bound.

## 3. The rational main term and a uniform smoothing error

Let $\gamma$ denote Euler's constant, and put

$$
 L_m(s)=L(s,\delta)\prod_{q\mid m}(1-\delta(q)q^{-s}).

$$
This notation includes $q=3$, whose factor is one. The contribution of rational ideals, each counted once, is

$$
 \begin{split}
 M(u,m)&=2\sum_{(b,m)=1}\frac{\delta(b)}b E_1(ub^2)\\
 &=2L_m(1)(-\gamma-\log u)+4L_m'(1)
                        +O(2^{\omega(m)}\sqrt u).                  \tag{11}
 \end{split}

$$
The sign of the derivative term in (11) is positive: differentiating the Dirichlet series for $L_m$ introduces $-\log b$, while the expansion of $E_1(ub^2)$ contains $-2\log b$.

Here is a uniform justification of the error, including the tail where the small-$x$ expansion of $E_1(x)$ cannot be used term by term. Let

$$
 F_u(x)=\frac{E_1(ux^2)+\gamma+\log(ux^2)}x
       =\sqrt u\,H(\sqrt u\,x),\quad
 H(y)=\frac{E_1(y^2)+\gamma+2\log y}{y}.

$$
At zero $H(y)=y+O(y^3)$; at infinity it is
$(\gamma+2\log y)/y+O(e^{-y^2}/y^3)$. Its derivative is integrable, so $H$ has bounded total variation on $(0,\infty)$. The same variation bound for $F_u$ is $O(\sqrt u)$. The partial sums of
$\delta(b)1_{(b,m)=1}$ are $O(2^{\omega(m)})$, by inclusion-exclusion. Partial summation proves (11). The unsmoothed series at $1$, and its differentiated series, converge by the same bounded-partial-sum argument.

All constants in

$$
 L_m(1)\gg D^{-1},\qquad M_1\ll D,\qquad
                       |L_m'(1)/L_m(1)|\ll D                       \tag{12}

$$
are effective and absolute, uniformly in $p$ and $B$. The first two estimates are the elementary Euler-product estimates already used in the central-value proof. For the third,

$$
 \frac{L_m'(1)}{L_m(1)}
   =\frac{L'(1,\delta)}{L(1,\delta)}
      +\sum_{q\mid m}\frac{\delta(q)\log q}{q-\delta(q)}.

$$
For $x=\max(3,\log^2(3N'))$, the sum over $q\le x$ is $O(\log x)=O(D)$ by Chebyshev's bound; over prime divisors of $N'$ greater than $x$ it is $O(\log(3N')/x)=O(1)$. The extra prime $p$ contributes $O(\log p/p)=O(1)$. The fixed constants $L(1,\delta)=\pi/(3\sqrt3)>0$ and $L'(1,\delta)$ are effective.

Also

$$
                 2^{\omega(m)}\sqrt u\ll p^{-1/2},                 \tag{13}

$$
because $2^{\omega(N')}\ll (N')^{1/4}$, with an absolute constant, and the additional prime $p$ costs at most a factor two.

## 4. Each primitive coefficient orbit

Label $\widehat T$ by $b\bmod n$. Put $r=1$ if $3\nmid n$, and $r=3$ otherwise. One coefficient orbit $\mathcal X$ is

$$
                  (b,n)=1,\qquad b\equiv e\pmod r,                 \tag{14}

$$
where for $r=3$ one takes $e=1$ or $2$ separately. Indeed $M\cap\mathbf Q(\zeta_n)$ is $\mathbf Q$ for $3\nmid n$ and $M$ otherwise, and the values of $\phi$ lie in $M$.

For $s\mid\operatorname{rad}(n)$, $(s,r)=1$, average the auxiliary scores over $s\mid b,\ b\equiv e\bmod r$, normalized throughout by $1/n$. Denote this average by $A_s'$. Its orthogonality coefficient is zero outside $T[rs]$; on $T[rs]$ it is $1/(rs)$ times a unit root of unity, and on the identity it is $1/(rs)$.

Let $h_0=6$ in the half-field case and $h_0=3$ in the full-field case. The inverse image of $T[rs]$ in the projective residue torus consists of $h_0rs$ lines. The shortest vector in each satisfies

$$
             a^{rs}\equiv\xi\,\bar a^{rs}\pmod{p\mathcal O},
                       \qquad \xi\in\mu_6.                         \tag{15}

$$
For the full field $\xi$ can in fact be chosen in $\mu_3$. If (15) is an equality in $\mathcal O$, then $a/\bar a$ is a root of unity in $M$. Such lines are precisely the real or imaginary lines and their unit multiples. Imaginary lines, when present in the orthogonality support, contribute zero because their primitive generators are multiples of $\sqrt{-3}$. The real lines contribute exactly the rational ideals in (11), with weight $1/(rs)$.

For each other line the nonzero difference in (15) is divisible by $p$ in $\mathcal O$, hence

$$
                              2\lambda^{rs}\ge p.                 \tag{16}

$$
Moreover the shortest vectors chosen in distinct residue lines are distinct even up to sign. Since there are $O(R^2)$ Eisenstein vectors of length at most $R$, the sum of reciprocals of the lengths of any $h$ distinct such vectors is $O(\sqrt h)$. Combining this observation, (8), (10), (11), and (16), and dividing by the orthogonality factor $rs$, gives

$$
 \begin{split}
 A_s'={M_{\rm main}\over rs}
 +O\left(p^{-1/2}+\sqrt{C/p}
       +M_1L_0\min\{(2/p)^{1/(rs)},(rs)^{-1/2}\}\right),\\
 M_{\rm main}=2L_m(1)(-\gamma-\log u)+4L_m'(1).                     \tag{17}
 \end{split}

$$
The factors $h_0=3,6$ are absolute. Uniformly in $rs$, the minimum in (17) is
$O((\log p)^{-1/4})$: split at $rs=\sqrt{\log p}$, using the first estimate below that value and the second above it.

The exact average of the actual primitive derivatives is

$$
 \boxed{\quad
 \frac1n\sum_{\chi\in\mathcal X}L'(1,\phi\chi)
   =\frac{|\mathcal X|}{n}M_{\rm main}
    +O\left(2^{\omega(n)}
       \left[p^{-1/2}+\sqrt{C/p}
                     +M_1L_0(\log p)^{-1/4}\right]\right).
       \quad}                                                     \tag{18}

$$
Indeed sum $\mu(s)A_s'$ over the indicated $s$. All imprimitive labels disappear, and each primitive label survives with weight one. The main coefficient is $|\mathcal X|/n$, either directly by counting or by summing $\mu(s)/(rs)$. For $\omega(n)\le k$ it is at least $1/(3\cdot2^k)$.

To prove that (18) is nonzero under (3), first choose $A_k\ge1$. Then (3) implies

$$
 C< p(\log p)^2,\qquad D\ll1+\log\log(3p),\qquad L_0\ll\log p.

$$
The last two bounds have absolute constants. Equations (11)–(12) now show, above an effective $k$-dependent absolute threshold, that

$$
                       M_{\rm main}\gg\frac{\log p}{D}>0.          \tag{19}

$$
The ratio of the last error in (18) to (19), after accounting for the coefficient $|\mathcal X|/n$, is

$$
                          O_k(D^2(\log p)^{-1/4}),

$$
which tends to zero. The planar error is controlled directly by (3):

$$
                 \sqrt{C/p}<\frac{\log p}{\sqrt{A_k}\,D}.

$$
Taking $A_k$ large makes this smaller than any prescribed fraction of the main term. The remaining $p^{-1/2}$ error is smaller as well. Finally, increase $A_k$ to absorb the effective absolute threshold: since $C\ge1$ and $D\ge1$, bounded $p$ cannot satisfy (3) once $A_k$ is large enough. The average in (18) has positive real part, proving (4) for every orbit, with all constants effective.

## 5. The exact arithmetic rank and both CM types

We use the rank-zero/rank-one theorem for weight-two modular abelian varieties in its general-level form: if a normalized cuspidal newform of trivial character has analytic order zero or one at $1$, its associated simple modular abelian variety over $\mathbf Q$ has rank equal to that order times its dimension. The version for CM theta forms, and the CM self-twist over the quadratic field, are stated explicitly in [Li–Xu, Theorem 4.2 and the following proof](https://arxiv.org/html/2502.12648v2#S4). The proof there uses the Gross–Zagier, Kolyvagin–Logachev and Zhang rank theorem. It is the same modular-factor input used for rank zero in the preceding central-value results. No assumption that the conductor is odd is imposed here.

By (2), (4) means that the selected theta form has analytic order exactly one. Its entire modular factor has rational rank equal to its dimension. Its quadratic twist by the character of $M/\mathbf Q$ is isogenous to itself, so over $M$ its rank is twice its dimension. In particular this statement holds at every coefficient embedding of this factor; it does not require separately asserting Galois conjugacy of transcendental derivatives.

The standard decomposition of $\operatorname{Res}_{F/M}B$, or its split CM Tate modules, identifies its primitive factors with the coefficient orbits of $\phi\chi$. The sum of their dimensions over $M$ is $\varphi(n)$: there is one one-dimensional CM summand for each primitive character in a fixed CM type. The two conjugate CM types give the two summands of each elliptic Tate module. The coefficient orbits in (14) account for all primitive characters; when $3\mid n$ both must be used. This is exactly the decomposition used in the primitive rank-zero argument, with arithmetic multiplicity one in place of zero.

Consequently each primitive CM character has arithmetic multiplicity exactly one, and the rational rank of the full primitive part is $2\varphi(n)$. This proves (5). It also fixes the possible factor-of-two ambiguity: the number in (5) is the rank over $\mathbf Z$ of $B(F)$'s primitive part, whereas its dimension as an $M$-vector space is $\varphi(n)$.

## 6. The remaining original negative-sign branch and an exact criterion for further use

For a true original prime with rotation field $M$, the actual trace over $C[6]$ lies on $B_-$ over $L$. The odd part of the actual trace over $C[3]$ transports to $A=B_-^{(d)}$ over $H$, with the specific rational quadratic character $d$ in the full-ring-class comparison. The transport is the previously proved projection of actual Mordell–Weil representations, including for integral $J$; it is not an arbitrary identification of projective fields.

If $[\Delta]=[-3]$, the comparison is $d=1$ or $-2$ and $W(A)=W(B_-)$, with the same three-adic conductor exponent. Thus in the previously remaining good-$p$ branch

$$
                     W(B_-)=+1,\qquad v_3N_{B_-}\ {\rm odd},

$$
both the half-field primitive characters on $B_-$ and the full-field primitive characters on $A$ satisfy (2). Provided (3) holds for the respective conductor and $\omega((p+1)/3)\le k$, their reference primitive ranks are exactly

$$
                   2\varphi((p+1)/6),\qquad
                   2\varphi((p+1)/3),                               \tag{20}

$$
and each individual CM character has dimension one.

Here is a concrete exclusion criterion with its necessary extra hypothesis stated explicitly. Suppose two actual vectors supplied by the original curve, transported to the **same** one of these reference representations, have linearly independent projections in a fixed primitive character over the split CM coefficient field. Then (3) is impossible for that reference curve. Thus that original prime satisfies

$$
             p(\log p)^2\le A_k\sqrt{N'}(1+\log\log(3N'))^2.

$$
Linear independence is required over the CM coefficient field in the same character. Two different characters, the two inverse CM embeddings, a point and its CM multiple, or marks on the two different reference curves do not establish it.

The existing bounded-length non-torsion theorem supplies nonzero actual primitive support, and its fixed CM-coefficient extension can separate prescribed cubic orientations. These facts alone give no second vector in a fixed character. Accordingly (20) pays for the negative-sign reference rank exactly, but does not remove the original negative-sign branch or establish G1. The remaining task is an actual independent same-character input, or another global condition incompatible with these rank-one reference spaces.
