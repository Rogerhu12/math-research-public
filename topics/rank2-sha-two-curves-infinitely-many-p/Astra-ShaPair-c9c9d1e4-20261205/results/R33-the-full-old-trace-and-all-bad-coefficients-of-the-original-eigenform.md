# R33 — The fixed-level trace is the original Hecke eigenform times its scalar character row, including the bad coefficients

**Status. Proved intermediate result.** Keep $f=f_{E_d}$, its old level $N$, $\phi$, the signed Farey weight $W$, the level-$Nq$ product $F_\chi$ and the unnormalized old trace of R30 and R32. For every sufficiently large prime $q=-1\bmod N$ and every nontrivial even character $\chi\bmod q$,
$$
       \operatorname{Tr}_{Nq/N} F_\chi=-\Theta_f(\chi)\, f.                 \tag{1}
$$
The eigenform is normalized by $a_1(f)=1$. The proof computes even the Fourier coefficients at indices not coprime to the original level. Every fixed old coefficient thus carries the same original quadratic scalar. Its horizontal nonvanishing remains open.

The universal Hecke Fourier series of the closed character-weighted winding cycle is already classical: [Merel, *Universal Fourier expansions of modular forms*, Theorems 1–2](https://wstein.org/edu/Fall2003/252/references/merel-universal/Merel_Universal_Fourier_expansions_of_modular_forms.pdf) include the primitive-row restriction at bad old primes. For the eigen-coordinate $\phi$ that series is $\Theta_f(\chi)f$. The assertion proved here is the exact match of the particular raw Eisenstein trace in R32 with that known series, including the bad indices and its constant. No nonvanishing theorem follows just from the general Hecke construction.

## A canonical choice of arcs at every cusp

Write $P_x=\{\infty,x\}$. For each integer $k>0$ define a periodic function $b_k$ on $\mathbf Z/N$ by
$$
               b_k(R)-b_k(R-k)=W(k,R).                                     \tag{2}
$$
Set it to zero on the orbits of $R\mapsto R+k$ with $\gcd(k,R,N)>1$. There the right side is zero by the convention for $W$. On each remaining orbit require its sum to be zero. Existence follows from the closed Farey chain of R30. Indeed choose a lift $R'$ of $R$ coprime to $qk$ (possible by CRT including primes of $qk$ outside $N$). Complete $(qk,-R')$ to the bottom row of $\gamma\in{\rm SL}_2(\mathbf Z)$. In the chart $\gamma$ of its cusp the incoming signed multiplicity at the integer $j$ is
$$
             W(qk,jqk-R')=W(k,R+jk).
$$
Here $q=-1\bmod N$ and simultaneous negation preserves $W$. Closedness gives zero sum over a cusp width. That width divides the period $N/\gcd(k,N)$ of $R+jk$, since translation through this period leaves the entire bottom row fixed modulo $N$. Thus (2) has the stated unique zero-mean primitive. In the cusp chart the connecting arc from $j$ to $j+1$ has multiplicity $b_k(R+jk)$: it has the prescribed incoming difference and zero mean. The zero-mean convention is consistent across charts of an identified cusp, since their integer coordinates differ by a translation and the true width divides the old period. In particular, for any $g$ prime to $N$,
$$
                     b_{gk}(gR)=b_k(R).                                   \tag{3}
$$
This follows directly from projective invariance of $W$ and uniqueness on the orbits, also on the nonprimitive orbits where both sides are zero.

For $1\le a<qk$, $(a,qk)=1$, choose $1\le R<qk$ satisfying $aR=-1\bmod qk$. Take $\gamma$ with first column $(a,qk)^t$ and bottom-right entry $-R$. In its chart the terminal tail of $P_{a/(qk)}$ points up at horizontal coordinate $\gamma^{-1}\infty=R/(qk)$, strictly between $0$ and $1$. Its contribution is therefore $-b_k(R)$. The initial tail gives the same constant for every point in $(0,1)$, as in R30.

## The transverse terms at an arbitrary fixed index

Fix $r\ge1$, allowing $(r,N)>1$, and suppose $q>r$. Extend $\chi$ by zero at multiples of $q$. Write
$$
 T(h)=\sum_{cu+dv=h,\ c,d,u,v>0} W(d,c)\chi(u)\bar\chi(d).
$$
Let $T^{\rm pr}(h)$ restrict this sum to $\gcd(c,d)=1$. Factoring $g=\gcd(c,d)$ gives
$$
  T(r)=\sum_{g\mid r,\ (g,N)=1}\bar\chi(g)T^{\rm pr}(r/g),\quad
  T(rq)=\sum_{g\mid r,\ (g,N)=1}\bar\chi(g)T^{\rm pr}(rq/g).             \tag{4}
$$
Indeed $q\mid g$ makes $\bar\chi(d)$ zero, $(g,N)>1$ makes $W(d,c)$ zero, and removing a unit $g\bmod N$ preserves $W$.

Write $\mathcal T(kq)$ for the $\chi(A)$-weighted sum, $0\le A<kq$, of the transverse intersections of $P_{A/(kq)}$ with the chain. The terms at $q\mid A$ have weight zero. With primitive Farey endpoints and $cu+dv=kq$, indices $q\nmid d$ give exactly the primitive summand by $Ad=-u\bmod q$, including zero-weight cases. Terms at $q\mid d$ absent from that summand must be paid separately. Write $d=qd'$. Since $(c,d)=1$, one has $u=qu'$ and
$$
                    cu'+d'v=k,\qquad (c,d')=1 .
$$
For $1\le k\le r<q$ this is a bijection with primitive solutions on the right, as $q\nmid c$. In the notation of R30 the right Farey endpoint $s/d$ satisfies $cs=1\bmod q$. Thus $A= r_0u+sv=v/c\bmod q$, with $r_0/c$ its left endpoint. The chain weight is $W(qd',c)=-W(d',c)$. Exchanging $(c,u')$ with $(d',v)$ and using $W(d',c)=W(c,d')$ gives the entire missing transverse contribution $-T^{\rm pr}(k)$. Consequently
$$
 T(rq)-T(r)=
       \sum_{g\mid r,\ (g,N)=1}\bar\chi(g)\mathcal T((r/g)q).            \tag{5}
$$

## The terminal arcs give exactly the two Fourier constants

For $m=r/g$, sum over the same $A$ with $q\nmid A$ and put $e=(A,m)$, $k=m/e$. The reduced endpoint is $(A/e)/(qk)$. As $A/e$ runs through the reduced residues modulo $qk$, the above inverse endpoint $R$ runs through the same residues, and $\chi(A)=\chi(e)\bar\chi(R)$ by evenness. Write $n=r/e$. The sum of the positive arc multiplicities, with the outer weights of (5), equals
$$
 \sum_{e\mid r}\chi(e)
 \sum_{g\mid n,\ (g,N)=1}\bar\chi(g)
 \sum_{\substack{1\le R\le(n/g)q\\(R,n/g)=1}}\bar\chi(R)b_{n/g}(R)
 =
 \sum_{e\mid r}\chi(e)\sum_{H=1}^{nq}\bar\chi(H)b_n(H).                \tag{6}
$$
The condition $q\nmid R$ is already in $\bar\chi$. On putting $H=gR$ one has $g=(H,n)$. Equation (3) justifies the substitution on the allowed strata. The omitted strata $(g,N)>1$ contribute zero on the right by definition. The upper limit $nq$ in (6) is taken inside the $e$-sum, with $n=r/e$.

Write $H=h+jq$, $1\le h\le q$, $0\le j<n$. The function $B_n(h)=\sum_{0\le j<n}b_n(h-j)$ satisfies
$$
          B_n(h)-B_n(h-1)=b_n(h)-b_n(h-n)=W(n,h).
$$
The Bernoulli CRT computation of R30 therefore identifies $\sum_{h=1}^q \bar\chi(h)B_n(h)=L(0,W(n,\cdot)\bar\chi)$. It uses only that $W(n,\cdot)$ is odd and $q=-1\bmod N$, and is valid also when $n$ is not an old unit. This proves that the right hand side of (6) is
$$
                         \sum_{e\mid r}\chi(e)L(0,W(r/e,\cdot)\bar\chi).
                                                                            \tag{7}
$$

The positive-coefficient convolution in $[r]F_\chi$ is $T(r)$. The constant term of the second factor in R30 adds half of (7). At $[rq]F_\chi$ the same constant term adds minus half of (7): every decomposition $cu=rq$ with $\chi(u)\ne0$ has $c=q(r/e)$, $u=e\mid r$, and $W(s,q(r/e))=-W(s,r/e)$. Together with (5) and the negative terminal-arc sign this gives
$$
  [rq]F_\chi-[r]F_\chi
    =\sum_{g\mid r,\ (g,N)=1}\bar\chi(g)
                 \sum_{A\bmod (r/g)q}\chi(A)\phi(P_{A/((r/g)q)}).        \tag{8}
$$
All intersection evaluations in (8) can be taken on the summed absolute chain. The *entire* right side is the Hecke image of a zero-boundary chain, so the chosen connecting arcs compute exactly its absolute period without any need to choose a relative extension. The interior and arc computations apply by linearity whether or not an individual subdivision is absolute. The initial arc constants disappear already separately for each $g$ since $\sum_{A\bmod (r/g)q}\chi(A)=0$.

To verify the Hecke description directly, use the upper triangular matrices $\left(\begin{smallmatrix}g&b\\0&r/g\end{smallmatrix}\right)$, $g\mid r$, $(g,N)=1$, $0\le b<r/g$, for $T_r$ (with the usual $U$ convention at primes of $N$). On $P_{a/q}$ their terminal coordinates are $(g a+bq)/((r/g)q)$. For each $g$, $(a,b)$ runs bijectively to the classes $A\bmod(r/g)q$ with $q\nmid A$, since $a$ is determined modulo $q$ by $A$ and then $b$ modulo $r/g$. Translating by an integer leaves projected paths unchanged. Also $\chi(a)=\bar\chi(g)\chi(A)$. This proves (8) equals $\phi(T_r\sum_a\chi(a)P_{a/q})=a_r(f)\Theta_f(\chi)$, as $\phi$ is the plus eigen-coordinate of the original modular parametrization. Characteristic zero suffices for this identity. This action of $T_r$ on periods follows as well by integrating $f(z)\,dz$ and changing variables in each upper triangular term, with the ordinary normalized weight-two Hecke formula. R32 gives $[r]\operatorname{Tr} F_\chi=[r]F_\chi-[rq]F_\chi$.

Finally put $G=\operatorname{Tr} F_\chi+\Theta_f(\chi)f$, of fixed level $N$ and weight two. Let $B$ be the weight-two valence bound at level $2N$, rounded up. For $q>B$, the above gives $[r]G=0$ for $1\le r\le B$. Then $G(z)-G(2z)$ of level $2N$ has vanishing constant and positive coefficients through $B$. The valence formula forces it to be zero. The identity $G(z)=G(2z)$ says every positive coefficient is zero, and a constant function of weight two for $\Gamma_0(N)$ must vanish, proving (1).

The argument applies separately to the two original levels. R30 already supplies the integral full-depth quadratic comparison directly on the finite cyclic group. Equation (1) identifies the entire characteristic-zero trace even at all its bad old indices. The freely varying scalar in (1) is exactly the scalar whose quadratic coefficient is needed for R1.
