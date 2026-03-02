import cv2
import numpy as np

img_kaynak = cv2.imread('kaynak.jpg')
img_sablon = cv2.cvtColor(img_kaynak, cv2.COLOR_BGR2GRAY)
template = cv2.imread('sablon.jpg', 0) # Şablonu gri okuyoruz
w, h = template.shape[::-1]

# Eşleştirme uygula.
res = cv2.matchTemplate(img_sablon, template, cv2.TM_CCOEFF_NORMED)
threshold = 0.8
loc = np.where(res >= threshold)

# Sonuçları çiz.
for pt in zip(*loc[::-1]):
    cv2.rectangle(img_kaynak, pt, (pt[0] + w, pt[1] + h), (0, 0, 255), 2)

# Sonucu göster.
cv2.imshow('Sonuc', img_kaynak)
cv2.imwrite('sonuc.jpg', img_kaynak)
cv2.waitKey(0)
cv2.destroyAllWindows()

