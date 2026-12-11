# R2142 — A doubly exponential finite unramified quotient with a fixed-point-free scalar

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-doubly-exponential-finite-unramified-quotient-with-a-fixed-point-free-scalar.md)。以下保留全部证明正文。

# A doubly exponential finite unramified quotient with a fixed-point-free scalar

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $F=K(E[p])$, $\Delta=\mathrm{Gal}(F/K)$, and $m=p-1$. Let $S$ consist of the places over $p$ and the fixed bad primes. Assume $p$ is sufficiently large and $\Sha(E/\mathbf Q)[p]\ne0$. The [first-division-field theorem](../notes/2026-12-11-an-infinite-completely-split-class-tower-already-over-the-first-division-field-at-every-large-exceptional-primary.md) gives an infinite everywhere unramified pro-$p$ tower over $F$ in which $S$ splits completely. The following **finite** quotient imposes additional splitting at a full family of Frobenius classes.

**Theorem.** There is a finite extension $L/F$, Galois over $\mathbf Q$, everywhere unramified over $F$ and completely split over $S$, such that $H=\mathrm{Gal}(L/F)$ has exponent $p$, nilpotency class at most $p-2$, and
$$
              \log_p|H|\ \ge\ c_E\,4^{p-1}/p^2.                     \tag{1}
$$
In a complement to $\Delta$, a generator $\delta$ of the rational scalar matrices has $C_H(\delta)=1$. More generally every good prime of $K$ whose residual Frobenius generates a subgroup of $\Delta$ containing $\mathbf F_p^\times I$ splits completely after passage to $F$ in $L/F$. A bound $o(4^{p-1}/p^2)$ for the logarithmic degrees of these finite extensions at infinitely many $p$ would give vanishing of the entire usual $p$-primary there. No such upper bound is used here.

### Filtration and the actual finite quotient

Let $G$ be the maximal unramified $S$-split pro-$p$ group over $F$. Take $k=\mathbf F_p$ at split $p$, $k=\mathbf F_{p^2}$ at inert $p$, and let $\psi,\bar\psi$ be the two CM characters over $k$. For a character $\chi$ of $\Delta$ give its space the smallest **positive** weight $w(\chi)=a+b$ among $\chi=\psi^a\bar\psi^b$ with $a,b\ge0$. The action on scalar $tI$ is $t^{w(\chi)}$. Complex conjugation preserves the weights by interchanging the two characters. The defining conditions of $G$ are stable over $\mathbf Q$. Choose a complement to $G$ in the full extension over $\mathbf Q$ by profinite Schur–Zassenhaus, as $|\mathrm{Gal}(F/\mathbf Q)|$ is prime to $p$. Thus we can use an actual action of this finite group on $G$.

For $A=k[[G]]$ let $A_+$ be the augmentation ideal. Average a linear section of $A_+\to A_+/\overline{A_+^2}$ under the whole complement and choose a $\Delta$-eigenbasis in its image. These lifts give a minimal surjection of a complete free associative algebra $B=k\langle\!\langle X_i\rangle\!\rangle$ to $A$. Give each letter its character weight. Write $A_{\ge j}$ for the image of the closed span of words of weight at least $j$. These are closed two-sided ideals, because positive weights add under products and the source is compact. The complement preserves each weight space in the chosen span up to permutation of characters of equal weight, so the filtration is stable under $\mathrm{Gal}(F/\mathbf Q)$. Moreover $\delta=tI$, with $t$ a generator of $k_0^\times=\mathbf F_p^\times$, acts on $A_{\ge j}/A_{\ge j+1}$ by $t^j$. This follows on words before taking the quotient.

Set
$$
 H=\operatorname{im}\big(G\longrightarrow(A/A_{\ge m})^\times\big),\quad
 N=\ker(G\to H),\quad L=(F^{\mathrm{ur},p,S\text{-split}})^N.
$$
This image is a finite $p$-group: the quotient is finite dimensional and its augmentation ideal has $m$th power zero. In characteristic $p$, $(1+x)^p=1+x^p$ makes its exponent divide $p$. The commutator of $1+A_{\ge i}$ and $1+A_{\ge j}$ lies in $1+A_{\ge i+j}$; hence the class is at most $m-1$. The kernel is stable under the full complement, giving normality over $\mathbf Q$. If $h\ne1$ in $H$, the first nonzero filtered component of $h-1$ has index $1\le j<m$. Its scalar eigenvalue $t^j$ is different from one. This proves $C_H(\delta)=1$.

In the finite semidirect product each element of $H\delta$ is $H$-conjugate to $\delta$: that conjugacy class has $|H|/|C_H(\delta)|=|H|$ elements, filling the coset. Suppose $y$ lifts an element $x\in\Delta$ with $x^b=\delta$. Then $y^{\operatorname{ord}(x)}\in H$ centralizes $y^b$, which is conjugate to $\delta$, so $y^{\operatorname{ord}(x)}=1$. Applying this to arithmetic Frobenius gives the asserted splitting, including the cases where $x$ is not scalar.

### How many relations truncation must add

For the chosen generators let $d_\chi,r_\chi$ be the multiplicities in the duals of $H^1(G,k),H^2(G,k)$. The original compact-support relation bound and two degree-one generator bounds in the first-division-field theorem apply also for infinite $G$. In its proof a continuous central extension of $G$ by the finite additive $k$ is now pro-$p$; a global lift trivial over $S$ still factors through $G$ by maximality and still gives a section. All finite-dimensional compact-support bounds are unchanged. In the complete presentation the relation space is $I/\overline{B_+I+IB_+}=H^2(G,k)^\vee$ for $I=\ker(B\to A)$, by the augmentation resolution or its completed last-letter decomposition. Averaging character lifts in this space gives actual eigenseries generating the closed ideal, by complete Nakayama. Thus relations for characters of weight one start at weight $p$, since they have no linear terms and all their words have weight $1\bmod p-1$. For all other characters they start at $w(\chi)$. Write $b(\chi)$ for these lower weights.

In particular, at $t_0=1/4$ the same horizontal estimate gives a constant $\eta>0$, independent of all sufficiently large $p$ in either splitting type, with
$$
       1-\sum_\chi d_\chi t_0^{w(\chi)}
                           +\sum_\chi r_\chi t_0^{b(\chi)}\le-\eta .   \tag{2}
$$
Indeed the proof there gives for every fixed $0<t<1$ the limiting upper bound $1/(1-t)^2-8t+t^2+2t^2/(1-t^2)$, using the rational $3$-torsion and a uniformly summable local tail. At $t=1/4$ it equals $-19/720$. All inputs are the two multiplicity bounds and the compact relation estimate, so finiteness of $G$ is unnecessary for (2).

Let $s=\dim_{\mathbf F_p}N/\overline{N^p[G,N]}$. We can choose $s$ elements of $N$ normally generating it as a closed subgroup of $G$. To verify this, take lifts of a basis. If the normal subgroup they generate were too small, a finite $p$-group quotient would have nonzero residual image $P$ of $N$. The nonzero Frattini quotient $P/\Phi(P)$ has nonzero coinvariants under the finite $p$-group acting on it, contradicting generation of the original coinvariants. For each chosen element $g$, $g-1\in A_{\ge m}$ by definition of $N$, so it has a lift in $B$ supported in weights at least $m$. Adjoin these $s$ series to the original relations. Their closed ideal gives precisely $k[H]$, since quotienting a completed group algebra by the elements $g-1$ takes the quotient by their closed normal closure. The additional lifts need not be individual $\Delta$-eigenvectors. Their high weight was proved before choosing them.

Now apply the weighted algebra Golod–Shafarevich inequality to the finite algebra $k[H]$. It holds also for these possibly redundant generators and relations, by the last-letter augmentation sequence. If $h(t_0)>0$ is its finite weighted Hilbert polynomial there, (2) gives
$$
                    1\le h(t_0)(-\eta+s\,4^{-m}),\qquad
                    s>\eta\,4^m .                                    \tag{3}
$$
In particular an estimate polynomial in $p$ for the total number of normal relations needed to pass to this finite quotient is impossible under the original nonvanishing assumption.

### Finite group cohomology and the uniform arithmetic estimate

Set $D=d(G)$, $d_H=d(H)$, $r_H=\dim H^2(H,\mathbf F_p)$, $M=\log_p|H|$. The five-term exact sequence of $1\to N\to G\to H\to1$ gives $s\le D-d_H+r_H$, since its middle term $H^1(N,\mathbf F_p)^H$ is dual to the normal relation space. For every finite $d_H$-generated $p$-group $H$,
$$
                         r_H\le (d_H+1)M .
$$
Indeed take a series of quotients successively killing central subgroups of order $p$. For one such step $P\to Q$, the three terms of total degree two on the Hochschild–Serre page bound $h^2(P)\le h^2(Q)+d(Q)+1$; centrality ensures trivial action on the fiber cohomology. Every quotient has $d(Q)\le d_H$. Induction proves the claim, including the trivial group. Thus (3) gives $\eta\,4^m<D+(D+1)M$.

Finally $D\le\log_p h_F=O_E(p^2)$. For details, $n=[F:\mathbf Q]\le2(p+1)(p-1)$ for inert $p$ and $n\le2(p-1)^2$ otherwise. CM reciprocity places $F/K$ in the ray field of modulus dividing the fixed CM conductor times $p\mathcal O_K$, so conductor–discriminant gives $\log |\mathrm{disc}(F)|=O_E(n\log p)$. By Minkowski each ideal class is represented by an integral ideal of norm at most $C^n\sqrt{|\mathrm{disc}(F)|}$ for an absolute $C$. The number of ideals of norm at most $B$ is at most $B^2\zeta_F(2)\le B^2\zeta(2)^n$, by the Euler factors. This gives $\log h_F=O_E(n\log p)$ as claimed. Inserting this bound proves (1), and also shows $H\ne1$ and hence its exponent equals $p$.

The same construction truncated at any prime divisor $\ell\mid p-1$ makes every nonidentity element of the scalar subgroup of order $\ell$ fixed-point-free: the geometric weights now range from one to $\ell-1$. The proof gives $\eta4^\ell < D+(D+1)\log_p|H_\ell|$. Thus whenever $4^\ell/p^2$ tends to infinity one obtains genuine finite Frobenius groups $H_\ell\rtimes C_\ell$ of the corresponding logarithmic size over the fixed field $F^{C_\ell}$. For the full scalar group of composite order the assertion in (1) concerns its generators.
