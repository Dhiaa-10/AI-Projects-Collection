import cv2 as cv
import numpy as np
import face_recognition as fr



# img = cv.imread('Resources/lena.png')
# print(type(img))
#
# cv.imshow('Image', img)
# cv.waitKey(0)



cap = cv.VideoCapture(0)

# while True:
#     isTrue, frame = cap.read()
#     if isTrue:
#         frame= cv.resize(frame, (720, 360))
#         cv.imshow('Resources/test_ video.webm', frame)
#     else:
#         break
#
#     if cv.waitKey(20) & 0xFF == ord('q'):
#         break




while True:
    success,imge = cap.read()
    if not success:
        break
    imge=cv.resize(imge,(720,560))
    cv.imshow('frame',imge)

    if cv.waitKey(50) & 0xFF == ord('q'):
        break
cap.release()
cv.destroyAllWindows()
