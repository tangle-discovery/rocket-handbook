import math
print('[sum 14] shrouded LOX impeller, no hub ring: eye force dp*pi/4*D1^2 with 37.5 MPa and 157 mm =',round(37.5e6*math.pi/4*.157**2/1e3),'kN; ring diameter error 0.25 mm at 160 mm changes thrust by',round(37.5e6*math.pi/4*((.16025)**2-.16**2)/1e3,1),'kN')
print('[sum 15] 31 vanes, 43 blades, 27,000 rpm: vane passing',31*450,'Hz;', '; '.join(f'{k}x31 -> nodal diameter {min(abs(31*k-43*m) for m in range(0,5))}' for k in (1,2,3,4)))
print('[sum 16] page budget: 7 MiB =',7*2**20,'bytes; binary behind base64 =',int(7*2**20*.75),'; 16 modes x 256 x 128 x 4 fields x 16 bit =',16*256*128*4*2,'bytes')
print('[sum 17] exact GP: n=2,700 factor flops',f'{2700**3/3:.1e}','memory MB',2700**2*8/1e6,'; n=100,000 flops',f'{1e5**3/3:.1e}','memory GB',1e10*8/1e9)
print('[sum 18] conformal: smallest n for 95% split conformal =',math.ceil(.95/.05),'; for 99% =',math.ceil(.99/.01))
E=180e9; S=600e6; Kt=2.5
s=Kt*S; 
# Neuber with elastic-perfectly-plastic at 1030 MPa
sy=1030e6; print('[sum 19] Neuber, 718-like: S 600 MPa Kt 2.5 -> elastic',round(Kt*S/1e6),'MPa; notch strain',round((Kt*S)**2/E/sy*100,3),'% against',round(Kt*S/E*100,3),'% elastic')
D=.3; p=20e6; print('[sum 20] weld land/hoop: 2219-like not used; case hoop example p 6 MPa R 1.85 m t 12.2 mm ->',round(6e6*1.85/.0122/1e6),'MPa')
# misalignment of joint thrust
print('[sum 21] gimbal moment: 200 kN side load at 2.5 m =',200*2.5,'kN m; actuator arm 0.6 m ->',round(200*2.5/.6),'kN')
print('[sum 22] miner with scatter: damage at life factor 4 equals',1/4,'; FAF 1.15 on strain range with exponent -0.6 costs life factor',round(1.15**(1/.6),2),'; FAF 1.25 on HCF slope b=-0.09:',round(1.25**(1/.09),1))
for q in (0.01,0.05,0.1): print('[sum 23] critical-path: 8 parallel agents with serial share',q,'speed-up',round(1/(q+(1-q)/8),2),'; 32:',round(1/(q+(1-q)/32),2))
