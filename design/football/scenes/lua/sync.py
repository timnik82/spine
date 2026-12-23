# copy the boxes assets.py measured into lua.css
import re,subprocess
out=subprocess.run(['python3','assets.py'],capture_output=True,text=True).stdout
p='/home/user/spine/src/components/worlds/lua.css';s=open(p).read()
M={'estrelas-1':'.fb-lua-stars--1','estrelas-2':'.fb-lua-stars--2','estrelas-3':'.fb-lua-stars--3','estrelas-4':'.fb-lua-stars--4','atmosfera':'.fb-lua-rim','cidades':'.fb-lua-cities','base':'.fb-lua-windows'}
for n,b in re.findall(r'lua-([\w-]+)\.webp.*\n((?:  \w+: .*\n){4})',out):
    b=re.sub(r'(\.\d*?)0+%',lambda m:(m[1] if m[1]!='.' else '')+'%',b)
    s,k=re.subn(re.escape(M[n])+r' \{\n(?:  (?:top|left|width|height): .*\n){4}',lambda m:M[n]+' {\n'+b,s);assert k==1,n
s=re.sub(r'(\.fb-lua-light--base \{\n  top: )[\d.]+%',r'\g<1>42.7%',s)
open(p,'w').write(s)
