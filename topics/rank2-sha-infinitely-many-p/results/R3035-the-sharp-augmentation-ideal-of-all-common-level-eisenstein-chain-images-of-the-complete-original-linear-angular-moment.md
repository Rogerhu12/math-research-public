# R3035 — The sharp augmentation ideal of all common-level Eisenstein chain images of the complete original linear angular moment

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-sharp-augmentation-ideal-of-all-common-level-eisenstein-chain-images-of-the-complete-original-linear-angular-moment.md)。以下保留全部证明正文。

# The sharp augmentation ideal of all common-level Eisenstein chain images of the complete original linear angular moment

Let $q$ be a retained short split conductor, let $p=P^+(q-1)>q^{\,2/3+o(1)}$ in a fixed family with exponent $\beta>2/3$, and take a sufficiently large regular $p$. Write $k$ for the residue field at a chosen study place of $K=\mathbf Q(\sqrt{-3})$. Use the complete undepleted Artin and Eisenstein correlation on $D_q=\mathbf F_q^\times/\mu_3$. Project it to $C_p$ by **summing every full-group label in each fiber**, and denote the resulting integral table by $T(a)$, after the fixed old clearing. Write $\tau T(a)=T(a+1)$ and $I=(1-\tau)$ in $k[C_p]$. The [complete short-conductor bound](../notes/2026-12-13-a-two-digit-bound-for-the-complete-original-index-weighted-sums-at-short-conductors-and-the-exact-residual-degree-of-all-their-integral-lifts.md) gives
$$
             1\le j=v_I(\bar T)<3(p-1)/8 .
$$
At every origin the quantity being represented is the complete original linear moment $W(a)=\sum_{k'=0}^{p-1}k'T(a+k')$. Its reduction is the original first coefficient up to the fixed unit and orientation.

We calculate the image of this moment under a specified family of classical weight-two $U$ operators. Take any finite number of distinct good split comparison primes with marked generators equal to one on the fixed old torsion markings and modulo $p$. At the $i$th prime put the Artin form at the end of a horizontal chain of length $N_i$, and put the Eisenstein form at an independently chosen position $u_i(k')$ between zero and $N_i$. Require the difference of the two physical angular labels to be $k'$, up to one common choice of origin. The initial CM evaluation of every such expression is $W$ modulo $p$. Allow every independent power $U_i^{b_i}$ with $0\le b_i\le N_i$, and evaluate the resulting form at the same marked CM sources. As the chains, lifts and angular origins vary, the $k$-span of these reduced tables is exactly
$$
                            I^2\bar T.                                  \tag{1}
$$
Two comparison primes and a change at the single index $k'=2$ attain the generator $2(1-\tau)^2\bar T$. This genuine common-level evaluation is a unit at at least $j+3$ origins. Another choice of lift of the very same complete moment on the same level has identically zero reduced image under the very same $U$ operators. Thus nonvanishing of a transformed evaluation alone does not determine the value of the original first coefficient.

## Physical realization before application of the operators

Use the [fixed-slope construction](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md). For each origin and each element of the kernel of $D_q\to C_p$, choose a CM isogeny realizing the corresponding slope. The split residue theorem supplies a representative prime to $pq$ and to the old levels by simultaneous congruences. Expand the old CM divisors and the three common unit lifts as in that construction. This is a finite list of fixed pairs of weight-one pullbacks $g,e$, with $g$ cuspidal Artin and $e$ split Eisenstein, and CM sources. The linear evaluation functional sums the values over the $q-1$ descending lines with weight $1/q$, their fixed old coefficients and the full kernel just specified. Its value on a pair at translated positions is the corresponding projected $T(a)$.

Choose the comparison primes *after* all these fixed maps. For any desired split projective residue at $q$, one can require a generator $\rho_i$ of a degree-one prime to have that residue ratio at $q$ and be one on the full old marking and modulo $p$. This follows from the Chinese remainder theorem and the prime ideal theorem in ray classes. Enlarge the old marking to account for all chosen isogenies. Avoid conjugate pairs. Write $\ell_i=\rho_i\bar\rho_i$. At the new levels mark the horizontal cyclic chains given by the ideals $(\rho_i^h)$ for $h\le N_i$. These cyclic subgroups for different rational primes commute with each other and with the $q$-neighbor. A power $V_i^h$ means the unscaled Fourier degeneracy $F(z)\mapsto F(\ell_i^h z)$. In weight one the degeneracy identified by the quotient differential pulling back to the original differential is $\ell_i^h V_i^h$, as is seen on the multiplicative Tate curve. Identification of the chosen horizontal quotient with the original CM model contributes $\rho_i^h$. Thus the additional factor for this convention is $(\rho_i/\ell_i)^h$, equal to one modulo $p$. The old markings are preserved. The same conclusion holds term by term for all old pullbacks because the isogenies have degree prime to $\ell_i$.

The action on a $q$-line is translation by the class of $\rho_i/\bar\rho_i$. Write its projected index as $t_i$. A pair of chain positions $(N_i,u_i)$ therefore has relative displacement $(u_i-N_i)t_i$. The translation of the common summation index over all descending lines is a permutation. Any remaining full-group displacement in the kernel is absorbed by summation over that kernel. Equivalently one may choose each comparison slope already in the subgroup of $D_q$ of order $p$, which maps isomorphically to $C_p$ since $p^2\nmid q-1$. The multiple comparisons use the same three original unit lifts and the same $q$-line in every pair. Consequently the following product, summed over the fixed list, gives exactly the announced reduction of the untransformed complete moment:
$$
   \left(\prod_i V_i^{N_i} g\right)
           \sum_{k'=0}^{p-1} k' \prod_i V_i^{u_i(k')}e ,
   \qquad
   \sum_i (u_i(k')-N_i)t_i=k'+c\pmod p.                               \tag{2}
$$
The fixed offset $c$ is absorbed into the origin. Each summand is a weight-two cusp form. All the forms in the finite list may be pulled to one further common old level away from the comparison primes.

## Every partial return agrees to first order on each label

At a positive comparison level use $U_\ell(\sum a_nQ^n)=\sum a_{\ell n}Q^n$. The Fourier identity
$$
             U_\ell^b((V_\ell^N g)h)=(V_\ell^{N-b}g)U_\ell^bh,
                       \qquad 0\le b\le N
$$
holds for the product. At a split comparison prime the good weight-one Eisenstein roots are $1,1$. Since the old isogenies are away from this prime and its norm is one on the markings, the good operator and diamond commute with the old pullbacks. Thus $Ue=2e-Ve$, $UV=1$, and $U^d e=(d+1)e-dVe$ for every $d\ge0$. These formulas follow directly from the good Hecke Fourier relation. The operators at the distinct comparison primes commute.

For a single chain put $z=\tau^{t_i}$ and omit its subscript. The reduced contribution of a pair of positions after the partial return, as a group-ring multiplier on the original CM evaluation, is
$$
 P_{N,b,u}(z)=
 \begin{cases}
     z^{u-N},&u\ge b,\\
     z^{b-N}\{1+(b-u)(1-z)\},&u<b.
 \end{cases}                                                            \tag{3}
$$
Indeed in the first case both endpoints move back $b$ steps, while in the second the Eisenstein factor becomes $U^{b-u}e$ and the Artin factor stays at position $N-b$. The normalization of each remaining horizontal shift is one in the residue field. In both cases (3) is congruent to $z^{u-N}$ modulo $(z-1)^2$. This property survives multiplication across all the comparison primes. Hence the full multiplier from (2) is congruent modulo $I^2$ to
$$
            \tau^c\sum_{k'=0}^{p-1} k'\tau^{k'}=0\pmod {I^2},
$$
by $\sum k'=\sum (k')^2=0$ in characteristic $p>3$. This proves the upper inclusion in (1) for all the partial returns.

## Exact attainment with two primes

Take $N_1=N_2=b_1=b_2=p$ and choose both full-group slopes to have the same index one and order $p$. For each $k'$ put $(u,v)=(k',0)$ except at $k'=2$, where put $(u,v)=(1,1)$. Equation (2) has offset zero. Writing $D=1-\tau$, the full multiplier is
$$
 \sum_{k'=0}^{p-1} k'\{1+(p-u)D\}\{1+(p-v)D\}
        =\left(\sum_{k'=0}^{p-1} k'uv\right)D^2=2D^2.
$$
The constant and linear terms vanish because $u+v=k'$. Leaving $(2,0)$ in place gives zero instead. Angular translates of the first evaluation generate (1) as a vector space. The attained table has exact $I$-order $j+2<p$. Any nonzero element of $I^h$ of length $p$ has at least $h+1$ nonzero entries: fewer entries would give a nonsingular binomial evaluation matrix on their distinct indices from the first consecutive vanishing coefficients at $\tau=1$. Applying this to $h=j+2$ proves the unit count. The calculation controls the image under these common-level operators even when the untransformed moment is zero in the study residue field.
