# The complete two Lang signs and the radial source in one binary theta convolution

**已证明的中间结论；两个原目标均未完成。**

Use the notation of R57.151. In particular $d=219$, $k=\mathbf F_q$, $q\equiv13\pmod {24}$ is inert in $K'=\mathbf Q(\sqrt{-d})$, and $J:k^\times\to R=\mathbf Z/p^a$ is the original angular coordinate. Here $p$ is odd and $p^a\mid q-1$; thus $q=1$ in $R$ and $q+1$ is a unit. Keep the stronger original ray conditions when using the original Miller comparison. Write $L=\mathbf F_{q^2}$, $s=\sqrt{-219}$, and fix $e=\sqrt2\in L$. Both $s^q=-s$ and $e^q=-e$. Bar denotes the nontrivial automorphism of $L/k$. We may and do exclude the fixed primes dividing the norms of the ideal representatives used in R57.151. All power series below use the formal variable $X$. Put $V_n F(X)=F(X^n)$.

## The torus parameter with both orientations paid

In the half of the shell of R57.151 determined by odd $A=(dq-r)/2$, set $B=(dq+r)/4$. For the binary integer $\theta=(l+h_0s)/2$ of that result, one has $\mathrm N\theta=AB,\ r=2B-A,\ A+2B=dq$. Thus $A,B,r$ are units at $q$, and

$$

             u=\frac{4\theta}{re}\in T=\ker(\mathrm N:L^\times\to k^\times).

$$

Indeed $\mathrm N\theta/r^2=-1/8$ and $\mathrm N e=-2$. Define over $k$

$$

  L_0(u)=e(u-u^{-1})/4,\quad H_0(u)=e(u+u^{-1})/(4s),
  \quad H_1(u)=(13L_0(u)-5)/219,\quad U=H_0+H_1,\quad V=H_0-H_1 .

$$

Here $L_0=l/r,H_0=h_0/r$; hence $U=n_1/r,V=n_2/r$. With $G_z(U,V)=(U^2+V^2)^2-4z^2U^2V^2$ as in R57.151, put

$$

    \phi(u)=-\left(\frac{UV}{q}\right)J\left(G_{z_+}(U,V)/G_{z_-}(U,V)\right),
             \qquad C_\phi=\sum_{u\in T}\phi(u).                    \tag{1}

$$

The two quartics have no pole or zero on these lines, including the four branches where the Lang exponent is zero. This follows from the bijection just below and the nonvanishing in R57.149. Keeping $UV=0$ with its zero exponent preserves precisely those four branches. Simultaneously replacing $n,r,\theta$ by their negatives fixes $u$.

The map from projective isotropic lines for the split ternary form $n\cdot n=0$ over $k$ to $T$ is a bijection. No such line belongs to $m_0\cdot n=0$, since that perpendicular plane is anisotropic (in the matrix realization a shared eigenline would split $X^2+d$). Normalize $m_0\cdot n=1$, then the coordinate formulas of (4) in R57.151, now mod $q$, identify this conic with $\mathrm N\theta=-1/8$. Multiplication by $4/e$ identifies the latter with $T$. Equivalently the inverse is given by the displayed $L_0,H_0,H_1$ and $n_3=-(13+10L_0)/219$. Thus $J(T_q)=96 C_\phi$ for the full target product of R57.151. In particular this is an oriented sum with its physical Lang exponent at each point.

## The two fixed binary lattices and their common cone

For each ordinary ideal class $c$ retain $I_c$, prime to $8dq$, as in R57.151 and put $a_c=\mathrm N I_c$. Write a pair of integral ideals $\mathfrak a=(x)I_c,\mathfrak b=(y)I_{c'}$ by using the full lattices $x\in I_c^{-1},y\in I_{c'}^{-1}$, both signs separately. Use only $cc'=1$ and choose $(\kappa)=I_c I_{c'}$. Their norm form and product generator are

$$

          Q(x,y)=a_c\mathrm N x+2a_{c'}\mathrm N y=A+2B,\qquad
          \theta=\kappa xy .

$$

Include zero vectors in both lattices. The fixed condition $O(x,y)$ is exactly the R57.151 old test: $A$ is odd and $l=\operatorname{Tr}\theta\equiv152(2B-A)\pmod d$. Recover the three coordinates by (4) there and require them odd. On this support put $w=\sum_{i<j}(2/n_i)(2/n_j)$. Thus $O$ and $Ow$ are fixed functions of the signed old lattice residues modulo $8d$, valid also on nonunit and zero residue classes; all later complete-lattice sums over the ideal classes are multiplied by $1/2$. For nonzero $x,y$, the four generator choices produce each of the two possible $\theta$'s twice. Changing the sign of the initially fixed $\kappa$ simply exchanges the two choices of $y$.

Define two data on the same local four-space $L^2$. Off the punctured cone $Q=0,(x,y)\ne(0,0)$ they are zero. On the punctured cone both entries are nonzero and

$$

       f(x,y)=J(a_c\mathrm N x),\qquad
       h(x,y)=\phi\left(\frac{-2\kappa}{e a_c}\frac y{\bar x}\right).             \tag{2}

$$

The argument has norm one since $\mathrm N\kappa=a_ca_{c'}$; the formula agrees with $4\theta/(re)$ as $r=-2a_c\mathrm N x$. For arbitrary local data $b$ of this kind write $\mathcal T_A[b]$ for the total sum of $A(x,y)b(x\bmod q,y\bmod q)X^{Q(x,y)}/2$ over the lattices and class pairs, with $A=O$ or $Ow$; the notation permits class-specific choices of $b$ as in (2). In particular $\mathcal S=\mathcal T_{Ow}[f]$, $\mathcal L=\mathcal T_O[h]$ are two actual whole series, and

$$

      [X^{dq}]\mathcal S=J(B_q),\qquad [X^{dq}]\mathcal L=48 C_\phi .
                                                                    \tag{3}

$$

The first is R57.151 (5) with labelled generators. The second follows from the 96-fold fibre on the full shell and its halving. The quotient in (2) accounts for the sign of each old generator individually. In particular the exact common-coefficient formula for the joint physical reading is

$$

 J\big((B_q/C_q^{12})^{96N}\big)=[X^{dq}]\big(96N\mathcal S+12b\mathcal L\big)-1152b J(f_0)

$$

by R57.151 (2).

One can separate (2) into products of two binary theta series without dividing by $p$. Adjoin prime-to-$p$ roots of unity. For $\chi\in\widehat T$ use the Fourier coefficient $(q+1)^{-1}\sum_{v\in T}\phi(v)\chi(v)^{-1}$. Extend $\chi$ to a prime-to-$p$ character $\tilde\chi$ of $L^\times$: this is possible by splitting off its $p$-Sylow and extending the character in the remaining cyclic group. For signed residues with the fixed old acceptance, the product has local factors

$$

 \tilde\chi(-2\kappa/(e a_c))\,\tilde\chi(\bar x)^{-1}\tilde\chi(y).

$$

Evaluate these products only at unit entries and coefficients divisible by $q$, or equivalently apply the projection onto the series supported at multiples of $q$ afterwards. The two characters have reciprocal central restrictions to $k^\times$; the product on the cone is independent of the extension. The source uses the radial $J(a_c\mathrm N x)$ on the same coefficients. No semisimplicity of the old residue monoid, or of the moving $p$-Sylow, is needed.

## The two complete old theta series

Over the integers, including all zero generators as specified, one has

$$

  \mathcal T_{Ow}[1]=0,\qquad
  \mathcal T_O[1]=E(X):=48\sum_{j\ge1,\ j\ {\rm odd}}\sigma_1(j) X^{219j}.
                                                                    \tag{4}

$$

Here the first equality is for the entire series. To verify both, put $r=2B-A$. As $r^2+2l^2+2d h_0^2=Q^2$ and $1+2\cdot152^2=0\bmod d$, the old congruence forces $d\mid Q$ (squarefree $d$). Write $Q=dj$, $j$ odd. Then the recovered shell has $n\cdot n=dj^2$.

For $A,B>0$ and a fixed nonzero generator $\theta$ in that shell, the number of ideal decompositions of $(\theta)$ with the prescribed norms is

$$

             \sum_{t\mid A,\ t\mid B,\ \theta\in t\mathcal O_{K'}}
                       \chi_{-219}(t).                              \tag{5}

$$

At a split prime put $v(A)=i,v(B)=j'$, with the two valuations of $(\theta)$ equal to $s,t'$. The number of allocations is $1+\min(i,j',s,t')$, as follows by assigning the part of the first prime going into the norm-$A$ ideal. At an inert prime $i+j'$ is even and $v((\theta))=(i+j')/2$; the alternating sum through $\min(i,j')$ gives one exactly if both norm valuations are even, zero otherwise. A ramified prime has one allocation and its nontrivial powers give zero in the character. This proves (5), also when the original individual norm sizes do not occur. The integer divisors with nonzero character in (5) are odd and prime to $d$. For such $t$ the conditions in (5) are exactly $t\mid j$ and $t\mid n$ coordinatewise, by the invertible linear formulas (4) of R57.151 away from $2d$. The condition that $A$ is the odd half is preserved under division by $t$; likewise $w(tn)=w(n)$.

There are two endpoint triples $\pm j m_0$; the odd-$A$ selection leaves only $-j m_0$, with $B=0$. This endpoint is absent when both ideal norms are positive. In the completed theta series the zero $y$ instead contributes once per ideal of norm $dj$: the class of the zero-leg lattice is the inverse class of this ideal, and the two choices of nonzero generator cancel the outer $1/2$. All these points have $w=3$. The number of ideals is $\sum_{t\mid dj}\chi_{-219}(t)=\sum_{t\mid j}\chi_{-219}(t)$, precisely the endpoints missing from the divisor sum above. A zero $x$ is excluded because $A$ must be odd. It follows that the coefficient of $X^{dj}$ in either old series is

$$

 \frac12\sum_{t\mid j}\chi_{-219}(t)
       \sum_{n\cdot n=219(j/t)^2} w_*(n),                          

$$

with $w_*=w$ or 1.

For $M\equiv3\pmod8$ all coordinates in three-square representations are odd. Of $(x+y)/2,(x-y)/2$ one is odd, say $v$, the other equals $2u$. The two assignments are disjoint and $(2/x)(2/y)=(-1)^u$, since $xy$ is $\pm(v^2-4u^2)$. Therefore

$$

 \sum_{n\cdot n=M}w(n)
 =6\big(2r_{z^2+2v^2+32u^2}(M)-r_{z^2+2v^2+8u^2}(M)\big)
 =12a(M).

$$

Here $a(M)$ is exactly Tunnell's coefficient of $\eta(8\tau)\eta(16\tau)\theta_2(\tau)$. At $M=219k^2$ it vanishes: 219 is a congruent number by the original point of positive rank, hence so is every positive square multiple. Tunnell's forward implication applies to all of them (Invent. Math. 72 (1983), 323--334, Theorem (a), pp. 323, 325). Alternatively $a(219)=0$ follows by the finite old count, and Theorem 2 of the same paper gives all odd-square Hecke recurrences, including at 3 and 73. [Tunnell, original article](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf)

For the unweighted coefficient let $r_3(n)$ denote the full signed and ordered three-square count. For odd primes $l$ one has

$$

 r_3(l^2 n)+\left(\frac{-n}{l}\right)r_3(n)
          + l r_3(n/l^2)=(l+1)r_3(n).

$$

For completeness construct one $l$-neighbor of $\mathbf Z^3$ for each of the $l+1$ isotropic lines modulo $l$: take the inverse image of its perpendicular and adjoin $1/l$ times a generating lift of norm zero modulo $l^2$ (lift by nonsingularity). Each neighbor is positive integral unimodular of rank three and hence isometric to $\mathbf Z^3$: Minkowski's convex body bound gives a vector of squared length less than 2, and one splits off a unit line and repeats in rank two. A nonintegral norm-$n$ vector in the neighbors contributes once, prescribed by its multiplied vector mod $l$. Such vectors total $r_3(l^2n)-r_3(n)$. An integral vector nonzero mod $l$ gives $1+(-n/l)$ perpendicular isotropic lines, with just one for an isotropic vector; one divisible by $l$ gives all $l+1$. This proves the formula. At $n=dj_0^2$, $l\nmid j_0$, the recurrence along $l^{2v} n$ has generating factor $(1-\chi_{-219}(l)T)/((1-T)(1-lT))$. Divisor convolution with $\chi_{-219}$ cancels its numerator. Since $r_3(219)=96$, this yields the second assertion of (4).

## The whole finite Fricke transform

Over the unramified extension of $R$ containing a primitive $q$-th root $\zeta$, use the normalized finite Fourier transform for the bilinear form of $Q$:

$$

    \widehat b(X_0,Y_0)=q^{-2}\sum_{x,y\in L} b(x,y)
       \zeta^{\operatorname{Tr}_{L/k}(a_c x\bar X_0+2a_{c'} y\bar Y_0)}.

$$

The trace is read in $\mathbf F_q=\mathbf Z/q\mathbf Z$. This is the finite Weil transform in the local Fricke operation at $q$: the lattice is self-dual for that bilinear pairing, and the Fourier transform of the inflated test is supported inside its $q^{-1}$-dilate. On scaling the argument back by $q^{-1}$, the factor $q^2$ in rank four combines with the measure $q^{-4}$ of a residue class. The split quadratic space has Weil index one (two hyperbolic planes); either additive-character sign gives the same answers since the tests are even. We take this $q$-local operation with the other local data fixed; no simultaneous permutation of the old ideal classes is implicit.

Write $a_0=a_c,b_0=2a_{c'}$. For $\delta\in L^\times$ with $\mathrm N\delta=-a_0/b_0$, the $q+1$ planes $L_v=\{(x,\delta v\bar x):x\in L\}$, $v\in T$, are maximal isotropic, self-perpendicular, and disjoint off zero. On each nonzero plane, the argument of $\phi$ is the corresponding $v$ times one common element of $T$. As the sum of the nontrivial additive characters on a plane is zero, the transform of the indicator of its punctured plane is ${\bf1}_{L_v}-q^{-2}$. Thus $\widehat h-h=C_\phi({\bf1}_0-q^{-2})$, i.e. zero at the origin and $-C_\phi$ elsewhere in $R$.

For the radial test put

$$

       \mathcal G=\sum_{x\in L^\times}J(\mathrm N x)\zeta^{\operatorname{Tr}x}
                 =2q\sum_{t\in k^\times}J(t)\zeta^t .

$$

For the equality, the trace-one fibre has norm-product one: its entries are the roots of $Z^q+Z-1$, of product one, and take the norm. Scaling this fibre by $t\ne0$ gives a total angular weight $2qJ(t)$. The nonzero trace-zero fibre is one $k^\times$-orbit and has angular sum zero since $q-1=0$ and the sum of an odd-order character's additive coordinates over $k^\times$ is zero in $R$. The same reason gives $\sum_{x\ne0}J(a_0\mathrm N x)=0$.

On $L_v$, the dual linear argument is $t_v=a_0\bar X_0+b_0\bar\delta v^{-1}Y_0$. If this vanishes the radial sum on the punctured plane is zero. Otherwise a change of variable gives exactly $\mathcal G+J(\mathrm N t_v)-J(a_0)$, since the punctured additive sum is minus one. The product of all $t_v$ is $a_0Q(X_0,Y_0)$. Off the cone they are all nonzero, so this formula includes even the two coordinate-axis cases. On the punctured cone there is one vanishing term, and the product of the others equals $(a_0\bar X_0)^q$ by differentiating $Z^{q+1}-\mathrm N(b_0\bar\delta Y_0)$ in characteristic $q$. At zero every term vanishes. Substitution in the normalized Fourier sum, using $q=1$ in $R$, proves

$$

 \widehat f-f=
 \begin{cases}
 0 &(X_0,Y_0)=0,\\
 \mathcal G &Q=0,\ (X_0,Y_0)\ne0,\\
 2\mathcal G+2J(Q)&Q\ne0 .
 \end{cases}                                                        \tag{6}

$$

In particular all these defect values are independent of the ideal classes.

It follows for the actual global theta sums that

$$

       \mathcal T_{Ow}[\widehat f]=\mathcal S,\qquad
       \mathcal T_O[\widehat h]-\mathcal L
              =-C_\phi\left(E-V_{q^2}E\right).                      \tag{7}

$$

For a fixed integral norm exponent, the off-cone factor in (6) is constant. For a cone exponent the zero residue class must be removed. Both lattice entries divisible by $q$ is exactly their rescaling by $q$ in the full integral lattices, since the old ideal representatives are prime to $q$. This multiplies $A,B,r,\theta,n$ by $q^2$; the mark condition is preserved in both directions ($q\nmid 2d$), and the insertion $w$ is unchanged. The subseries is thus $V_{q^2}$ of the complete old one. Equation (4) now proves (7) including the zero-generator terms.

## The full target series

In fact the entire unweighted test satisfies over $R$

$$

              \mathcal L=C_\phi\big(V_q E-V_{q^2}E\big).            \tag{8}

$$

The value-bearing cone consists exactly of norms divisible by $q$ with both generator residues nonzero. At exponent $dqk$, the ideal-to-triple parametrization gives $q$-primitive triples; equivalently $q\nmid r$. Their norm sizes $A,B$ are nonzero. In (5) all divisors are prime to $q$ here. Dividing a triple by such a divisor preserves its projective direction and its $u$-mark, since $r,\theta$ scale together. Both orientations give the same mark. For each resulting old ternary shell the $q$-primitive triples have equal multiplicities on all projective isotropic lines. Here are details at every power of $q$.

Write the norm as $d k_0^2 q^{2j}$, $q\nmid k_0$, $j\ge1$. At $j=1$ every previous vector of norm $d k_0^2$ has irreducible characteristic polynomial modulo $q$. Every normalized norm-$q$ representative gives a primitive output, once per line. At $j>1$ the previous vector must be $q$-primitive and is nonzero nilpotent mod $q$. For a fixed representative $D=M(\beta)$ its only forbidden previous image line is $\ker D$, the unique invariant line of that nilpotent. Exactly one of the $q+1$ previous lines is therefore omitted. Uniformity persists by induction, since the output image is $\operatorname{im}D$. At either step the unique inverse is integral by the same Smith-matrix argument as R57.151 (3); it only used divisibility of the norm by $q^2$ and primitivity at $q$, and so applies without a squarefreeness restriction on $k_0$. This counts every term in the shell. Halving the orientations preserves uniformity because opposite triples determine the same point of $T$.

The total unweighted coefficient on the punctured cone comes from $E-V_{q^2}E$, restricted to multiples of $q$, so the common count per torus point at $dqk$ is

$$

 \frac{48}{q+1}\big(\sigma_1(qk)-{\bf1}_{q\mid k}\sigma_1(k/q)\big)
       =48q^{v_q(k)}\sigma_1(k/q^{v_q(k)}) .

$$

Multiplying by $C_\phi$ gives precisely the coefficient in (8). This proves that at every level coefficient all nontrivial $T$-character contributions cancel for the unweighted target. For arbitrary odd $p^a\mid q-1$, at the physical coefficient $dq$ the Fricke-even projection of $\mathcal L$ is zero by (7) and (8), whereas $\mathcal S$ has only its even part. The scalar $C_\phi$ still contains the original Miller value; it is not a Fourier coefficient determined by the level alone. To control the original signed discrepancy one must compare the radial angular coefficient in (3) with precisely that scalar. Equality of the old nonangular counts or the separate Fricke descriptions does not give that comparison.

## Which inducing characters occur, with the old ramified valuations retained

Here is a further restriction on the products of the binary theta series. Throughout this argument subtract the zero vector from each lattice: for the physical data on the punctured cone both legs must be nonzero. At fixed old modulus $M=8d$, regard the original fixed weights as functions of two nonzero integral ideals. If their product is not principal the value is zero; otherwise sum over **both** generators of their product, testing all the old residues as above, with $w$ inserted for the radial series only. This is precisely the preceding signed-lattice convention after its factor $1/2$. For the radial series keep the factor $J(A)$ separate. For the target $T$-character one may use the same construction at modulus $Mq$ on ideals prime to $q$, with the extra factor $\tilde\chi(-2\theta/(A e))$ for each accepted generator. Its extension outside the cone is only used before projecting onto the coefficients divisible by $q$; there it equals the specified character on the cone.

Fix arbitrary valuations of the two ideals at each place of $K'$ above $M$, including valuations greater than those of the modulus. The pair of remaining good ideals defines a point of $G^2$, where $G$ is the ray class group for the stated modulus (omit $q$ for the old part of the radial datum). Each weight is a function on this finite group: multiplication of a good component by a principal ideal with generator congruent to one at the modulus preserves all recorded residues. More strongly, multiplying the full pair of ideals by $(\mathfrak c,\bar{\mathfrak c})$ for any good integral ideal $\mathfrak c$ preserves the weight. The product ideal changes by the positive rational integer $m=\mathrm N\mathfrak c$; thus principal generators, $A,B,r,\theta$ and the three coordinates all scale by the same $m$. The congruences and the binary old weight are invariant because $m$ is prime to $M$, with $w(mn)=w(n)$. On the target extension the ratio $\theta/A$ is unchanged. Every ray class has a good integral representative. This proves invariance under the entire graph $\{(g,\bar g):g\in G\}$, including the class-group part. Locally the unit action on the two generators is $(x,y)\mapsto(t x,\bar t y)$, which also applies to nonunit residues of the original vectors.

Consequently the good-ideal Fourier expansion contains only the character pairs

$$

                      (\lambda,(\lambda^c)^{-1}),\qquad
                      \lambda^c(g)=\lambda(\bar g).                 \tag{9}

$$

For the fixed old group this is integral after excluding the finitely many $p\mid |\mathrm{Cl}_M|$ and adjoining the needed character values. On the target with modulus $Mq$, the $p$-Sylow of the ray class group is in the image of the local $p$-Sylow of $(\mathcal O_{K'}/q)^\times$, by the ray-class exact sequence and $p\nmid|\mathrm{Cl}_M|$. The target extension is invariant on **each leg separately** under this subgroup: representatives are obtained by a generator congruent to one at $M$ with that specified local residue at $q$, and $\tilde\chi$ has prime-to-$p$ order. Thus one uses Fourier expansion only on its prime-to-$p$ quotient. This makes no assertion that characters span all functions of a finite multiplicative residue monoid with nonunits.

In fact the valuation strata above $M$ give finite old degeneracy polynomials on the two legs of each pair in (9). The primes 2, 3, 73 each have a unique place $\mathfrak p$ in $K'$; put $e_{\mathfrak p}=v_{\mathfrak p}(M)$, respectively 3, 2, 2. Consider the first leg with valuation $i\ge e_{\mathfrak p}$. Its residue generator vanishes modulo $\mathfrak p^{e_{\mathfrak p}}$, and so do the local residues of $A$ and $\theta$. Multiplication on this leg by a principal ideal $(t)$ with any unit residue at $\mathfrak p$ and $t\equiv1$ at all other modulus factors preserves the entire old condition and, if present, the target character at $q$. The norm $\mathrm Nt\equiv1$ at the other old factors since each is conjugation stable. Such $t$ exist by the Chinese remainder theorem. The Fourier coefficient for $\lambda$ on this tail is therefore zero unless $\lambda$ is unramified at $\mathfrak p$.

For an unramified $\lambda$, instead take $v_{\mathfrak p}(t)=1$ and the same congruences at the other factors. Write $(t)=\mathfrak p\mathfrak c$ with $\mathfrak c$ good. Increasing $i$ by one and multiplying the first good class by $[\mathfrak c]$ preserves the weight. Thus the Fourier coefficient in the new stratum is the preceding one times $\lambda(\mathfrak c)^{-1}=\lambda(\mathfrak p)$, evaluated in the primitive conductor of $\lambda$. The second leg satisfies exactly the corresponding recurrence with $(\lambda^c)^{-1}$, also when the first one is already on a tail. Equivalently take one finite difference $C_i-\lambda(\mathfrak p)C_{i-1}$ on each unramified valuation variable, with missing negative coefficients read as zero, and no difference on ramified variables. The resulting coefficient array is supported at indices at most $e_{\mathfrak p}$ in every variable. Restoring the unramified Euler sequences, or retaining the zero tails at ramified primes, realizes the expansion as a finite sum of fixed old degeneracy shifts of the two primitive binary character theta series. At $q$ retain the indicated unit restriction; an unramified local Euler sequence there may be removed by its usual linear factor in $V_{q^2}$ since $q$ is inert. For the radial series apply the angular coordinate to the **entire** first-leg index after the fixed shifts; the factors $J((\mathrm N\mathfrak p)^i)$ must also be included. Thus this decomposition keeps the original bad-prime vectors. At the good primes the two induced systems in (9) are contragredient, because induction from $K'$ is unchanged by conjugating its inducing character. The statement is about the two inducing theta systems before multiplying their power series; no Hecke eigenvalue for their pointwise product follows from (9).


## Original sources and computation receipt

The full shell, fixed dyadic insertion and the physical formula for the discrepancy are [R57.151](R57-one-hundred-fifty-first-supplement-the-complete-primitive-shell-and-the-original-binary-theta-convolution.md), commit 5cf3026b6c089c0eeae0cf2dc5966ab475fe3302. The two actual Lang signs and the original Miller normalization are R57.147 and R57.149. Tunnell's published forward theorem is used in the direction and for the counting coefficient stated above; no converse or BSD assumption is used. The finite transforms and all global boundary terms are proved here. Root ran [the accompanying exact script](../scripts/r152-common-binary-fricke-and-old-theta.mjs) at 2026-12-09 02:46:45 UTC, checking all 28561 vectors of the four-dimensional space at q=13 over the stated characteristic-three cyclotomic ring, all 14 planes, every degenerate coordinate, and the 21 odd old integral layers through 41. The q=13 check tests the abstract local Fourier identity, not an infinite-prime assertion or a new study-prime success. It agrees with the formulas for arbitrary allowed odd coefficient depth proved above.

The final paired-character statement concerns the two inducing theta systems and all original old local vectors. It neither identifies their pointwise product with the DHRV traced product nor identifies the original coefficient functional with a Shimura class. The exact difference in quaternion algebras, prime-ray assumptions and Hecke functionals is recorded in [source56](../notes/source-sync56-and-the-exact-old-theta-interfaces-20261209.md).
