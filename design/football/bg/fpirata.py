import sys; sys.path.insert(0,'mock')
import photo
TITLE='Baía dos piratas'; PITCH='background:none'; CSS=photo.css('fpirata')
def scene(): return photo.scene(photo.extend('gen/pirata.jpg',1270)[0],'76%',fog=True,birds=False)
