import struct,pathlib,numpy as np,pandas as pd

def read_sav(path):
 b=pathlib.Path(path).read_bytes();layout,ncol,comp,weight,nrow,bias=struct.unpack_from('<5id',b,64); assert layout==2 and comp==1
 p=176; v=[]; long={}; labels={}; last=[]
 while True:
  t,=struct.unpack_from('<i',b,p);p+=4
  if t==2:
   ty,lab,mis,pr,wr,n=struct.unpack_from('<5i8s',b,p);p+=28;n=n.decode().strip(); l=''
   if lab:
    ln,=struct.unpack_from('<i',b,p);p+=4;l=b[p:p+ln].decode(errors='replace');p+=(ln+3)//4*4
   missing=struct.unpack_from('<'+'d'*abs(mis),b,p) if mis else ();p+=abs(mis)*8
   v.append(dict(short=n,type=ty,label=l,missing=missing,missing_type=mis))
  elif t==3:
   n,=struct.unpack_from('<i',b,p);p+=4;last=[]
   for _ in range(n):
    val,=struct.unpack_from('<d',b,p);ln=b[p+8];last.append((val,b[p+9:p+9+ln].decode(errors='replace')));p+=8+((1+ln+7)//8)*8
  elif t==4:
   n,=struct.unpack_from('<i',b,p);p+=4
   for i in struct.unpack_from('<'+'i'*n,b,p):labels[v[i-1]['short']]=dict(last)
   p+=4*n
  elif t==6:
   n,=struct.unpack_from('<i',b,p);p+=4+80*n
  elif t==7:
   sub,size,n=struct.unpack_from('<3i',b,p);p+=12
   if sub==13:long=dict(x.split('=',1) for x in b[p:p+size*n].decode().strip('\x00').split('\t') if '=' in x)
   p+=size*n
  elif t==999:p+=4;break
  else:raise ValueError(t)
 assert len(v)==ncol
 values=[]
 while len(values)<nrow*ncol:
  codes=b[p:p+8];p+=8
  for c in codes:
   if c==0:continue
   if c==252:break
   ty=v[len(values)%ncol]['type']
   if c==253:
    raw=b[p:p+8];p+=8;val=raw if ty!=0 else struct.unpack('<d',raw)[0]
   elif c==255:val=np.nan
   elif c==254:val=b' '*8
   else:val=c-bias
   values.append(np.nan if isinstance(val,float) and val<-1e300 else val)
 assert len(values)==nrow*ncol
 a=np.array(values,dtype=object).reshape(nrow,ncol);d={};meta=[]
 for i,x in enumerate(v):
  if x['type']==-1:continue
  name=long.get(x['short'],x['short']).lower();x['name']=name;x['value_labels']=labels.get(x['short'],{})
  if x['type']>0:
   slots=(x['type']+7)//8;d[name]=[b''.join(row).decode(errors='replace').strip() for row in a[:,i:i+slots]]
  else:d[name]=a[:,i].astype(float)
  meta.append(x)
 return pd.DataFrame(d),pd.DataFrame(meta)
