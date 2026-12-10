# Archimedean concentration and the first possible exterior primes of the marked ordinary cyclic primitive

Use the [normalized cyclic primitive](2026-12-10-the-normalized-cyclic-primitive-of-the-original-ordinary-masses-and-its-prime-divisors.md) at a fixed ordinary prime \(q=\pi a>7\) outside the old set. Let \(s\) increase, \(N=q^s,\ d=(q-1)/6,\ n=dq^{s-1}\); the group \(H_s=(\mathbf Z/N)^\times/\mu_6\) acts on the entire primitive marked sphere. Choose a simultaneous system of division points and a compatible generator \(G\). Write \(b_{s,r}\) for the actual additive mass at \(G^r\), \(r\in\mathbf Z/n\). For any \(t\in(\mathbf Z/n)^\times\) set
\[
       B_{s,r,t}=\frac1n\sum_{j=0}^{n-1}j\,b_{s,r+tj},
             \qquad Y_{s,r,t}=B_{s,r,t}/b_{s,r}.
\]
All finite orientations occur among the possible generators. Two conclusions here retain the same \(Y\). At infinitely many depths some orientation satisfies
\[
       \#\{r:\ |Y_{s,r,t}|\ge c_q\sqrt{q^s}\}\ \ge\ c_q n             \tag{1}
\]
at one fixed complex embedding, for \(c_q>0\) independent of \(s\). Hence \(h(Y_{s,0,t})\gg_q s\log q\) along these depths. At an exterior prime a new numerator valuation, beyond all valuations at the immediately smaller depth with the induced orientation, requires complete splitting in the wild subextension of degree \(q^{s-1}\).

## Exact transfer of divisibility

The trace from layer \(s\) to \(s-1\) sends \(b_{s,r}\) to \(b_{s-1,r}\), since its \(q\) conjugates run through the lifts of the given cylinder. It also sends \(B_{s,r,t}\) to \(B_{s-1,r,\bar t}\). Indeed the trace commutes with the shift, the successive difference of the trace is the lower mass, and its average is zero. These two conditions determine the lower primitive in characteristic zero.

At every exterior place all \(b_{s,r}\) have the same valuation \( -v(1296)\), independent of \(s\). Injectivity of prime-to-residual-characteristic torsion and the six-factor divisor give equality across \(r\), as in the preceding source. Taking the valuation of the exact full primitive product there gives the stated value. Consequently the trace identities yield
\[
       Y_{s-1,r,\bar t}
        = \sum_{k\in\ker(H_s\to H_{s-1})}
                  \frac{b_{s,r+k}}{b_{s-1,r}}Y_{s,r+k,t},            \tag{2}
\]
where the coefficients are units at every exterior place and sum to one.

Fix a place over a prime of the old field away from \(q\), and use compatible prolongations. If its decomposition group at layer \(s\) contains the kernel in (2), all \(q\) summands \(Y_{s,r+k,t}\) have the same valuation. In the valuation on the fixed algebraic closure this gives
\[
       v(Y_{s,r,t}+x)\ \le\ v(Y_{s-1,r,\bar t}+x)                    \tag{3}
\]
for any \(x\) in the old field; one may take \(x=0\). The kernel is the unique subgroup of order \(q\) in \(H_s\). Every subgroup whose order is divisible by \(q\) contains it. If (3) fails, the entire decomposition group therefore has order prime to \(q\), which gives complete splitting in the degree-\(q^{s-1}\) wild subfield. For an unramified exterior prime with ray character value \(v\in\mathbf Z_q^\times/\mu_6\), the splitting condition is \(v^{q-1}=1\bmod q^s\). Formula (3) is valid for varying orientations provided the smaller layer has its actual reduction \(\bar t\).

## Positive complex energy carried by the highest wild conductor

Fix the old embedding and use the canonical complex metric on the marked theta line. At a primitive opposite-division point \(Q_r\), one has
\[
        |b_{s,r}|^2=N^{-1}\|C(Q_r)\|^2 .
\]
The kernel \(E[a^s]\) is the lattice \(a^{-s}\Lambda/\Lambda\). The full averages of the continuous function \(\|C\|^2\) on these points converge to its positive Haar integral. For example the mesh of the rotated lattice is \(O(N^{-1/2})\), so this follows directly from uniform continuity on the complex torus. Subtracting the sublattice for level \(s-1\) and accounting for the six equal labels proves
\[
       \sum_{r\bmod n}|b_{s,r}|^2\ \longrightarrow\
             c=\frac{1-q^{-1}}6\int_{E(\mathbf C)}\|C\|^2>0.           \tag{4}
\]
Let \(\widehat b_s(k)=\sum_r b_{s,r}e^{-2\pi i kr/n}\). The values at \(q\mid k\) come from the level-\((s-1)\) characters exactly, by the trace identity. Parseval at the two levels gives
\[
        \frac1n\sum_{q\nmid k}|\widehat b_s(k)|^2
                 \longrightarrow c(1-q^{-1}).                        \tag{5}
\]
In particular a highest-wild-conductor coefficient has magnitude bounded below at each sufficiently large depth. Write \(M_s=\max_k|\widehat b_s(k)|\); the trivial coefficient vanishes. This sequence is nondecreasing since all old coefficients persist. If it is bounded, (5) gives \(|\widehat b_s(k)|\ge c'_q M_s\) at some \(q\nmid k\) at every sufficiently large depth. If it is unbounded, choose the infinitely many depths where its value exceeds the preceding one, and take a maximizing coefficient. It necessarily satisfies \(q\nmid k\). Thus in either case infinitely many depths have a highest-wild frequency with \(|\widehat b_s(k)|\ge c'_q M_s\).

At such a depth the integer \(e=(k,n)\) divides \(d\). There exists a unit \(t\bmod n\) with \(kt=e\bmod n\): the inverse of \(k/e\) modulo \(n/e\) lifts to a unit modulo \(n\). The normalized Fourier coefficient of \(B_{\bullet,t}\) at \(k\) now has magnitude
\[
     \frac{|\widehat b_s(k)|}{n|e^{2\pi i e/n}-1|}
                       \ \ge\ \alpha_q M_s,\qquad
                    \alpha_q=c'_q/(2\pi d).
\]
Consequently the orbit average of \(|B_{\bullet,t}|\) is at least \(\alpha_q M_s\). On the other hand its orbit average square is bounded above by \(M_s^2/12\), using \(\sum_{j=1}^{n-1}|e^{2\pi i j/n}-1|^{-2}=(n^2-1)/12\). Cauchy–Schwarz on the set where \(|B_{\bullet,t}|\ge\alpha_q M_s/2\) shows that this set has proportion at least \(3\alpha_q^2\). Since \(M_s\gg_q1\) and \(|b_{s,r}|\le C_0/\sqrt N\), division by the actual mass gives (1). The \(n\) conjugates at the fixed old embedding have their usual common positive weight in the absolute height, even if some of the values coincide. This proves the asserted height lower bound.

The estimate concerns positive logarithms. To turn (3) into a growth estimate for the norm of \(Y\), the negative logarithms at the other complex conjugates must also be controlled. Neither (1) nor (5) replaces this missing bound, and they give no implication from finite-layer nonvanishing to an infinite family of nonzero central tangents.