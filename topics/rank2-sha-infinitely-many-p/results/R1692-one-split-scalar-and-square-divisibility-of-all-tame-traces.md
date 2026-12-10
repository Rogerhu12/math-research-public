# R1692 — One split scalar and simultaneous square divisibility of all tame traces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md)。以下保留全部证明正文。

# One integral split scalar and simultaneous square divisibility of all tame traces

Fix $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, the marking, the negative generator and the ordered rational basis used in [the mixed comparison](../notes/2026-12-10-the-split-tame-heegner-trace-reads-the-original-inert-scalar-at-every-precision.md). Write $R=\mathbf Z/m$, $m=p^a$, $S_a=\operatorname{Sel}_{m}(E/\mathbf Q)$ and $M\subset S_a$ for the rational plane. Retain sufficiently large $p$. Allow any finite set $J$ of good auxiliary primes $q$ split in $F$, outside the fixed levels, satisfying
$$
                  m\mid q-1,\qquad A_q=a_q-2\in R^\times .
$$
For each $q$ fix a surjective ring class character $\chi_q$ to $R$. For $v\in R^J$ with at least one unit put $\chi_v=\sum v_q\chi_q$, take its field $D_v/F$, let $\chi_v(\sigma)=1$, $z=\sigma-1$, and let $H_v$ be the full norm kernel. Use $P_v=H_v(F)^\wedge_p$, the completed lattice. Write $R_{J,v}\in P_v$ for the full conductor-$\prod_{q\in J}q$ trace to this field, including primes where $v_q$ is zero. Its norm is zero by the conductor-one normalization.

There is a **single** $\eta_p\in\mathbf Z_p$, independent of $J,a,v$ and the individual orientations, such that
$$
 \boxed{\quad
   \frac{\partial_z R_{J,v}}{\prod_{q\in J}A_q}
           =\eta_p\,\mathcal J\left(\sum_{q\in J}v_q l_q|_M\right)
                               \quad\text{in }M,\qquad
        v_p(\eta_p)=v_p(\gamma_p).\quad}                             \tag{1}
$$
Here $l_q$ is the actual second-lift form evaluated against $T_-$, and $\gamma_p$ is the original inert scalar. Use the same projection, Weil pairing and local invariant conventions everywhere. Moreover
$$
         p^a\mid\gamma_p\quad\Longleftrightarrow\quad
            R_{J,v}\in z^2P_v \text{ for every such }J,v.            \tag{2}
$$
The reverse implication already follows from first divisibility on one prime with primitive rational row. In particular even failure of second divisibility on a single trace suffices for finiteness of the entire original usual primary at this $p$, with no primitivity hypothesis on its rows.

## Linear local conditions and linear first moments

The actual form at $\chi_v$ is the sum of the forms at $\chi_q$ with coefficients $v_q$. For clarity, in the affine-sequence model of [the split prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md), a lift has cochains $(x,y)$ with $dy=-\chi\cup x$. The global second cochain can be added linearly for the same first coordinate. At good places away from $p$ and the conductors one does this on unramified cochains. At the new and fixed bad places there is no local obstruction by acyclicity. Above $p$ take the fiber product of the extensions over the common first coordinate, followed by addition with coefficients $v_q$ on the lower copies of $E[m]$. This is the extension for the sum, as is seen after unramified splitting on the affine sequences. The maps are defined over the integer ring. Local flat lifts combine by this operation since their projected torsors are isomorphic over the integer ring, by injectivity of flat cohomology into generic cohomology for finite flat groups. Flat and Kummer conditions agree here as in the mixed comparison. Hence the standard local differences defining the obstruction add, including when the places above $p$ do not split.

Let $D$ be the product of the single prime fields and $U$ the full trace there. For $h=1,2$ put
$$
  B_h(v)=\sum_{g\in\operatorname{Gal}(D/F)}
                    {\chi_v(g)\choose h} gU\quad\bmod m
                   \quad\text{in } E(D)^\wedge_p/m.
$$
These are polynomials of degrees at most $h$, since $2$ is a unit. Grouping the summands by their character value gives exactly the single cyclic moments of $R_{J,v}$ after inclusion. On $P_v$ one has $z\sum j\sigma^j=m$, as the norm vanishes. The first moment is thus the restriction of the Kummer class $\partial_z R_{J,v}$ on the diagonal. This restriction to $D$ is injective by absence of residual torsion.

In $B_1(v)$ take the trace to each coordinate separately. At every omitted prime the operator $a_q-\Phi-\Phi^{-1}$ has augmentation $A_q$ and acts by that scalar on the first moment since the moment descends. This gives, with $\kappa_q$ the single-prime derivative,
$$
          \frac{\partial_z R_{J,v}}{\prod A_q}
                 =\sum_{q\in J}v_q\frac{\kappa_q}{A_q}.               \tag{3}
$$
By the mixed comparison all terms are rational. Also the left side lifts at the second kernel by the actual point Kummer. Consequently the functional $\sum v_q l_q$ kills the right side.

## Polarization and depth

Choose two auxiliary primes whose functionals on $M$ are the two coordinate projections, possible by the split prescription. Put $u_q=\kappa_q/A_q$. For each $q$ one has $l_q(u_q)=0$, and for distinct $q,r$ the sum with both coefficients one gives
$$
                          l_q(u_r)+l_r(u_q)=0.
$$
On the two chosen primes the resulting matrix is alternating, so $u_q=\eta_{p,a}\mathcal J(l_q|_M)$ there for a unique scalar. Testing against both primes proves the equality at all other primes. The same test with fresh primes works for every orientation. By the equality of ideals at a prime with primitive rational row, $(\eta_{p,a})=(\gamma_p\bmod m)$.

At lower depth use the reduced characters and the normed points. Grouping the first moment modulo the lower modulus gives exactly the first moment of the norm down, so the two derivatives are compatible. The forms on rational points are also compatible. Project both elliptic coefficients and the character to the lower modulus in the cochains for integral points. This takes the pairing to the lower pairing by the corresponding power map on roots of unity and the local invariant to its reduction in the chosen coordinates. It takes finite corrections to finite corrections, including by the flat description above $p$. Using the two coordinate rows at the higher depth now gives compatibility of the scalars. This proves (1).

## The second moment with arbitrary rows

Suppose $p^a\mid\gamma_p$. Every $R_{J,v}$ belongs to $zP_v$ by (1). Write $w=\sigma-\sigma^{-1}$, which generates the same ideal as $z$. Center the orbit under reflection, so its trace is negative. This is possible since reflection takes the trace to its negative up to a translate and fixed torsion, and squaring on the odd cyclic group is bijective. Translation preserves both divisibilities. Then $R_{J,v}/w$ is positive since $w$ is injective on $P_v$ and changes sign. Its first Kummer is therefore negative, by the induced minus sign on the diagonal in the connecting map. Thus it is a multiple of $T_-$ and it lifts to the second kernel. If the second-lift obstruction of $T_-$ against some rational point is a unit, this proves $R_{J,v}\in z^2P_v$.

This last unit test can be removed completely. Add one fresh prime $r$ from the split prescription where the obstruction of $T_-$ against the first rational basis point is a unit, by symmetry there. For the enlarged conductor and slopes $(v,t)$ this test holds for all but at most one residue of $t$ modulo $p$, by the linearity proved above, applied with the two arguments in this order. Hence $B_2(v,t)$ is zero for those $t$. Indeed in cyclic coordinates
$$
                  z\sum_j {j\choose2}\sigma^j
                        \equiv -\sum_j j\sigma^j+N\pmod m,
$$
where $N$ is the norm. On a point in $z^2P$ the second moment thus vanishes modulo $m$. Interpolation at three distinct allowed residues gives zero also at $t=0$ in the full product field.

At zero the trace is $(a_r-\Phi-\Phi^{-1})R_{J,v}$. This operator is a unit on the completed cyclic module by its augmentation. For $R=zX$ with $X\in P_v$, the second moment equals the negative first moment of $X$ modulo $m$. Its vanishing after restriction to the product therefore gives $\partial_z X=0$ by injectivity. This proves second divisibility at the original conductor. Conversely if the second divisibilities hold, (1) with a primitive coordinate row proves $p^a\mid\gamma_p$. The argument proves (2) also when the original functional vanishes identically.
