# A normal basis of actual values of the conductor-ninety elliptic function and simultaneous nonvanishing of its full angular sums on one original rational translate

Let $A:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Use the fixed [original conductor-ninety elliptic function](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md)
$$
    G(Z)=\frac1{90}\sum_{d\in(\mathcal O_K/90)^\times}
                     \overline{\epsilon(d)}\,E_1^*(Z+T_d).
$$
It is $K$-rational with simple poles at the distinct old torsion points $-T_d$ and is regular at $O$. Put $D=\deg G$. Fix **any** nontorsion $P\in A(\mathbf Q)$. Take arbitrary mixed conductors $N>1$ supported on split primes outside a fixed finite set, at sufficiently large $N$. A primitive label means $S\in A[N]$ with $\operatorname{Ann}_{\mathcal O_K}(S)=(N)$.

The $\varphi(N)^2$ actual values $G(P+S)$ form a **normal basis of $K(A[N])/K$**. In particular a full angular sum at this rational translate with nonzero $K$-coefficient row is nonzero. Its generated field is exactly the fixed field of the translations stabilizing the coefficient row in $(\mathcal O_K/N)^\times$. For example choose the two orientations at each prime of $N$ and write a primitive label as $(a,b)\in((\mathbf Z/N)^\times)^2$ after fixing a basis. The row consisting of the least positive representatives of $a/b$ gives exactly the original projective field $K((\psi_A/\bar\psi_A)\bmod N)$. The integer representatives of any surjective cyclic angular quotient give its complete corresponding cyclic field.

There is simultaneous additive nonvanishing across distinct mixed conductors. Let $I$ be any finite collection of distinct pairs $(N,S)$ in these layers and let $\xi_{N,S}$ be arbitrary algebraic units. For every $\epsilon>0$,
$$
 h\left(\sum_{(N,S)\in I}\xi_{N,S} G(P+S)\right)
 \ \ge\ \sum_{(N,S)\in I}
                        D\big(\widehat h_A(P)-O_{P,G,\epsilon}(N^{-2+\epsilon})\big).       \tag{1}
$$
In particular the sum never vanishes for nonempty $I$. If all coefficients are algebraic integers and even a single nonzero coefficient is a unit, the same pole argument proves nonvanishing without a uniform lower estimate from the other terms. These statements allow all the roots of unity in multiplicative or additive Fourier weights. They concern the complete sum, with every requested label retained.

## A place for each term and each old pole

Let $L=K(A[90])$. For every old pole $T$ apply the [CM primitive divisor theorem of Streng, including (4.4)](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf) over $L$ to the fixed point $T-P$. Away from a finite exceptional set the relevant places satisfy
$$
                      \operatorname{Ann}(\overline{T-P})=(N).           \tag{2}
$$
The normalized logarithmic norm of their primitive denominator, in the square-root denominator convention, is
$$
                    \varphi(N)^2\widehat h_A(P)+O_{P,G,\epsilon}(N^\epsilon).
                                                                         \tag{3}
$$
Indeed $\operatorname{Nm}(N)=N^2$ and every rational prime $p\mid N$ gives two distinct ideals of norm $p$, so the product in Streng's formula is $\prod_{p\mid N}(1-1/p)^2$. Only finitely many $T$ occur. Any fixed finite set of places may be discarded for all sufficiently large $N$, since each fixed point has a single first ideal of apparition at each such place. In particular discard places of bad reduction of the curve or of the function and places where old poles meet or their simple leading coefficients cease to be units. No place above $p\mid N$ satisfies (2): in ordinary characteristic $p$ one CM direction of the geometric $p$-power torsion has trivial reduction, whereas the annihilator $(N)$ requires an element primitive in both directions.

Fix such a place and extend it to $L(A[N])$. The torsion of exact CM annihilator $(N)$ reduces bijectively onto the corresponding special-fiber labels. There is exactly one $S_*$ reducing to $T-P$. This label generates the full $\mathcal O_K/N$-module. Frobenius there fixes $S_*$, hence fixes all of $A[N]$, so the original place of $L$ splits completely. The value $G(P+S_*)$ has a pole with order equal to the formal depth of $P+S_*-T$. This is the depth of $[N](T-P)$ since $N$ is a unit at the place. Every other label in this layer gives an integral value. Indeed reaching any pole $T'$ would require $\bar S'=\bar S_*+(\bar T'-\bar T)$. Since the old difference has order coprime to $N$, this is possible only for $T'=T$ and $S'=S_*$.

In fact every label of a different conductor $M$ is integral there. The integer order of any primitive label of $A[M]$ remains exactly $M$ on reduction at any good place under consideration. If its residue characteristic does not divide $M$, this is étale specialization. If it is a study prime $r\mid M$, the étale CM component of an $r$-primitive pair has its full order $r^{v_r(M)}$, and the other prime factors survive unchanged. An equality $\bar S'=\bar S_*+(\bar T'-\bar T)$ forces the old part to vanish and then forces $M=N$ by the integer orders. This argument only uses the poles of $G$. It makes no assumption on the locations of its zeros.

## Normality, the exact angular fields and the height sum

Enlarge the fixed excluded set of study primes so that the CM image over $L$ contains the full product of the local unit groups at all remaining primes, independently of the old action. Thus for each $N$ all primitive labels form a free transitive orbit of size $\varphi(N)^2$ over $L$, and also over $K$. At a place in (2), every chosen label can be made the distinguished one by selecting the place above it. Suppose $\sum a_S G(P+S)=0$ with $a_S\in L$ not all zero. Choose a label of minimum valuation among the nonzero coefficients at that base place and make it the distinguished label. Its term has strictly smaller valuation than every other term, a contradiction. This proves linear independence over $L$. The values are in $K(A[N])$ since $P,G$ are defined over $K$, and their cardinality equals its degree. Hence they form the asserted normal basis over $K$. Applying any Galois automorphism merely permutes its elements. Uniqueness of basis coordinates now identifies the stabilizer and proves the field statements.

At each external place distinguishing a given $(N,S,T)$, a unit-weighted sum has precisely the pole order of that single term. The places for different triples are disjoint by the preceding arguments. For one fixed $T,S$ the normalized sum of its pole logarithms over the distinguished places is (3) divided by $\varphi(N)^2$, by complete splitting and transitivity of the primitive orbit. The error becomes $O_{P,G,\epsilon}(N^{-2+\epsilon})$ after adjusting $\epsilon$, since $\varphi(N)\gg_\delta N^{1-\delta}$ for every $\delta>0$. Summation over the $D$ simple poles and over all selected terms gives (1), with the usual local-degree weights after any further coefficient extension. If just one coefficient is a unit and the others integral, only the places for that one term are needed to exclude zero.

For $P=O$ the point $T-P$ is torsion. It no longer has primitive denominator ideals at arbitrarily large $N$, and $G(O)=0$ itself. The proof therefore gives genuine nonvanishing at a fixed original nontorsion rational translate without deciding the unshifted ordinary center.
