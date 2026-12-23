import sys
from PIL import Image
o=Image.new('RGB',(1840,1400));T=sys.argv[1:3]
for i,t in enumerate(T):
  a=Image.open(f'p-{t}.png').convert('RGB');b=Image.open(f'l-{t}.png').convert('RGB')
  o.paste(a.crop((640,220,1536,660)).resize((915,449)),(i*920,0));o.paste(b.crop((1380,560,1980,800)).resize((915,366)),(i*920,455));o.paste(b.crop((0,0,1200,740)).resize((915,564)),(i*920,826))
o.save('v.png')
