import cv2

#captura de video
cap = cv2.VideoCapture(0)
#Carrega a imagem do disco
#Certifique-se de que o caminho da imagem está correto
fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=16, detectShadows=True)
if not cap.isOpened():
    print("Erro: Não foi possível abrir a webcam.")
else:
    while True:
        ret, frame = cap.read()

        if not ret:
            print("Erro: Não foi possível ler o frame da webcam.")
            break
        fgmask = fgbg.apply(frame)

        #Exibe o frame original e a máscara de primeiro plano
        cv2.imshow('Original', frame)
        cv2.imshow('Mascara de Primeiro Plano', fgmask)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()