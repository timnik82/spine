import sys; sys.path.insert(0,'mock')
import photo
TITLE='Navio afundado'; PITCH='background:none'; CSS=photo.css('fmar')
def scene(): return photo.scene(photo.extend('gen/mar2.jpg',1290)[0],'76%',fog=False,birds=False)
