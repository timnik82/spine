import sys; sys.path.insert(0,'mock')
import photo
TITLE='Noite de final'; PITCH='background:none'; CSS=photo.css('festadio')
def scene(): return photo.scene(photo.extend('gen/estadio.jpg',1180)[0],'78%',fog=True,birds=False)
