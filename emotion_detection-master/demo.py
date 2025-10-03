'''
python emotion_app.py --input webcam
python emotion_app.py --input image --path data_demo/friends1.jpg
'''
import utils_emotion as fed
import cv2
from imutils.video import VideoStream
import imutils
import argparse

# instanciar detector
Detector = fed.predict_emotions()
type_input = 'image'

if type_input == 'image':
    # ----------------------------- image -----------------------------
    #ingestar data
    im = cv2.imread('data_demo/friends1.jpg')
    # detectar_rostro
    emotions,boxes_face = Detector.get_emotion(im)
    # visualizacion
    if len(emotions)!=0:
        img_post = fed.bounding_box(im,boxes_face,emotions)
    else:
        img_post = im
    cv2.imshow('emotion_detection',img_post)
    cv2.imwrite('result.jpg', img_post) 
    cv2.waitKey(0)