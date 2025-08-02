
import pyQRCode
import png
from pyqrcode import QRCode

s="shubhamtiwari2043@gmail.com"
url= pyQRCode.create(s)
url.svg("myqr.svg", Scale=8 )
url.png('mqr.png', Scale=6)