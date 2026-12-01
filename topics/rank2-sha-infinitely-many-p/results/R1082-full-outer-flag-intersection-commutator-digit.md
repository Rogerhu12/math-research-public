# The horizontal intersection after both outer CM edges move

**已证明。** 原 $S$ 的两条外边移标在每一个有限水平交点上的模 $p$ 权，都可由同一中央边上两个实际 CM 自同态的交换子约化范数计算。该交点的三边交重正好等于中央边交重。公式对每个真实 Hecke 分支和每个属标分别成立，保留 $p$ 的一次损失。先前的最大阶水平分离界不需施加到移标后的非极大阶。

Use the actual packets at $K=\mathbf Q(\sqrt{-7})$ and $D=\mathbf Q(\sqrt{-959})$ of the [short separation result](R1082-short-hecke-separation-of-the-two-horizontal-cm-packets.md). Let $\Pi:X_0(32p^3)\to X_0(32p)$ remember the central oriented edge, with its original $32$ subgroup. Take a positive index $n$ prime to $2p$ and a true geometric branch of $T_n$ applied to the first packet. Include every noncyclic subgroup required in the ordinary Hecke convention. Move the two outer edges of the first packet by the actual residual $S$ correspondence. On the second packet retain both original maximal horizontal continuations. Good Hecke transport commutes with the move. On a single central marked edge all $p^2$ pairs of outer continuations occur once and the pair with displacement $(i,j)$ from the original first path has weight $ij\bmod p$. The two affine scales are reciprocal, so their product is intrinsic.

Fix a finite place of residue characteristic $r$ and a meeting of a pair of central sections. Work geometrically with an identified marked central elliptic curve at their reductions. If the isogeny from the first central elliptic curve to the second has degree $n$, use its actual reduction $\phi$ together with this identification. Pull the second endomorphism back as $B=\phi^\vee\sqrt{-959}\,\phi$, and on the first central elliptic curve use $A=\sqrt{-7}$. This is valid also for $r\mid n$ by extension of the individual characteristic-zero isogeny and the equality $\phi^\vee\phi=[n]$. On the $p$-adic Tate lattice, $\phi$ transports the entire marked fiber isomorphically. Scalar multiplication by the $p$-unit $n$ has no effect on its projective continuations. Set
$$
       t=\operatorname{Trd}(AB),\qquad
       C= \operatorname{Nrd}(AB-BA)=26852n^2-t^2>0.
$$
The positivity at an encounter follows from supersingularity and the two distinct quadratic subfields, as in the linked separation result. At $2,p$ both CM fields split and an encounter is impossible even at the central $j$-invariant, since an ordinary isogeny class has a single quadratic endomorphism algebra. This argument also applies after an outer edge has moved, since its endpoint is isogenous to the central elliptic curve.

At $r\nmid2p$ the prime-to-$r$ marking is étale. Choose a $p$-adic basis for the first central vertex in its two actual $A$-eigenlines, compatible with its central edge and putting the two outer horizontal extensions at $(0,0)$. In this basis
$$
     A=\operatorname{diag}(\alpha,-\alpha),\qquad
     B=\begin{pmatrix}a&b\\pc&-a\end{pmatrix},\qquad
     \alpha^2=-7,\quad a^2+pbc=-959n^2,\quad t=2\alpha a.
$$
In particular $t$ is a $p$-unit. The central edge is horizontal for each embedding. The two outer horizontal continuations for the second embedding are the unique choices fixed by $B$ on both sides and not reversing the central edge. Indeed both eigenvalues are distinct modulo $p$. For $g_{ij}=\left(\begin{smallmatrix}1&i\\pj&1\end{smallmatrix}\right)$ the reference continuation stabilizer requires the upper-right entry of $g_{ij}^{-1}Bg_{ij}$ and its lower-left entry divided by $p$ both to vanish modulo $p$. These are $b+2ai$ and $c-2aj$. Thus the one matching pair has exactly the weight
$$
               ij=-\frac{bc}{4a^2}
                 =-\frac{C}{4p\,t^2}\pmod p .            \tag{1}
$$
In particular $p\mid C$, and the residual coefficient is nonzero precisely when $v_p(C)=1$. At $v_p(C)\ge2$ at least one displacement is zero and the original weight itself is zero. Interchanging the sign of either CM generator or scaling the two eigenvectors leaves (1) unaltered.

Write $m_\phi$ for the horizontal intersection multiplicity of the two central sections at their marked meeting, over the actual local discrete valuation ring of the chosen isogeny branch. At all these noncuspidal points the central forgetful map $\Pi$ is étale: it prescribes two further continuations of prime-to-$r$ isogenies. There is no extra geometric stabilizer on the coarse central curve modulo $\{\pm1\}$. In odd residue characteristic an extra automorphism of order $3$ cannot preserve a line modulo $2$, and one of order $4$ cannot preserve a cyclic subgroup modulo $4$; these exclude the possibilities also at $r=3$. Alternatively one works first with a prime-to-$r$ rigidification and takes the genuine orbifold masses. The completions at the matching marked point and its central image agree strictly henselian locally. Consequently the full intersection multiplicity of the one matching outer path is precisely $m_\phi$. All other lifted paths have disjoint reductions. The total residual horizontal contribution over this central meeting is
$$
                   -\frac{C}{4p\,t^2}\,m_\phi\pmod p.    \tag{2}
$$
Here the integer coefficient represents the original Teichmüller weight modulo $p$. Norms to a base in which the parent CM points are defined give the ordinary sum of local valuations multiplied by residue degrees. In particular, when $r\mid n$, take the local lengths over the normalization of each horizontal Hecke branch and use those residue degrees, by the projection formula for the divisor. No division modulo $p$ by a possibly ramified splitting-field degree is needed. Equation (2) is additive over branches, over all original oriented parents with their genus coefficients, and over both signs under complex conjugation. It does not discard the rare cases $r\mid n\operatorname{disc}(K)\operatorname{disc}(D)$.

For example if $r\nmid2pn\,7\,137$ is inert in both fields, the central branches at a geometric meeting are unramified canonical lifts. Their length over the Witt ring is
$$
                         m_\phi=\frac{1+v_r(C)}2 .
$$
To see this, after the étale degree-$n$ transport use the first unramified quadratic order $\mathcal O$ and the presentation $\mathcal O_{\rm div}=\mathcal O+\mathcal O\varpi$ with $\varpi z=\bar z\varpi$ and $\varpi^2=r$ up to a unit. Write the second endomorphism as $b_0+b_1\varpi$. The difference $A-\bar A$ is a unit, hence $v_r(C)=1+2v_r(b_1)$. Gross's canonical lifting formula gives the endomorphism ring over $W/r^k$ as $\mathcal O+r^{k-1}\mathcal O_{\rm div}$, so this second endomorphism lifts exactly for $k\le 1+v_r(b_1)$. Its quadratic polynomial has unit discriminant, and the unramified quadratic action with its given special-fiber Lie character has a unique deformation. Thus these are exactly the orders of coincidence with the specified second canonical lift. The prime-to-$r$ isogenies and all prime-to-$r$ markings lift uniquely through the nilpotent thickenings. See [Gross, *On canonical and quasi-canonical liftings*, Props. 2.1 and 3.3](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf#page=73).

Finally $r\mid C$ follows from the commutative residue field of the local division order. Since $r\ne p$, the possible primes in (2) satisfy
$$
                       rp\le C\le26852 n^2 .
$$
For indices $n\le Cp$ in the [linear-length expansion of the good projector](R1082-short-good-hecke-on-the-full-three-edge-image.md), this bounds the residual horizontal support by a constant times $p$. For each fixed degree, all horizontal contributions vanish for all sufficiently large $p$. The fixed quarter-translation in the discriminant $-55$ test can be treated by carrying its genuine degree $16$ isogeny in addition to the degree $n$, and replacing $7$ by $55$ in the bound; in (1) an integral generator transported through this fixed isogeny is used on its real marked central curve. Equation (2) is a finite horizontal intersection identity. It does not identify a finite Néron height with the reduced Tate symbol, and it does not remove the vertical or archimedean height terms.
