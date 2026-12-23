import sys; sys.path.insert(0,'mock')
import photo
TITLE='Lisboa ao anoitecer'; PITCH='background:none'; CSS=photo.css('flisboa')
def scene(): return photo.scene(photo.extend('gen/lisboa2.jpg',1250)[0],'78%',fog=True,birds=False)
