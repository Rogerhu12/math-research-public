# R3595. Extend the accurate interval to the preceding clock

Use R3539 on B, retaining R3306 from the left at $a=29/48$ and joining the same fourth position at $b=.622$ (nearest binary64 clocks). Use R3539's formula with these endpoints, R3438 piece 34 interiors from 16672406870 and **fifteen** high fields at the degree-16 Lobatto nodes from [16694924080](https://github.com/Rogerhu12/math-research-public/actions/runs/49156257746/artifacts/16694924080), array `correction[0,2,1:16]`. The two verifiers compare the endpoint fields to 16658039817 and 16610290937. The center Jacobian was reused at the other clocks after carrying correction covectors through the moving tangent and normal frames.

[Gram](https://github.com/Rogerhu12/math-research-public/actions/runs/49160299462), R3539 test on even and odd cells of both charts, degree 22, $\eta<2.076\cdot10^{-17}$. All $1234+802$ pass with margins above $1.67\cdot10^{-7},.0027008$, giving $<.009990052$ ppb. [Geometry](https://github.com/Rogerhu12/math-research-public/actions/runs/49160298741), order 40 with raw remainder below $1.1\cdot10^{-47}$, 24 displacement columns and paired mass below $1.022$. Both signs at $3.02378$ pass on $1234+812$ cells above $.0001533,.41381$. Position and regular derivative bounds against R2151 are $.000102,.000990,.002658$. Use R3179. The marked half-distance decreases with speed in $(.668570,.680288)$. Thus from $a$ through $5/8$ on the direct arcs it decreases by more than $.0140477$ ($>.96387486$ to $<.94982709$).

This gives accuracy on $[a,5/8]$. The old peak there drops by more than $.2082677$ ppb by R3539's argument at the first exit to the **left** of $b$. All joins are equal as material maps. R3539's optional common neighborhoods and localized final descent persist, as do reach and both displacements.

SHA256, fit state then Gram in part order then geometry

    c05838a4d47fb4d9fe56e72ab353f43f183d3eec8eca2b49fa9df746a4597fd8
    8870dfe5883fafd6e1dc4b1e216cf11244fa895dffa120154bd0a7dc6033b32c
    874c19ce7eca58876191eea0781629e6417a89781e544569b49c676ab0ce1716
    8e185e22f267e2a76754da9b0c973de07b64713783faa3424112f32da84ebbfe
    75289e9b07c24fa1b50891100ec0c37afc29c329849e1525ed1ec32316ea44a3
    1d87f530865e93c3cdd7ae65fd51c6f62cad0a4d9ec28a25c6199b708b7e25a0
    4addc880b61a2a5e9e7416ff99b69918112502e7a97f906cc35b30fe66aa08b1
