import sys
from PIL import Image
o=Image.new('RGB',(1840,1480))
for i,t in enumerate(sys.argv[1:5]):o.paste(Image.open(f'p-{t}.png').convert('RGB').crop((520,200,1480,980)).resize((915,743)),((i%2)*920,(i//2)*740))
o.save('v.png')
