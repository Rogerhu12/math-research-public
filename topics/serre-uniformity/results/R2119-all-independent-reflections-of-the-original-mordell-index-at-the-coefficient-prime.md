# All independent reflections of the original Mordell index at the coefficient prime

Use one of the four original marked Mordell curves $M_d:y^2=x^3+(3d)^3$, $d=19,43,67,163$, and its fixed rational generator $G$. For signed $m$ prime to six put $D_m=B_{|m|}(\frac{B_{|m|}}d)$ as in the [signed denominator theorem](R2119-signed-denominator-residues-at-the-coefficient-prime-of-an-original-mordell-power.md). Fix a coefficient prime $p>37$ with $p\equiv5\bmod6$. The constant $\theta_p=A_p/(27d^2\sqrt[3]{16})$ is the unit defined in that theorem; the cube root is unique in $\mathbf F_p$. For an actual prime-power denominator $B_r=Z^p>1$ subject to the original CM congruence, that theorem gives $D_r=1\bmod p$. The [index-residue theorem](R2119-complete-residue-classes-of-original-mordell-indices-without-a-ratio-bound.md) established the period $p^2-1$ and invariance under signs and multiplication by $p$. We now give all the following independent reflections and a more general multiplier test, with no bound on $r/p$.

## The multiplier formula and the reflection group

The same $\theta_p$ gives a uniform formula on every progression at $p\equiv5\bmod6$. For any signed $s$ prime to six and any integer $v$,

$$
                       D_{s+v(p+1)}=D_s\,\theta_p^{\,v(s+v)}
                             \quad \text{in }\mathbf F_p .                    \tag{9}

$$
This equality includes zeros on either side. Indeed set $h=(p+1)/2$, $a=v(s+v)$ and $m=s+v(p+1)$. Translation gives $F_m=A_p^a F_s$. For $\Delta=m^2-s^2$, the exponent $\Delta/2$ is $2a\bmod p-1$, since $p+1\equiv2\bmod p-1$ and $(p+1)^2/2-2=(p-1)(p+3)/2$. The unique cube root in $\mathbf F_p^\times$ gives $2^{\Delta/3}=(\sqrt[3]{16})^a$. Finally

$$
                    \Delta/4-a=(h-1)[vs+v^2(h+1)] .

$$
The bracket is $vh\bmod2$. Hence $3^{\Delta/4}=3^a(3/p)^{vh}$. When $h$ is odd, $p\equiv5\bmod12$ and $(3/p)=-1$; when $h$ is even, $vh$ is even. Thus the extra factor is exactly $(-1)^{(m-s)/2}$ in both cases, proving (9).

For any $u\bmod p-1$ whose value at each exact prime power in $p-1$ is independently $0$ or $-1$, multiplication of an index by $e_u=1+(p+1)u\bmod p^2-1$ preserves $D_m\bmod p$. This follows from (9) with $s=m,\ v=um$, because $p-1\mid u(u+1)$. These multipliers form an elementary abelian group of order $2^{\omega(p-1)}$. In the parameter $u$ their multiplication is $u_1+u_2+2u_1u_2\bmod p-1$, giving the two-element law at each prime power. The multiplier is $1\bmod p+1$, while it is $\pm1$ at each prime dividing $p-1$; it is therefore a unit. Adjoining the independent action $m\mapsto-m$ doubles the group size. Consequently every actual index with $r\equiv\pm e_u s\bmod p^2-1$ forces $p\mid D_s-1$. For unit $s\bmod p^2-1$, these are $2^{1+\omega(p-1)}$ distinct classes. In particular this sharpens the four classes whenever $p-1$ has several prime factors.

More generally, take any actual $r=s+v(p+1)$ with $B_{|s|}>1$. Put $e=(p-1)/\gcd(p-1,v(s+v))$, with $e=1$ if $v(s+v)=0$. Then

$$
      p\mid D_s^{\,e}-1,\qquad
      \log p\le e\log B_{|s|}+\log2
               \le e\bigl(\widehat h(G)s^2+O_d(1)\bigr)+\log2 .              \tag{10}

$$
The first integer is nonzero since $|D_s|>1$. This bounds the coefficient prime on all such simultaneous congruences with bounded $s,e$, independently of $r/p$.