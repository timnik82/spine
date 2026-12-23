import sys; sys.path.insert(0,'mock')
import photo
TITLE='Superfície lunar'; PITCH='background:none'; CSS=photo.css('flua')
def scene(): return photo.scene(photo.extend('gen/lua.jpg',1000)[0],'76%',fog=False,birds=False)
