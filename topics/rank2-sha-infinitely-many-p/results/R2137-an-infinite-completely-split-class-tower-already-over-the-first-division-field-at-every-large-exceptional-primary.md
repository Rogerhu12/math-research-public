# R2137 — An infinite completely split class tower already over the first division field at every large exceptional primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-infinite-completely-split-class-tower-already-over-the-first-division-field-at-every-large-exceptional-primary.md)。以下保留全部证明正文。

# An infinite completely split class tower already over the first division field at every large exceptional primary

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $F=K(E[p])$, and let $S_f$ consist of the places of $K$ over $p$ and the fixed bad primes. Write $G$ for the Galois group over $F$ of its maximal everywhere unramified pro-$p$ extension in which every place above $S_f$ splits completely.

**Theorem.** For every sufficiently large rational prime $p$, in either splitting type,
$$
             \Sha(E/\mathbf Q)[p]\ne0
                     \quad\Longrightarrow\quad G\text{ is infinite}.       \tag{1}
$$
There is no residual unit-root exception. In particular finiteness of the indicated tower at infinitely many primes would give the stronger vanishing of the entire original primary at those primes. Compared with [the fixed-length quotients of the first field](../notes/2026-12-11-fixed-derived-length-at-the-very-first-division-field-as-the-study-prime-varies.md), we use both CM characters at once, and let all higher generator dimensions enter the relation estimate. Their contributions cancel. The proof of (1) uses no uniform bound on exceptional primes for modular forms of growing weight.

## Two sets of generators and the compact relation bound

Put $\Delta=\operatorname{Gal}(F/K)$. Write $k=\mathbf F_{p^2}$ at an inert prime and $k=\mathbf F_p$ otherwise. The characters $\psi,\bar\psi$ of $\Delta$ on the two CM summands are distinct. The image is the full Cartan, by CM reciprocity on generators trivial modulo the fixed conductor and arbitrary units modulo $p$. In particular $\Delta$ has order prime to $p$. At inert $p$ one has $\bar\psi=\psi^p$, and at split $p$ these are the independent coordinate characters. Write $\epsilon=\psi\bar\psi$ for the cyclotomic character. All characters below take values in $k^\times$.

For a character $\chi$, let $d_\chi,r_\chi$ be the multiplicities of $\chi$ in the $k$-duals of $H^1(G,k),H^2(G,k)$, respectively. The actions come from conjugation. We argue under the assumption that $G$ is finite. Put $S=S_f\cup S_\infty$. We claim
$$
 \begin{split}
 d_\chi&=\dim_k\ker\left(H^1(G_{K,S},k(\chi))
                      \longrightarrow\bigoplus_{v\in S_f}H^1(K_v,k(\chi))\right),\\
 r_\chi&\le d_\chi+1+\sum_{v\in S_f}\dim_k H^0(K_v,k(\chi))
                         -{\bf1}_{\chi=1}+{\bf1}_{\chi=\epsilon}.           \tag{2}
 \end{split}
$$
Indeed in degree one pass first to $F$. The strict homomorphisms there factor through $G$ by its definition. Taking $\Delta$-invariants after twisting is exact, and restriction to $F$ gives the claimed isomorphism both globally and on the local terms by the prime-to-$p$ degree.

For degree two there is a natural injection
$$
             H^2(G,k)\ \longrightarrow\ H^2_c(G_{F,S},k).
$$
Take a normalized cocycle, inflate it and use zero local primitives. This works because the local maps at $S_f$ to $G$ are trivial. The resulting compact class is unchanged under normalized coboundaries. If it vanishes, the central extension of $G$ by $k$ has a global lifting of $G_{F,S}\to G$ which is trivial on the local groups at $S_f$. In fact a primitive supplied by the compact coboundary has local restrictions equal to coboundaries of degree-zero cochains, hence zero for trivial coefficients. This lift goes to a finite $p$-group, so it factors through $G$ and supplies a section. This proves injectivity. The map is equivariant by transporting the central extension with its canonical trivial local lifts, since these lifts remain trivial on conjugating the decomposition groups. We use the Tate modification at infinity throughout.

After twisting and taking invariants the target becomes $H^2_c(G_{K,S},k(\chi))$ by the same restriction argument on the mapping cone. Its compact Euler characteristic is $1$, since the global Euler characteristic is $-1$ and the sum of the finite local characteristics is $-2$. Its degree zero vanishes. In degree one the compact group has dimension $d_\chi+\sum_{v\in S_f}h^0_v-{\bf1}_{\chi=1}$ by the cone sequence. In degree three it has dimension $\mathbf 1_{\chi=\epsilon}$ by compact-support duality. This proves (2).

For the curve in question the original rational rank is two and the dimension of $\Sha(E/\mathbf Q)[p]$ is even. Here we use the original parity result for the divisible corank and the alternating pairing on the finite quotient. Thus a nonzero $p$-torsion group gives at least four independent classes in $\operatorname{Sel}_p(E/\mathbf Q)$. The usual finite local condition at $p$ has dimension one. Indeed good reduction at an inert prime has trace zero. At split $p$, $a_p(E)\equiv2\bmod3$ by the rational point $(0,15)$ of order three and $p\equiv1\bmod3$. Thus $a_p(E)\ne1$, and the Hasse bound excludes $a_p(E)\equiv1\bmod p$ for large $p$. Reduction and the formal logarithm give the assertion. At fixed bad places the mod-$p$ point quotient vanishes for large $p$, and outside $S$ the classes are unramified. Taking the localization kernel and using Shapiro on each CM induction over $K$ gives
$$
                       d_\psi\ge3,\qquad d_{\bar\psi}\ge3 .                \tag{3}
$$
More explicitly, over $k$ the original two-dimensional residual representation is the induction of either character. Local Shapiro at each rational place uses the direct sum over all places of $K$ above it, preserving zero local restrictions. The global extension of scalars and restriction are taken with $S$ containing all ramification.

## A weighted finite algebra inequality

Give a character $\chi$ the smallest **positive** weight $w(\chi)=a+b$ for which $\chi=\psi^a\bar\psi^b$ with $a,b\ge0$. Every character occurs, and at most $n+1$ have weight $n$. On rational scalar matrices all such presentations have exponent congruent to $w(\chi)$ modulo $p-1$. In particular weights one are precisely the two characters in (3).

Here we give the finite group algebra proof of the weighted Golod–Shafarevich bound so the character bookkeeping does not require a choice of eigenvectors in a nonabelian group. The full extension group over $K$ splits over $\Delta$ by Schur–Zassenhaus. Choose a complement acting on $G$. Let $A=k[G]$ and $\mathfrak m$ be its augmentation ideal. It is nilpotent for a finite $p$-group. The dual of $\mathfrak m/\mathfrak m^2$ is $H^1(G,k)$. By semisimplicity choose eigenvector lifts of a basis of this quotient, giving a minimal surjection from the free associative algebra $B=k\langle X_i\rangle$ onto $A$. Each variable has its actual character and receives the weight of that character. Its kernel $I$ contains a high power of the positive-word ideal $B_+$ and is contained in $B_+^2$.

The relation space $I/(B_+I+IB_+)$ is $\operatorname{Tor}_2^A(k,k)$, the dual of $H^2(G,k)$. Indeed decompose a positive word by its last letter. Modulo $I$ on the coefficients the map
$$
         \bigoplus_i A e_i\longrightarrow\mathfrak m,\qquad
                       e_i\longmapsto X_i\bmod I
$$
has kernel $L=I/IB_+$ under this decomposition. One has $L\subset\bigoplus_i\mathfrak m e_i$, so the two successive exact sequences ending in $\mathfrak m$ and $k$ identify the second Tor with $L/\mathfrak m L$. All identifications respect $\Delta$ if $e_i$ has the character of $X_i$. Choose eigenvector relations lifting a basis. Their last-letter decompositions generate $L$ by nilpotence. Each word of a $\chi$-relation has character $\chi$ and degree at least two in ordinary word length. Its weight is at least $w(\chi)$, and for the two weight-one characters it is at least $p$, since the weight must be $1$ modulo $p-1$. Put $b(\chi)=w(\chi)$ except that $b(\chi)=p$ at weight one.

Filter $A$ by the images of spans of words of weight at least $n$. Give $\bigoplus A e_i$ the shifts by the variable weights and $L$ the subspace filtration. The displayed surjection onto $\mathfrak m$ is strict by last-letter decomposition. Write $H(t)$ for the Hilbert polynomial of the associated graded algebra. The Hilbert polynomial of $L$ is therefore
$$
             H(t)\sum_\chi d_\chi t^{w(\chi)}-(H(t)-1).
$$
There is a filtration-preserving surjection onto $L$ from copies of $A$ shifted by $b(\chi)$, one per chosen relation. For $0<t<1$ its source Hilbert polynomial bounds that of $L$ from above, even without strictness. Indeed the map on quotients by filtration degree $n$ is surjective for every $n$, and the weighted sum of those dimension inequalities with coefficients $(1-t)t^{n-1}$ for $n\ge1$ gives the assertion. All filtrations terminate by nilpotence and boundedness of the variable weights. Thus
$$
  1\ \le\ H(t)\left(1-\sum_\chi d_\chi t^{w(\chi)}
                         +\sum_\chi r_\chi t^{b(\chi)}\right).          \tag{4}
$$

## Controlling the local terms with no varying exclusion

Take $t=1/3$. In (4) every unknown $d_\chi$ at weight at least two is canceled by using (2). The two weight-one terms together contribute at most $-6(t-t^p)$ before adding the constants in the relation bound. The absolute constants at weight one are $O(t^p)$ since $|S_f|$ is bounded. The cyclotomic term has weight two. The sum of the other constant contributions at weights at least two is at most $\sum_{n\ge2}(n+1)t^n$ if one omits the favorable subtraction at the trivial character.

It remains to bound the sum involving $h_v^0$. Fix for now an arbitrary integer $N\ge2$ and take $p$ sufficiently large depending on $N$. At every fixed old bad place and for $2\le n\le N$ all these terms vanish. After passing to a fixed field of good reduction, a Frobenius value on a product of $a$ copies of one CM character and $b$ of the other is the reduction of an algebraic number of complex absolute value $Q_v^{n/2}$ for a fixed residue size $Q_v>1$. No such number is one, and there are only finitely many for this range. Excluding the prime divisors of the finitely many differences proves the claim.

At an inert prime, the inertia exponent $a+pb$ is positive and less than $p^2-1$ for $0<a+b\le N$ and large $p$. There are no local invariants. At a split prime the two inertia exponents are $a,b$ at the two places. Thus a local invariant in the indicated range is possible only for a pure power, and only at its unramified place. Its Frobenius condition is $a_p(E)^n\equiv1\bmod p$, by the ordinary unit root. The multiplicative order of $a_p(E)\bmod p$ is at least two, by the rational three-torsion argument in (3). Hence the combined contribution through weight $N$ is at most
$$
                      2\sum_{i\ge1} t^{2i}=\frac{2t^2}{1-t^2}.
$$
Indeed for any order $b\ge2$ the exponents are multiples of $b$ and their geometric series is no larger. The remaining local contributions are at most $|S_f|\sum_{n>N}(n+1)t^n$, uniformly in $p$.

Consequently the limsup, along any unbounded sequence of primes satisfying the left side of (1) but with finite $G$, of the parenthesis in (4) is at most
$$
      1-6t+\sum_{n\ge2}(n+1)t^n+t^2+\frac{2t^2}{1-t^2}
     =\frac{1}{(1-t)^2}-8t+t^2+\frac{2t^2}{1-t^2}
     =-\frac1{18}.
$$
Here first take the limsup with $N$ fixed, then let $N$ tend to infinity. This contradicts (4) since $H(t)>0$ and proves (1).

The splitting conditions in this proof are essential to the stated stronger conclusion about the tower. The result gives a new sufficient upper-bound problem on fields of the very first level. Neither the sign of the inequality for bad primaries nor infinitude of a tower by itself establishes that infinitely many of the towers are finite.
