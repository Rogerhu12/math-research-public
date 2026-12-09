"""Upper bound on the initial diameter using the residual control widths in each actual direction."""
def positive_upper(x):
    return x.upper()
def width(direction,controls,core):
    values=[core.dot(direction,v) for v in controls]
    return max(x.upper() for x in values)-min(x.lower() for x in values)
def price(B,matrix,old_hull,new_hull,osc,norm,core,parent,old):
    oldC=[[old.A(v) for v in row] for row in old_hull]
    newC=[[old.A(v) for v in row] for row in new_hull]
    L=old.A(osc);items=[]
    for v,h,twice_eta in B.unit:
        dv=parent.row_vector(v,matrix)
        w=[a+b for a,b in zip(v,dv)]
        nu=parent.magnitude(w)+twice_eta*norm
        hi=(h*nu+L).upper()
        items.append((hi,w,h,twice_eta,nu))
    items.sort(key=lambda item:-float(item[0]))
    high=old.A(0);priced=0
    for before,w,h,twice_eta,nu in items:
        if before<=high:continue
        support=width(w,oldC,core)+width(w,newC,core)
        # A member u of this incoming direction cell is within twice_eta/2 of v.
        # Thus h_controls(u A) <= h_controls(v A)+eta ||A|| radius(controls).
        cross=min((nu*L).upper(),(support+twice_eta*(1+norm)*L/2).upper())
        hi2=(h*h*nu*nu+2*h*cross+L*L).sqrt().upper()
        high=max(high,min(before,hi2));priced+=1
    margin=(1+norm)*B.margin
    return dict(upper=parent.upper(high+margin),separate=parent.upper(max(a[0] for a in items)+margin),directions=len(items),refined=priced)
