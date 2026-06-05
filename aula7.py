import cv2

#Carrega a imagem do disco
#Certifique-se de que o caminho da imagem está correto
img = cv2.imread('cartas.png', cv2.IMREAD_GRAYSCALE)
#Verifica se a imagem foi carregada corretamente
if img is None:
    print("Erro:Não foi possível carregar a imagem. Verifique o caminho do ficheiro.")
else:
    orb = cv2.ORB_create()

    keypoints, descriptors = orb.detectAndCompute( img, None)
    
    img_keypoints = cv2.drawKeypoints(img, keypoints, None, color=(0,255,0), flags=0)

    cv2.namedWindow("Original", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Original", 640, 480)
    cv2.imshow("Original", img)

    cv2.namedWindow("Pontos Chave ORB", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Pontos Chave ORB", 640, 480)
    cv2.imshow("Pontos Chave ORB", img_keypoints)

    cv2.moveWindow("Original", 0, 0)
    cv2.moveWindow("Pontos Chave ORB", 660, 0)
    cv2.waitKey(0)
    cv2.destroyAllWindows()