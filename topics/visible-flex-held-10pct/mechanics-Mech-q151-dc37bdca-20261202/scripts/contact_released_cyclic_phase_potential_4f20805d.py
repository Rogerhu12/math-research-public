"""Periodic Koiter and pad sums for Y_s(q,u)=X(q,u+s) with a free exterior pose."""
import numpy as np
from scipy.spatial.transform import Rotation


def correlate(weight, field):
    """Sum weight(q,u) * field(q,u+s) for every positive cyclic offset s."""
    left = np.fft.rfft(weight, axis=1)
    right = np.fft.rfft(field, axis=1)
    return np.fft.irfft(np.sum(left.conj() * right, axis=0), n=field.shape[1])


def curve_for_form(current, reference, inverse, det_inverse, weight, modulus):
    from q151_ritz import NU
    # Center at a fixed tensor on each material ring before expanding the square.
    # This retains angular variations of the true reference tensor and area element.
    mean = np.mean(reference, axis=2, keepdims=True)
    f, r = current - mean, reference - mean
    a, b, c = inverse
    v = (1 - NU) * det_inverse
    Q = (a*a, 4*a*b, 2*(a*c-v), 4*b*b+2*v, 4*b*c, c*c)
    pairs = ((0,0), (0,1), (0,2), (1,1), (1,2), (2,2))
    energy = np.zeros(weight.shape[1])
    for (i,j), term in zip(pairs,Q):
        h = modulus * weight * term
        energy += correlate(h, f[i]*f[j]) - correlate(h*r[j], f[i]) - correlate(h*r[i], f[j])
        energy += np.sum(h*r[i]*r[j])
    return energy


def shell_scan(stream, x, direct=None):
    from q151_ritz import forms
    total = np.zeros((2,512,2)) if direct is None else np.zeros((2,len(direct),2))
    for i in range(len(stream.schedule)):
        stream.guard()
        block, _ = stream.block(i)
        a, b, _, _ = forms(block.jets(x))
        for component, current, ref, modulus in ((0,a,block.s.a,block.Cm/4),(1,b,block.s.b,block.Cb)):
            current, ref = np.asarray(current), np.asarray(ref)
            if direct is not None:
                for k, step in enumerate(direct):
                    energy = block.s.invariant(np.roll(current,-step,axis=2)-ref,modulus)[0]
                    total[0,k,component] += energy.sum()
                    total[1,k,component] += 2 * energy[:,::2].sum()
                continue
            w = block.s.weights
            coarse = np.zeros_like(w)
            coarse[:,::2] = 2*w[:,::2]
            for level, weights in enumerate((w,coarse)):
                total[level,:,component] += curve_for_form(current,ref,block.s.ai,block.s.detai,weights,modulus)
    return total / 1000.


def pad_scan(sh, cp, x, extra, guard):
    from contact_waist_4f20805d import skin
    rot = Rotation.from_rotvec(extra[:3]/30.).as_matrix()
    shift = extra[3:]
    actual = cp.value(x,0.,np.zeros(2),128.,rot,shift)
    energy = np.zeros(512)
    active = np.zeros((512,2))
    g = sh.grid
    native = cp.bands[0]
    rings = []
    for chart, mask in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
        for side in (1,-1):
            ix = np.flatnonzero(mask & (g.side==side))
            rings.append((chart,side,g.q[ix],native.weights[ix],128))
    for side in (1,-1):
        parts = [b for b in cp.bands[1:] if np.all(b.side==side)]
        if not parts or not all(np.array_equal(p.q,parts[0].q) for p in parts):
            raise ValueError('Incomplete shoulder contact quadrature')
        u = np.concatenate([p.u for p in parts])
        if len(u)!=1536 or not np.allclose(u,np.arange(1536)*2*np.pi/1536):
            raise ValueError('Different loaded contact quadrature circumference')
        rings.append(('shoulder',side,parts[0].q,np.concatenate([p.weights for p in parts],axis=1),1536))
    for chart, side, q, weights, nu in rings:
        count = max(nu,512)
        u = np.arange(count)*2*np.pi/count
        step = np.arange(512)*(count//512)
        for a in range(0,len(q),4):
            guard()
            w = weights[a:a+4]
            if not np.any(w):
                continue
            full = np.zeros((len(w),count))
            full[:,::count//nu] = w
            y = sh.sample(chart,q[a:a+4],u,side).jets(x)
            surface = skin(y,-side if chart=='shoulder' else side,sh.h)[0] @ rot.T + shift
            for j, center in enumerate(cp.rest_centers):
                penetration = np.maximum(0.,cp.radius-np.linalg.norm(surface-center,axis=-1))
                energy += .5*128.*correlate(full,penetration**2)[step]
                active[:,j] += correlate((full>0).astype(float),(penetration>0).astype(float))[step]
    nearest = np.rint(active)
    if np.max(abs(nearest-active))>1.e-5 or not np.array_equal(nearest[0],[v['active_nodes'] for v in actual[4]['fingers']]):
        raise ValueError('Cyclic pad active sets disagree with the original contact calculation')
    if not np.isclose(energy[0],actual[0],rtol=3.e-7,atol=1.e-9):
        raise ValueError('The stored pole-release pose did not reproduce the unshifted pad energy')
    return energy/1000., nearest.astype(int)


def align_seed(shell,x,extra,step):
    from q151_ritz import D
    g = shell.grid
    shifted = []
    for chart, mask in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
        for side in (1,-1):
            indices = np.flatnonzero(mask & (g.side == side))
            for first in range(0,len(indices),4):
                r = indices[first:first+4]
                y = shell.sample(chart,g.q[r],(g.u+step*2*np.pi/512)%(2*np.pi),side).jets(x)[0]
                shifted.append((r,y))
    y = np.empty_like(g.y0[0])
    for r, block in shifted:
        y[r] = block
    ref = g.y0[0]
    top = (g.side>0) & (g.d<=.1*D)
    w = shell.weights[top].copy()
    w /= w.sum()
    moved = np.einsum('ru,ruc->c',w,y[top])
    natural = np.einsum('ru,ruc->c',w,ref[top])
    cross = np.einsum('ru,rui,ruj->ij',w,y[top]-moved,ref[top]-natural)
    left, sv, vt = np.linalg.svd(cross)
    sign = np.eye(3);sign[-1,-1] = np.linalg.det(left@vt)
    rigid = left@sign@vt
    translation = natural-moved@rigid
    rotation = Rotation.from_rotvec(extra[:3]/30.).as_matrix()
    after_rot = rotation@rigid
    after_translation = extra[3:]-translation@after_rot.T
    aligned = y@rigid+translation
    error = np.max(np.linalg.norm((aligned@after_rot.T+after_translation)-(y@rotation.T+extra[3:]),axis=-1))
    if np.linalg.det(rigid)<.999999999 or error>1.e-8:
        raise ValueError('The registered seed does not preserve its physical world positions')
    weights = shell.weights / shell.weights.sum()
    return dict(row_right_alignment_matrix=rigid.tolist(),alignment_translation_mm=translation.tolist(),
                free_world_pose_tail=np.r_[30*Rotation.from_matrix(after_rot).as_rotvec(),after_translation].tolist(),
                gauge_correlation_singular_values_mm2=sv.tolist(),world_positions_max_difference_mm=float(error),
                native_reference_area_position_RMS_to_natural_mm=float(np.sqrt(np.sum(weights*np.sum((aligned-ref)**2,axis=-1)))),
                native_reference_area_position_max_to_natural_mm=float(np.max(np.linalg.norm(aligned-ref,axis=-1))))


def point_pad(sh,cp,x,extra,step,guard):
    from contact_waist_4f20805d import skin, SIGNS
    rot = Rotation.from_rotvec(extra[:3]/30.).as_matrix()
    fingers = [dict(active_nodes=0,contact_J=0.,normal_load_N=0.,center_reaction_N=0.,area_mm2=0.) for _ in range(2)]
    for band in cp.bands:
        for chart,mask in [('shoulder',band.dq<0),('cap',band.dq>=0)]:
            for side in (-1,1):
                rows = np.flatnonzero(mask & (band.side==side))
                for first in range(0,len(rows),4):
                    guard()
                    r = rows[first:first+4]
                    w = band.weights[r]
                    if not np.any(w):
                        continue
                    field = sh.sample(chart,band.q[r],(band.u+step*2*np.pi/512)%(2*np.pi),side)
                    xyz=skin(field.jets(x),-side if chart=='shoulder' else side,sh.h)[0]@rot.T+extra[3:]
                    for i,c in enumerate(cp.rest_centers):
                        diff=xyz-c;distance=np.linalg.norm(diff,axis=-1)
                        penetration=np.maximum(0.,cp.radius-distance)
                        load=128.*w*penetration
                        f=fingers[i];f['contact_J']+=float(np.sum(load*penetration)/2000.)
                        f['normal_load_N']+=float(np.sum(load))
                        act=(penetration>0)&(w>0)
                        if np.any(distance[act]<=1.e-16):raise ValueError('Singular fingertip normal')
                        f['center_reaction_N']-=float(SIGNS[i]*np.sum(load[act]*diff[:,:,1][act]/distance[act]))
                        f['active_nodes']+=int(np.count_nonzero(act));f['area_mm2']+=float(np.sum(w[act]))
    return fingers



def registered_harmonics(sh, x):
    """Read the native two-ring c,s projections after registering the upper material frame for every shift."""
    from q151_ritz import D
    g=sh.grid;top=(g.side>0)&(g.d<=.1*D);u=np.arange(512)*2*np.pi/512
    check_grid=np.allclose(g.u,u[::4],rtol=0,atol=1.e-14)
    if len(g.u)!=128 or not check_grid:
        raise ValueError('Different original angular observable rule')
    weights=sh.weights[top];total=weights.sum()
    natural=np.einsum('ru,ruc->c',weights,g.y0[0,top])/total
    moved=np.zeros((512,3));cross=np.zeros((512,3,3));mat=np.zeros((2,512,3,3))
    force_sum=np.zeros((2,3))
    er=np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=1)
    for side in (-1,1):
        for chart,mask in [('shoulder',g.dq<0),('cap',g.dq>=0)]:
            rows=np.flatnonzero((mask&(g.side==side)) & (top|np.isin(np.arange(len(top)),sh.rings)))
            for first in range(0,len(rows),4):
                r=rows[first:first+4];Y=sh.sample(chart,g.q[r],u,side).jets(x)[0]
                good=top[r]
                if np.any(good):
                    qw=sh.weights[r[good]]/total
                    tab=np.zeros((len(qw),512));tab[:,::4]=qw
                    template=g.y0[0,r[good]]-natural
                    for i in range(3):
                        y=Y[good,:,i];moved[:,i]+=correlate(tab,y)
                        for j in range(3):
                            wt=np.zeros_like(tab);wt[:,::4]=qw*template[:,:,j]
                            cross[:,i,j]+=correlate(wt,y)
                use=np.isin(r,sh.rings)
                if np.any(use):
                    for h,trig in enumerate((np.cos,np.sin)):
                        F=er*(2*trig(2*g.u)/(len(g.u)*len(sh.rings)))[:,None]
                        force_sum[h]+=np.count_nonzero(use)*F.sum(axis=0)
                        for j in range(3):
                            wt=np.zeros((np.count_nonzero(use),512));wt[:,::4]=F[:,j][None]
                            for i in range(3):
                                mat[h,:,i,j]+=correlate(wt,Y[use,:,i])
    U,sv,Vt=np.linalg.svd(cross)
    U[:,:,-1]*=np.linalg.det(U@Vt)[:,None];rotation=U@Vt
    trans=natural-np.einsum('si,sij->sj',moved,rotation)
    val=np.einsum('hsij,sij->sh',mat,rotation)+trans@force_sum.T
    return val
