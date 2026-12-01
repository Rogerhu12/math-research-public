# Two new time nodes on the actual three-node waist field

The source `scripts/3f95_short_waist_d2_nested_five_time_nodes.cjs` accepts the complete physical carrier `9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08`, its original static parent `7b60020dd3cb66f93c9c81f8f55557f82fa4c9f1b7904a1b23ebcc98b40e6d8e` and material registration `235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e`. The old phases are 0, π/4 and π/2, with the three distinct physical groups interpolated by the original S5 formula.

The new displacement has five time nodes. Its controls are exactly zero at indices 0, 2 and 4. At π/8 and 3π/8 the producer solves a separate complete physical normal system on top of the **actual interpolated old field**. Each new solve has 44 radial spans and 12 angular modes, giving 1,634 independent Cartesian coefficients per new time. The old and new time-dependent groups are evaluated separately and added as positions. Replacing the three old control arrays by five interpolated arrays would produce a different temporal curve. All three old nodal positions and their spatial derivatives are preserved pointwise by the zero increments. In particular, vertex zero retains its paid complete Gram bound. The two remaining old vertex certificates are in progress.

On each finest time interval the old and new coefficient vectors are polynomials of degree at most five in the normalized time parameter. Restricting the old polynomial to half its interval does not change that bound. Their sum, and each spatial derivative of that sum, therefore has time degree at most five in body coordinates. The unmarked induced Gram has degree at most ten. For the signed curvature test with a fixed vector \(d\) of norm at most one, \((d\cdot(V\times U))I\) has degree at most twenty and the signed second-form numerator has degree at most fifteen. Both can be represented with degree-twenty Bernstein controls. The true stationary markers and marked target need their uniform derivative bounds at the actual material labels. These degree counts concern the underlying spatial jets. They supply no whole-time error or curvature estimate on their own.

The producer checks the byte-bound native body, band, registration and complete three-node manifest. It saves each attempted physical node and its solver report by atomic rename before proceeding. A full output hash covers all five rows in order. A zero correction at an unsuccessful node is recorded as such. No new numerical acceptance or geometry certificate is reported here.

```sh
node scripts/3f95_short_waist_d2_nested_five_time_nodes.cjs FIELD_DIRECTORY THREE_VERTEX_MANIFEST NESTED_FIVE_NODE_OUTPUT 1
node scripts/3f95_short_waist_d2_nested_five_time_nodes.cjs FIELD_DIRECTORY THREE_VERTEX_MANIFEST NESTED_FIVE_NODE_OUTPUT 1
```

Source commit `ae7af677b5b14744fd72f06b564f65bfed96d7a3`.
