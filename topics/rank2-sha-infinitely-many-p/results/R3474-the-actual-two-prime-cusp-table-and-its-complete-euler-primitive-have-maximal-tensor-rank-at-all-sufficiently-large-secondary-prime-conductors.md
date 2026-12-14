# R3474 — The actual two-prime cusp table and its complete Euler primitive have maximal tensor rank at all sufficiently large secondary prime conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-actual-two-prime-cusp-table-and-its-complete-euler-primitive-have-maximal-tensor-rank-at-all-sufficiently-large-secondary-prime-conductors.md)。以下保留全部证明正文。

# The actual two-prime cusp table and its complete Euler primitive have maximal tensor rank at all sufficiently large secondary prime conductors

Fix a good prime $q>3$ for $E:y^2=x^3+225$ and its original integrally normalized even modular symbol $F$. Write $G_s=(\mathbf Z/s)^\times$. At a distinct good prime $l$ consider the integral matrix
$$
 T(x,y)=F(a/(ql)),\qquad a\equiv x\pmod q,\quad a\equiv y\pmod l,
 \qquad (x,y)\in G_q\times G_l .
$$
Here and below the argument of $F$ may be translated by an integer. Define its primitive part $D$ by subtracting its two actual one-prime Euler faces using the identity-coordinate embeddings of the [squarefree Euler decomposition](../notes/2026-12-14-one-fixed-fricke-stable-set-of-genuine-cusps-realizes-every-punctured-second-symbol-and-its-prime-data-extend-through-all-exact-squarefree-euler-norms.md). Concretely subtract the row sums placed in column $y=1$ and the column sums placed in row $x=1$. The total sum is zero by the vanishing original central value and the Hecke relations. Thus $D$ has zero row and column sums and belongs to $I_q\otimes I_l$ over the integers. Matrix rank here is rank for the two different conductor factors, equivalently the minimum number of separated tensors over the indicated field.

**Theorem.** For every sufficiently large prime $l$, depending on $q$, one has
$$
                  \operatorname{rank}_{\mathbf Q}T=q-1,\qquad
                  \operatorname{rank}_{\mathbf Q}D=q-2.                \tag{1}
$$
Deleting row $x=1$ and column $y=1$ of $D$ preserves its rank, and every remaining entry equals the actual $T(x,y)$. In this submatrix there is a nonzero integral minor of order $q-2$ of absolute value at most
$$
                        (C_E\sqrt q\log(2ql))^{q-2}.                  \tag{2}
$$
In particular every prime $p\mid l-1$ exceeding this quantity preserves the full primitive rank in (1). For a set of relative density one of the primes $l$, there is such a $p$. The same relative density holds inside any fixed reduced progression. All sufficiently large ordinary and supersingular study primes are individually eligible for the size test; the density statement by itself makes no selection between them.

## A parity-resolved first moment

Write $a_m$ for the arithmetic weight-two Fourier coefficients of $E$. Fix a character $\chi$ at $q$, allowing the trivial character, and in this paragraph take $g=f\otimes\chi$ in its primitive normalization, meaning just the original form when $\chi=1$. Its coefficients away from $q$ are $a_m\chi(m)$, with the trivial character interpreted as one in the untwisted case. For positive fixed $d,n$, average over nonprincipal characters $\psi$ modulo $l$ of the specified parity $\delta$. Normalize the sum by $2/(l-1)$, whether or not the principal term was excluded. Then
$$
 \operatorname{Av}_\psi\bar\psi(n)\psi(d)L(g\otimes\psi,1)
 =\begin{cases} a_{n/d}(g)/(n/d),& d\mid n,\\0,&d\nmid n,\end{cases}
           +O_{g,d,n,\epsilon}(l^{-1/4+\epsilon}).                   \tag{3}
$$
The leading term is the same for both parities. This statement concerns the full matching parity family at prime conductor. We give its estimate to keep the single large conductor and the error explicit. For background on recovering forms from twisted central values see [Luo and Ramakrishnan, Determination of modular forms by twists of critical L-values](https://www.its.caltech.edu/~dinakar/papers/det.pdf).

Use the two sums of the weight-two central functional equation with direct cutoff $X=l^{3/2}$ and dual cutoff $Y\asymp_g l^2/X$. In this weight their smooth factors can be taken exponential: split the Mellin integral of the twisted cusp form along the imaginary axis, and apply Fricke to the lower part. Constants in the two exponential scales depend only on the fixed level. The direct series has terms $a_m(g)\psi(m)/m$; the dual has conjugate-form coefficients and the root factor, a fixed unit times $\psi(N_g)\tau(\psi)^2/l$ for each parity, up to the harmless common Gauss convention. This coprime twist formula follows by expanding the primitive Gauss translate of $g$ and applying Fricke; the additional fixed nebentype evaluated at $l$ is a unit of absolute value one independent of $\psi$.

In the direct sum the parity average selects $dm\equiv n\bmod l$ with coefficient one and $dm\equiv-n\bmod l$ with coefficient $\delta$. Only the former has a fixed positive equality $dm=n$. All other positive solutions have $m\gg_{d,n}l$ and are in at most two classes modulo $l$. Using $|a_m(g)|\ll_{g,\epsilon}m^{1/2+\epsilon}$ and exponential decay, their total contribution is $O(l^{-1} X^{1/2+\epsilon}+l^{-1/2+\epsilon})$. Removing the principal character in even parity contributes $O(l^{-1}X^{1/2+\epsilon})$. The smoothing of a fixed diagonal tends to one with error $O(1/X)$.

In the dual sum the parity average of the normalized square Gauss sum against any multiplicative character evaluation at a unit is bounded by $O(l^{-1/2})$, uniformly in the unit. Expanding its two Gauss variables and applying character orthogonality gives at most two classical Kloosterman sums divided by $l$, with nonzero arguments; Weil's bound applies. The excluded principal term contributes $O(l^{-2})$ to this average. Terms with $l\mid m$ vanish. Thus the dual contributes $O(l^{-1/2}Y^{1/2+\epsilon})$. Combining these estimates proves (3) after rescaling $\epsilon$. In particular the negative congruence has been retained in odd parity throughout; it has no fixed positive diagonal.

## The two-variable character matrix

Fourier transform the two indices of $T$ with weights $\bar\chi(x)\bar\psi(y)$. Rows and columns of mismatched parities pair to zero because $T(-x,-y)=T(x,y)$. Keep all even-even and odd-odd pairs, with nonprincipal $\psi$. If $\chi$ is nonprincipal, $\chi\psi$ is primitive of conductor $ql$. The integral definition of the modular symbol gives a fixed common nonzero period factor times
$$
            \tau(\bar\chi)\bar\chi(l)\,\tau(\bar\psi)\bar\psi(q)
                                L(f\otimes\chi\psi,1).                \tag{4}
$$
Indeed the additive Fourier expansion of the modular integral and the primitive Gauss identity give this equality for the even product character; one can use Abel limits at the cusp. The CRT Gauss identity gives the displayed separate factors. The fixed period factor is that of the even symbol for both blocks, including when the two component characters are individually odd.

Divide the columns by the common period factor and $\tau(\bar\psi)\bar\psi(q)$ and divide each nonprincipal row by $\tau(\bar\chi)\bar\chi(l)$. The trivial old row instead has the genuine norm factor from deleting $q$:
$$
               (a_q\psi(q)-1-\psi(q)^2)L(f\otimes\psi,1)             \tag{5}
$$
in even parity. In fact projecting the original table down to $l$ acts by $a_q-[q]-[q]^{-1}$, and the indicated common column denominator still includes $\bar\psi(q)$. Formula (3) with $d=1,q,q^2$ now shows that for $n$ coprime to $q$ its limiting row moment equals $-a_n/n$.

For each $c\in G_q$ fix a prime $n_c\equiv c\bmod q$ split in the CM field and away from $Nq$. Existence follows by Dirichlet in the joint reduced class with $n_c\equiv1\bmod3$. A good split prime has $a_{n_c}\ne0$: a trace-zero CM integer has norm three times an integer square, which cannot be the indicated prime. At each $n_c$ form the column combination in (3) in its parity, then divide by $a_{n_c}/n_c$. The limiting rows of the resulting matrix on $G_q$ are the characters $\chi(c)$ for nonprincipal rows and the negative constant function for the principal row. These row functions are independent in each parity. All approximations are uniform over these fixed finite sets, so for sufficiently large $l$ the two genuine blocks have their full row ranks. This proves the first part of (1).

## Rank of the real primitive and an integral witness

The face in column $y=1$ is the translate sum $(a_l-[l]-[l]^{-1})\Theta_q$. Its old-character evaluation has size $O_q(1+|a_l|)$, which is $O_q(\sqrt l)$ rather than bounded. After the column normalization in (4), its contribution to the *averaged* row moment at $n_c$ nevertheless tends to zero. Indeed
$$
    1/\tau(\bar\psi)=\psi(-1)\tau(\psi)/l
$$
for nonprincipal $\psi$. After the additional phase $\psi(q)\bar\psi(n_c)$, the parity average of $\tau(\psi)$ is bounded absolutely by a fixed constant: orthogonality leaves at most two unit complex exponentials, with an $O(1/l)$ correction for the principal character. This face therefore contributes $O_q(l^{-1/2})$ in each tested moment; the fixed nonprincipal old row denominators are bounded away from zero. This cancellation is needed at primes with large $|a_l|$.

The second face, in row $x=1$, is the full trivial-old row evaluated in the new variable, the same for every old character before row normalization. It is zero at odd $\psi$. At even $\psi$ its normalized moments are given by (5), with limit $-1$ after the $n_c$ scaling. Thus, for each nontrivial even $\chi$, subtracting it adds a constant function of $c$ times the bounded scalar $1/(\tau(\bar\chi)\bar\chi(l))$ to the character row. To avoid any parity mismatch introduced by the individual faces, test all nonprincipal old rows against *both* parity families of new characters. In the mismatched block the original row was zero; the first face gives an error tending to zero and the second face again gives at most a constant in $c$. In each new parity test take the nonprincipal Fourier projections in $c$, which remove all these constants simultaneously. The limiting matrix on the nonprincipal old characters is the identity, with the odd and even nonprincipal characters detected in their matching block. This gives rank at least $q-2$. The zero column sums give the opposite bound.

Since the rows of $D$ sum to zero as row vectors and the columns sum to zero as column vectors, deleting any one row and any one column preserves rank over every field. Outside the two identity axes the entries are exactly the true $F(a/(ql))$. The continued-fraction decomposition into a fixed finite list of Manin symbols gives their uniform absolute bound $C_E\log(2ql)$. Hadamard's bound on one nonzero minor of the remaining matrix gives (2).

For completeness, for fixed $A>1$ the number of integers up to $x$ with all prime factors at most $(\log x)^A$ is $O_A(x^{1-1/(2A)+o(1)})$. Rankin's bound at $\sigma=1-1/(2A)$ gives $x^\sigma\prod_{r\le (\log x)^A}(1-r^{-\sigma})^{-1}$; the logarithm of the product is $O_A(\sqrt{\log x})$ by comparison with the sum over integers. Taking $A>q$ and applying the bound to $l-1$ shows that the exceptional primes are $o(x/\log x)$. This proves the asserted relative densities and unboundedness of the study primes.

The witness is one minor of the complete Euler primitive, after both real Hecke faces have been removed. A projection onto the specified new degree-two angular coefficient uses the entire new-coordinate axis; (1) does not localize its surviving directions to that coefficient. It gives no finiteness theorem for the original usual primary groups without an additional estimate on that projection.
