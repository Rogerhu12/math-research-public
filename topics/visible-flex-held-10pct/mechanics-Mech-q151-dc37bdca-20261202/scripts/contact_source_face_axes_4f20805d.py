"""Read independent surface grids at the same physical field; refine only a measured failing required axis."""
from contact_F15_held_face_peaks_4f20805d import read_level,envelope,compare_envelopes

REQUIRED=('membrane_J','bending_J','shell_J','middle_max_abs_strain','exterior_max_abs_strain',
          'interior_max_abs_strain','surface_most_compressive_strain','surface_most_tensile_strain')


def peak_batch(shell,states,nr,nt,guard):
    rows=[{} for _ in states]
    def add(grid,indices):
        if not indices:return
        guard()
        found=read_level(shell,[states[i] for i in indices],*grid)
        if len(found)!=len(indices):raise ValueError('Surface read count differs')
        for i,r in zip(indices,found):rows[i][grid]=r
    all_states=list(range(len(states)))
    for grid in ((nr//2,nt),(nr,nt//2),(nr,nt)):add(grid,all_states)
    def compare(i,r,t):
        fine=rows[i][r,t]
        return dict(radial=compare_envelopes(rows[i][r//2,t],fine),angular=compare_envelopes(rows[i][r,t//2],fine))
    def failed(item):
        # Two exactly zero readings have no relative denominator and are reported as such in the final record.
        return any(item['items'][k]['relative_to_fine'] is not None and item['items'][k]['relative_to_fine']>.02
                   or item['items'][k]['relative_to_fine'] is None and item['items'][k]['coarse']!=0 for k in REQUIRED)
    wanted=[];first=[];extra={}
    for i in all_states:
        axes=compare(i,nr,nt);first.append(axes)
        r=nr*(2 if failed(axes['radial']) else 1)
        t=nt*(2 if failed(axes['angular']) else 1)
        wanted.append((r,t))
        for grid in ((r,t),(r//2,t),(r,t//2)):
            if grid not in rows[i]:extra.setdefault(grid,[]).append(i)
    for grid,indices in extra.items():add(grid,indices)
    result=[]
    for i,(r,t) in enumerate(wanted):
        last=rows[i][r,t]
        result.append(dict(grid=[r,t],initial_grid=[nr,nt],initial_axes=first[i] if (r,t)!=(nr,nt) else None,
                           face_sampling=compare(i,r,t),fine_envelope=envelope(last),peak_coordinates=last['extrema'],
                           von_mises=last['von_mises_MPa']))
    return result
