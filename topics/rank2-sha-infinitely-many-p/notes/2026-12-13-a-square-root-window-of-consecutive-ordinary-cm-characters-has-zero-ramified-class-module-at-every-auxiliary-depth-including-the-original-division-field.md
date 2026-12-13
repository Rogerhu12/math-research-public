# A square-root window of consecutive ordinary CM characters has zero ramified class module at every auxiliary depth including the original division field

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. For each $v\mid7$ let $K_n^v$ be the degree $7^n$ layer of the one-sided extension unramified outside $v$. Fix any positive function $L(x)\longrightarrow\infty$. On a set of relative natural density one among rational primes $p$ split in $K$, for **both** study primes $\mathfrak p\mid p$, both $v$, all $n\ge0$ and every integer
$$
                   2\le k\le \frac{\sqrt p}{(\log p)L(p)},           \tag{1}
$$
we have
$$
       e_{\theta_{\mathfrak p}^{\,k}} X\big(K_n^v(E[\mathfrak p^\infty])\big)=0.
                                                                        \tag{2}
$$
Here $\theta_{\mathfrak p}$ is the character on $E[\mathfrak p]$, and $X$ is the Galois group of the maximal abelian pro-$p$ extension unramified outside the marked study prime. Its other auxiliary and wild study actions are unrestricted. Consequently the same tame component of the ordinary $p$-class group vanishes at every finite study-division level $K_n^v(E[\mathfrak p^m])$, $m\ge1$. On the full field $K_n^v(E[p])$ the component for the indicated character of the actual CM line also vanishes. This includes $n=0$, the original bare full division field. The range starts immediately after the original character $\theta_{\mathfrak p}$. No vanishing in weight one is used.

## The fixed integral values and their heights

Use the fixed old modulus $\mathfrak g$, old point $V$ and the functions $R_k$ of the [logarithmic depth estimate](2026-12-13-an-explicit-logarithmic-stabilization-depth-for-the-actual-class-groups-of-all-one-sided-cm-division-layers-and-the-two-original-characters-of-the-full-division-field.md). Choose its fixed smoother $u$ nonreal with $u/\bar u$ not a root of unity, possible in the required old progression. At conductor $v^b$, $b=n+1$, let $T$ be primitive and let $\phi$ be primitive on the cyclic wild quotient $D_b$ of order $7^n$. Write
$$
     A_{k,b}(\phi)=\sum_{j\in D_b}\phi^{-1}(j)R_k([j]T).
$$
For $n=0$ use the trivial character and the six-unit sum at a primitive $v$-division point. Summing Lamplugh's Lemma 6.4 over the corresponding ray classes gives the same imprimitive finite formula, including the Euler deletion at $v$ in this case. For $n>0$ it is exactly his Theorem 6.5. In all cases the complex value is nonzero for $k\ge2$. Indeed the unitary Hecke $L$-function is evaluated at $k/2$, in the absolutely convergent Euler product for $k>2$. At $k=2$ its unitary character $\eta$ has nonzero infinity type, as does $\eta^2$. The inequality $3+4\cos t+\cos(2t)\ge0$ in the Euler logarithms shows that $\zeta_K(s)^3|L(s,\eta)|^4|L(s,\eta^2)|$ is bounded below as $s\downarrow1$. Removing finitely many factors does not affect this. A zero of $L(1,\eta)$ would contradict the simple pole of $\zeta_K$ and holomorphy of $L(s,\eta^2)$ at one. All deleted factors are nonzero. The smoothing factor $N(u)-u^k\phi(\operatorname{Art}(u))$ is nonzero by absolute values if $k>2$, and by the choice of $u/\bar u$ if $k=2$. [Lamplugh, §§6–7](https://doi.org/10.1112/jlms/jdv004).

For the absolute logarithmic Weil height we claim, uniformly in $b,k,\phi$,
$$
                         h(A_{k,b}(\phi))\ll k(\log(2k)+b).           \tag{3}
$$
At a complex embedding use the fixed lattice uniformization. The distance from each primitive $[j]T$ to every old polar point is $\gg7^{-b/2}$: a nonzero difference lies in the lattice divided by a fixed old denominator times a generator of $v^b$, of complex absolute value $7^{b/2}$. The same holds at the conjugate embedding. Cauchy's formula on a disk of half this radius for the fixed simple-pole functions bounds the $(k-1)$st derivative by $(k-1)!C^k 7^{bk/2}$, after increasing $C$ to account for the order-one poles. There are at most a constant times $7^b$ summands, proving the asserted archimedean contribution.

For the finite-place bound work over a fixed field where $E$ has good reduction at its old bad places and where the fixed old pole labels are rational. It suffices to do this locally since these places and labels are finite. Away from a finite set, the simple-pole functions are integral off their polar sections, and the invariant differential and its vector field extend as a basis. At each of the finitely many remaining places a fixed denominator makes the simple-pole functions regular on the complement of the closures of those sections in the good model. Indeed their only further poles can be vertical, and the model is regular. The old invariant vector field differs from an integral invariant vector field by a fixed scalar. Its successive application therefore costs at most a fixed denominator to the power $k$. At residue characteristic different from 7 the primitive points retain their exact 7-power order, whereas the reductions of all old poles have order prime to 7. At residue characteristic 7 each old pole stays nonzero of prime-to-7 order. Thus evaluation takes place in the indicated open model everywhere; this also applies to the primitive point of order 7 when $n=0$. The nonarchimedean triangle inequality keeps the bound independent of the number of summands. Summing over the fixed bad places proves (3).

## An exceptional prime consumes a positive fraction of the height

For a fixed $b$ it suffices to count with just one chosen primitive $\phi_0$. The value $A=A_{k,b}(\phi_0)$ lies in $M=K(E[v^b],\mu_{7^n})$. An automorphism over $K$ acts on $T$ by a scalar and on $\phi_0$ by a power, so its value on $A$ is a root-of-unity multiple of the coefficient with that power character. The projection to $\operatorname{Gal}(K(\mu_{7^n})/K)$ is surjective, since $K$ and the cyclotomic field of 7-power conductor are disjoint over $\mathbf Q$. Therefore all primitive characters occur with equal multiplicity among the $K$-conjugates, up to these unit factors.

Fix $C\ge1$. Suppose $p$ is a permitted split study prime with $c(p)=v_7(p^6-1)\le C$ and some primitive coefficient is not a unit at some place over $p$. All coefficients are integral there. Frobenius at the marked place permutes the characters by the $p$-power map and the points by a CM scalar. The full orbit of that character is consequently nonunit. Its proportion among primitive characters is at least $1/(6\cdot7^C)$, since $\langle p\rangle$ contains $1+7^C\mathbf Z_7$ in the units modulo $7^n$. This includes $n\le C$ and, with the same lower bound, the singleton $n=0$. The field $M$ is unramified at $p$, so each positive valuation contributes at least one in the normalization $v_p(p)=1$. Evaluating all conjugates at the same place over $p$, and allowing a factor of two for the embeddings of $K$, gives
$$
 \sum_{\substack{p:\ c(p)\le C\\ \text{some coefficient at }(k,b)
                    \text{ is nonunit}}}\log p\ll_C h(A^{-1})
                      =h(A)\ll_C k(\log(2k)+b).                     \tag{4}
$$
The displayed sums omit the fixed bad primes and $p\le k$, which are never needed. Formula (4) counts divisibility of a single coefficient at any possible marking. Its proof uses the relative frequency of nonunit conjugates, so no growing number-field degree occurs on the right.

## Summing the degrees in the growing window

Take $X<p\le2X$ and $2\le k\le K<X$. On $c(p)\le C$ all primitive coefficients with $b>2C+\log_7(d_0k)+1$ are already units by the translated-pole argument of the cited logarithmic depth estimate. Sum (4) over the other $O_C(\log(2k))$ levels and all $k\le K$. The number of study primes in this dyadic interval for which even one of these tests fails is
$$
                       O_C\!\left(\frac{K^2\log^2(2K)}{\log X}\right).       \tag{5}
$$
With $K=\sqrt{2X}/(\log X\cdot\inf_{X\le x\le2X}L(x))$, the count is $o_C(X/\log X)$. As in the [fixed-layer theorem](2026-12-13-one-fixed-layer-supports-the-entire-usual-selmer-group-in-two-one-sided-seven-adic-towers-for-density-one-of-the-ordinary-study-primes.md), the complementary primes with $c(p)>C$ have relative density $7^{-C}$ among the split primes. Summing dyadic intervals and then letting $C$ increase proves the density-one statement for simultaneous units. All four choices of $v$ and $\mathfrak p$ are permitted by finite intersection.

To obtain (2), for a component $\phi\theta_{\mathfrak p}^k$ use Lamplugh's elliptic-unit criterion in weight $k$. At auxiliary depth zero the imprimitive finite sum has one additional Euler factor at $v$ compared with the value for the base modulus $\mathfrak g$; this factor is integral at the study place. Integrality of the base value and of each primitive value follows by using the second smoother congruent to one modulo the full modulus with $N(u')-(u')^k$ a study unit, as in the logarithmic depth estimate. A unit finite sum therefore gives the unit required in his Theorem 7.7. In the range (1) the anomalous exceptional character cannot occur: on study inertia the cyclotomic character is $\theta_{\mathfrak p}$ and $2\le k<p-1$. The main conjecture and the absence of finite Iwasawa submodules now give the vanishing of $X$ in every indicated component, with its full wild study action. Base change of Hilbert class fields and prime-to-$p$ descent from the full first division field to the one-sided one yield the asserted actual class groups, as in the logarithmic depth estimate. The split CM dual pair at the remaining weight one still contains the original Selmer obstruction.
