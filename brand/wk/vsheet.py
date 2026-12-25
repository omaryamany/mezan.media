import sys,subprocess,os
from PIL import Image
n=sys.argv[1];ts=sys.argv[2].split(',')
ims=[]
for t in ts:
    f=f'out/_f_{n}_{t}.png';subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',t,'-i',f'out/{n}.mp4','-frames:v','1',f],check=True);ims.append(Image.open(f).convert('RGB'));os.remove(f)
W,H=ims[0].size;s=float(sys.argv[3]) if len(sys.argv)>3 else 0.3
S=Image.new('RGB',(int(W*s)*len(ims),int(H*s)))
for i,im in enumerate(ims):S.paste(im.resize((int(W*s),int(H*s))),(i*int(W*s),0))
S.save(f'out/vs_{n}.jpg',quality=85)
