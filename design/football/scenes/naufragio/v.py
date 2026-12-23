from PIL import Image
o=Image.new('RGB',(1810,1210));b=(420,800,760,1240);c=(900,600,1420,900)
for i,n in enumerate(('c1','filled','cut')):
  a=Image.open(n+'.png');o.paste(a.crop(b).resize((600,776),3),(i*605,0));o.paste(a.crop(c).resize((600,346),3),(i*605,780))
o.save('v.png')
