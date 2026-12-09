# Complete residue classes of original Mordell indices without a ratio bound

Use $d,M_d,G,B_m,D_m,C_m$ and the original pair $B_r=Z^p>1$ from the [signed denominator theorem](R2119-signed-denominator-residues-at-the-coefficient-prime-of-an-original-mordell-power.md). For every nonzero $m$ prime to six, that theorem gives the exact identity $D_m=(-1)^{(m-1)/2}\psi_m(G)/C_m$; this also applies if $p\mid B_m$.

If $p\equiv5\bmod6$, then

$$
 D_{-m}=D_m,\qquad D_{m+p^2-1}\equiv D_m,\qquad D_{pm}\equiv D_m\pmod p. \tag{1}

$$
Indeed $t=\operatorname{ord}(G\bmod p)\ge3$ and $t\mid p+1$. Silverman's translation formula, as used in the linked theorem, gives period $t(p-1)$ for the division values. Hence the shift $L=p^2-1$ preserves them. Its sign is unchanged because $4\mid L$. The difference of index squares is $L(2m+L)$, and all exponents in $C_{m+L}/C_m$ are divisible by $p-1$, using $6\mid p+1$ and $2\mid2m+L$.

For the last identity take $m>0$. The division chain rule gives $F_{pm}(G)=F_m([p]G)F_p(G)^{m^2}=-F_m(G)$: on the trace-zero fibre $F_p=-1$, $[p]G=-G$, and odd-index $F_m=\psi_m$ is even as a function of the point. The factors from $3d$ and $2$ in $C_{pm}/C_m$ equal one. The factor from $3$ is one for $p\equiv11\bmod12$, and is $(3/p)=-1$ for $p\equiv5\bmod12$. The index-sign ratio is $(-1/p)$, which cancels these signs. No division by $F_m(G)$ is used, so zero values are included. Negative indices follow from the first identity.

Consequently, for every actual prime index $r$,

$$
 r\equiv s,-s,ps,\text{ or }-ps\pmod{p^2-1}
       \quad\Longrightarrow\quad p\mid D_s-1,\qquad (s,6)=1.        \tag{2}

$$
This uses $D_r\equiv1\bmod p$ from the original pole condition. For any fixed $s$ with $B_{|s|}>1$, every coefficient prime on these complete progressions divides the fixed nonzero integer $D_s-1$. There is no ratio bound and no bound on the number of periods traversed by $r$. The four fixed $B_{13}$ certificates in the linked theorem therefore exclude, for all sufficiently large $p\equiv5\bmod6$, every original prime index $r\equiv\pm13,\pm13p\bmod p^2-1$.

For example $r=p^2+12$ forces $p\mid D_{13}-1$. More generally fixed $f\in\mathbf Z[x]$ with $(f(1),6)=1$ and $B_{|f(1)|}>1$ gives the same finite-prime conclusion for $r=f(p^2)$ or $r\equiv\pm p f(p^2)\bmod p^2-1$. These are implications for prime values when they occur.

Let $s_*$ have least absolute value among representatives of $r,-r,pr,-pr\bmod p^2-1$. If $B_{|s_*|}>1$, the fixed denominator-height bound gives

$$
 \log p\le\log|D_{s_*}-1|\le\widehat h(G)s_*^2+O_d(1).

$$
Thus sufficiently short representatives must have $B_{|s_*|}=1$. The latter indices form a fixed finite set by Siegel and the non-torsion of $G$. No general remaining index is excluded by this observation.

For every actual ordinary or supersingular $p$ with $t\ge3$, there is also the period $L'=(p-1)\operatorname{lcm}(t,6)$. Its Silverman multiplier is one, $4\mid L'$, and $L'(2m+L')/12$ is divisible by $p-1$, so $D_{m+L'}\equiv D_m\bmod p$. An actual $r\equiv\pm s\bmod L'$ necessarily satisfies $p\mid D_s-1$. Only the extra Frobenius symmetry and the modulus $p^2-1$ require trace-zero reduction.
