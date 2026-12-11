# The two ordinary disks determine the real type for every prime three modulo four

**Theorem (proved).** Let $p>37$ be a nonsplit-normalizer prime for a non-CM rational elliptic curve of invariant $J$. Suppose
$$
                 p\equiv3\bmod4,\quad v_2(J)=0,\quad
                 \operatorname{den}J\ \text{is a square}.
$$
Then
$$
 \boxed{\quad \left(\frac{-7}{p}\right)=-1,\qquad
         J<1728\ \Longleftrightarrow\ J\equiv1\bmod4,\qquad
         J>1728\ \Longleftrightarrow\ J\equiv3\bmod4.\quad}                \tag{1}
$$
In particular if $J$ is odd integral and $p$ sufficiently large, its sign is determined and $|J|\equiv3\bmod4$. This treats both disks and all possible primes in the indicated residue class, with no hypothesis on the order of 2, the class group, or the Cartan quadratic field. Even-order poles can occur on either side of $p$ in size.

We use the notation and the signed formulas of [the first ordinary-disk comparison](R2119-an-archimedean-exclusion-from-the-ordinary-dyadic-disk-and-the-signs-of-the-original-half-products.md). In particular $G=\mathbf F_p^\times/\{\pm1\}$ has odd order $s$, $H$ is parity of the least absolute representative and
$$
                     C(b)=\sum_{v\in G}H(v)H(bv)\quad\bmod2 .
$$

## 1. A uniform nonperiod lemma

For every $p>37$ as above with $(-7/p)=-1$ we prove
$$
                       C(7b)\ne C(b)\quad\text{for some }b.              \tag{2}
$$
By quadratic reciprocity $p\equiv 3,19,-1\bmod28$. The case $19$ follows from §4 of the first comparison. Suppose $C$ has period 7 and write $p=14q+r$ with $q$ even, $r=3$ or $-1$. Put
$$
 A=(1/7,3/7)\cup(5/7,1),\qquad
 D=\{1\le v\le s:2v/p\in A\}.
$$
As in that comparison, $D$ is the support of $H(v)+H(7v)$. Thus for every positive integer $n$ prime to $p$ we have
$$
                       \sum_{v\in D}H(nv)=0\quad\bmod2 .                 \tag{3}
$$
The two parts of $D$ are the integers of $[q,3q),[5q,7q)$ for $r=-1$ and of $[q+1,3q+1),[5q+2,7q+2)$ for $r=3$. Both lengths are $2q$, so even the sum of $v$ over their union is even. Now
$$
              H(nv)\equiv nv+\lfloor nv/p+1/2\rfloor\bmod2 .
$$
Count the jumps of the floor at $v=jp/(2n)$ for odd $0<j<n$. A jump outside the two intervals contributes zero modulo two since both lengths are even. Inside one interval its contribution is the exclusive upper endpoint in the integer description minus $\lceil jp/(2n)\rceil$. We only use $7\nmid n$, so there are no coincidences with the interior endpoints of $A$. Consequently (3) reads, with $I_n=\{0<j<n:j\ \mathrm{odd},\ j/n\in A\}$,
$$
        0=\sum_{j\in I_n}
        \left(\left\lceil\frac{jp}{2n}\right\rceil+
                   [r=3][j<3n/7]\right)\quad\bmod2 .                    \tag{4}
$$
This jump count also works for $n$ comparable to $p$.

For $n=5,10$ the sets $I_n$ are $\{1\}$ and $\{3,9\}$. Equation (4) for 5 leaves $p\equiv3,7\bmod20$ for $r=3$ and $11,19\bmod20$ for $r=-1$. For 10 the ceiling sums at $3,7,11,19$ are $3,6,7,12$ respectively and translation by 20 adds 12. This forces $p\equiv r\bmod20$. For $r=-1$ we also need $3\mid p+1$. The other possibility is $p\equiv19\bmod60$. At $n=30$ the indices are $5,7,9,11,23,25,27,29$ and the ceilings at 19 are $2,3,3,4,8,8,9,10$. Their sum is odd and adding 60 preserves its parity, a contradiction.

Set $a=v_2(p-r)\ge2$ and choose $n=2^a t$ with $t$ in the following table. The entries ensure $M=(p-r)/n$ is an odd integer.
$$
\begin{array}{c|ccc}
 a\bmod3&0&1&2\\ \hline
 t\ (r=-1)&3&5&1\\
 t\ (r=3)&1&5&1
\end{array}
$$
All these $n$ are prime to $p$ and to 7. For $r=-1$ the ceiling in (4) equals $(Mj+1)/2$, since $0<j<n$. For $r=3$ it equals $(Mj+1)/2+[j>n/3]$, since $3\nmid n$. The set $I_n$ has even cardinality. Therefore the parity in (4) is
$$
         \#\{j\in I_n:j\equiv3\bmod4\}
          +[r=3]\#\{\text{odd }j:n/3<j<3n/7\}\quad\bmod2 .              \tag{5}
$$
Indeed changing $M$ by two flips each of the first parities, and for $r=3$ the extra summands on the second interval cancel.

Here are the elementary counts needed for (5), reduced modulo two.
$$
\begin{array}{c|rrrrrr}
 n\bmod28 &4&8&12&16&20&24\\ \hline
 |I_n|&0&0&0&0&0&0\\
 \#\{j\in I_n:j\equiv3\bmod4\}&1&0&0&0&0&1\\
 1+\#\{\text{positive odd }j<3n/7\}&0&1&0&0&1&0
\end{array}
$$
For the first two rows one can count on $(n/7,3n/7),(5n/7,n)$ for the displayed representatives. Adding 28 shifts their left endpoints by 4 and 20 and lengthens each by 8. The last row follows by counting below $3n/7$ and is unchanged on adding 28. For $r=3$, $n\equiv4,8\bmod12$, so the number of positive odd integers below $n/3$ is odd, giving the last row for the second count in (5).

Since $2^a\bmod 28$ cycles through $4,8,16$ for $a=2,3,4\bmod3$ respectively, the choice for $r=-1$ always gives $n\equiv\pm4\bmod28$. For $r=3$ it gives $n\equiv 8,-4,4\bmod28$ for $a\equiv0,1,2\bmod3$. In every case (5) is odd. This proves (2).

## 2. The two CM comparisons

The good model at two in §1 of the first comparison has trace of absolute value one. The trace excludes the outer coset, and the discriminant $-7$ must be nonsquare for its Frobenius to belong to the nonsplit Cartan. Thus (2) applies. For $J\equiv1\bmod4$ the argument through equation (5) of that comparison would force period 7 in positive type, which proves this half of (1).

For $J\equiv3\bmod4$ take the other CM point
$$
            \tau_\circ=\sqrt{-7},\qquad J_\circ=255^3,\qquad D_\circ=-28
$$
(see A. Bajolet, Y. Bilu, B. Matschke, [*Computing integral points on $X_{\rm ns}^+(p)$*](https://arxiv.org/pdf/1212.0665), 2020 version, Table 1). Its order has conductor two, coprime to $p$, and gives a rational nonsplit marking for the same inert primes. This is a rectangular lattice with norm proportional to $y^2+7x^2$, so its positive label $d$ satisfies $d^4=1/7$ in $G$. Its invariant is $3\bmod4$. Hence the marked models agree modulo four as before, and the same global Hilbert orthogonality holds with this reference point.

If the actual type were negative with label $c$, formulas (2) and (3) of the first comparison and the adjacent difference argument there give
$$
                 (T_d+T_{1/d}+T_{1/c}+T_{c/2})C=0 .
$$
Inverting and adding shows $(1+T_2)(T_{1/c}+T_{c/2})C=0$. The second factor applied to $C$ sums to zero on every coset of $\langle2\rangle$, since the coset sums of $C$ are all equal. The cosets have odd size. Thus $(T_{1/c}+T_{c/2})C=0$, and now $(T_d+T_{1/d})C=0$. This forces period $d^2$ and therefore period $1/7$, contradicting (2). This proves (1). For the integral assertion use finiteness of the interval $[0,1728]$ in $\mathbf Z$ and the open image theorem on its non-CM values.

In positive type the actual label similarly satisfies $(T_c+T_{1/c}+T_d+T_{1/d})C=0$. If $s$ is prime then (2) supplies a faithful character with nonzero coefficient, so $c=d$ or $1/d$. The negative labels in the other disk are as in §4 of the first comparison, now for all these primes with $s$ prime.

Agreement of the real type does not force the point to be CM. The cases of even $J$ and odd-order poles also remain.
