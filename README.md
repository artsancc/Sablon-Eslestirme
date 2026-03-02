# Şablon Eşleştirme

Bu proje, bir ana görsel (kaynak.jpg) içerisinde, önceden belirlenmiş küçük bir parçayı (sablon.jpg) otomatik olarak bulan ve işaretleyen bir görüntü işleme uygulamasıdır.

# Özellikler

Gri Tonlama Dönüşümü: 
Daha hızlı ve tutarlı sonuçlar için şablon ve kaynak görseller gri tonda işlenir.

Hassas Eşleştirme: 
cv2.TM_CCOEFF_NORMED metodu kullanılarak benzerlik oranı hesaplanır.

Eşik Değeri: 
Belirlenen benzerlik oranının üzerindeki tüm eşleşmeler tespit edilir.

Otomatik İşaretleme:
Bulunan tüm eşleşmeler ana görsel üzerinde kırmızı dikdörtgen içine alınır.

# Kullanılan Kütüphaneler

OpenCV 

Numpy

pip install opencv-python numpy

#Input

![kaynak](https://github.com/user-attachments/assets/eed5c143-48cf-4742-b422-c5478eb39106)
![sablon](https://github.com/user-attachments/assets/def115da-2089-4fc5-97b5-34c3699d6f3d)

#Output

![sonuc](https://github.com/user-attachments/assets/4f728c36-1c34-4987-92d1-6aa7dc7ab52b)
