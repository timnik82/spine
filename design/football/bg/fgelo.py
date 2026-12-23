import sys; sys.path.insert(0,'mock')
import photo
TITLE='Aurora polar'; PITCH='background:none'; CSS=photo.css('fgelo')
def scene(): return photo.scene(photo.extend('gen/gelo.jpg',1080)[0],'80%',fog=True,birds=False)
