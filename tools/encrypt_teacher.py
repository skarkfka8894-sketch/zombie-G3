# 가람쌤 그림을 입장 비밀번호로 암호화해 teacher.enc 만들고 index.html에 SALT/IV 넣기
# 사용: python3 encrypt_teacher.py 원본그림.webp 사이트폴더 비밀번호
import sys,os,base64,re
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
src,site,pw=sys.argv[1],sys.argv[2],sys.argv[3].strip()
salt=os.urandom(16);iv=os.urandom(12)
key=PBKDF2HMAC(algorithm=hashes.SHA256(),length=32,salt=salt,iterations=200000).derive(pw.encode())
open(os.path.join(site,'teacher.enc'),'wb').write(AESGCM(key).encrypt(iv,open(src,'rb').read(),None))
p=os.path.join(site,'index.html');s=open(p).read()
s=re.sub(r"const SALT='[^']*',IV='[^']*';",f"const SALT='{base64.b64encode(salt).decode()}',IV='{base64.b64encode(iv).decode()}';",s)
open(p,'w').write(s);print('ok')
