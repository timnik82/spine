import sys; sys.path.insert(0,'mock')
import photo
TITLE='Templo na selva'; PITCH='background:none'; CSS=photo.css('fselva')
def scene(): return photo.scene(photo.extend('gen/selva.jpg',1330)[0],'86%',fog=True,birds=False)
