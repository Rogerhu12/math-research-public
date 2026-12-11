# R1999. Opposite tangent balls on the entire moving Enneper disk

Status: proved by exact rational subdivision.

For the material disk of [R1995](R1995-a-single-thick-enneper-disk-and-a-full-nonanalytic-collar-with-genuine-isometric-image-motion.md), put
$$
P(z)=(\bar z-z^3/3,\ \Re z^2),\qquad N(z)=(2z,\ |z|^2-1)/(1+|z|^2),
$$
using complex horizontal coordinates. On $|z|,|w|\le6/5$, for $\tau=12/25$,
$$
 |(P(w)-\tau N(w))-(P(z)+\tau N(z))|^2\ \ge\
 4\tau^2+\frac{13}{17500(1+(6/5)^2)^2}|w-z|^2.
$$
The same statement holds for both orders of the two material points at every clock phase, since $z\mapsto e^{i\alpha}z$ preserves the disk. It permits opposite balls to touch at the same material point and separates them strictly at distinct points. Closing the complement with the same metric and controlling the balls centered on that complement remain open.

## Reduction including the diagonal limit

Write $z=e^{i\theta}(a+ib-v)$ and $w=e^{i\theta}(a+ib+v)$, with $v=|w-z|/2$. Put
$$
u=a^2+b^2,\ A=1+u+v^2,\ D=(1+(a-v)^2+b^2)(1+(a+v)^2+b^2),\
C=(1+u)^2+2v^2(a^2-b^2)/3+v^4/9 .
$$
Direct substitution gives $|P(w)-P(z)|^2/(4v^2)=C-2v^2\cos(4\theta)/3$, $|N(w)-N(z)|^2=16v^2/D$, and the linear-in-$\tau$ term in the normalized squared center separation is
$$
 \frac{8\tau v}{3D}\left[(2A-4v^2)a\cos(2\theta)+2Ab\sin(2\theta)\right].
$$
The full normalized excess over $4\tau^2$ adds $-4\tau^2/D$ to the preceding chord and mixed terms. Because the signs of the sine and cosine can be chosen independently with fixed absolute values, a uniform lower bound follows by taking $a,b\ge0$, replacing the sine term by its negative absolute value, and testing both signs on the cosine term. Physical feasibility is $(a+v)^2+b^2\le R^2$. Set $B=1+t^2$, $|\cos(2\theta)|=(1-t^2)/B$, $|\sin(2\theta)|=2t/B$, $0\le t\le1$. Multiplication by $DB^2$ leaves the two polynomials
$$
 D\big[B^2C-2v^2(1-6t^2+t^4)/3\big]-4\tau^2 B^2
 -\frac{8\tau vB}{3}\big[\pm a(2A-4v^2)(1-t^2)+4Abt\big].
$$
They include the limiting $v=0$ without division. In the physical domain $DB^2\le4(1+R^2)^2$.

After setting $(a,b,v)=R(x,y,z_1)$, the four variables occupy a subset of the unit cube. Each power-basis row converts to degree-$n$ Bernstein coefficients using $b_k=\sum_{i\le k}c_i\binom{k}{i}/\binom{n}{i}$. Tensor products and midpoint de Casteljau subdivision use integer numerators and a shared positive denominator. The least coefficient bounds the full polynomial on each box. The completed jobs certified the entire cube in each sign. No exterior box was discarded. Numerical probes in the producer only look for candidate counterexamples.

| $R,\tau$ | minimum certificate, negative sign | positive sign | visited boxes by sign |
|---|---:|---:|---:|
| $11/10,41/100$ | $73663/240000$ | $219403/840000$ | 1, 1 |
| $6/5,23/50$ | $6792/109375$ | $99/1750$ | 3, 1 |
| $6/5,12/25$ | $794/21875$ | $13/4375$ | 5, 3 |

The smallest bound in the last row proves the assertion. Strict positivity on the compact normalized cube also persists for all sufficiently small enlargements of $R$ about $6/5$.

## Reproduction

In the workflow for run 48791221225, file .github/workflows/larger-6b811939-enneper-signed-hard-ball-certificate.yml, recover the literal hard_pairs.py between its ENNEPER_CONTACT heredoc markers in the parsed shell step. Its 6235 bytes have SHA-256 082b490a5cca08c614b6b36c4ecec2f61e91acabcb2bd4a49a4f8ab27592fcfa. Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.13.3. Set ENNEPER_BALL_WORD as in the table and run the file once. All three original jobs finished.

| word | job | hard-pairs.json bytes | SHA-256 |
|---|---:|---:|---|
| compact41 | 150004490589 | 747 | db6ec31067d3d6b9b81d07c3ba551a0169f7a8ed4b6ec5c49edc0241752e4e7e |
| macro46 | 150004491113 | 765 | a627c8b0155f18d53af538d93720963d857e2546a9003df89f23093403858563 |
| macro48 | 150004491204 | 777 | e5b5c36594ef5aeae94c2952220f27a503f97c2801e4d6e42dad5cde48634beb |
