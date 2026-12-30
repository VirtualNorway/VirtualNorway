"""Reproduces the numbers in docs/research/geospatial-standards.md.

Standard library only. Calls the public Kartverket transformation service.
Evidence for the inception phase, not production code.
"""
import math,json,urllib.request
a=6378137.0;f=1/298.257222101;e2=f*(2-f)
def tm(lat,lon,lon0,k0=0.9996):
    n=f/(2-f);A=a/(1+n)*(1+n**2/4+n**4/64)
    al=[n/2-2*n**2/3+5*n**3/16+41*n**4/180,13*n**2/48-3*n**3/5+557*n**4/1440,61*n**3/240-103*n**4/140,49561*n**4/161280]
    p,l=math.radians(lat),math.radians(lon-lon0);s=2*math.sqrt(n)/(1+n)
    t=math.sinh(math.atanh(math.sin(p))-s*math.atanh(s*math.sin(p)))
    xi=math.atan2(t,math.cos(l));eta=math.atanh(math.sin(l)/math.sqrt(1+t*t))
    E=eta+sum(c*math.cos(2*j*xi)*math.sinh(2*j*eta) for j,c in enumerate(al,1))
    N=xi+sum(c*math.sin(2*j*xi)*math.cosh(2*j*eta) for j,c in enumerate(al,1))
    return 500000+k0*A*E,k0*A*N
def ecef(lat,lon,h):
    p,l=math.radians(lat),math.radians(lon);N=a/math.sqrt(1-e2*math.sin(p)**2)
    return((N+h)*math.cos(p)*math.cos(l),(N+h)*math.cos(p)*math.sin(l),(N*(1-e2)+h)*math.sin(p))
def enu(o,q):
    x0=ecef(*o);x=ecef(*q);d=[x[i]-x0[i] for i in range(3)];p,l=map(math.radians,o[:2])
    sp,cp,sl,cl=math.sin(p),math.cos(p),math.sin(l),math.cos(l)
    return(-sl*d[0]+cl*d[1],-sp*cl*d[0]-sp*sl*d[1]+cp*d[2],cp*cl*d[0]+cp*sl*d[1]+sp*d[2])
def api(lat,lon,fra,til,z=0):
    r=json.load(urllib.request.urlopen(f"https://ws.geonorge.no/transformering/v1/transformer?x={lon}&y={lat}&z={z}&fra={fra}&til={til}"));return r['x'],r['y'],r['z']
print("name, ownE,ownN | api dE,dN mm | conv deg | scale ppm | geoid N")
for nm,lat,lon,z,cm in[("Bjorvika",59.9075,10.7528,25832,9),("Grunerlokka",59.9230,10.7590,25832,9),("Holmenkollen",59.9640,10.6670,25832,9),("Bergen",60.3930,5.3240,25832,9),("Oslo in 33",59.9075,10.7528,25833,15),("Kirkenes in 33",69.7270,30.0450,25833,15),("Kirkenes in 35",69.7270,30.0450,25835,27)]:
    E,N=tm(lat,lon,cm);q=api(lat,lon,4258,z);h=1e-6
    E2,N2=tm(lat+h,lon,cm);conv=math.degrees(math.atan2(E2-E,N2-N))
    M=a*(1-e2)/(1-e2*math.sin(math.radians(lat))**2)**1.5
    k=math.hypot(E2-E,N2-N)/(M*math.radians(h))
    g=api(lat,lon,5942,4937)[2]
    print(f"{nm}: {E:.4f},{N:.4f} | {1000*(E-q[0]):.3f},{1000*(N-q[1]):.3f} | {conv:.4f} | {(k-1)*1e6:.1f} | {g:.3f}")
o=(59.9075,10.7528,0)
print("ENU of points at h=0 relative to Bjorvika; and UTM-offset minus ENU (unrotated)")
E0,N0=tm(o[0],o[1],9)
for d in(0.001,0.01,0.05,0.1,0.2):
    q=(o[0]+d,o[1],0);e=enu(o,q);E,N=tm(q[0],q[1],9)
    print(d,[round(v,3) for v in e],"utm",round(E-E0,3),round(N-N0,3),"horiz diff",round(math.hypot(E-E0-e[0],N-N0-e[1]),3))
import struct
for v in(6642407.301,598032.316,1000.0,250.0,16000.0):
    b=struct.unpack('>I',struct.pack('>f',v))[0];print("float32 ulp at",v,struct.unpack('>f',struct.pack('>I',b+1))[0]-struct.unpack('>f',struct.pack('>I',b))[0])
