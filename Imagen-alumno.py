
import cv2
# Daniel Nieves NC=1343
# Nombre de la imagen
ruta_imagen = 'Dr. Doom.jpg'
# Cargar la imagen
image = cv2.imread(ruta_imagen)
# Comprobar que la imagen se haya cargado correctamente
if image is None:
    print("Error: No se pudo cargar la imagen.")
    print("Verifica que Dr. Doom.jpg esté en la carpeta del proyecto.")
    exit()
# 1. Lectura y visualización de imágenes
cv2.imshow('Dr.Doom-1343', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
# 2. Conversión entre espacios de color
# 2.1 Convertir imagen a escala de grises
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imwrite('imagen-gris.jpg', gray_image)
print("Imagen en escala de grises guardada.")
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
# 3. Cambiar el tamaño de una imagen
resized_image = cv2.resize(image, (300, 200))
cv2.imwrite('resized_image.jpg', resized_image)
print("Imagen redimensionada guardada.")
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
# 4. Rotar una imagen 90 grados
(h, w) = image.shape[:2]
center = (w // 2, h // 2)
matrix = cv2.getRotationMatrix2D(center, 90, 1.0)
rotated_image = cv2.warpAffine(image, matrix, (w, h))
cv2.imwrite('rotated_image.jpg', rotated_image)
print("Imagen rotada guardada.")
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
# 5. Desenfoque de una imagen
blurred_image = cv2.GaussianBlur(image, (15, 15), 0)
cv2.imwrite('blurred_image.jpg', blurred_image)
print("Imagen desenfocada guardada.")
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
# 6. Detección de bordes mediante Canny
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray_image, 100, 200)
cv2.imwrite('edges.jpg', edges)
print("Imagen de bordes guardada.")
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
# 7. Dibujar un rectángulo y añadir texto
output_image = image.copy()
cv2.rectangle(
    output_image,
    (50, 50),
    (200, 200),
    (255, 0, 0),
    3
)
cv2.putText(
    output_image,
    'OpenCV',
    (60, 40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 255, 0),
    2
)
cv2.imwrite('output_image.jpg', output_image)
print("Imagen con rectangulo y texto guardada.")
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
# 8. Aplicar umbralización binaria
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
_, thresh_image = cv2.threshold(
    gray_image,
    127,
    255,
    cv2.THRESH_BINARY
)
cv2.imwrite('threshold_image.jpg', thresh_image)
print("Imagen umbralizada guardada.")
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
# 9. Detectar contornos y dibujarlos
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray_image, 100, 200)
contours, _ = cv2.findContours(
    edges,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
contours_image = image.copy()
cv2.drawContours(
    contours_image,
    contours,
    -1,
    (0, 255, 0),
    2
)
cv2.imwrite('contours_image.jpg', contours_image)
print("Imagen con contornos guardada.")
# +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
print("\nTodos los ejercicios se ejecutaron correctamente.")