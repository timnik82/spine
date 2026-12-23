import sys; sys.path.insert(0,'mock')
import photo
TITLE='Vale jurássico'; PITCH='background:none'; CSS=photo.css('fdinos')
def scene(): return photo.scene(photo.extend('gen/dinos.jpg',1230)[0],'70%',fog=True,birds=False)
