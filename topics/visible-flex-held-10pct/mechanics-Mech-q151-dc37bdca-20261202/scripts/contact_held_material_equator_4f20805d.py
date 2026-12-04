"""Read the two material equator traces directly on a held shell field, including physical diameters."""
import numpy as np


def ring_measure(shell, x, theta_rad, intervals=(512,1024)):
    """Diametric material chords and caliper widths of the planar waist projections, in mm.

    Material u and planar spatial azimuth differ if the displacement is tangential.
    The upper pose angle rotates the entire loaded field after the material-frame read.
    """
    levels={}
    for n in intervals:
        if n<8 or n%4:raise ValueError('Expected a positive angular rule divisible by four')
        u=np.arange(n)*2*np.pi/n
        unit=np.stack((np.cos(u),np.sin(u)),axis=-1)
        out={};traces=[]
        for side in (1,-1):
            sample=shell.sample('shoulder',[0.],u,side)
            xy=sample.jets(x)[0,0,:,:2]
            traces.append(xy)
            pulled=np.sum(xy*unit,axis=1)
            c,s=2*np.mean(pulled*np.cos(2*u)),2*np.mean(pulled*np.sin(2*u))
            shape_angle=float(.5*np.arctan2(s,c))
            diam=xy[:n//2]-xy[n//2:]
            chord=np.linalg.norm(diam,axis=1)
            # True support widths use all material vertices. No star-shaped boundary or
            # alignment of its physical principal directions with u is assumed.
            normal=unit[:n//2]
            widths=[]
            for i in range(0,len(normal),64):
                projection=xy@normal[i:i+64].T
                widths.extend(np.ptp(projection,axis=0))
            widths=np.asarray(widths)
            directions=np.array([[np.cos(shape_angle),np.sin(shape_angle)],[-np.sin(shape_angle),np.cos(shape_angle)]])
            aligned_widths=np.ptp(xy@directions.T,axis=0)
            max_i,min_i=np.argmax(widths),np.argmin(widths)
            out[str(side)]=dict(c_mm=float(c),s_mm=float(s),second_harmonic_amplitude_mm=float(np.hypot(c,s)),
                material_half_phase_deg=float(np.rad2deg(shape_angle)),four_material_radii_mm=np.linalg.norm(xy[::n//4],axis=1).tolist(),
                opposite_material_chord_at_0_mm=float(chord[0]),opposite_material_chord_at_90_mm=float(chord[n//4]),
                minimum_opposite_material_chord_mm=float(np.min(chord)),maximum_opposite_material_chord_mm=float(np.max(chord)),
                caliper_min_mm=float(widths[min_i]),caliper_max_mm=float(widths[max_i]),
                caliper_width_difference_mm=float(widths[max_i]-widths[min_i]),
                caliper_min_world_angle_deg=float(np.rad2deg(u[min_i]+theta_rad)%180),
                caliper_max_world_angle_deg=float(np.rad2deg(u[max_i]+theta_rad)%180),
                caliper_major_candidate_world_angle_deg=float(np.rad2deg(shape_angle+theta_rad)%180),
                caliper_at_harmonic_axes_mm=aligned_widths.tolist())
        out['north_south_max_coordinate_difference_mm']=float(np.max(abs(traces[0]-traces[1])))
        levels[str(n)]=out
    return dict(levels=levels,scope='Exact material q=0 equator traces sampled on each angular lattice, before whole-body yaw. Projected second harmonic, opposite material-point chords and translation-invariant caliper widths are reported separately. Angles quoted in the laboratory apply only to the held pose yaw in this call.')
