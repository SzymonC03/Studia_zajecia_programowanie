import numpy as np
import cv2
from imutils.object_detection import non_max_suppression


def detektor(image_path):
    image = cv2.imread(image_path)
    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

    rects, weights = hog.detectMultiScale(
        image, winStride=(4, 4), padding=(8, 8), scale=1.05
    )

    rects_array = np.array([[x, y, x + w, y + h] for (x, y, w, h) in rects])
    pick = non_max_suppression(rects_array, probs=None, overlapThresh=0.65)

    for xA, yA, xB, yB in pick:
        cv2.rectangle(image, (xA, yA), (xB, yB), (0, 255, 0), 2)
    liczba_ludzi = len(pick)
    print(f"Wykryto osób: {liczba_ludzi}")
    cv2.imwrite("wynik_detekcji.jpg", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return liczba_ludzi
