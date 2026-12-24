# prepare.py in.vrm out.glb : rounds a VRM character's body and rewrites the directions its surface catches light from
import json,struct,sys,time
import numpy as np
t0=time.time(); b=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); data=bytearray(b[28+n:])
TY={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; CO={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def read(i):
    a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; t=np.dtype(TY[a['componentType']]); c=CO[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or t.itemsize*c
    if st==t.itemsize*c: x=np.frombuffer(data,t,a['count']*c,o).reshape(-1,c)
    else: x=np.stack([np.frombuffer(data,t,c,o+k*st) for k in range(a['count'])])
    x=x.copy(); return x.astype(np.float32)/np.iinfo(t).max if a.get('normalized') else x
def write(x,kind,target=34962):
    while len(data)%4: data.append(0)
    g['bufferViews'].append({'buffer':0,'byteOffset':len(data),'byteLength':x.nbytes,'target':target}); data.extend(x.tobytes())
    ct={np.dtype(np.float32):5126,np.dtype(np.uint16):5123,np.dtype(np.uint32):5125}[x.dtype]; a={'bufferView':len(g['bufferViews'])-1,'componentType':ct,'count':len(x),'type':kind}
    if kind=='VEC3': a['min']=[float(v) for v in x.min(0)]; a['max']=[float(v) for v in x.max(0)]
    g['accessors'].append(a); return len(g['accessors'])-1
unit=lambda v:v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-9)
def places(p): return np.unique(np.round(p*4000).astype(np.int64),axis=0,return_inverse=True)[1].reshape(-1)
def shared(p,nn):
    k=places(p); s=np.zeros((k.max()+1,3)); np.add.at(s,k,nn); return unit(s)[k]
def split(v,tri,puff=.42,seal=False):
    p,nn,uv,j,w=v[:5]; e=np.sort(np.concatenate([tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]]]),axis=1); u,inv=np.unique(e,axis=0,return_inverse=True); inv=inv.reshape(-1); a,c=u[:,0],u[:,1]; m=(p[a]+p[c])/2
    da=((m-p[a])*nn[a]).sum(1,keepdims=True); dc=((m-p[c])*nn[c]).sum(1,keepdims=True); rim=np.ones(len(u))
    if seal:
        k=places(p); q=np.sort(k[u],1); q=q[:,0]*(k.max()+1)+q[:,1]; h=np.sort(k[e],1); h,hc=np.unique(h[:,0]*(k.max()+1)+h[:,1],return_counts=True); rim=(hc[np.searchsorted(h,q)]>1)*1.
    mp=m-(puff*rim)[:,None]*(da*nn[a]+dc*nn[c])
    J=np.concatenate([j[a],j[c]],1).astype(np.int64); W=np.concatenate([w[a],w[c]],1)/2
    for x in range(8):
        for y in range(x): same=(J[:,x]==J[:,y])&(W[:,x]>0); W[:,y]+=np.where(same,W[:,x],0); W[:,x]=np.where(same,0,W[:,x])
    o=np.argsort(-W,axis=1)[:,:4]; W=np.take_along_axis(W,o,1); J=np.take_along_axis(J,o,1); W/=np.maximum(W.sum(1,keepdims=True),1e-9)
    N=len(p); f=len(tri); x,y,z=(inv[k*f:(k+1)*f]+N for k in range(3)); A,B,C=tri.T
    return [np.concatenate(q) for q in((p,mp),(nn,unit(nn[a]+nn[c])),(uv,(uv[a]+uv[c])/2),(j,J),(w,W))]+[np.concatenate([x_,(x_[a]+x_[c])/2]) for x_ in v[5:]],np.concatenate([np.stack(q,1) for q in((A,x,z),(x,B,y),(z,y,C),(x,y,z))])
def calm(p,nn,tri,times):
    k=places(p); m=np.zeros((k.max()+1,3)); m[k]=nn; t=k[tri]; e=np.unique(np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1),axis=0)
    for _ in range(times): s=m*1.; np.add.at(s,e[:,0],m[e[:,1]]*.5); np.add.at(s,e[:,1],m[e[:,0]]*.5); m=unit(s)
    return m[k]
def iron(v,tri,times):
    k=places(v[0]); N=k.max()+1; q=np.zeros((N,3)); q[k]=v[0]; t=k[tri]; e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); open_=np.zeros(N,bool); open_[u[c==1].ravel()]=True; only=u[c==1]
    for i in range(times*2):
        step=.5 if i%2==0 else -.53
        for edges,mask in((u,~open_),(only,open_)):
            s=np.zeros((N,3)); d=np.zeros(N); np.add.at(s,edges[:,0],q[edges[:,1]]); np.add.at(s,edges[:,1],q[edges[:,0]]); np.add.at(d,edges.ravel(),1); ok=mask&(d>1); q[ok]+=step*(s[ok]/d[ok][:,None]-q[ok])
    n=np.zeros((N,3)); f=np.cross(q[t[:,1]]-q[t[:,0]],q[t[:,2]]-q[t[:,0]])
    for a in range(3): np.add.at(n,t[:,a],f)
    old=np.zeros((N,3)); old[k]=v[1]; n=unit(n); n=np.where((n*old).sum(1,keepdims=True)<0,-n,n); v[0]=q[k]; v[1]=unit(n+old*.3)[k]; return v
# smooth the topmost piece of a garment (a collar); pieces that lie on each other stay as they are, or one would cut through the other
def press(v,tri,times):
    old=v[0].copy(); lab=pieces(v[0],v[2],tri)[1]; ids=np.unique(lab)
    if len(ids)<3: return v
    top=lab==max(ids,key=lambda l:old[lab==l][:,1].max()); v=iron(v,tri,times); v[0]=np.where(top[:,None],v[0],old); return v
# the jaw and cheeks become one clean curve; eyes, nose, mouth and the neck seam stay where they are
def jaw(v,tri,times):
    k=places(v[0]); N=k.max()+1; q=np.zeros((N,3)); q[k]=v[0]; n=np.zeros((N,3)); n[k]=v[1]; t=k[tri]; e=np.sort(np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); d=np.zeros(N); np.add.at(d,u.ravel(),1)
    ease=lambda x,a,b:(lambda s:s*s*(3-2*s))(np.clip((x-a)/(b-a),0,1)); w=ease(-(q[:,1]-head[1]),.035,.065)*ease(-np.abs(n[:,2]),-.85,-.55); w[u[c==1].ravel()]=0; print('jaw points',int((w>.5).sum()),'of',N)
    for _ in range(times): s=np.zeros((N,3)); np.add.at(s,u[:,0],q[u[:,1]]); np.add.at(s,u[:,1],q[u[:,0]]); q+=(w*.6)[:,None]*(s/np.maximum(d,1)[:,None]-q)
    print('moved at most',round(float(np.linalg.norm(q[k]-v[0],axis=1).max()*1000),1),'mm'); v[0]=q[k]; return v
# one plain color for each separate piece of clothing (a sleeve, a vest, a collar)
from PIL import Image; import io
pics={}
def picture(mat):
    t=g['materials'][mat]['pbrMetallicRoughness']['baseColorTexture']['index']; i=g['textures'][t]['source']
    if i not in pics: v=g['bufferViews'][g['images'][i]['bufferView']]; pics[i]=np.asarray(Image.open(io.BytesIO(bytes(data[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]))).convert('RGBA').resize((1024,1024)),float)
    return pics[i]
def pieces(p,uv,tri):
    k=np.unique(np.concatenate([np.round(p*4000),np.round(uv*4000)],1).astype(np.int64),axis=0,return_inverse=True)[1].reshape(-1); t=k[tri]; lab=np.arange(k.max()+1)
    while True:
        m=lab[t].min(1); new=lab.copy()
        for c in range(3): np.minimum.at(new,t[:,c],m)
        new=new[new]
        if (new==lab).all(): return lab[t[:,0]],lab[k]
        lab=new
def plain(v,tri,mat):
    px=picture(mat); uv=v[2]; bary=np.random.default_rng(1).dirichlet([1,1,1],12); found=[]; tl,vl=pieces(v[0],v[2],tri); out=np.full((len(v[0]),4),-1.); area=np.linalg.norm(np.cross(v[0][tri[:,1]]-v[0][tri[:,0]],v[0][tri[:,2]]-v[0][tri[:,0]]),axis=1)
    for l in np.unique(tl):
        f=tl==l; at=np.einsum('sc,fcd->fsd',bary,uv[tri[f]]).reshape(-1,2)%1; w=np.repeat(area[f],12); c=px[(at[:,1]*1023).astype(int),(at[:,0]*1023).astype(int)]; ok=c[:,3]>127; c,w=c[ok,:3],w[ok]
        if not len(c): continue
        lum=c.sum(1); o=np.argsort(lum); cw=np.cumsum(w[o]); top=c[o[np.searchsorted(cw,cw[-1]*.80)]]; q=(c+30)/(c.sum(1,keepdims=True)+90); z=(top+30)/(top.sum()+90); like=(np.abs(q-z).sum(1)<.16); share=w[like].sum()/w.sum()
        if True: out[vl==l]=[*(((top/255+.055)/1.055)**2.4),1]
        found.append((vl==l,top)); print('  piece',f.sum(),top.astype(int),round(float(share),2))
    # a light cloth in its own shade is still that cloth
    lights=[t for _,t in found if t.max()>150]
    if lights: best=max(lights,key=lambda t:t.sum()); [out.__setitem__(m,[*(((best/255+.055)/1.055)**2.4),1]) for m,t in found if t.max()>150 and t[2]>=t[0]*.9 and best[2]>=best[0]*.9]
    global cloth
    for l in np.unique(vl):
        m=(vl==l)&(out[:,3]>0)
        if m.any(): out[m,3]=10+cloth%20; cloth+=1
    return out
cloth=0
# where the head is, at rest
def world():
    par={c:i for i,x in enumerate(g['nodes']) for c in x.get('children',[])}; out={}
    def M(i):
        if i in out: return out[i]
        x=g['nodes'][i]; m=np.eye(4)
        if 'matrix' in x: m=np.array(x['matrix'],float).reshape(4,4).T
        else:
            a,bb,c,d=x.get('rotation',[0,0,0,1]); r=np.array([[1-2*(bb*bb+c*c),2*(a*bb-c*d),2*(a*c+bb*d)],[2*(a*bb+c*d),1-2*(a*a+c*c),2*(bb*c-a*d)],[2*(a*c-bb*d),2*(bb*c+a*d),1-2*(a*a+bb*bb)]]); m[:3,:3]=r*np.array(x.get('scale',[1,1,1])); m[:3,3]=x.get('translation',[0,0,0])
        out[i]=M(par[i])@m if i in par else m; return out[i]
    return M
def tubes(v,nn):
    M=world(); at=lambda n:M(hb[n])[:3,3]; best=np.full(len(v[0]),9.); out=nn.copy()
    for a,b in [(x+y,x+z) for x in('left','right') for y,z in(('UpperArm','LowerArm'),('LowerArm','Hand'),('UpperLeg','LowerLeg'),('LowerLeg','Foot'))]:
        A,B=at(a),at(b); d=B-A; t=((v[0]-A)@d)/(d@d); q=v[0]-A-np.clip(t,0,1)[:,None]*d; r=np.linalg.norm(q,axis=1); ok=(t>.08)&(t<.96)&(r<best)&(r<.13); best[ok]=r[ok]; k=np.clip(np.minimum(t-.08,.96-t)/.18,0,1)[:,None]*.75
        out[ok]=unit(nn[ok]*(1-k[ok])+unit(q[ok])*k[ok])
    return out
# every finger gets its own number, so the pen can draw between them; the palm takes its nearest finger's number
def fingers(v,mesh):
    out=np.full((len(v[0]),4),-1.); sk=g['skins'][next(x['skin'] for x in g['nodes'] if x.get('mesh')==g['meshes'].index(mesh) and 'skin' in x)]['joints']; M=world()
    for side in('left','right'):
        W=np.zeros((len(v[0]),5)); near=np.full((len(v[0]),5),9.)
        for i,f in enumerate(('Thumb','Index','Middle','Ring','Little')):
            js=[sk.index(hb[side+f+b]) for b in('Metacarpal','Proximal','Intermediate','Distal') if side+f+b in hb]; W[:,i]=(v[4]*np.isin(v[3],js)).sum(1)
            for j in js: near[:,i]=np.minimum(near[:,i],np.linalg.norm(v[0]-M(sk[j])[:3,3],axis=1))
        is_=W.sum(1)>.5; best=np.where(is_,W.argmax(1),near.argmin(1)); ok=near.min(1)<.12; out[ok,0]=31+best[ok]; out[ok,1]=is_[ok]
    return out
ex=g['extensions']; hb=(ex['VRM'] if 'VRM' in ex else ex['VRMC_vrm'])['humanoid']['humanBones']; hb={h['bone']:h['node'] for h in hb} if isinstance(hb,list) else {k:v['node'] for k,v in hb.items()}
head=world()(hb['head'])[:3,3]+[0,.09,0]; cache={}; tris=0
for m in g['meshes']:
    for pr in m['primitives']:
        at=pr['attributes']; name=g['materials'][pr['material']]['name'].lower()
        for t in pr.get('targets',[]): t.pop('NORMAL',None)
        key=(at['POSITION'],at['NORMAL'])
        if key not in cache: P=read(at['POSITION']); cache[key]=(P,shared(P,read(at['NORMAL'])))
        P,R=cache[key]; kind='face' if 'face_00_skin' in name or ('face' in name and 'skin' in name) else 'hair' if 'hair' in name else 'part' if 'eye' in name or 'face' in name else 'body'
        if kind=='part':
            k=(key,kind)
            if k not in cache: n_=write(R.astype(np.float32),'VEC3'); cache[k]=(n_,n_)
            at['NORMAL'],at['_ROUND']=cache[k]; at.pop('TANGENT',None); tris+=g['accessors'][pr['indices']]['count']//3; continue
        idx=read(pr['indices']).reshape(-1).astype(np.int64); used,tri=np.unique(idx,return_inverse=True); tri=tri.reshape(-1,3)
        v=[P[used].astype(float),R[used].astype(float),read(at['TEXCOORD_0'])[used].astype(float),read(at['JOINTS_0'])[used].astype(np.int64),read(at['WEIGHTS_0'])[used].astype(float)]
        if 'cloth' in name and 'shoe' not in name and 'accessory' not in name: v=iron(v,tri,4)
        if kind!='body': v+=[read(t['POSITION'])[used].astype(float) for t in pr.get('targets',[])]
        for _ in range(1 if kind=='hair' or 'shoe' in name else 2): v,tri=split(v,tri,.16 if kind=='hair' else .42,kind=='face' or 'skin' in name)
        ear=kind=='face' and np.abs(v[0][:,0]).min()>.02 # the pieces beside the face that never reach its middle: the ears
        if kind=='face': z=v[0]-head; print('ears' if ear else 'face',z.min(0).round(3),z.max(0).round(3),'nearest the middle',np.abs(z[:,0]).min().round(3),'moves',max([np.abs(x).max() for x in v[5:]],default=0).round(4))
        if ear: v=iron(v,tri,30)
        if kind=='face' and not ear: v=jaw(v,tri,60)
        if kind!='body':
            f=np.float32; ball=unit((v[0]-head)*[1,.55,1]); q=unit(v[1]*[1,.6,1]+ball*(3.2 if kind=='face' else 1.3))
            pr['attributes']={'POSITION':write(v[0].astype(f),'VEC3'),'NORMAL':write(q.astype(f),'VEC3'),'_ROUND':write(v[1].astype(f),'VEC3'),'TEXCOORD_0':write(v[2].astype(f),'VEC2'),'JOINTS_0':write(v[3].astype(np.uint16),'VEC4'),'WEIGHTS_0':write(v[4].astype(f),'VEC4')}
            if ear: pr['attributes']['_FLAT']=write(np.tile(np.array([36,1,-1,-1],f),(len(v[0]),1)),'VEC4')
            if len(v)>5: pr['targets']=[{'POSITION':write(x.astype(f),'VEC3')} for x in v[5:]]
            pr['indices']=write(tri.reshape(-1,1).astype(np.uint32),'SCALAR',34963); tris+=len(tri); continue

        if 'tops' in name: v=press(v,tri,24)
        flat=plain(v,tri,pr['material']) if 'skin' not in name else fingers(v,m)
        c=tubes(v,calm(v[0],v[1],tri,16)); f=np.float32
        pr['attributes']={'POSITION':write(v[0].astype(f),'VEC3'),'NORMAL':write(c.astype(f),'VEC3'),'_ROUND':write(v[1].astype(f),'VEC3'),'TEXCOORD_0':write(v[2].astype(f),'VEC2'),'JOINTS_0':write(v[3].astype(np.uint16),'VEC4'),'WEIGHTS_0':write(v[4].astype(f),'VEC4'),'_FLAT':write(flat.astype(f),'VEC4')}
        pr['indices']=write(tri.reshape(-1,1).astype(np.uint32),'SCALAR',34963); tris+=len(tri)
# a garment's painting becomes a drawing: red = where a fold is in shade, green = seams, ribbing, buttons
def blur(x,r):
    k=max(1,round(r)); 
    for _ in range(3):
        for ax in(0,1):
            c=np.cumsum(np.pad(x,[(k+1,k) if a==ax else (0,0) for a in(0,1)],mode='edge'),axis=ax); n=x.shape[ax]; x=(np.take(c,range(2*k+1,2*k+1+n),ax)-np.take(c,range(n),ax))/(2*k+1)
    return x
from scipy import ndimage
def big(x,n): # leave out specks
    l,_=ndimage.label(x>.2); return x*(np.bincount(l.ravel())>=n)[l]
done={}
for mt in g['materials']:
    if 'cloth' not in mt['name'].lower(): continue
    i=g['textures'][mt['pbrMetallicRoughness']['baseColorTexture']['index']]['source']
    if i in done: continue
    done[i]=1; v=g['bufferViews'][g['images'][i]['bufferView']]; im=Image.open(io.BytesIO(bytes(data[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]))).convert('RGBA'); im=im.resize((2048,2048),Image.LANCZOS)
    import hashlib,os; keep=f"{sys.argv[3] if len(sys.argv)>3 else '.'}/{hashlib.md5(open(__file__,'rb').read().split(b'# a garment')[1]+im.tobytes()).hexdigest()}.png"
    a=np.asarray(im,float); L=a[:,:,:3]@[.35,.5,.15]+6; step=lambda x,lo,hi:np.clip((x-lo)/(hi-lo),0,1)
    if os.path.exists(keep): buf=io.BytesIO(open(keep,'rb').read())
    else:
        wide,mid,soft,fine=blur(L,90),blur(L,16),blur(L,9),blur(L,1.6)
        fold=step(blur(step(1-mid/wide,.08,.12),5),.45,.55); fold=fold*0; line=step(blur(step(1-fine/soft,.10,.20),1.2),.35,.6); line=big(line,1500)
        if 'bottoms' in mt['name'].lower(): line=line*(1-ndimage.binary_dilation(ndimage.binary_erosion(line>.5,iterations=5),iterations=9))
        buf=io.BytesIO(); Image.fromarray(np.stack([fold*255,line*255,0*L,a[:,:,3]],2).astype(np.uint8)).save(buf,'PNG')
        if len(sys.argv)>3: Image.fromarray(np.stack([255-fold*110-line*145]*3,2).clip(0,255).astype(np.uint8)).resize((700,700)).save(f"{sys.argv[3]}/mask_{mt['name'].split('_')[3]}.png")
        open(keep,'wb').write(buf.getvalue())
    while len(data)%4: data.append(0)
    g['bufferViews'].append({'buffer':0,'byteOffset':len(data),'byteLength':len(buf.getvalue())}); data.extend(buf.getvalue()); g['images'][i]={'bufferView':len(g['bufferViews'])-1,'mimeType':'image/png'}
used=set()
for m in g['meshes']:
    for pr in m['primitives']: used|={*pr['attributes'].values(),pr['indices'],*[x for t in pr.get('targets',[]) for x in t.values()]}
used|={s['inverseBindMatrices'] for s in g.get('skins',[]) if 'inverseBindMatrices' in s}; amap={a:i for i,a in enumerate(sorted(used))}; g['accessors']=[g['accessors'][a] for a in sorted(used)]
for m in g['meshes']:
    for pr in m['primitives']:
        pr['attributes']={k:amap[a] for k,a in pr['attributes'].items()}; pr['indices']=amap[pr['indices']]
        if 'targets' in pr: pr['targets']=[{k:amap[a] for k,a in t.items()} for t in pr['targets']]
for s in g.get('skins',[]):
    if 'inverseBindMatrices' in s: s['inverseBindMatrices']=amap[s['inverseBindMatrices']]
views=sorted({a['bufferView'] for a in g['accessors'] if 'bufferView' in a}|{i['bufferView'] for i in g.get('images',[]) if 'bufferView' in i}); vmap={v:i for i,v in enumerate(views)}; fresh=bytearray(); nv=[]
for v in views:
    b_=dict(g['bufferViews'][v]); o_=b_.get('byteOffset',0)
    while len(fresh)%4: fresh.append(0)
    b_['byteOffset']=len(fresh); fresh.extend(data[o_:o_+b_['byteLength']]); nv.append(b_)
g['bufferViews']=nv; data=fresh
for x in g['accessors']+g.get('images',[]):
    if 'bufferView' in x: x['bufferView']=vmap[x['bufferView']]
while len(data)%4: data.append(0)
g['buffers'][0]['byteLength']=len(data); j=json.dumps(g,ensure_ascii=False,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
open(sys.argv[2],'wb').write(b'glTF'+struct.pack('<II',2,28+len(j)+len(data))+struct.pack('<I',len(j))+b'JSON'+j+struct.pack('<I',len(data))+b'BIN\0'+bytes(data))
print(f'{tris} triangles, {(28+len(j)+len(data))/1e6:.1f} MB, {time.time()-t0:.1f} s')
