from PIL import Image
W='/home/user/spine/public/worlds/'
n=Image.open(W+'naufragio.webp').convert('RGB'); n.crop((980,40,1720,800)).resize((1480,1520)).save('c1.png')
s=Image.open(W+'submarino.webp').convert('RGB'); s.crop((1120,140,1860,960)).resize((1480,1640)).save('c2.png'); s.save('s.png')
s.crop((200,560,1000,980)).point(lambda v:min(255,v*2)).resize((1600,840)).save('c3.png')
l=Image.open(W+'lua.webp').convert('RGB'); l.crop((1380,560,1940,800)).resize((1680,720)).save('c4.png')
