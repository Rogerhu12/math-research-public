# R3034. The second interior pressure time passes on the five-position reference

On the **same** initial map and induced metric as R3018, the full spectral price at the interior time $.650625$ satisfies, in ppb,
$$
 E_3>1/35,\qquad 1/119<E_4<.01.
$$
Thus one of the two tested pressure positions passes and the other still requires correction at this resolution.

Use exactly the R3018 formula with $a=31/48,b=2/3,u=.23$ and $t=.650625$, all stored binary64. Take the joint row indexed by this $t$ from the same run 48998641632 part 0. Add the fine vector from [run 49022512715](https://github.com/Rogerhu12/math-research-public/commit/124416a7c9cf309e864703d3287154fa4fd60ebd) part 1. Both arrays defining the change to the initial surface and the chosen moving row agree exactly.

R2958 applied at multiplier $10^{11}$ gives strictly positive margins above $.00003136,.001083$ on all $1278,834$ shoulder and disk cells for both signs. For the lower witnesses use the shoulder minus form of R3018. At level three, multiplier $35\cdot10^9$, cell 311, local radius 0 and angle $1.141281706186917$ give a minimum eigenvalue below $-.01252$. At level four, multiplier $119\cdot10^9$, cell 499, local radius $-.25$ and angle $1.0799224746714913$ give below $-.01353$. Both inequalities include the $2\cdot10^{-5}$ reserve. Use the program grid angles nearest those shown. This tests a whole sphere strictly inside the right interval, independent of how the two pressure positions are connected.

[Run 49035863661](https://github.com/Rogerhu12/math-research-public/commit/53710f9ad92e9e5fca4491aa8a87349b27838628) parts 2–3. SHA-256 of the added fine state and the two chart reports in order

```
07a15cf5734b30641f117e3356d625bbad050af382a989c195ca5f260683a077
ebdd9dae057b5571ac882b1e4d20b0b11fd0fcfdf4c62a2424303b9ec4693af0
30fa0d830b17b03015e5453268eb56a602ab192757934cb935524050a6879ac4
```
