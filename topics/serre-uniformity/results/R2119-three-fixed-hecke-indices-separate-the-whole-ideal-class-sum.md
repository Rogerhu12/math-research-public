# Three fixed Hecke indices separate the whole ideal class sum

**Theorem (proved).** Fix an imaginary quadratic field $K\ne\mathbf Q(\sqrt{-3})$ in which two is nonsplit. Use an optimal embedding of $\mathcal O_K$ into a Hurwitz order $R$ in the definite algebra ramified at two. Such an embedding exists by the quadratic embedding criterion, extension to a maximal order and class number one. Choose integral class representatives $\mathfrak a_i$, with the trivial one equal to $\mathcal O_K$, and elements
$$
        b_i R=\mathfrak a_i R,\qquad A_i=\mathrm{Nrd}(b_i)=
         \mathrm N\mathfrak a_i,\qquad \mathfrak a_i^h=(\lambda_i),
                       \quad h=h_K .
$$
Take $b_1=\lambda_1=1$. At a ramified two use $\mathfrak p_2$ itself for its class if nonprincipal. All other representatives can be taken prime to two. Use fixed ideal idèles $t_i$ for these representatives.

At an inert $p\equiv2\bmod3$ sufficiently large, write $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$. Use a ring class character $\Theta$ of conductor dividing $p$ (the order conductor), with angular character $\kappa=\Theta_p^{-1}$, and $c_i=\Theta(t_i)^{-1}$. Put $E_0$ a fixed positive even integer. Suppose
$$
                        |\ker(\kappa^{E_0})|\ll_K\log^2p .            \tag{1}
$$
All labels here are ordinary finite cyclic labels, including their three-parts. For an odd Hecke index $n$ take the graphs
$$
             g=b_j y b_i^{-1},\qquad y\in R,\quad
                    \mathrm{Nrd}(y)=n,\quad y\bmod\{\pm1\}.
$$
Their edges at $x\in T$ have compressed left and right labels
$$
                   (c_i\kappa(x))^{E_0},\qquad
                       (c_j\kappa(gx))^{E_0}.                       \tag{2}
$$
They also carry the radial value $r_g(x)=\mathrm{Nm}(gx)/(\det(g)\mathrm{Nm}(x))$. The matrices act in the finite quadratic plane. Assign the coefficient given by the prime-to-three part of $(c_i\kappa(x))/(c_j\kappa(gx))$, reduced modulo three.

There exist three fixed odd indices prime to $6\operatorname{disc}K$ such that for at least one of them an off-normalizer graph has $\gg_K p$ edges whose entries in the sum at the two labels and radial value have nonzero coefficient modulo three. This holds uniformly in $\Theta$ under (1), also after adding a second copy of every graph with radial values multiplied by four and coefficients negated. One may drop all normalizer graphs. Equivalently the rectangular middle matrix with nodes (left label, radial value) and (right label, radial value) of the off-normalizer graphs has rank $\gg_K p$ over the residue field: each radial block has bounded size because any nonconstant normalized norm ratio has fibres of size at most two.

## 1. Choice of the three graphs

At every odd ramified prime $q$, the action of a quadratic uniformizer in $R/qR=M_2(\mathbf F_q)$ has kernel and image the same line $L_q$. Indeed one can take $\sqrt{\operatorname{disc}K}$ locally; it is nilpotent and has rank one by its norm valuation. Choose $\beta\in R$ of norm prime to $6\operatorname{disc}K$ moving every $L_q$ there, by the Chinese remainder theorem. Require $\beta$ outside the normalizer of $K$: this is possible since the excluded set is the union of the linear and antilinear rational planes, and the congruences specify a full lattice translate. Put $n=\mathrm{Nrd}(\beta)$ and use the graph $i=j=1$, $y=\beta$.

At a split prime $q$ diagonalize the quadratic order integrally. This is possible by the two orthogonal idempotents splitting the lattice into rank-one factors. Let $S(\beta)$ be the set of split primes where some entry of this matrix is not a unit. It is finite. Indeed the two diagonal and two off-diagonal entries come from the nonzero linear and antilinear components of $\beta$; the two reduced norms of these rational components are fixed nonzero rationals, and away from their denominators and divisors each product of the corresponding entries is a unit. Repeat the construction twice requiring all four entries to be units at the previous bad split primes, e.g. prescribe the matrix with rows $(1,1),(1,2)$. These primes are odd. We have three pairwise disjoint sets $S(\beta)$.

## 2. Identities among shifted graphs

For a competing edge to have both labels of the selected edge at $x$, the input must be $t x$ with $c_i\kappa(t)$ killed by $E_0$, and the output must be $r\beta x$ with $c_j\kappa(r)$ killed by $E_0$. Thus there are $O_K(\log^4p)$ shift pairs per graph. Unless
$$
                                 g t=r\beta                         \tag{3}
$$
projectively, each pair costs at most two directions. In an identity the radial ratios agree, so copies scaled by four cannot contribute to this identity. Nonidentity exceptions in total are $o(p)$.

Every possible identity for sufficiently large $p$ lifts to fixed $t,r\in K^\times$ with (3) exact over the rationals, after scalar choices. Indeed in the four-dimensional quaternion space intersect $g K$ with $K\beta$. The intersection has dimension at most one over $\mathbf Q$ since a two-dimensional intersection forces $\beta$ to normalize $K$. The same dimensions hold for the reductions outside a finite set, by minors, since the list of rational graphs is fixed. A nonzero rational intersection gives the required line, and its reductions determine the projective shifts uniquely.

For this lift let
$$
                     X=(r)\mathfrak a_j^{-1},\qquad
                     Y=(t)^{-1}\mathfrak a_i .
$$
Then $\mathrm N(XY)=1$ by taking norms in (3). Locally, multiplying $\beta$ on the left and right by generators of $X,Y$ gives an integral quaternion. Indeed $g=b_j y b_i^{-1}$ lies in $\mathfrak a_j R\mathfrak a_i^{-1}$ locally. At a split prime outside $S(\beta)$ let the valuations of $X$ be $a_1,a_2$ and those of $Y$ be $b_1',b_2'$. Integrality gives $a_i+b_j'\ge0$ for all four pairs since the entries of $\beta$ are units. The sum of the four valuations is zero, so $a_1=a_2$ and $b_1'=b_2'$. Thus all differences between valuations at conjugate primes are supported in $S(\beta)$.

## 3. Three independent small reductions are impossible

The character identity on principal idèles gives $c_i^h=\kappa(\lambda_i)^{-1}$: the idèle $t_i^h/\lambda_i$ is a unit everywhere finite and its component at $p$ is $\lambda_i^{-1}$. Therefore the classes in $T$ of
$$
                      r^h/\lambda_j,\qquad \lambda_i/t^h
$$
belong to the common kernel of (1). Their principal ideals are $X^h,Y^h$. If for each of the three choices an identity has either $X$ or $Y$ not conjugation-stable, select the corresponding one of these two numbers. The three selected numbers are independent modulo $\mathbf Q^\times$: each has a nonzero conjugate valuation difference at a split prime outside the other two supports. They belong to a finite list independent of $p$.

In a group of order $O_K(\log^2p)$ their reductions satisfy a nontrivial multiplicative relation with exponents $O_K((\log p)^{2/3})$, by comparing triples in a box. Clearing denominators, including those arising from inverses, gives an integral element of $\mathcal O_K$ with coefficients in a fixed integral basis $1,\omega_K$ bounded by $\exp(O_K((\log p)^{2/3}))<p$. The $\omega_K$ coefficient vanishes modulo $p$ by the relation in $T$. It must be zero integrally, contradicting independence. It follows that for one of the three chosen graphs every identity has $X,Y$ stable.

## 4. Counting the stable identities, including two

At each odd ramified $q$ write the local ideals $X,Y$ as $q^a\mathfrak q^e,q^b\mathfrak q^f$ with $e,f=0,1$. Their norm product forces $e=f$, $a+b=-e$. If both exponents are one, integrality requires $\pi\beta\pi/q$ integral for a quadratic uniformizer $\pi$ there. Reduction modulo $q$ would force $\beta L_q=L_q$, excluded by construction. At unramified places the stable ideals are rational ideals. Thus the only possible remaining common odd valuation at a ramified quadratic prime is above two.

If there is no such odd valuation, both class indices are trivial. The shifts $r,t$ are rational multiples of units. There are $w^2$ possibilities modulo rational scalars, where $w=|\mathcal O_K^\times/\{\pm1\}|\in\{1,2\}$. Each occurs since one can multiply $\beta$ by these units on either side, all giving the same labels and coefficient. They are distinct by the uniqueness of the shifts in (3).

If two ramifies and $\mathfrak p_2$ is nonprincipal, the additional identities have $i=j$ its class. Now $w=1$ (a nontrivial extra unit here would give the Gaussian field). The shifts are rational projectively. The generator $b_i$ normalizes $R$ since $\mathfrak p_2 R$ is locally two-sided everywhere, so $y=b_i^{-1}\beta b_i$ gives exactly the additional graph. The value $c_i$ is a sign because the prime ideal squares to $(2)$; the two identical signs disappear from (2) and cancel in the coefficient.

If two ramifies and $\mathfrak p_2=(\pi_2)$, the additional identities have shifts given by $\pi_2$ times units, independently on either side. Conjugation by $\pi_2$ preserves $R$ since the norm-two ideal is two-sided. Thus all $w^2$ additional graphs occur. The value $\kappa(\pi_2)$ is a sign since $\pi_2^2$ is twice a unit and $\kappa$ kills global units. Again (2) is unchanged and the coefficients agree. This gives total multiplicity $w^2$ or $2w^2$, a unit modulo three. The same argument works if either start exponent in the coefficient is replaced by any odd exponent congruent to one modulo $E_0$. This proves the theorem.
