# Complete Hecke transposes of the two original Euler rows

Work on the primitive infinity orbit of $X_1(548)$ with $\epsilon=\chi_{-4}\chi_{137}$, the primitive theta series $G=\sum a_k q^k$, and R178's integral Euler columns ${\cal E}_r$. For $n$ prime to $548$, let $T_n$ denote the weight-one operator in the primitive $q$-expansion normalization. Take $u=h+v$ in either of the corrected R178/R181 marked affine spaces. Its interior poles are the prescribed simple CM poles with the original residues. At the cusps it retains the fixed simple logarithmic parts, and only the primitive infinity diamond orbit may carry higher principal parts. A test obtained by multiplying a marked differential by a mask is covered if it has these same pole and residue properties. A general mask in $j$ can introduce higher poles at other cusps. The single-orbit calculation below makes no assertion about the complete set of physical coefficient rows of such a multi-cusp test. Include the entire diamond orbit and actual Tate widths. Write $[u,F]_{\rm cusp}$ for the resulting residue sum for a cuspidal expansion, and $m_r(u)=[u,{\cal E}_r]_{\rm cusp}$. Then
$$
                      m_r(T_n^*u)=a_n m_r(u)                         \tag{1}
$$
for every Euler index $r$, including $r\mid n$. Thus the complete primitive Euler rows of all these translates span at most one line per original marking. The case where $n$ shares good split factors with $r$ requires the derivative term in the proof.

Indeed the Euler factors defining a single ${\cal E}_r$ give the formal normalized series $G+t{\cal E}_r$, $t^2=0$, by varying the corresponding old or split Gaussian character locally at $r$; the conjugate exponents are opposite, and the good determinant stays $\epsilon$. For $r=137$ the local factor at the omitted old branch is varied with the original multiplicity one. The coefficients are multiplicative and the coefficients at every good prime $v$ satisfy the Euler recurrence $A_{v^{i+1}}=A_vA_{v^i}-\epsilon(v)A_{v^{i-1}}$. The good Fourier formula, including $v$-multiples, therefore gives
$$
              T_n{\cal E}_r=a_n{\cal E}_r+{\cal E}_r[n]\,G .         \tag{2}
$$
This is a formal coefficient identity and does not require the individual varied series to be a modular form.

For precision about the transpose, pair a finite principal part $x$ with a series $b$ by $\sum_{m\ge1}x_m b_m$, retaining its fixed geometric normalization. The coefficient of index $k$ of its complete transpose is the sum of $x_m\epsilon(d)$ over $d\mid(m,n)$ with $mn/d^2=k$. This is simply the transpose of the full double-coset Fourier formula, and equals the cusp residue adjoint of the two finite degeneracy maps by the local trace formula for differentials. With $n$ prime to the level, poles over the primitive infinity diamond orbit remain over that orbit. The other simple cusp parts do not pair with the zero constant terms. Consequently (2) gives
$$
 m_r(T_n^*u)=a_n m_r(u)+{\cal E}_r[n]\,[u,G]_{\rm cusp}.
$$
The last scalar is zero: the sum of residues of $uG$ at its fixed CM poles is the original marked functional on $G$, which vanishes on both rows by the pure weight-zero identities of R165 and R175 (and remains zero under the given projector and Galois average). There are no further interior poles. The global residue theorem proves (1), with the same widths on both sides. Distinct conductors of the geometric off-horizontal poles can separate the transposed differentials before the Euler map. They do not separate their completed primitive Euler rows.

There is a precise exception in the **shifted** joint blocks. For $t$ a split matched study prime put $V_tq^j=q^{tj}$, $a_t=2\alpha_t$, $\alpha_t^2=\epsilon(t)=1$, and $m_{s,r}(u)=[u,V_s{\cal E}_r]_{\rm cusp}$, allowing $s=1,t,t^2$. For study primes $v\ne t$ the operator $T_t$ commutes with $V_v$; also ${\cal E}_r[t]=0$ for every primitive Euler column, as $t$ is matched. The row of $T_t^*u-2\alpha_tu$ is therefore zero on the primitive and every other study block. On its own $t$-block it is exactly
$$
      m_{1,r}(u)-2\alpha_t m_{t,r}(u)+m_{t^2,r}(u).                  \tag{3}
$$
For this last assertion use $T_t V_t=1+\epsilon(t)V_{t^2}$ on the full coefficient series. In particular a principal part through length $L_0<t^2$ has zero last term. The remaining $m_{t,r}$ is supported on $r\le L_0/t$. At the study prime $p=t$, the original source pairs the primitive and $t$-block with coefficients $(\Lambda_p,-\alpha_p\Lambda_p)$; under vanishing of the original scalar the reading of the isolated row is $(m_{p}-\alpha_p m_{p^2})\cdot\Lambda_p$. This finite correction does not give a second unshifted relation. In particular the ordinary $V_pD$ term cannot be discarded from a supersingular residue calculation: even at the first digit $V_pD$ can have pole order $p+1$ when $D$ has a simple pole. The one-power mask for $D$ does not impose the same residue condition there.
