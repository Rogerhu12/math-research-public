# Variation of the entire binary Cassels matrix at a fixed set of true-pole candidates

**Proved.** Keep $p,g,Q=\prod_{i=1}^m q_i,d=QR$ and the local conditions of [the pole-column theorem](R2119-the-pole-columns-of-the-distinguished-cassels-row-and-the-exact-one-pole-two-selmer-group.md). Thus $m$ is odd, $q_i\equiv3\bmod4,\ (q_i/p)=1$, and $R$ is an odd product of distinct primes $r\ge5,\ r\equiv3\bmod4,\ (r/p)=-1$. Use additive notation for quadratic symbols, writing $[z/\ell]=0,1$ according as the ordinary Legendre symbol is $+1,-1$.

The isogeny Selmer group $S_\psi=\langle-1,p,q_1,\ldots,q_m\rangle$ is the same for all these twists. Its alternating Cassels form kills the rational torsion class $-1$. Denote the induced matrix on the quotient by $C_R$, with ordered basis $p,-q_1,\ldots,-q_m$ and zero-based index for the first entry. For any second admissible odd product $R'$, put $\Delta=\mathrm{supp}(R)\mathbin{\triangle}\mathrm{supp}(R')$ and define
$$
   a_{ri}=[r/q_i],\qquad \eta_i=\sum_{r\in\Delta}a_{ri},\qquad
   b_{ij}=[-q_i/q_j]\quad(i\ne j).
$$
Then the entire change in the matrix is given over $\mathbf F_2$ by
$$
\begin{split}
 (C_{R'}-C_R)_{0i}&=\eta_i,\\
 (C_{R'}-C_R)_{ij}&=\sum_{r\in\Delta}a_{ri}a_{rj}
                          +\eta_i b_{ji}+\eta_j b_{ij}\qquad(1\le i<j\le m).
\end{split}                                                        \tag{1}
$$
In particular one reference matrix suffices for every set of contacts with this fixed $Q$; the changes involve only quadratic residue symbols of the listed primes. As contact sets vary, every alternating matrix of size $m+1$ occurs infinitely often. The full two-Selmer dimension of the twist equals $1+\dim\ker C_R$. Each nonsingular matrix excludes the corresponding binary discriminants for an original point with the signed positive-rank projection. There is no bound on the number of pole candidates or contacts. This gives a comparison of support classes for fixed $Q$; it does not determine its reference pole–pole entries from the Legendre symbols alone.

## Comparison on the common two-torsion

Identify the two source two-torsion modules canonically and write $M$ for their common module. The sequence comprising the diagonal kernel line, $M$, and its quotient line is independent of the twist. In the cohomological Cassels formula, choose identical global lifts and identical global Brauer cochain for the two pairings. Subtraction leaves the local corrections between the full Kummer lifts of the first argument, paired with the second argument by local Hilbert symbol. The local difference lies in the image of the diagonal line; any lift to that line has the same pairing, by local isogeny duality. This follows directly from the local-cochain definition in Morgan–Smith, [*The Cassels–Tate pairing for finite Galois modules*](https://arxiv.org/abs/2103.08530).

At two the characters of every basis argument $p,-q_i$ are unramified, including the possibility of being trivial. Both twists have the same unique unramified Kummer lift for such a class, by the one-pole two-adic argument. At $p$ the difference of the two twists is a square, and the same holds at the real place. Unchanged good primes give zero. At a contact common to both twists, their full local Kummer lines coincide: in the squareclass group of the unramified quadratic completion there is a unique class of odd valuation with nonsquare norm class in the base field. This is the generator in each of the two ramified twists.

At a toggled contact $r\in\Delta$ the basis arguments are units. For a quotient class trivial locally take lift zero in both twists. For the nontrivial unramified quotient class, the old good Kummer lift has even valuation and the ramified Kummer lift has odd valuation, under Shapiro for the unramified quadratic completion. The difference is represented by a class of odd valuation from the diagonal line. As the second argument is a unit only this valuation affects the Hilbert symbol. Thus this place contributes $[n/r][x/r]$ for basis arguments $n,x$. Here $[p/r]=1$, while $[-q_i/r]=[r/q_i]=a_{ri}$ by quadratic reciprocity.

## The correction at a pole

Fix $q=q_k$. Both twists ramify there and differ by the unramified character $\eta=\eta_k$ times the nontrivial unramified binary character $U$. Write $P$ for the diagonal point of $M$ and $\pi:M\to\mathbf F_2$ for the quotient map. Here $M$ is a split plane: all its points are rational locally. For either ramified twist, reduction to the good curve over the ramified extension shows that all its local two-primary points are two-torsion. The full Kummer map on $M$ is injective: the local subgroup has exponent two. Its composite with the quotient on cohomology is an isomorphism $M\to\mathbf Q_q^\times/\mathbf Q_q^{\times2}$, since $L_\phi=0$ and $L_\psi$ is the full space. Write $D(P_0)$ for the old full Kummer class of a point $P_0\in M$. On inertia $D(P_0)$ has valuation vector $P_0$: a half of $P_0$ on the original good variety is unramified, and twisting by the ramified character changes it by $P_0$. The quotient $n=\pi D(P_0)$ therefore has valuation $\beta=\pi(P_0)\bmod2$. Also $\pi D(P)=U$, the connecting character $\chi_{-4}$ at $q$.

Changing to the new twist changes the full Kummer class of the same point by $\eta U P_0$; this follows by using the same half of $P_0$, as a twisting sign changes it by $P_0$. If $\beta=0$, then $P_0=0$ or $P$. For a unit $n$, the resulting diagonal correction is exactly $\eta[n/q]U$. It pairs trivially with any unit and contributes $\eta[n/q]$ against a second argument of odd valuation. If $\beta=1$, the quotient of the new Kummer class of $P_0$ is $n+\eta U$. To recover $n$ use $P_0+\eta P$ in the new twist. The diagonal correction now has valuation $\eta$, since the two Kummer inertia vectors differ by $\eta P$. When the second argument $x$ is a unit this contributes $\eta[x/q]$. These cases suffice for all off-diagonal basis entries: at a given pole at most one of two distinct basis vectors has odd valuation. Diagonal entries vanish by alternation. This gives precisely the two pole corrections in (1). For $p$ the pole corrections vanish because $p$ is square at every $q_k$.

## Prescribing the matrix

Let $H(a)$ denote the additive change displayed in (1) from one toggled prime of residue vector $a=(a_i)$. This is a notation for one summand; we always add an even number of primes to an odd contact set. Dirichlet's theorem and the Chinese remainder theorem provide infinitely many new admissible primes of each specified vector, avoiding the previous support. Two new primes of vectors $0,e_i$ give first-row change $e_i$. Four new primes of vectors $0,e_i,e_j,e_i+e_j$ have zero first-row change. All terms linear in the vectors cancel, and the quadratic term in (1) flips exactly the $ij$ pole–pole entry. First set the desired first row by pairs, then correct all pole–pole entries by quartets. Every prescribed alternating matrix is obtained, even starting from any fixed contact support. Further pairs of distinct primes with vector zero preserve the matrix and give infinitely many distinct supports.

Finally $S_\phi=\langle p\rangle$ is exhausted by the opposite kernel point, so the full two-Selmer group identifies with the radical of the pairing on $S_\psi$. Its dimension is the asserted $1+\dim\ker C_R$. In particular, when $C_R$ is nonsingular the true Mordell–Weil rank of the modular factor is zero, independent of any finiteness conjecture on Tate–Shafarevich.
