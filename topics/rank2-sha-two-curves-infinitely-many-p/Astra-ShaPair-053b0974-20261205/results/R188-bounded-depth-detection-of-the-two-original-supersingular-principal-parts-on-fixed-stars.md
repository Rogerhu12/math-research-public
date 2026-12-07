# Bounded-depth detection of the two original supersingular principal parts on the fixed 5- and 13-isogeny stars

Put $K=\mathbf Q(i)$, $d_1=137,\ d_2=219,\ \ell_1=137,\ \ell_2=73$. We use the two primitive forms $G_i=\theta_{\eta_i}$ of levels $4\ell_i$ of R165 and their common fine cover $X=X_1(4\ell_1\ell_2)$ from R166. The character $\eta_i((w))$ is the quadratic residue symbol of $w\bmod\delta_i$, where $\delta_1=11-4i,\ \delta_2=3-8i$. Write $\omega$ for the Hodge bundle on $X$, $S_p$ for the set of geometric supersingular points, $g_\omega=\deg_X\omega$, and $b_0=1/(2\sqrt2\,i)$. All geometric counts below are on this fixed curve. In particular $|S_p|=(p-1)g_\omega$ at all sufficiently large good primes.

Let $\mathcal P$ be any fixed positive-density set of split good study primes at which $\chi_{\ell_1}(p)=\chi_{\ell_2}(p)=1$, with compatible study embeddings of the fixed old field. A concrete choice is $p\equiv1\bmod 8\cdot3\cdot73\cdot137$. At these primes let
$$
 D_i=\left.\partial_T(\mathbf H_{i,-}-\mathbf H_{i,+})\right|_{T=0},
 \qquad T=(1+p)^s-1 .
$$
Pull back both forms to $X$. R166 provides one fixed meromorphic weight-one test $h$ on $X$. Its poles are ordinary at these primes, and its reduction has at most $O_X(1)$ zeros. For each $a\ge1$, R170 provides a meromorphic weight-one representative $R_{i,a}$ for $D_i\bmod p^a$, with poles only along the integral Hasse lift $E_{p-1}=0$. The normalization of $h$ includes the original two old tests, the inverse degrees of the two forgetful maps and the dual diamond-character projections. For each $i$ the sum over all geometric disks (equivalently the sum of closed-point residue traces over a field of definition) is
$$
 \sum_{x\in S_p}\operatorname{Res}_x\mathrm{KS}(h R_{i,a})
       =-M'_{d_i}(0)/b_0\pmod {p^a}.                              \tag{1}
$$
The two summands use the primitive forms $G_{137}$ and $G_{73}$ with their corresponding tests. In particular (1) accounts for the physical old labels before the common-cover count.

## Statement

For every $\varepsilon>0$ there are an integer $a\ge1$ and a subset of $\mathcal P$ of lower prime density at least $\operatorname{dens}(\mathcal P)-\varepsilon$ with the following properties. Discard finitely many primes so that $p>2a+2$. Put $W=W(\overline{\mathbf F}_p)$, $W_a=W/p^a$. For each pair $u=(u_1,u_2)\in W_a^2$ with nonzero reduction, use the two original rows to form
$$
 \mathcal P_x(u)=\mathrm{pp}_x\,
       \mathrm{KS}\bigl(h(u_1R_{1,a}+u_2R_{2,a})\bigr).
$$
Here $\mathrm{pp}$ is the full negative Laurent part at the Hensel lift of the supersingular point. Its coefficients are the disk residues against $1,t,\ldots,t^{N-1}$ in a uniformizer $t$ at that lift. R170 allows $N\le a+1$ for this range of $p$.

* For every such pair the number of $x$ with $\mathcal P_x(u)\ne0$ is at least $(|S_p|-C_X)/6$, with $C_X$ independent of $p$, $u$ and $a$.
* For every $y\in S_p$ outside a set of at most $C'_X$ points independent of $u$, the two collections of principal parts on the union of its complete 5- and 13-isogeny stars detect every pair with nonzero reduction. One can choose $\gg_X p$ centers whose target sets are pairwise disjoint. Quantitatively the two-column map on each of these unions has its two elementary-divisor exponents at most $a-1$ over $W_a$, with exponent $a$ designating a zero invariant factor.

These are bounded-precision assertions about the local expansions paired with the actual test $h$. The constant coefficient of the testing jet is the residue used in (1); the other jet coordinates are recorded separately.

## The fixed logarithms and their Hecke identities

Take $w_5=2+i,\ w_{13}=3+2i,\ z_q=\bar w_q/w_q$. The roots $i\bmod\delta_i$ are $37\bmod137,\ 46\bmod73$. Direct quadratic reciprocity or Euler's criterion gives
$$
\begin{array}{c|rrrr}
q&\eta_1(w_q)&\eta_1(\bar w_q)&\eta_2(w_q)&\eta_2(\bar w_q)\\\hline
5&1&-1&1&-1\\
13&1&-1&-1&1 .
\end{array}                                                        \tag{2}
$$
Both $z_q$ have nonzero valuations at their two distinct Gaussian primes over $q$, so neither is torsion. Apply the fixed-family logarithm theorem in the mother topic, R1239, to $K$ and this fixed pair. Off a set of upper prime density $<\varepsilon$, the valuations of both logarithms at either study embedding are bounded by an absolute integer depending on $\varepsilon$. Thus
$$
 c_q=\log_p(z_q)/\log_p(1+p),\qquad
 t_q=v_p(c_q),\qquad 0\le t_q<a\quad(q=5,13) .                   \tag{3}
$$
The division subtracts one from the unnormalized depth. We use the same fixed $a$ for the whole retained set.

Write $\epsilon_i=\eta_i(\pi)=\eta_i(\bar\pi)\in\{\pm1\}$. On the ordinary locus the entire geometric weight-one correspondence, with its usual tame-level normalization, satisfies
$$
 T_qD_i=2\eta_i(w_q)c_q\,G_{i,\alpha_i},\qquad
 G_{i,\alpha_i}=G_i-\epsilon_iV_pG_i.                             \tag{4}
$$
Indeed the two eigenvalues at weight $s$ are $\eta_i(w_q)\langle\bar w_q\rangle^s+
\eta_i(\bar w_q)\langle w_q\rangle^s$ and its counterpart with $w_q,\bar w_q$ interchanged. They both have constant term zero by (2); their derivatives differ by $2\eta_i(w_q)c_q$. The two branches have identical weight-zero specialization $G_{i,\alpha_i}$, so the derivative of the weight-dependent Hecke action cancels in taking the difference. The ordinary stabilization and the weight-one Fourier expansion, whose coefficients are rational, give on the ordinary locus modulo $p$
$$
 G_{i,\alpha_i}=G_i-\epsilon_iG_i^p/A,\qquad A=\mathrm{Ha}.       \tag{5}
$$
This is the equality of weight-one sections from R165, including the Hasse factor in the chosen frame. As a meromorphic section the right side has only simple supersingular poles.

## Passing the logarithmic depth to geometric principal parts

In the completed smooth disk at $y$ fix a frame of $\omega$ and a parameter $t$ at the simple zero of $E_{p-1}$. The principal-part module over $W_j=W/p^j$ is $W_j((t))/W_j[[t]]$. Reduction and the inclusion
$$
 \overline{\mathbf F}_p((t))/\overline{\mathbf F}_p[[t]]
     \longrightarrow W_{t_q+1}((t))/W_{t_q+1}[[t]],
 \qquad L\longmapsto p^{t_q}\widetilde L
$$
are taken coefficient by coefficient; the displayed inclusion is injective and independent of the coefficient lifts. A change of local coordinate, including a displacement of the center by an element of $pW$, preserves regularity and gives the same localized completed ring at each finite precision. Indeed the ratio of the two defining equations is invertible on the punctured disk modulo $p$, hence invertible there modulo $p^j$ by nilpotence. This allows for the Hecke pullback of the Hensel zero to move within its disk.

Correspondences of degree $q=5,13$ are etale on the noncuspidal prime-to-$p$ fine curve, and the differential isomorphisms on isogeny edges have unit factors there. Thus $T_q$ is a sum over its $q+1$ edge pullbacks on the completed disks, with the standard common normalization by a $p$-unit. Its source is regular if all terms from the target disks are regular. To use (4) formally on the punctures, restrict the R170 representatives to the open where $E_{p-1}$ is invertible and apply the correspondence there. Its preimage on both sides is the ordinary open modulo $p^j$; the same pullbacks restrict to each localized formal disk. Equivalently one can clear the finitely many Hasse denominators, including their edge pullbacks. Then equality on the ordinary locus is equality of sections, since a local equation of the special-fiber Hasse divisor remains a nonzerodivisor modulo $p^j$. The Kodaira--Spencer map is an isomorphism on the noncuspidal curve. At every target where $h$ is a unit, vanishing of the displayed differential principal part is therefore equivalent to regularity of the corresponding unpaired weight-one section.

Use (4) at precision $t_q+1$, followed by (5). Up to a nonzero common scalar and a local frame, the simple principal part seen at the source is $p^{t_q}$ times the mod-$p$ principal part of
$$
 -\frac{\bar u_1\eta_1(w_q)\epsilon_1G_1^p+
         \bar u_2\eta_2(w_q)\epsilon_2G_2^p}{A}.                    \tag{6}
$$
In particular it is nonzero when the numerator of (6) is nonzero at the source. This step only uses (5) modulo $p$; (3) and the coefficientwise inclusion supply every digit needed to read it at the asserted precision. Vanishing of all the original target principal parts at precision $a$ would imply vanishing after reduction to $t_q+1$.

For $q=5$, the numerator of (6) is the $p$-th power of a nonzero weight-one section. Indeed $G_1,G_2$ on the common curve have first coefficient 1 and second coefficients $1,-1$. These remain independent in every residue characteristic under consideration. The geometric residue field is perfect, so arbitrary reduced $\bar u_i$ are allowed. The resulting section vanishes at at most $g_\omega$ geometric points. Also exclude centers adjacent to a supersingular zero of $h$, at cost at most six times the number of those zeros. All remaining centers have a target carrying a nonzero $\mathcal P_x(u)$. Counting incidences with multiplicities, each target has indegree six, proving the first assertion.

For the two stars remove the zeros of the individual $G_i$ and the centers adjacent in either star to zeros of $h$. The number removed is still bounded by a constant depending only on the fixed data. At any remaining $y$ the reduced rows in (6) before multiplication by $p^{t_q}$, in common frames, are
$$
 (\epsilon_1G_1(y)^p,\epsilon_2G_2(y)^p),\qquad
 (\epsilon_1G_1(y)^p,-\epsilon_2G_2(y)^p).
$$
They are linearly independent. Testing each equation at its own precision $t_q+1$ forces both reduced coefficients of any common target-kernel element to be zero. Over $W_a$ the target of the bounded jet map is a finite free module, so this also proves the stated elementary-divisor bound by diagonal reduction over the truncated discrete valuation ring. The union has at most twenty targets; each target lies in at most twenty centers' unions. Greedy selection consequently retains at least $(|S_p|-C'_X)/400$ disjoint unions.

The supported coefficients are geometric principal parts at the actual fixed test, prior to closed-point trace and signed summation. At depth $t_q>0$, a target can be detected by a higher jet while its scalar residue is zero. The count and the two-star rank bound leave the two sums (1) individually undetermined.

**Sources and scope.** The fixed-log input is mother [R1239](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-infinitely-many-p/results/R1239-bounded-depth-of-fixed-algebraic-logarithms-on-prescribed-primes.md), proof blob `f5b9ea25a3292f14c8c2a30a55dfc6533d1da88f`. The original two primitive rows and the common test are those of [R166](R166-two-small-gaussian-primes-and-local-rank-two-at-supersingular-points.md); the actual finite-precision representative is [R170](R170-a-linear-pole-order-bound-for-the-original-tangent-at-every-precision.md). With $p>2a+2$, its formula gives $B=0$, $n=a$, $k=1$, hence exactly $N=a+1$.

The complete original marked functional annihilates $G_{i,\alpha_i}$. Consequently (4) has zero total original marked reading at both $q=5,13$. The local nonzero principal parts and their two-star independence above do not turn the full Hecke-translated signed sum into a nonzero value.
