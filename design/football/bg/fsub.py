import sys; sys.path.insert(0,'mock')
import photo
TITLE='Salão submarino'; PITCH='background:none'; CSS=photo.css('fsub')
def scene(): return photo.scene(photo.extend('gen/submarino3.jpg',1250)[0],'80%',fog=False,birds=False)
