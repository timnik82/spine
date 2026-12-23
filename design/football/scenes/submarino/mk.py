L,T,Wi,H=59.34,15.99,26.27,39.84
def box(l,t,w,h):return f"  top: {(t-T)/H*100:.2f}%;\n  left: {(l-L)/Wi*100:.2f}%;\n  width: {w/Wi*100:.2f}%;\n  height: {h/H*100:.2f}%;\n"
def org(l,t,w,h,x,y):
    px=(1165+x)/20.48;py=(230+y)/15.26
    return f"  transform-origin: {(px-l)/w*100:.0f}% {(py-t)/h*100:.0f}%;\n"
agua=box(59.57,24.77,26.56,26.87)
c=(73.49,23.39,14.55,17.04)
a=[(59.96,31.59,16.31,8.91),(62.79,34.53,13.72,15.01),(68.02,35.52,9.08,15.47)]
css=open('tpl.css').read()
css=css.replace('/*AGUA*/',agua).replace('/*CORPO*/',box(*c))
for i,q in enumerate(a):css=css.replace(f'/*T{i+1}*/',box(*q)+org(*q,372,318))
open('/home/user/spine/src/components/worlds/submarino.css','w').write(css)
